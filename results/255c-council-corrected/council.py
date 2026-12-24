"""255c: the 253c council study at the corrected reinvestment shares (net financial and pension, the 254c route in `results/255c-headline-corrected/corr.py`), with graceful-slowdown measures. ANALYSIS ONLY: nothing under `model/` changes.
Imports `results/253c-council-two/council_two.py` (the council hook, the adverse scenarios A1 and A2, `core`, `measures`, `extra`): cases P0 (passive), G1 (pace governor on the forecast), G2 (slope rule, k 3), G3 (n and p raised when L is projected short); G4 is out (it breaks the
fund at every 253c case), G5 is not run. Cases by reinvestment: code 0 no extra gain (P0 and G1 only, the reference), code 1 the total share s that gives 1.1% a year of payer wealth over GDP, code 2 the share that gives 2.1% (the 237c measure; secant at seed 1,
x 5%, 1,000 paths, tolerance 0.05 points, as `results/255c-headline-corrected/run.py`, so the two studies use the same s).
Stage 1: 200 paths, seed 20261118, x of 2, 3, 4, 5, 6, 8, scenarios none, A1 (zero growth in years 30 to 49), A2 (a 30% valuation fall in year 40). Stage 2: 1,000 paths for P0 and G1 at the three x nearest the P0 boundary of each case (the 75% line, stage 1).
Graceful slowdown, per job: fund failure (refunds or running costs unpaid), the share of paths with a deferred or paused commitment, reversals per path, P14a to P14d, delivered replacement of the six taxes at years 30, 50, 100 and the years to complete (253c `extra`),
and L over L* from year 30: the lowest point (p10, median, p90 over paths), the share of paths below 1 at the lowest point, with L at zero from year 30, and the recovery (the share of the paths below 1 at their lowest that are back at 1 by year 100, and the median years from the lowest point to it).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/255c-council-corrected/council.py [--workers 4] [--out DIR] [--paths 200] [--big 1000]"""
import sys, json, time, argparse, importlib.util, subprocess, os, pickle, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='results/255c-council-corrected')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--big', type=int, default=1000)
ap.add_argument('--tol', type=float, default=0.0005)
ap.add_argument('--xs', default='2,3,4,5,6,8')
ap.add_argument('--cases', default='P0,G1,G2k3,G3')
ARGS = ap.parse_args()
_argv, sys.argv = sys.argv, ['x']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


ct = _load('ct', 'results/253c-council-two/council_two.py')
sys.argv = _argv
import numpy as np
C = _load('corr', 'results/255c-headline-corrected/corr.py')
sw = ct.sw
TOL, T = ct.TOL, ct.T
TARGET = {1: 0.011, 2: 0.021}
PARAM = {0: 0.0}
LABEL = {0: 'no extra gain', 1: 'net financial and pension, 1.1% a year', 2: 'net financial and pension, 2.1% a year'}
CTX = {}


def set_code(code, ctx):
    ct.DELTA.clear()
    C.set_s(PARAM[code], ctx)


ct.set_s = lambda code, ctx: set_code(code, ctx)                     # ct.one is not used: one2 below; kept so ct.checks-style code that names set_s also works


def graceful(raw, adv):
    """L over L* from year 30 on: the lowest point and the recovery, per path (the state the council and the scenario leave the fund in)."""
    f = raw.r['fund']
    L, Lt = np.asarray(f['L']), np.asarray(f['L_target'])
    ratio = np.where(Lt > TOL, L / np.where(Lt > TOL, Lt, 1.0), 0.0)
    w = ratio[29:]                                                    # years 30 to 100
    imin = w.argmin(axis=0)
    mn = w.min(axis=0)
    P = w.shape[1]
    below = mn < 1.0
    rec, yrs = np.zeros(P, bool), np.full(P, np.nan)
    for p in np.nonzero(below)[0]:
        after = w[imin[p]:, p] >= 1.0
        if after.any():
            rec[p], yrs[p] = True, float(after.argmax())
    zero_from30 = (L[29:] <= TOL).any(axis=0)
    q = lambda v: [float(z) for z in np.percentile(v, (10, 50, 90))] if len(v) else [None] * 3
    return dict(L_over_Lstar_min_from_year30=q(mn), L_over_Lstar_min_year_median=float(np.median(imin + 30)), share_below_target_at_lowest=float(below.mean()), share_L_zero_from_year30=float(zero_from30.mean()),
                recovered_by_year100_share_of_below=float(rec[below].mean()) if below.any() else None, years_to_recover_median=float(np.nanmedian(yrs[below])) if below.any() and rec[below].any() else None,
                L_over_Lstar_year29_median=float(np.median(ratio[28])), L_over_Lstar_year100=q(ratio[-1]))


def one2(job):
    name, code, x, adv, tag = job
    ctx, th, gr, gd = CTX[tag]
    set_code(code, ctx)
    cfg = dict(ct.CASES[name])
    t0 = time.time()
    a = None if adv == 'none' else adv
    raw = ct.core(ctx, th, gr, gd, x, council=cfg, adv=a)
    hk = ct.HOOK[0]
    m, ser = ct.measures(raw, None)
    e, es = ct.extra(raw, hk, None)
    m.update(e)
    m['graceful'] = graceful(raw, adv)
    m['growth_pct_a_year'] = 100 * C.growth(raw)
    m['seconds'] = round(time.time() - t0, 1)
    return job, m, {**ser, **es}


def calibrate(ctx):
    th, gr, gd = ctx[1:]
    out = {}
    for code, tg in TARGET.items():
        def setter(v, code=code):
            PARAM[code] = v
            set_code(code, ctx[0])
        v, g, trail = C.solve(tg, lambda: ct.core(ctx[0], th, gr, gd, 5, council={}), setter, 50.0, 100.0)
        PARAM[code] = v
        out[code] = dict(label=LABEL[code], target=tg, s_pct=v, growth_at_s=g, miss_pp=100 * (g - tg), within_tol=abs(g - tg) <= ARGS.tol, trail=trail, paths=ARGS.big, x=5)
        print(f'solve code {code} ({LABEL[code]}): s {v:.4f}% growth {100 * g:.4f}% target {100 * tg:.2f}% miss {100 * (g - tg):+.4f} pp', flush=True)
    return out


def neutral_checks(tag):
    """Each rule set never to bind equals P0 (count of per-path fields that differ), at x 5%, codes 1 and 2; and a constant s of 0 against the stored 217c point (P0, x 5%)."""
    ctx, th, gr, gd = CTX[tag]
    eq = lambda a, b: int(not np.array_equal(a, b, equal_nan=True))
    neutral = {'G1': dict(g1=dict(hi=0.0, rise=1.0, p=0.75, proj=False)), 'G2': dict(g2=dict(k=10 ** 6, hi=1.5)), 'G3': dict(g3=dict(n=5.0, p=0.9, short=-1e18, long=1.5))}
    nd = {}
    for code in (1, 2):
        set_code(code, ctx)
        base = sw.per_path(ct.core(ctx, th, gr, gd, 5, council={}).r)
        for nm, c in neutral.items():
            rec = sw.per_path(ct.core(ctx, th, gr, gd, 5, council=c).r)
            nd[f'code{code}_{nm}'] = sum(eq(base[k], rec[k]) for k in base)
    out = dict(neutral_rule_differences_vs_P0_at_x5=nd)
    set_code(0, ctx)
    kk = sw.key(dict(x=5, n=3, case=0, p=0.75, o=20.0))
    pts217 = json.load(open('results/217c-screening/household_points.json'))['points']
    if kk in pts217 and tag == 'small' and ARGS.paths == 200:
        old = np.load('results/217c-screening/household_paths.npz')
        rec = sw.per_path(ct.core(ctx, th, gr, gd, 5, council={}).r)
        out['p0_code0_vs_217c_x5_fields_differing'] = {fl: int((old[f'{kk}/{fl}'] != v).reshape(len(v), -1).any(axis=1).sum()) for fl, v in rec.items() if eq(old[f'{kk}/{fl}'], v)}
    return out


RUN = {}


def run_job(j):
    r = one2(j)
    pickle.dump(r, open(RUN['pf'](j) + '.tmp', 'wb'))
    os.replace(RUN['pf'](j) + '.tmp', RUN['pf'](j))
    print('done', *j, f'{time.time() - RUN["t0"]:.0f} s', flush=True)
    return r


def run_jobs(jobs, out, name):
    os.makedirs(f'{out}/partial', exist_ok=True)
    RUN['pf'] = lambda j: f'{out}/partial/{j[0]}_c{j[1]}_x{j[2]}_{j[3]}_{j[4]}.pkl'
    RUN['t0'] = time.time()
    todo = [j for j in jobs if not os.path.exists(RUN['pf'](j))]
    if ARGS.workers > 1 and todo:
        with mp.get_context('fork').Pool(ARGS.workers) as pool:
            list(pool.imap_unordered(run_job, todo, chunksize=1))
    else:
        [run_job(j) for j in todo]
    return [pickle.load(open(RUN['pf'](j), 'rb')) for j in jobs]


def main():
    t0 = time.time()
    os.makedirs(ARGS.out, exist_ok=True)
    xs = [int(v) for v in ARGS.xs.split(',')]
    names = ARGS.cases.split(',')
    CTX['big'] = sw.setup('household', ARGS.big)                                   # seed 20261118 (seed 1)
    C.MODE['y'] = float(CTX['big'][0].arm['inputs']['yreg']['mid'])
    solve = calibrate(CTX['big'])
    CTX['small'] = sw.setup('household', ARGS.paths)
    chk = neutral_checks('small')
    print('checks', chk, f'{time.time() - t0:.0f} s', flush=True)
    jobs1 = [(n, c, x, adv, 'small') for c in (1, 2, 0) for n in names for x in xs for adv in ('none', 'A1', 'A2') if c != 0 or n in ('P0', 'G1')]
    res1 = run_jobs(jobs1, ARGS.out, 'stage1')
    succ = {(c, x): m['political_success'] for (n, c, x, adv, tag), m, _ in res1 if n == 'P0' and adv == 'none'}
    bnd, near = {}, {}
    for c in (0, 1, 2):
        sc = [succ[(c, x)] for x in xs]
        bnd[c] = ct.boundary(xs, sc)
        b = bnd[c] if isinstance(bnd[c], float) else (xs[0] if str(bnd[c]).startswith('<') else xs[-1])
        near[c] = sorted(sorted(xs, key=lambda x: (abs(x - b), x))[:3])
    print('stage 1 boundary x at 75% (P0, 200 paths):', bnd, 'nearest x:', near, f'{time.time() - t0:.0f} s', flush=True)
    jobs2 = [(n, c, x, adv, 'big') for c in (1, 2) for n in ('P0', 'G1') for x in near[c] for adv in ('none', 'A1', 'A2')]
    res2 = run_jobs(jobs2, ARGS.out, 'stage2')
    res = {f'{n}/c{c}/x{x}/{adv}/n{ARGS.paths if tag == "small" else ARGS.big}': dict(case=n, code=c, x=x, adv=adv, paths=ARGS.paths if tag == 'small' else ARGS.big, settings=ct.CASES[n], measures=m) for (n, c, x, adv, tag), m, _ in res1 + res2}
    np.savez_compressed(f'{ARGS.out}/series.npz', **{f'{n}/c{c}/x{x}/{adv}/n{ARGS.paths if tag == "small" else ARGS.big}/{k}': v.astype(np.float32) for (n, c, x, adv, tag), _, ser in res1 + res2 for k, v in ser.items()})
    json.dump(dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths_small=ARGS.paths, paths_big=ARGS.big, seed=sw.SEED, schedule=sw.SPEC, xs=xs, cases=names,
                   reinvestment=dict(labels=LABEL, s_pct={c: PARAM[c] for c in PARAM}, solve=solve, share_of_saving_that_is_yield=C.MODE['share']), checks=chk, boundary_x_at_75_stage1={str(c): v for c, v in bnd.items()}, nearest_x={str(c): v for c, v in near.items()},
                   seconds=round(time.time() - t0, 1), results=res), open(f'{ARGS.out}/results.json', 'w'), indent=1, default=float)
    print(f'done: {len(res)} runs, {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
