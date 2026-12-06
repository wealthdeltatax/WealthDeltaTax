"""294c: relax the burden cap. What tax rates does each take need, and what is the ceiling? ANALYSIS ONLY: nothing under `model/` changes; the 268c driver (`results/council-scenario/run.py`) is loaded as is, as in 286c.
The 268c council (G1, the 256c hold on the 272c D5_n10_m8 detector, the 266c order one tax at a time), situations a and b as in 268c, the first N of the 10,000 paths drawn at seed 20261118, scenario none, the constant 2.82% levy, x 10,
the register's phase-two multiplier (the 268c council as it is). The take M2 does not depend on the levy, the pace or the phase-two multiplier (the household arm is exogenous to them, 094r); the pace outputs are by-products at one x.
The schedule is RESHAPED, not scaled (the author's ruling 2026-12-06): `tau_m` is the top marginal rate (a share of the gain), and the take is raised by `tau_0` (the entry rate), the threshold ratio (W_min over the median house price) and `k_ln` (the logistic in ln W).
Grid per situation: tau_m {0.7, 0.9, 1.0, 1.25, 1.5} x tau_0 {0.04, 0.08, 0.12, 0.2} x ratio {0.5, 0.25, 0.1} x k_ln {0.5, 1, 2, 4}, plus a probe of tau_m 1.02, 1.05, 1.1 at (0.04, 0.5, 1) that places where the top rate above 100% of the gain breaks the model.
A cell the model cannot run (the schedule is not progressive, ratio 0.1 as in 260c; or I1 fails in the household arm) is a recorded row with its first error line, never a crash and never dropped: that is how the cap is reported as an output.
`rate_function` refuses tau_m above 1, so a cell with tau_m above 1 is built as the same schedule at tau_m 1 and tau_0 / tau_m, times the constant multiplier mu = tau_m (`council_two.core`'s `mu`: T = mu x tau(W / W_min) G, so tau_0 and tau_m both scale and the shape is the same).
Regime labels: tau_m <= 1 is "taxation of gains", tau_m > 1 "redistribution of wealth" (the author, 2026-12-06: not claimed to be politically feasible).
Stages (from the repo root, NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/relaxed-cap/run.py STAGE ..., on Actions only):
  checks   the early check (brief 294c): 286c's M2 1.0 and 1.5 cells, rebuilt by the multiplier route (lam as 286c) and by the direct schedule (tau_0 and tau_m scaled), must give 286c's stored take and pace; the mu route with tau_m 0.9 equals the direct build. A miss writes checks.json and stops.
  grid     every cell of the grid at GRID_PATHS paths: cells.jsonl (one row per cell, written as it finishes) and grid.json (the run record)
  all      checks, grid (the study run)
--smoke cuts the paths and the grid, to test the code."""
import sys, json, time, argparse, importlib.util, os, subprocess, csv, itertools, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('stage', choices=('checks', 'grid', 'all'))
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv, sys.argv = sys.argv, ['x', 'checks'] + (['--smoke'] if ARGS.smoke else [])


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


cs = _load('run268', 'results/council-scenario/run.py')
sys.argv = _argv
import numpy as np
from dataclasses import replace
from model_v3.core import burden as bd

ct, sw = cs.ct, cs.sw
SEED = 20261118
SM = ARGS.smoke
GRID_PATHS = 40 if SM else 200
X_RUN = 10.0                                                                     # the pace of every cell: the take does not depend on it; the pace outputs are read at this one x
TAU_M = (0.9, 1.25) if SM else (0.7, 0.9, 1.0, 1.25, 1.5)
TAU_0 = (0.04, 0.2) if SM else (0.04, 0.08, 0.12, 0.2)
RATIOS = (0.5, 0.1) if SM else (0.5, 0.25, 0.1)
K_LN = (1.0, 4.0) if SM else (0.5, 1.0, 2.0, 4.0)
PROBE = (1.05,) if SM else (1.02, 1.05, 1.1)                                     # tau_m above 1 on the central shape: where does I1 break
SPEC0 = dict(cs.sw.SPEC)                                                         # the 217c schedule: tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5
R286 = 'results/effective-rate-frontier/stage1-run47648930696'                   # 286c stage 1 (run 47648930696, commit 320b221): the stored calibration and cells
REAL_RETURN_PCT = 4.3                                                            # the brief's mean real return, % a year, for the arithmetic bound
IP = {}
N_ONE = len(cs.ASC)


class _Rows:
    """Stands in for `fund_switches` inside council_two.core only: adds EXTRA to the fund rows (I-D8p, the phase-two multiplier), for the early check against 286c's m 1.0 cells. Every other attribute is the module's."""
    EXTRA = {}

    def __init__(self, mod):
        self._m = mod

    def __getattr__(self, k):
        return getattr(self._m, k)

    def setting(self, mode='off', replacement=(), rows=None):
        return self._m.setting(mode, replacement, {**(rows or {}), **self.EXTRA})


ct.fs = _Rows(ct.fs)


def regime(tau_m):
    return 'taxation of gains' if tau_m <= 1.0 + 1e-12 else 'redistribution of wealth'


def build(tau_m, tau_0, ratio, k_ln):
    """(spec, mu) of a reshaped schedule: tau_m <= 1 goes to `rate_function` as it is; above 1 it is the schedule at tau_m 1 and tau_0 / tau_m, times the constant mu = tau_m."""
    if tau_m <= 1.0 + 1e-12:
        return dict(SPEC0, tau_0=float(tau_0), tau_m=float(tau_m), ratio=float(ratio), k_ln=float(k_ln)), 1.0
    return dict(SPEC0, tau_0=float(tau_0) / tau_m, tau_m=1.0, ratio=float(ratio), k_ln=float(k_ln)), float(tau_m)


def core(sit, n_paths, spec, mu_value=1.0, x=X_RUN, p2=None, force_mu=False):
    """One run on the first n_paths of the 10,000 drawn: the 268c council, the constant levy, scenario none. mu_value 1 passes no `mu` (as 268c) unless force_mu; p2 a number overrides I-D8p (286c's m 1.0 cells)."""
    ctx, th, gr, gd = cs.context(SEED, cs.N_ALL)
    cs.set_sit(sit, ctx)
    _Rows.EXTRA = {} if p2 is None else {'I-D8p': float(p2)}
    mu = np.full((ct.T, n_paths), float(mu_value)) if (mu_value != 1.0 or force_mu) else None
    ct.ODD[0] = 0
    try:
        raw = ct.core(ctx, {**th, 'I-D7a': cs.LEVY}, gr[:, :n_paths], gd[:, :n_paths], x, council=dict(cs.COUNCIL), mu=mu, adv=None, spec=spec)
    finally:
        _Rows.EXTRA = {}
    if mu is not None and ct.ODD[0]:
        raise RuntimeError(f'the rate multiplier was not applied in {ct.ODD[0]} calls (length not a multiple of the paths)')
    return raw, ct.HOOK[0]


def commit():
    return subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()


def pool_map(fn, jobs, unordered=False):
    if ARGS.workers > 1 and len(jobs) > 1:
        with mp.get_context('fork').Pool(ARGS.workers) as p:
            it = p.imap_unordered(fn, jobs, chunksize=1) if unordered else p.map(fn, jobs, chunksize=1)
            for r in it:
                yield r
    else:
        for j in jobs:
            yield fn(j)


def nm(v, f):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(f(v)) if v.size else None


def metrics(raw, hk):
    """Per-cell scalars: the take (M2 over the short window by band, M2b, the median payer), the base (payers' wealth over GDP), the outcomes of the run, and M2 on the initial wealth as well as the evolving (the brief's open question)."""
    r = raw.r
    rec = sw.per_path(r)
    pf, ff = np.asarray(rec['political_n']) > 0, np.asarray(rec['fund_fail']) > 0
    start = hk.start_year

    def years(phi):
        full = phi >= 1.0 - 1e-9
        has = full.any(axis=0) & (start > 0)
        return np.where(has, full.argmax(axis=0) + 1 - start + 1, np.nan)

    y6, y9 = years(hk.phi_group(hk.names[:6])), years(hk.phi_group(None))
    six_never, nine_never = ~np.isfinite(y6), ~np.isfinite(y9)
    fl, ok, P = raw.fl, raw.ok, len(pf)
    lo, hi = raw.lo['short'], raw.hi['short']
    gate = lambda v: np.where(ok, v, np.nan)
    m2 = bd.m2(fl, lo, hi)
    net, w0, wt = bd._net(fl, True), fl['w0'], fl['wt'][None, :, None]
    win = bd._window(net.shape[0], lo, hi, net.shape[2])[:, None, :] & (net > 0) & (w0 > 0)
    w_init = np.broadcast_to(w0[:1], w0.shape)                                     # the line's wealth in year 1, not the year's start
    m2_init = bd._ratio(np.where(win & (w_init > 0), wt * net ** 2 / np.where(w_init > 0, w_init, 1.0), 0.0).sum((0, 1)), np.where(win & (w_init > 0), wt * net, 0.0).sum((0, 1)))
    f = np.asarray(raw.run['wbase']) / np.asarray(r['gdp'])                        # payers' mean wealth over GDP, (T, P)
    f0, f30 = f[:3].mean(axis=0), f[27:30].mean(axis=0)
    okf = (f0 > 0) & (f30 > 0)
    p75 = lambda y: (lambda v: None if not np.isfinite(v) else float(v))(np.percentile(np.where(np.isfinite(y), y, np.inf), 75, method='higher'))
    out = dict(n_paths=int(P), success=float(1 - pf.mean()), political_failure=float(pf.mean()), fund_failure=float(ff.mean()), started=float((start > 0).mean()),
               six_never=float(six_never.mean()), nine_never=float(nine_never.mean()), six_done_nine_never=float((~six_never & nine_never).mean()),
               years_six_median=nm(y6, np.median), years_nine_median=nm(y9, np.median), years_six_p75_all=p75(y6), years_nine_p75_all=p75(y9),
               M2_short=nm(gate(m2['overall']), np.mean), M2_on_initial_short=nm(gate(m2_init), np.mean), M2b_short=nm(gate(bd.m2b(fl, lo, hi)['overall']['mean']), np.mean),
               median_payer_p50=nm(gate(cs.median_payer(fl, lo, hi)), np.median), median_payer_mean=nm(gate(cs.median_payer(fl, lo, hi)), np.mean),
               payer_wealth_gdp_change_30y_pct=nm(100 * (f30[okf] / f0[okf] - 1.0), np.median),                # median over paths, years 28 to 30 against years 1 to 3: erosion of the payers' base (the payers, not the top decile; S3 reads the decile)
               growth_pct=float(100 * cs.C.growth(raw)))
    for k in m2:
        if k != 'overall':
            out[f'M2_{k}'] = nm(gate(m2[k]), np.mean)
    return out


# ---- the early check --------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def checks():
    res, bad = {}, []
    cal = json.load(open(f'{R286}/calib.json'))
    cells = list(csv.DictReader(open(f'{R286}/cells.csv')))
    for sit in cs.SIT:
        for target in (1.0, 1.5):
            c = cal[f'{sit}|0.5|{target}']
            lam = c['lam']
            row = next(r for r in cells if (r['sit'], r['ratio'], r['levy'], r['p2'], r['target_M2'], r['x']) == (sit, '0.5', 'constant', 'm1.0', str(target), '10.0'))
            via_mu = metrics(*core(sit, GRID_PATHS if SM else 200, dict(SPEC0), lam, p2=1.0))                                # 286c's route: the 217c shape, mu = lam
            direct = metrics(*core(sit, GRID_PATHS if SM else 200, dict(SPEC0, tau_0=lam * SPEC0['tau_0'], tau_m=lam * SPEC0['tau_m']), 1.0, p2=1.0))   # the same schedule, built directly
            keys = ('M2_short', 'success', 'fund_failure', 'years_nine_median', 'years_six_median')
            stored = {k: (None if row[k] == '' else float(row[k])) for k in keys}
            same = lambda a, b: (a is None and b is None) or (a is not None and b is not None and abs(a - b) <= 1e-9 * max(1.0, abs(b)))
            ok = all(same(via_mu[k], stored[k]) for k in keys) and all(abs((via_mu[k] or 0) - (direct[k] or 0)) <= 1e-6 * max(1.0, abs(via_mu[k] or 0)) for k in keys)
            res[f'{sit}_{target}'] = dict(lam=lam, stored=stored, via_mu={k: via_mu[k] for k in keys}, direct={k: direct[k] for k in keys}, ok=bool(ok), M2_286c_calibrated=c['M2'])
            print('check', sit, target, res[f'{sit}_{target}'], flush=True)
            if not ok:
                bad.append(f'{sit}_{target}')
    # the mu route against the direct schedule it stands for, at a top rate of 0.9 (no I1 issue): (tau_0 0.02, tau_m 0.45) x 2 is (0.04, 0.9)
    a = metrics(*core('a', GRID_PATHS if SM else 200, dict(SPEC0, tau_0=0.04 / 2.0, tau_m=0.45, k_ln=1.0), 2.0))
    b = metrics(*core('a', GRID_PATHS if SM else 200, dict(SPEC0, tau_0=0.04, tau_m=0.9, k_ln=1.0), 1.0))
    res['mu_route_equivalence'] = dict(via_mu=a['M2_short'], direct=b['M2_short'], ok=bool(abs(a['M2_short'] - b['M2_short']) <= 1e-9 * abs(b['M2_short']) and abs(a['success'] - b['success']) <= 0.005))
    print('check mu_route_equivalence', res['mu_route_equivalence'], flush=True)
    if not res['mu_route_equivalence']['ok']:
        bad.append('mu_route_equivalence')
    res['commit'], res['stop'] = commit(), bad
    json.dump(res, open(f'{ARGS.out}/checks.json', 'w'), indent=1)
    if not SM and bad:
        sys.exit(f'294c early check: {bad} do not reproduce 286c; stop (see checks.json)')


# ---- the grid ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def _cell(job):
    sit, tau_m, tau_0, ratio, k_ln, tag = job
    t0 = time.time()
    row = dict(sit=sit, tag=tag, tau_m=tau_m, tau_0=tau_0, ratio=ratio, k_ln=k_ln, regime=regime(tau_m), top_rate=tau_m, top_rate_over_100pct=bool(tau_m > 1.0 + 1e-12),
               route='spec' if tau_m <= 1.0 + 1e-12 else 'mu', bound_pct=round(tau_m * REAL_RETURN_PCT, 3))
    try:
        spec, mu = build(tau_m, tau_0, ratio, k_ln)
        row.update(metrics(*core(sit, GRID_PATHS, spec, mu)))
        row['error'] = None
    except Exception as e:
        row['error'] = f'{type(e).__name__}: {str(e)[:200]}'
    row['wall_s'] = round(time.time() - t0, 1)
    print('cell', sit, tag, tau_m, tau_0, ratio, k_ln, 'M2', row.get('M2_short'), row['error'] or '', flush=True)
    return row


def grid():
    cs.context(SEED, cs.N_ALL)                                                   # the draw once, before the fork
    jobs = [(s, tm, t0, r, k, 'grid') for s in cs.SIT for tm, t0, r, k in itertools.product(TAU_M, TAU_0, RATIOS, K_LN)]
    jobs += [(s, tm, 0.04, 0.5, 1.0, 'probe') for s in cs.SIT for tm in PROBE]
    t0, n = time.time(), 0
    with open(f'{ARGS.out}/cells.jsonl', 'w') as f:
        for row in pool_map(_cell, jobs, unordered=True):
            f.write(json.dumps(row) + '\n')
            f.flush()
            n += 1
    json.dump(dict(brief='294c', stage=1, commit=commit(), seed=SEED, paths=[0, GRID_PATHS], draw=cs.N_ALL, x=X_RUN, council='268c', levy='constant 2.82% (I-D7a)', scenario='none', tau_m=list(TAU_M), tau_0=list(TAU_0), ratios=list(RATIOS),
                   k_ln=list(K_LN), probe=list(PROBE), real_return_pct=REAL_RETURN_PCT, cells=n, situations=list(cs.SIT), early_check_against=f'{R286} (286c stage 1, run 47648930696, commit 320b221)', wall_s=round(time.time() - t0)),
              open(f'{ARGS.out}/grid.json', 'w'), indent=1)


if __name__ == '__main__':
    os.makedirs(ARGS.out, exist_ok=True)
    if ARGS.stage in ('checks', 'all'):
        checks()
    if ARGS.stage in ('grid', 'all'):
        grid()
