"""249c: fixed parameters, a slow start for the wealth tax, and a stylised council rule (does L grow and then settle?). A study driver; NO change under `model/`.
Household arm, `median_mid`, the 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, case E0. DIRECTIONAL ONLY: one seed, 200 paths, a stylised rule.

How the study reaches into the model without editing it (everything is put back after each run):
  * the wealth tax rate. The schedule is a function `rate_fn(W / index)` made once per run by `schedule.rate_function`. Scaling tau_0 and tau_m by the same factor mu scales the marginal rate by exactly mu
    (the logistic's (tau_m - tau_0) / tau_0 does not change), so a multiplier per path and year is applied to the function's value. The function does not know the year, so the household hook's `pre(book, t, g)`
    (called at the start of every year) is wrapped to record t. The multiplier is read at the path of each element (path-major, as the book is laid out); an array whose length is not a multiple of the paths
    is left alone and counted (`ODD`, expected 0). Check 2 below: a constant mu of 0.5 equals the run of the schedule with tau_0 and tau_m halved, bit for bit.
  * B, the phased start, is open-loop: mu(t) = min(1, r0 + (1 - r0)(t - 1) / N), the same on every path; one run.
  * C, the stylised rate rule, needs L, which the waterfall computes AFTER the receipts of all years. The walk runs forward and the waterfall is causal, so a run on the first Y rows of the paths gives the same
    receipts and L for years 1 to Y - 1 (row Y holds the horizon settlement, 120c; `short_m1` of the runner relies on the same property). Year k's multiplier is decided from the L of the years before it: a run
    on k rows with the multipliers known so far gives L for years 1 to k - 1; the rule is applied to year k - 1; k goes up one year at a time (about 50 full-run equivalents per case and x). Check 3: the final run's L
    gives back the multiplier path by the rule (count of differences, expected 0), and a truncated run's rows equal the full run's.
  * C2, the rule that moves the pace x instead of the rate, sits in the replacement hook (a subclass of `core.replacement.Replacement` put in its place for the run): one run.
The rule C (per path and year, from the first year after the fill): L above (1 + a) L* for k years running -> mu falls by the share d; L below p L* for k years running -> mu rises by the share d; otherwise unchanged;
mu in [0.25, 1/tau_m = 1.111] (the brief's cap of 1.5 is not reachable: see FLOOR, CAP); the tests use the year's closing L and target of the waterfall record and are not restarted after a step (the rule can move every year once a run has reached k). C2 is the same test on the
pace: xm (a multiplier of x) *(1 + d) when L is high, *(1 - d) when low, floor 0, no cap (reported), tested in the hook on the L the pause test reads.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/249c-council-rule/council.py --all [--workers 2] [--paths 200] [--out results/249c-council-rule]"""
import sys, json, time, argparse, importlib.util, subprocess, types, multiprocessing as mp
sys.path.insert(0, 'model'); sys.argv, _argv = ['x', '--arm', 'household'], sys.argv
def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); sys.modules[name] = m; s.loader.exec_module(m); return m
sw = _load('sw', 'results/217c-screening/sweep.py')
s4 = _load('s4', 'results/217c-screening/sweep_series4.py')
from dataclasses import replace
import numpy as np
from model_v3.core import replacement as rp, revenue as rv, schedule as sched
from model_v3.runner import runner as R, fund_switches as fs, arm as ARM

TOL, T = 1e-9, 100
FLOOR, CAP = 0.25, 1.0 / 0.9                      # the brief says a cap of 1.5; a multiplier above 1 / tau_m puts the top marginal rate above 100% of the gain, which `schedule.rate_function` refuses (tau_m <= 1) and which breaks the I1 check (mu 1.5: I1 fails, found in this brief); the cap is therefore 1 / tau_m = 1.111
XS = (1, 2, 3, 5, 10)
CFG = dict(mu=None, rule=None)                     # mu: (T, P) multiplier on the wealth tax rate, or None; rule: the C2 settings or None
YEAR = [0]
ODD = [0]
HOOK = [None]


# ---- the patches --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
class Council(rp.Replacement):
    """The 208c hook; with CFG['rule'] set (C2) the pace x is scaled per path by xm, which the year's closing L moves."""

    def __init__(self, b, gdp, spec=None):
        super().__init__(b, gdp, spec)
        Tn, P = self.gdp.shape
        self.rule = CFG['rule']
        self.xm, self.hi, self.lo = np.ones(P), np.zeros(P, int), np.zeros(P, int)
        self.XM = np.ones((Tn, P))
        HOOK[0] = self

    def demand(self, t):
        base = self._base(t)
        step = np.minimum(1.0 - self.phi, self.spec['m'][:, None] * self.spec['x'] * self.xm[None, :]) * self._open(self.phi)
        self.seen = (base, step)
        self.d, self.delta = (self.phi * base).sum(axis=0), (step * base).sum(axis=0)
        return self.d, self.delta

    def after(self, t, residual, S, L, surplus, St, Lt):
        self.XM[t] = self.xm
        out = super().after(t, residual, S, L, surplus, St, Lt)
        if self.rule:
            a, d, k, p = self.rule['a'], self.rule['d'], self.rule['k'], self.spec['p']
            hi, lo = self.started & (L > (1.0 + a) * Lt + TOL), self.started & (L < p * Lt - TOL)
            self.hi, self.lo = np.where(hi, self.hi + 1, 0), np.where(lo, self.lo + 1, 0)
            self.xm = np.maximum(np.where(self.hi >= k, self.xm * (1.0 + d), np.where(self.lo >= k, self.xm * (1.0 - d), self.xm)), 0.0)
        return out


def _rate_function(orig):
    def rf(k, tau_0, tau_m, w_min, form='logistic'):
        base = orig(k, tau_0, tau_m, w_min, form)
        def f(W):
            v = np.asarray(base(W), float)
            if CFG['mu'] is None:
                return v
            n = v.shape[0] if v.ndim else 0
            P = CFG['mu'].shape[1]
            if n == 0 or n % P:
                ODD[0] += 1
                return v
            return v * np.repeat(CFG['mu'][YEAR[0] - 1], n // P)
        return f
    return rf


class patched:
    def __enter__(self):
        self.o = (rv.rp.Replacement, sched.rate_function, ARM.HouseholdHook.pre)
        orig_pre = ARM.HouseholdHook.pre

        def pre(hk, book, t, g):
            YEAR[0] = t
            return orig_pre(hk, book, t, g)
        rv.rp.Replacement, sched.rate_function, ARM.HouseholdHook.pre = Council, _rate_function(sched.rate_function), pre
        return self

    def __exit__(self, *a):
        rv.rp.Replacement, sched.rate_function, ARM.HouseholdHook.pre = self.o


def core(ctx, th, gr, gd, x, rows=T, mu=None, rule=None, n=3, p=0.75, o=20.0, spec=None):
    """One run (the first `rows` years), as sweep.one does it; mu (T, P) or None; rule the C2 settings or None. Returns the core result (`.r` is revenue.py's result)."""
    CFG['mu'], CFG['rule'] = (None if mu is None else np.asarray(mu, float)[:rows]), rule
    r = {'I-D8o': x / 100.0, 'I-D8l': float(n), 'I-D8s': 0, 'I-D8q': p, 'I-D8m': o}
    try:
        with patched():
            return R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, r)), th, spec or sw.SPEC, gr[:rows], gd[:rows], full=True)
    finally:
        CFG['mu'], CFG['rule'] = None, None


# ---- the rule C ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def step_mu(mu_prev, L, Lt, started, hi_run, lo_run, a, d, k, p):
    """One year of the rule: the counts of years running, then the multiplier of the next year."""
    hi, lo = started & (L > (1.0 + a) * Lt + TOL), started & (L < p * Lt - TOL)
    hi_run, lo_run = np.where(hi, hi_run + 1, 0), np.where(lo, lo_run + 1, 0)
    mu = np.where(hi_run >= k, mu_prev * (1.0 - d), np.where(lo_run >= k, mu_prev * (1.0 + d), mu_prev))
    return np.clip(mu, FLOOR, CAP), hi_run, lo_run


def run_rule_c(ctx, th, gr, gd, x, d, a, k, p=0.75, k0=4):
    """The final run of the rule C and the multiplier path; see the module note."""
    P = gr.shape[1]
    MU = np.ones((T, P))
    hi_run, lo_run = np.zeros(P, int), np.zeros(P, int)
    for y in range(k0, T + 1):                                           # a run on y rows gives L for years 1 to y - 1; the rule then sets year y's multiplier
        raw = core(ctx, th, gr, gd, x, rows=y, mu=MU)
        f = raw.r['fund']
        L, Lt, fill = np.asarray(f['L'])[y - 2], np.asarray(f['L_target'])[y - 2], np.asarray(f['fill'])
        started = (fill > 0) & (fill <= y - 1)                          # year y - 1 is the fill year or later
        MU[y - 1], hi_run, lo_run = step_mu(MU[y - 2], L, Lt, started, hi_run, lo_run, a, d, k, p)
    return core(ctx, th, gr, gd, x, rows=T, mu=MU), MU


def replay_mu(raw, MU, a, d, k, p=0.75):
    """The multiplier path the rule gives from a full run's own L: the fixed point check (count of (year, path) cells that differ; expected 0)."""
    f = raw.r['fund']
    L, Lt, fill = np.asarray(f['L']), np.asarray(f['L_target']), np.asarray(f['fill'])
    P = L.shape[1]
    out, hi_run, lo_run = np.ones((T, P)), np.zeros(P, int), np.zeros(P, int)
    for t in range(1, T):                                                # year t + 1 from year t
        started = (fill > 0) & (fill <= t)
        out[t], hi_run, lo_run = step_mu(out[t - 1], L[t - 1], Lt[t - 1], started, hi_run, lo_run, a, d, k, p)
    out[:3] = 1.0
    return int((np.abs(out[3:] - MU[3:]) > 0).sum())


# ---- the measures --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEC = tuple(range(10, 101, 10))


def qs(a, ax=1):
    return np.percentile(a, (10, 50, 90), axis=ax)


def measures(raw, MU=None, XM=None):
    """One run's measures and the by-year series (quantiles over paths)."""
    r, f = raw.r, raw.r['fund']
    L, Lt, gdp = np.asarray(f['L']), np.asarray(f['L_target']), np.asarray(r['gdp'])
    rec = sw.per_path(r)
    ns, fail, nocommit, p3 = s4.size4(raw)
    ratio = np.where(Lt > TOL, L / np.where(Lt > TOL, Lt, 1.0), np.nan)
    zero = L <= TOL
    out = dict(political_success=float(1 - fail.mean()), fund_failure_share=float(rec['fund_fail'].mean()), p3_check_max_abs_diff=p3,
               fill=dict(p10_p50_p90=[float(v) for v in np.percentile(rec['fill'][rec['fill'] > 0], (10, 50, 90))] if (rec['fill'] > 0).any() else None, never_share=float((rec['fill'] == 0).mean())),
               start=dict(p10_p50_p90=[float(v) for v in np.percentile(rec['start_year'][rec['start_year'] > 0], (10, 50, 90))] if (rec['start_year'] > 0).any() else None, never_share=float((rec['start_year'] == 0).mean())),
               L_zero_ever_share=float(zero.any(axis=0).mean()), L_zero_year100_share=float(zero[-1].mean()),
               L_over_Lstar_decades={str(t): [float(v) for v in np.nanpercentile(ratio[t - 1], (10, 50, 90))] for t in DEC}, L_zero_share_decades={str(t): float(zero[t - 1].mean()) for t in DEC},
               L_in_band_year100=None, M1a_pct_gdp_decades={str(t): [float(v) for v in np.percentile(np.asarray(r['M1a'])[t - 1], (10, 50, 90))] for t in DEC},
               L_pct_gdp_decades={str(t): [float(v) for v in np.percentile(100.0 * L[t - 1] / gdp[t - 1], (10, 50, 90))] for t in DEC})
    for g in ('six', 'all'):
        for qq in (0.5, 0.9):
            tt = rec[f'T_{g}_{qq:g}']
            out[f'T_{g}_{qq:g}'] = dict(p10_p50_p90=[float(v) for v in np.percentile(tt[tt > 0], (10, 50, 90))] if (tt > 0).any() else None, never_share=float((tt == 0).mean()))
    for nme in s4.NAMES:
        v = ns[nme]
        out['P14_' + nme] = [float(z) for z in s4.summ4(v, fail, nme != 'first_unmet_year')]
    series = dict(L_over_Lstar=qs(np.nan_to_num(ratio, nan=0.0)), L_zero_share=zero.mean(axis=1), M1a=qs(np.asarray(r['M1a'])), L_pct_gdp=qs(100.0 * L / gdp))
    if MU is not None:
        out['mu'] = dict(decades={str(t): [float(v) for v in np.percentile(MU[t - 1], (10, 50, 90))] for t in DEC}, end_median=float(np.median(MU[-1])), at_floor_year100=float((MU[-1] <= FLOOR + 1e-12).mean()),
                         at_cap_year100=float((MU[-1] >= CAP - 1e-12).mean()), floor_ever=float((MU <= FLOOR + 1e-12).any(axis=0).mean()), cap_ever=float((MU >= CAP - 1e-12).any(axis=0).mean()),
                         min=float(MU.min()), max=float(MU.max()))
        series['mu'] = qs(MU)
    if XM is not None:
        out['xm'] = dict(decades={str(t): [float(v) for v in np.percentile(XM[t - 1], (10, 50, 90))] for t in DEC}, end_median=float(np.median(XM[-1])), zero_year100_share=float((XM[-1] <= 1e-12).mean()), max=float(XM.max()))
        series['xm'] = qs(XM)
    return out, {k: np.asarray(v, np.float32) for k, v in series.items()}


def boundary(xs, succ, line=0.75):
    """The x at which political success crosses `line`, by linear interpolation between the grid points (as 238c): '<min' when x = min fails, '>max' when none fails."""
    xs, succ = list(xs), list(succ)
    if succ[0] < line:
        return f'<{xs[0]}'
    for i in range(1, len(xs)):
        if succ[i] < line:
            return round(xs[i - 1] + (succ[i - 1] - line) / (succ[i - 1] - succ[i]) * (xs[i] - xs[i - 1]), 2)
    return f'>{xs[-1]}'


# ---- the cases -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
CASES = [('base', dict(kind='base'))]
CASES += [(f'B_N{N}_r{int(r0 * 100)}', dict(kind='ramp', N=N, r0=r0)) for N in (5, 10) for r0 in (0.25, 0.5)]
CASES += [(f'C_d{int(d * 100)}_a{a:g}_k3', dict(kind='rate', d=d, a=a, k=3)) for d in (0.02, 0.05) for a in (0.5, 1.0)]
CASES += [(f'C2_d{int(d * 100)}_a{a:g}_k3', dict(kind='pace', d=d, a=a, k=3)) for d in (0.02, 0.05) for a in (0.5, 1.0)]
CTX = None


def one(job):
    name, cfg, x = job
    ctx, th, gr, gd = CTX
    t0 = time.time()
    MU = XM = None
    odd0 = ODD[0]
    if cfg['kind'] == 'base':
        raw = core(ctx, th, gr, gd, x)
    elif cfg['kind'] == 'ramp':
        r = np.minimum(1.0, cfg['r0'] + (1.0 - cfg['r0']) * np.arange(T) / cfg['N'])
        MU = np.tile(r[:, None], (1, gr.shape[1]))
        raw = core(ctx, th, gr, gd, x, mu=MU)
    elif cfg['kind'] == 'rate':
        raw, MU = run_rule_c(ctx, th, gr, gd, x, cfg['d'], cfg['a'], cfg['k'])
    else:
        raw = core(ctx, th, gr, gd, x, rule=dict(d=cfg['d'], a=cfg['a'], k=cfg['k']))
        XM = HOOK[0].XM.copy()
    m, ser = measures(raw, MU, XM)
    m['seconds'] = round(time.time() - t0, 1)
    m['odd_rate_calls'] = ODD[0] - odd0
    if cfg['kind'] == 'rate':
        m['fixed_point_differences'] = replay_mu(raw, MU, cfg['a'], cfg['d'], cfg['k'])
    rec = sw.per_path(raw.r)
    return name, x, m, ser, {k: v for k, v in rec.items() if k in ('fill', 'start_year', 'political_n', 'T_six_0.5', 'T_six_0.9', 'unmet')}


def checks(ctx, th, gr, gd):
    """1: the no-rule, full-rate point against the stored 217c point (per-path fields, then the aggregate measures; at the model of 241c one path differs in four fields, see the report); 2: a constant mu of 0.5 equals the halved schedule; 3: a truncated run's rows equal the full run's."""
    out = {}
    eq = lambda a, b: int(not np.array_equal(a, b, equal_nan=True))
    d1, cmp, paths_bad, agg_bad, seen = {}, 0, {}, {}, set()
    for fname, pname in (('household_paths.npz', 'household_points.json'), ('household_2_X_paths.npz', 'household_2_X_points.json')):
        old, pts = np.load('results/217c-screening/' + fname), json.load(open('results/217c-screening/' + pname))['points']
        for x in XS:
            kk = sw.key(dict(x=x, n=3, case=0, p=0.75, o=20.0))
            if kk not in pts or x in seen:
                continue
            seen.add(x)
            rec = sw.per_path(core(ctx, th, gr, gd, x).r)
            bad = {f: int((old[f'{kk}/{f}'] != v).reshape(len(v), -1).any(axis=1).sum()) for f, v in rec.items() if eq(old[f'{kk}/{f}'], v)}
            d1[f'x{x}'], cmp = len(bad), cmp + len(rec)
            paths_bad[f'x{x}'] = bad                                                       # field -> number of paths that differ
            ag = sw.agg(rec)
            agg_bad[f'x{x}'] = [m for m in ag if json.dumps(ag[m]) != json.dumps(pts[kk]['measures'][m])]
    out['equality_217c_fields_differing_by_x'], out['equality_217c_fields_compared_per_x'] = d1, len(rec)
    out['equality_217c_paths_differing_by_x_and_field'], out['equality_217c_aggregate_measures_differing_by_x'] = paths_bad, agg_bad
    a = sw.per_path(core(ctx, th, gr, gd, 5, mu=np.full((T, gr.shape[1]), 0.5)).r)
    b = sw.per_path(core(ctx, th, gr, gd, 5, spec=dict(sw.SPEC, tau_0=sw.SPEC['tau_0'] / 2, tau_m=sw.SPEC['tau_m'] / 2)).r)
    out['constant_mu_half_vs_halved_schedule_differences'] = sum(eq(a[k], b[k]) for k in a)
    out['constant_mu_half_fields_compared'] = len(a)
    # a mu that varies by year and path: the truncated run's rows 1 to Y-1 equal the full run's
    mu = np.clip(1.0 + 0.15 * np.sin(np.arange(T)[:, None] / 7.0 + np.arange(gr.shape[1])[None, :] / 13.0), FLOOR, CAP)
    full, part = core(ctx, th, gr, gd, 5, mu=mu).r, core(ctx, th, gr, gd, 5, rows=40, mu=mu).r
    out['truncated_rows_differences'] = sum(eq(np.asarray(full['fund'][k])[:39], np.asarray(part['fund'][k])[:39]) for k in ('S', 'L', 'Lt', 'due', 'paidS', 'paidL', 'unmet', 'D')) + eq(np.asarray(full['M1a'])[:39], np.asarray(part['M1a'])[:39])
    out['odd_rate_calls_total'] = ODD[0]
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--all', action='store_true'); ap.add_argument('--paths', type=int, default=200); ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--out', default='results/249c-council-rule'); ap.add_argument('--cases', default=''); ap.add_argument('--xs', default=','.join(map(str, XS)))
    a = ap.parse_args(_argv[1:])
    t0 = time.time()
    CTX = sw.setup('household', a.paths)
    xs = [int(v) for v in a.xs.split(',')]
    sel = [c for c in CASES if not a.cases or c[0] in a.cases.split(',')]
    chk = checks(*CTX)
    print('checks', chk, f'{time.time() - t0:.0f} s', flush=True)
    jobs = [(n, c, x) for n, c in sorted(sel, key=lambda c: c[1]['kind'] != 'rate') for x in xs]       # the slow ones first
    import os, pickle
    os.makedirs(f'{a.out}/partial', exist_ok=True)
    pf = lambda j: f'{a.out}/partial/{j[0]}_x{j[2]}.pkl'
    todo = [j for j in jobs if not os.path.exists(pf(j))]                       # a job is saved when it ends, so an interrupted run restarts where it stopped (partial/ is not committed)

    def run_job(j):
        r = one(j)
        pickle.dump(r, open(pf(j) + '.tmp', 'wb')); os.replace(pf(j) + '.tmp', pf(j))
        print('done', j[0], j[2], f'{time.time() - t0:.0f} s', flush=True)
        return r
    if a.workers > 1 and todo:
        with mp.get_context('fork').Pool(a.workers) as pool:
            list(pool.imap_unordered(run_job, todo, chunksize=1))
    else:
        [run_job(j) for j in todo]
    res = [pickle.load(open(pf(j), 'rb')) for j in jobs]
    results = {f'{n}/x{x}': dict(case=n, x=x, settings=dict(sel_cfg for sel_cfg in dict(CASES)[n].items()), measures=m) for n, x, m, _, _ in res}
    np.savez_compressed(f'{a.out}/series.npz', **{f'{n}/x{x}/{k}': v for n, x, _, s, _ in res for k, v in s.items()})
    np.savez_compressed(f'{a.out}/paths.npz', **{f'{n}/x{x}/{k}': v for n, x, _, _, p in res for k, v in p.items()})
    bnd = {n: boundary(xs, [results[f'{n}/x{x}']['measures']['political_success'] for x in xs]) for n, _ in sel}
    json.dump(dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths=a.paths, seed=sw.SEED, schedule=sw.SPEC, xs=xs, floor=FLOOR, cap=CAP,
                   seconds=round(time.time() - t0, 1), checks=chk, boundary_x_at_75=bnd, results=results), open(f'{a.out}/results.json', 'w'), indent=1)
    print('boundary x at 75%:', bnd, f'{time.time() - t0:.0f} s')
