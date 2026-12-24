"""265c: a council that trims the rate only once replacement is complete (the author's hypothesis, tested in the right order). ANALYSIS ONLY: nothing under `model/` changes.
Imports the 256c driver (`results/256c-council-stall/stall.py`: the council hook, scenarios A3 and A4) which imports the 253c one (`council_two.py`: `core` with a rate multiplier mu per path and year, A1, A2) and the 254c wrapper (`corr.py`). Corrected inputs of 255c: net financial and pension,
s = 68.64% (1.1% a year) and 98.17% (2.1%); household arm, `median_mid`, the 217c schedule, n 3, p 0.75, o 20 bp, E0, seed 20261118, 200 paths. x of 2 and 3 at 1.1%; 3, 4 and 5 at 2.1%.
Rules (a multiplier mu per path and year; year y is decided from the closing L, the target and phi6 of year y - 1, by the 249c truncated replay: a run on the first y rows gives the same receipts and L for years 1 to y - 1), mu is 1 until the path's phi6 (the six taxes' replaced share) has reached 1:
  T1_d  after phi6 = 1: L/L* above 3: mu x (1 - d); L/L* below 1.5: mu x (1 + d); floor 0.25, cap 1.111 (d 2% and 5%: T1_2, T1_5).
  T2    the same band (1.5 to 3) but proportional: above 3 mu x (1 - min(0.10, 0.02 (L/L* - 3))), below 1.5 mu x (1 + min(0.10, 0.05 (1.5 - L/L*))).
  T3_d  T1 with the cut on the top of the schedule only: the marginal rate becomes tau_0 + m (rate - tau_0), the base rate tau_0 is unchanged.
Bases: P0 (passive council) and G1 (pace governor). A passive base with no trim is run beside every case (the comparison for a late stall).
Scenarios (the late stalls, after year 60): none, A1L (growth 0 in years 60 to 79: every class gain and the fund's asset return), A2L (a 30% fall of every class and of the fund's assets in year 70).
Measures: L/L* band by decade, the time until L/L* has stayed in 1.5 to 3 for 10 years, mu by decade and at the end, the wealth-tax equivalent (receipts over payer wealth, the M2 reading), receipts over GDP, the share of paths with L at zero after year 60, unmet commitments (P14), fund failure,
refunds; summaries as p10, median, mean and p90 over paths, with the share of paths where a measure is never reached.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/265c-rate-trim/trim.py [--workers 4] [--out DIR] [--paths 200]"""
import sys, json, time, argparse, importlib.util, subprocess, os, pickle, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='results/265c-rate-trim')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--rules', default='T1_2,T1_5,T2,T3_2,T3_5')
ap.add_argument('--bases', default='P0,G1')
ap.add_argument('--advs', default='none,A1L,A2L')
ap.add_argument('--combos', default='1:2,1:3,2:3,2:4,2:5')
ARGS = ap.parse_args()
_argv, sys.argv = sys.argv, ['x']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


ST = _load('st', 'results/256c-council-stall/stall.py')
sys.argv = _argv
import numpy as np
from model_v3.runner import arm as ARM
from model_v3.core import fund_design as fd
ct, C, sw = ST.ct, ST.C, ST.sw
TOL, T = ct.TOL, ct.T
FLOOR, CAP = 0.25, ct.CAP
TAU0 = sw.SPEC['tau_0']
TOP = [False]                                                                      # True: the multiplier scales the rate above the base rate only (T3)
ct.TOPFLAG = False
DEC = tuple(range(10, 101, 10))


# ---- the rate function: T3 scales the part above the base rate -----------------------------------------------------------------------------------------------------------------------------------
def _rate_function(orig):
    def rf(k, tau_0, tau_m, w_min, form='logistic'):
        base = orig(k, tau_0, tau_m, w_min, form)

        def f(W):
            v = np.asarray(base(W), float)
            if ct.CFG['mu'] is None:
                return v
            n = v.shape[0] if v.ndim else 0
            P = ct.CFG['mu'].shape[1]
            if n == 0 or n % P:
                ct.ODD[0] += 1
                return v
            m = np.repeat(ct.CFG['mu'][ct.YEAR[0] - 1], n // P)
            return np.where((v >= tau_0) & (m != 1.0), tau_0 + (v - tau_0) * m, v) if TOP[0] else v * m
        return f
    return rf


ct._rate_function = _rate_function


# ---- the late stalls A1L and A2L (the 253c A1 and A2 moved after year 60) -------------------------------------------------------------------------------------------------------------------------
class patched3:
    def __enter__(self):
        self.p = ST.patched2()
        self.p.__enter__()
        self.o = (ARM.HouseholdHook._gn, fd.mix_return, ARM.HouseholdHook._year)
        gn1, mix1, yr1 = self.o

        def _gn(hk, g):
            gn, a, t = gn1(hk, g), ct.ADV[0], ct.YEAR[0]
            if a == 'A1L' and 60 <= t <= 79:
                return {k: np.zeros_like(np.asarray(v, float)) for k, v in gn.items()}
            if a == 'A2L' and t == 70:
                return {k: np.full_like(np.asarray(v, float), -0.30) for k, v in gn.items()}
            return gn

        def mix(r, safe=None, safe_share=0.0):
            r = np.array(mix1(r, safe, safe_share), float)
            if ct.ADV[0] == 'A1L':
                r[59:79] = 0.0
            elif ct.ADV[0] == 'A2L' and len(r) > 69:
                r[69] = (1.0 + r[69]) * 0.7 - 1.0
            return r

        def year(self_, q, inc, sav, acc, gn):
            a, t = ct.ADV[0], ct.YEAR[0]
            if (a == 'A1L' and 60 <= t <= 79) or (a == 'A2L' and t == 70):
                return C._orig(self_, q, inc, sav, acc, gn)
            return yr1(self_, q, inc, sav, acc, gn)
        ARM.HouseholdHook._gn, fd.mix_return, ARM.HouseholdHook._year = _gn, mix, year
        return self

    def __exit__(self, *a):
        ARM.HouseholdHook._gn, fd.mix_return, ARM.HouseholdHook._year = self.o
        self.p.__exit__(*a)


ct.patched = patched3


# ---- the rules -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def step_mu(rule, mu, ratio, done):
    """One year's update of the multiplier (P,) from the previous year's L/L* and whether phi6 has reached 1."""
    if rule[0] == 'T2':
        down = np.where(ratio > 3.0, 1.0 - np.minimum(0.10, 0.02 * (ratio - 3.0)), 1.0)
        up = np.where(ratio < 1.5, 1.0 + np.minimum(0.10, 0.05 * (1.5 - ratio)), 1.0)
        f = down * up
    else:
        d = rule[1]
        f = np.where(ratio > 3.0, 1.0 - d, np.where(ratio < 1.5, 1.0 + d, 1.0))
    return np.clip(np.where(done, mu * f, mu), FLOOR, CAP)


def parse_rule(name):
    if name == 'T2':
        return ('T2', 0.0, False)
    k, d = name.split('_')
    return (k, int(d) / 100.0, k == 'T3')


def ratio_of(f):
    L, Lt = np.asarray(f['L']), np.asarray(f['L_target'])
    return np.where(Lt > TOL, L / np.where(Lt > TOL, Lt, 1.0), 0.0)


def phi6_of(hk):
    return hk.phi_group(hk.names[:6])


def run_rule(ctx, th, gr, gd, x, council, adv, rule):
    """The 249c truncated replay: year y's multiplier from the run on the first y rows. mu is 1 until a path completes, so the loop starts the year after the first completion of the all-ones run."""
    P = gr.shape[1]
    MU = np.ones((T, P))
    raw0 = ct.core(ctx, th, gr, gd, x, rows=T, mu=MU, council=council, adv=adv)
    ph = phi6_of(ct.HOOK[0])
    tc = np.where((ph >= 1.0 - 1e-9).any(axis=0), (ph >= 1.0 - 1e-9).argmax(axis=0) + 1, T + 1)
    y0 = max(4, int(tc.min()) + 1)
    for y in range(y0, T + 1):
        raw = ct.core(ctx, th, gr, gd, x, rows=y, mu=MU, council=council, adv=adv)
        ratio = ratio_of(raw.r['fund'])[y - 2]
        done = phi6_of(ct.HOOK[0])[y - 2] >= 1.0 - 1e-9
        MU[y - 1] = step_mu(rule, MU[y - 2], ratio, done)
    return ct.core(ctx, th, gr, gd, x, rows=T, mu=MU, council=council, adv=adv), MU, y0


def replay_diff(raw, MU, rule):
    """Fixed point: the multiplier recomputed from the final run's own L and phi6 against the one used (cells that differ, expected 0)."""
    ratio, ph = ratio_of(raw.r['fund']), phi6_of(ct.HOOK[0])
    out = np.ones_like(MU)
    for t in range(1, T):
        out[t] = step_mu(rule, out[t - 1], ratio[t - 1], ph[t - 1] >= 1.0 - 1e-9)
    out[:3] = 1.0
    return int((np.abs(out[3:] - MU[3:]) > 0).sum())


# ---- the measures ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def q4(v, tol=None):
    v = np.asarray(v, float)
    v = v[~np.isnan(v)]
    return [float(z) for z in (np.percentile(v, 10), np.median(v), v.mean(), np.percentile(v, 90))] if len(v) else [None] * 4


def trim_measures(raw, MU, adv):
    f, r = raw.r['fund'], raw.r
    L, gdp, ratio = np.asarray(f['L']), np.asarray(r['gdp']), ratio_of(f)
    wbase = np.asarray(raw.run['wbase'], float)
    wdt = np.asarray(r['wdt_bn'], float)
    ph = phi6_of(ct.HOOK[0])
    P = L.shape[1]
    inband = (ratio >= 1.5) & (ratio <= 3.0)
    run = np.zeros(P, int)
    tband = np.zeros(P, int)
    for t in range(T):
        run = np.where(inband[t], run + 1, 0)
        tband = np.where((tband == 0) & (run >= 10), t + 1, tband)                # the year the 10-year stay in the band is first completed
    reached = tband > 0
    tcomp = np.where((ph >= 1.0 - 1e-9).any(axis=0), (ph >= 1.0 - 1e-9).argmax(axis=0) + 1, 0)
    wte = np.where(wbase > 0, 100.0 * wdt / np.where(wbase > 0, wbase, 1.0), np.nan)       # receipts over the payers' wealth, percent a year (the M2 reading)
    m1a = np.asarray(r['M1a'], float)
    last = lambda a: a[90:].mean(axis=0)
    out = dict(
        six_complete_share=float((tcomp > 0).mean()), six_complete_year=q4(tcomp[tcomp > 0]) if (tcomp > 0).any() else [None] * 4,
        ratio_by_decade={str(t): q4(ratio[t - 10:t].mean(axis=0)) for t in DEC}, ratio_after80=q4(np.median(ratio[80:], axis=0)), ratio_after80_median_over_paths_and_years=float(np.median(ratio[80:])),
        L_zero_after60_share=float((L[60:] <= TOL).any(axis=0).mean()), L_zero_year100_share=float((L[-1] <= TOL).mean()),
        band_reached_share=float(reached.mean()), band_never_share=float(1 - reached.mean()), band_year=q4(tband[reached]) if reached.any() else [None] * 4,
        band_years_after_completion=q4((tband - tcomp)[reached & (tcomp > 0)]) if (reached & (tcomp > 0)).any() else [None] * 4,
        share_in_band_years91_100=float(inband[90:].mean()), share_above3_years91_100=float((ratio[90:] > 3.0).mean()),
        wte_years91_100=q4(np.nanmean(wte[90:], axis=0)), wte_years31_40=q4(np.nanmean(wte[30:40], axis=0)), M1a_years91_100=q4(last(m1a)), M1a_years31_40=q4(m1a[30:40].mean(axis=0)))
    if MU is not None:
        top = TAU0 + MU * (sw.SPEC['tau_m'] - TAU0) if ct.TOPFLAG else sw.SPEC['tau_m'] * MU
        out['mu'] = dict(end=q4(MU[-1]), years91_100=q4(last(MU)), by_decade={str(t): q4(MU[t - 1]) for t in DEC}, share_at_floor_year100=float((MU[-1] <= FLOOR + 1e-9).mean()), share_at_cap_year100=float((MU[-1] >= CAP - 1e-9).mean()),
                         share_ever_below_1=float((MU < 1.0 - 1e-9).any(axis=0).mean()), share_never_trimmed=float((MU >= 1.0 - 1e-9).all(axis=0).mean()), top_rate_years91_100=q4(last(top)))
    return out


def one(job):
    rule, base, code, x, adv, tag = job
    ctx, th, gr, gd = ST.CTX[tag]
    ST.set_code(code, ctx)
    cfg = dict(ct.CASES['G1'] if base == 'G1' else {})
    a = None if adv == 'none' else adv
    t0 = time.time()
    if rule == 'none':
        TOP[0], ct.TOPFLAG = False, False
        raw, MU, y0, fp = ct.core(ctx, th, gr, gd, x, council=cfg, adv=a), None, None, None
    else:
        rl = parse_rule(rule)
        TOP[0], ct.TOPFLAG = rl[2], rl[2]
        raw, MU, y0 = run_rule(ctx, th, gr, gd, x, cfg, a, rl)
        fp = replay_diff(raw, MU, rl)
        TOP[0] = False
    hk = ct.HOOK[0]
    m, ser = ct.measures(raw, None)
    e, es = ct.extra(raw, hk, None)
    m.update(e)
    m['trim'] = trim_measures(raw, MU, adv)
    m['replay_start_year'], m['fixed_point_cells_differing'] = y0, fp
    m['growth_pct_a_year'] = 100 * C.growth(raw)
    m['seconds'] = round(time.time() - t0, 1)
    if MU is not None:
        ser['mu'] = np.percentile(MU, (10, 50, 90), axis=1)
    return job, m, ser


def neutral_checks(tag):
    """A trim that never moves (d = 0) equals the passive base with no rule (per-path fields differing), both bases, x 3, both growths; the constant multiplier of 0.5 on the top only equals the schedule with the top halved (informational)."""
    ctx, th, gr, gd = ST.CTX[tag]
    eq = lambda a, b: int(not np.array_equal(a, b, equal_nan=True))
    nd = {}
    for code in (1, 2):
        ST.set_code(code, ctx)
        for base in ('P0', 'G1'):
            cfg = dict(ct.CASES[base])
            ref = sw.per_path(ct.core(ctx, th, gr, gd, 3, council=cfg).r)
            for nm, top in (('T1_0', False), ('T3_0', True)):
                if (code, base, top) not in ((1, 'P0', False), (1, 'G1', True), (2, 'P0', True), (2, 'G1', False)):
                    continue                                                        # four of the eight cells (each is a full replay)
                TOP[0] = top
                raw, MU, _ = run_rule(ctx, th, gr, gd, 3, cfg, None, ('T1', 0.0, top))
                TOP[0] = False
                nd[f'code{code}_{base}_{nm}'] = sum(eq(ref[k], v) for k, v in sw.per_path(raw.r).items())
    return dict(neutral_rule_differences_vs_passive_at_x3=nd)


RUN = {}


def run_job(j):
    r = one(j)
    pickle.dump(r, open(RUN['pf'](j) + '.tmp', 'wb'))
    os.replace(RUN['pf'](j) + '.tmp', RUN['pf'](j))
    print('done', *j, f'{time.time() - RUN["t0"]:.0f} s', flush=True)
    return r


def run_jobs(jobs, out):
    os.makedirs(f'{out}/partial', exist_ok=True)
    RUN['t0'] = time.time()
    RUN['pf'] = lambda j: f'{out}/partial/{j[0]}_{j[1]}_c{j[2]}_x{j[3]}_{j[4]}_{j[5]}.pkl'
    todo = [j for j in jobs if not os.path.exists(RUN['pf'](j))]
    todo.sort(key=lambda j: j[0] == 'none')                                         # the slow replays first
    if ARGS.workers > 1 and todo:
        with mp.get_context('fork').Pool(ARGS.workers) as pool:
            list(pool.imap_unordered(run_job, todo, chunksize=1))
    else:
        [run_job(j) for j in todo]
    return [pickle.load(open(RUN['pf'](j), 'rb')) for j in jobs]


def main():
    t0 = time.time()
    os.makedirs(ARGS.out, exist_ok=True)
    rules, bases, advs = ARGS.rules.split(','), ARGS.bases.split(','), ARGS.advs.split(',')
    combos = [tuple(int(v) for v in c.split(':')) for c in ARGS.combos.split(',')]
    ST.CTX['small'] = sw.setup('household', ARGS.paths)
    C.MODE['y'] = float(ST.CTX['small'][0].arm['inputs']['yreg']['mid'])
    chk = neutral_checks('small')
    print('checks', chk, f'{time.time() - t0:.0f} s', flush=True)
    jobs = [(rl, b, c, x, a, 'small') for rl in ['none'] + rules for b in bases for (c, x) in combos for a in advs]
    res = run_jobs(jobs, ARGS.out)
    R = {f'{rl}/{b}/c{c}/x{x}/{a}': dict(rule=rl, base=b, code=c, x=x, adv=a, measures=m) for (rl, b, c, x, a, tag), m, _ in res}
    np.savez_compressed(f'{ARGS.out}/series.npz', **{f'{rl}/{b}/c{c}/x{x}/{a}/{k}': v.astype(np.float32) for (rl, b, c, x, a, tag), _, ser in res for k, v in ser.items()})
    json.dump(dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths=ARGS.paths, seed=sw.SEED, schedule=sw.SPEC, floor=FLOOR, cap=CAP, rules=rules, bases=bases, advs=advs, combos=combos,
                   reinvestment=dict(labels=ST.LABEL, s_pct={c: ST.PARAM[c] for c in (1, 2)}), checks=chk, seconds=round(time.time() - t0, 1), results=R), open(f'{ARGS.out}/results.json', 'w'), indent=1, default=float)
    print(f'done: {len(R)} runs, {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
