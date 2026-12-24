"""251c: the two headline cases (50% and 85% of the yield reinvested) run directly at 1,000 paths and three seeds, with s = 0 as the reference. ANALYSIS ONLY: nothing under `model/` changes.
Reuses the 247c override (`results/247c-reinvest/run.py`, imported: its `household_inputs` and `build` hooks add s x y to the real gain of net financial and pension and hold the fund's safe return at the 217c value;
its `growth`, `p14`, `wealth_series`, `factor_rows`) and the 239c method (`results/239c-boundary/boundary.py`: 1,000 paths, seeds 20261118, 20261125, 20261202, points run in a fork pool, one `core_run` per point).
Household arm, `median_mid`, the 217c schedule, n 3, p 0.75, o 20 bp, E0. x in XS (13 values). Per (seed, s, x): `core_run`, the per-path record, the 217c/231c/233c series quantiles, the 247c series (payer wealth over GDP,
L over L*), P14 per path, and (x 5% only) the per-path growth of payer wealth over GDP. Per (seed, s): the rate trace (factors F1 to F4 by decade at x 1, 5, 10; seed 1 only).
Growth targets: after the grid, the s that gives the target growth (1.1% and 2.1% a year, the 237c measure: median over paths of ln(R10 / R1) / 90) is solved by secant at seed 1 (x does not touch wealth); a case
at that s is added to the run only if the s of 50 or 85 misses its target by more than 0.1 points (`--add-solved always|never|auto`, default auto).
Writes under --out: `headline_points.json` (settings, measures, P14, growth, seconds), `headline_paths.npz` (`s<s>/s<seed>/x<x>/<name>` per-path arrays, float32), `headline_series.npz` (`q/...`, `mean/...`, `scalar/...`),
`headline_factors.csv`, `solve.json`. `--equal` instead of the grid: only s = 0 at the 239c x values, for the equality check against `results/239c-boundary/` (analyse.py reads it).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/251c-headline-cases/run.py [--paths 1000] [--workers 4] [--out DIR] [--seeds 0,1,2] [--s 0,50,85] [--xs ...] [--equal]"""
import sys, json, time, argparse, subprocess, os, importlib.util, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--workers', type=int, default=2)
ap.add_argument('--out', default='results/251c-headline-cases')
ap.add_argument('--seeds', default='0,1,2', help='indexes into SEEDS')
ap.add_argument('--s', default='0,50,85', help='reinvested shares of the yield, percent')
ap.add_argument('--xs', default='1,2,2.5,3,3.5,4,4.5,5,5.5,6,7,8,10')
ap.add_argument('--equal', action='store_true', help='s = 0 at the 239c x values only (the equality check)')
ap.add_argument('--add-solved', default='auto', choices=('auto', 'always', 'never'))
ap.add_argument('--no-solve', action='store_true')
A = ap.parse_args()
_argv, sys.argv = sys.argv, ['x']                                       # 247c-reinvest/run.py and the screening modules parse sys.argv at import
spec = importlib.util.spec_from_file_location('rv', 'results/247c-reinvest/run.py')
RV = importlib.util.module_from_spec(spec)
sys.modules['rv'] = RV
spec.loader.exec_module(RV)
sys.argv = _argv
import numpy as np

SEEDS = (20261118, 20261125, 20261202)
TARGETS = {50: 0.011, 85: 0.021}                                         # the 236r central and high growth of payer wealth over GDP, a year
XS_EQ = (1, 2, 2.5, 3, 3.5, 4, 5, 10)                                    # the 239c E0 grid points in common with XS
SW = RV.sw
KEEP = ('political_n', 'political_year', 'fund_fail', 'refund_unpaid_year', 'cost_unpaid_year', 'insolvent_year', 'l_backstop_n', 's_zero_after_refunds_year', 'fill', 's_fill', 'l_fill', 'paused_years', 'longest_pause', 'start_year',
        'phi_six_end', 'phi_all_end', 'cap_violations', 'unmet', 'unpaid') + tuple(f'T_{g}_{q:g}' for g in SW.GROUPS for q in SW.QS)        # the 239c reduced set (the equality check compares these)
Y = float(0)
CTX_BY_SEED = {}


def set_delta(spct):
    y = float(RV.CTX[0].arm['inputs']['yreg']['mid'])
    d = spct / 100.0 * y
    RV.DELTA.clear()
    RV.DELTA.update({k: d for k in ('net_financial', 'pension')} if d else {})
    return y, d


def p14_arrays(raw):
    """Per-path P14 inputs (the arrays behind RV.p14), float32 (P,): unmet years, unmet share of the committed replacement, cumulative shortfall in % of GDP-years, first unmet year (0 never), share of years 71 to 100 unmet."""
    f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'])
    U, D = np.asarray(f['unmet']), np.asarray(f['D'])
    flag = U > 1e-9
    den = D.sum(axis=0)
    return dict(p14_unmet_years=flag.sum(axis=0), p14_unmet_share=np.where(den > 0, U.sum(axis=0) / np.where(den > 0, den, 1.0), 0.0), p14_cum_shortfall=(100.0 * U / gdp).sum(axis=0),
                p14_first_unmet=np.where(flag.any(axis=0), flag.argmax(axis=0) + 1, 0), p14_last30_unmet=flag[70:].mean(axis=0))


def one(task):
    seed, spct, x = task
    set_delta(spct)
    ctx, th, gr, gd = RV.CTX
    t0 = time.time()
    raw = RV.run_x(x)
    pt = dict(x=x, n=3, case=0, p=0.75, o=20.0)
    k = SW.key(pt)
    rec = SW.per_path(raw.r)
    meas = SW.agg(rec)
    ser = SW.series(raw, gr)
    f_pay, f_all = RV.wealth_series(raw)
    ser |= dict(payer_wealth_over_gdp=f_pay.astype(np.float32), all_wealth_over_gdp=f_all.astype(np.float32))
    ns, sc, _ = RV.s3.series3(raw, gr)
    ser |= ns
    L, Lt = np.asarray(raw.r['fund']['L']), np.asarray(raw.r['fund']['L_target'])
    ser['L_zero_flag'] = (L < 1e-9).astype(np.float32)
    ser['L_over_Lstar'] = np.where(Lt > 0, L / np.where(Lt > 0, Lt, 1.0), np.nan).astype(np.float32)
    q = {n: (v.mean(axis=1).astype(np.float32) if n.endswith('_flag') else RV.s3.quant(v)) for n, v in ser.items()}
    mean = {n: np.nanmean(v, axis=1).astype(np.float32) for n, v in ser.items() if n in ('M1', 'M1a', 'M1b', 'M1c', 'D_pct_gdp', 'S_pct_gdp', 'L_pct_gdp', 'L_over_Lstar', 'payer_wealth_over_gdp', 'all_wealth_over_gdp', 'gdp_index')}
    paths = {n: np.asarray(rec[n], np.float32) for n in KEEP} | {n: np.asarray(v, np.float32) for n, v in p14_arrays(raw).items()}
    if x == 5:                                                              # x does not touch wealth (235c): one growth record per (seed, s), at x 5%
        r1, r10 = f_pay[:10].mean(axis=0), f_pay[-10:].mean(axis=0)
        ok = (r1 > 0) & (r10 > 0)
        paths['growth_ln_ratio_over_90'] = np.where(ok, np.log(np.where(ok, r10, 1.0) / np.where(ok, r1, 1.0)) / 90.0, np.nan).astype(np.float32)
        paths['wealth_r1'], paths['wealth_r10'] = r1.astype(np.float32), r10.astype(np.float32)
    return dict(seed=seed, s=spct, x=x, k=k, pt=pt, paths=paths, meas=meas, q=q, mean=mean, sc=sc, growth=RV.growth(raw), p14=RV.p14(raw), seconds=round(time.time() - t0, 2))


def solve_s(target, s_lo, s_hi, g_lo, g_hi, tol=2e-5, it=8):
    """The s (percent) at which the realised growth (seed 1, x 5%, this many paths) equals `target`: secant from two measured (s, growth) pairs."""
    pts = [(s_lo, g_lo), (s_hi, g_hi)]
    for _ in range(it):
        (a, fa), (b, fb) = pts[-2], pts[-1]
        if abs(fb - target) < tol or fb == fa:
            break
        c = b + (target - fb) * (b - a) / (fb - fa)
        set_delta(c)
        pts.append((c, RV.growth(RV.run_x(5))[0]))
    return pts[-1], pts


def main():
    T0 = time.time()
    seeds = [SEEDS[int(i)] for i in A.seeds.split(',')]
    xs = [float(v) if '.' in v else int(v) for v in A.xs.split(',')]
    svals = [int(v) for v in A.s.split(',')]
    if A.equal:
        xs, svals = list(XS_EQ), [0]
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    os.makedirs(A.out, exist_ok=True)
    RV.ARGS.out, RV.ARGS.fund_moves, RV.ARGS.paths = A.out, False, A.paths
    points, paths, series, secs, solve, frows = {}, {}, {}, {}, {}, []
    for sd in seeds:
        SW.sw_seed = sd
        SW.SEED = RV.sw.SEED = sd
        t0 = time.time()
        RV.CTX = SW.setup('household', A.paths)
        y, _ = set_delta(0)
        t_setup = time.time() - t0
        tasks = [(sd, s, x) for s in svals for x in xs]
        t0 = time.time()
        if A.workers > 1:
            with mp.get_context('fork').Pool(A.workers) as pool:
                res = pool.map(one, tasks, chunksize=1)
        else:
            res = [one(t) for t in tasks]
        for r in res:
            g = f's{r["s"]}/s{sd}/{r["k"]}'
            points[g] = dict(seed=sd, s=r['s'], settings=r['pt'], measures=r['meas'], growth_median=r['growth'][0], growth_paths_used=r['growth'][1], p14=r['p14'], seconds=r['seconds'])
            paths |= {f'{g}/{n}': v for n, v in r['paths'].items()}
            series |= {f'q/{g}/{n}': v for n, v in r['q'].items()} | {f'mean/{g}/{n}': v for n, v in r['mean'].items()} | {f'scalar/{g}/{n}': v for n, v in r['sc'].items()}
        secs[sd] = dict(setup=round(t_setup, 1), points=round(time.time() - t0, 1), n_points=len(res))
        print(f'seed {sd}: {len(res)} points, setup {t_setup:.0f} s, points {secs[sd]["points"]:.0f} s', flush=True)
        if sd == seeds[0] and not A.equal:
            for s in svals:                                                 # the rate trace: seed 1 only
                _, d = set_delta(s)
                rows, ferr = RV.factor_rows(s)
                frows += [dict(seed=sd, **r) for r in rows]
                print(f'factors s {s}: identity worst {ferr:.2e}', flush=True)
            if not A.no_solve:
                set_delta(0)
                g0 = RV.growth(RV.run_x(5))[0]
                gm = {0: g0} | {s: points[f's{s}/s{sd}/x5_n3_E0_p0.75_o20']['growth_median'] for s in TARGETS if s in svals}
                for s, tg in TARGETS.items():
                    lo, hi = (50, 100) if s == 50 else (50, 100)
                    sa, ga = 0, g0
                    sb = s if s in gm else 50
                    set_delta(sb)
                    gb = RV.growth(RV.run_x(5))[0]
                    (sf, gf), trail = solve_s(tg, sa, sb, ga, gb)
                    solve[s] = dict(target=tg, s_solved_pct=sf, growth_at_solved=gf, growth_at_s=gm.get(s), miss_at_s=(gm.get(s) - tg) if s in gm else None, trail=trail, paths=A.paths, seed=sd, x=5)
                    print(f'solve target {100 * tg:.2f}%: s = {sf:.3f}% (growth {100 * gf:.4f}%), at s {s}: {100 * gm.get(s, float("nan")):.3f}%', flush=True)
        if sd == seeds[0] and solve and not A.equal:
            extra = [round(v['s_solved_pct'], 2) for s, v in solve.items() if A.add_solved == 'always' or (A.add_solved == 'auto' and v['miss_at_s'] is not None and abs(v['miss_at_s']) > 0.001)]
            extra = [e for e in extra if e not in svals]
            if extra:
                print('adding solved s:', extra, flush=True)
                svals = svals + extra
                solve['added_cases'] = extra
        if sd != seeds[0] and A.equal:
            pass
    # the cases added after seed 1 are run for seed 1 too, so every seed has the same cases
    if solve.get('added_cases'):
        for sd in seeds:
            if any(k.startswith(f's{solve["added_cases"][0]}/s{sd}/') for k in points):
                continue
            SW.SEED = RV.sw.SEED = sd
            RV.CTX = SW.setup('household', A.paths)
            tasks = [(sd, s, x) for s in solve['added_cases'] for x in xs]
            with mp.get_context('fork').Pool(A.workers) as pool:
                res = pool.map(one, tasks, chunksize=1)
            for r in res:
                g = f's{r["s"]}/s{sd}/{r["k"]}'
                points[g] = dict(seed=sd, s=r['s'], settings=r['pt'], measures=r['meas'], growth_median=r['growth'][0], growth_paths_used=r['growth'][1], p14=r['p14'], seconds=r['seconds'])
                paths |= {f'{g}/{n}': v for n, v in r['paths'].items()}
                series |= {f'q/{g}/{n}': v for n, v in r['q'].items()} | {f'mean/{g}/{n}': v for n, v in r['mean'].items()} | {f'scalar/{g}/{n}': v for n, v in r['sc'].items()}
            print(f'added cases, seed {sd}: {len(res)} points', flush=True)
    tag = 'equal' if A.equal else 'headline'
    meta = dict(commit=commit, paths=A.paths, seeds=seeds, s=svals, xs=xs, arm='household', point=SW.POINT, schedule=SW.SPEC, regime_yield=float(y), workers=A.workers, seconds_total=round(time.time() - T0, 1), seconds_by_seed=secs,
                numpy=np.__version__, npy_disable_cpu_features=os.environ.get('NPY_DISABLE_CPU_FEATURES'), fund_safe_return='held at the 217c value (247c)')
    json.dump(dict(meta=meta, points=points), open(f'{A.out}/{tag}_points.json', 'w'), indent=1, default=float)
    np.savez_compressed(f'{A.out}/{tag}_paths.npz', **paths)
    np.savez_compressed(f'{A.out}/{tag}_series.npz', **series)
    if solve:
        json.dump(solve, open(f'{A.out}/solve.json', 'w'), indent=1, default=float)
    if frows:
        import csv
        with open(f'{A.out}/headline_factors.csv', 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(frows[0]))
            w.writeheader(), w.writerows(frows)
    print(f'{tag}: {len(points)} points, {time.time() - T0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
