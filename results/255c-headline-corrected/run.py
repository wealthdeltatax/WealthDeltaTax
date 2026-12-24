"""255c: the headline boundary at the corrected reinvestment shares. ANALYSIS ONLY: nothing under `model/` changes. The 251c study (`results/251c-headline-cases/run.py`, imported: its `one` per-point job, the 247c override and the 239c method) with the case set changed:
  code 0  the reference, no extra gain (equals the 251c s = 0 point);
  code 1  net financial and pension, 1.1% a year: the total share s of the yield reinvested with the overlap taken out (254c, `corr.py`), s solved to the target;
  code 2  the same at 2.1% a year;
  code 3  all four classes, 1.1% a year: the 237c/252c reading (the same extra gain d on every class, every line, every year), d solved to the target;
  code 4  the same at 2.1% a year.
The solve is a secant on the realised growth (the 237c measure: median over paths of ln(R10/R1)/90) at seed 1, x 5%, with the study's own paths (1,000), to `--tol` (default 0.0005 = 0.05 points; the secant stops at 2e-5).
Household arm, `median_mid`, the 217c schedule, n 3, p 0.75, o 20 bp, E0, x in --xs (the 251c grid), 3 seeds. Writes under --out the files of 251c (`headline_points.json`, `headline_paths.npz`, `headline_series.npz`, `headline_factors.csv`, `solve.json`);
the point key is `s<code>/s<seed>/x<x>_n3_E0_p0.75_o20`.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/255c-headline-corrected/run.py [--paths 1000] [--workers 4] [--out DIR] [--seeds 0,1,2] [--xs ...] [--cases 0,1,2,3,4]"""
import sys, json, time, argparse, subprocess, os, importlib.util, csv, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--workers', type=int, default=2)
ap.add_argument('--out', default='results/255c-headline-corrected')
ap.add_argument('--seeds', default='0,1,2')
ap.add_argument('--xs', default='1,2,2.5,3,3.5,4,4.5,5,5.5,6,7,8,10')
ap.add_argument('--cases', default='0,1,2,3,4')
ap.add_argument('--tol', type=float, default=0.0005)
A = ap.parse_args()
_argv, sys.argv = sys.argv, ['x']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


H = _load('hc', 'results/251c-headline-cases/run.py')                       # imports results/247c-reinvest/run.py as `rv`
sys.argv = _argv
import numpy as np
C = _load('corr', 'results/255c-headline-corrected/corr.py')
RV, SW = H.RV, H.SW

SEEDS = H.SEEDS
CLS4 = ('property', 'net_financial', 'physical', 'pension')
CASES = {0: ('ref', None), 1: ('fp', 0.011), 2: ('fp', 0.021), 3: ('all', 0.011), 4: ('all', 0.021)}
LABEL = {0: 'no extra gain', 1: 'net financial and pension, 1.1%', 2: 'net financial and pension, 2.1%', 3: 'all four classes, 1.1%', 4: 'all four classes, 2.1%'}
PARAM = {0: 0.0}                                                         # fp: s in percent; all: the extra gain (a fraction)


def set_delta(code):
    kind = CASES[code][0]
    RV.DELTA.clear()
    C.set_s(0.0, RV.CTX[0])
    if kind == 'fp':
        C.set_s(PARAM[code], RV.CTX[0])
    elif kind == 'all':
        RV.DELTA.update({k: PARAM[code] for k in CLS4})
    return float(RV.CTX[0].arm['inputs']['yreg']['mid']), PARAM[code]


H.set_delta = set_delta                                                  # H.one calls it by name


def calibrate(code):
    kind, target = CASES[code]
    if kind == 'fp':
        setter, a, b = (lambda v: set_delta_param(code, v)), 50.0, 100.0
    else:
        setter, a, b = (lambda v: set_delta_param(code, v)), 0.01, 0.04
    v, g, trail = C.solve(target, lambda: RV.run_x(5), setter, a, b)
    PARAM[code] = v
    return dict(kind=kind, label=LABEL[code], target=target, param=v, param_unit='percent of the yield (total share)' if kind == 'fp' else 'extra real gain on every class (fraction)', growth_at_param=g, miss_pp=100 * (g - target), within_tol=abs(g - target) <= A.tol,
                trail=trail, paths=A.paths, x=5)


def set_delta_param(code, v):
    PARAM[code] = v
    set_delta(code)


def main():
    T0 = time.time()
    seeds = [SEEDS[int(i)] for i in A.seeds.split(',')]
    xs = [float(v) if '.' in v else int(v) for v in A.xs.split(',')]
    codes = [int(v) for v in A.cases.split(',')]
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    os.makedirs(A.out, exist_ok=True)
    RV.ARGS.out, RV.ARGS.fund_moves, RV.ARGS.paths = A.out, False, A.paths
    points, paths, series, secs, solve, frows = {}, {}, {}, {}, {}, []
    for sd in seeds:
        SW.sw_seed = sd
        SW.SEED = RV.sw.SEED = sd
        t0 = time.time()
        RV.CTX = SW.setup('household', A.paths)
        t_setup = time.time() - t0
        if sd == seeds[0]:                                               # the calibration, seed 1, 1,000 paths
            for code in codes:
                if CASES[code][0] == 'ref':
                    continue
                solve[code] = calibrate(code)
                print(f'solve case {code} ({LABEL[code]}): param {solve[code]["param"]:.5f} growth {100 * solve[code]["growth_at_param"]:.4f}% target {100 * CASES[code][1]:.2f}% miss {solve[code]["miss_pp"]:+.4f} pp', flush=True)
        t0 = time.time()
        tasks = [(sd, c, x) for c in codes for x in xs]
        with mp.get_context('fork').Pool(A.workers) as pool:
            res = pool.map(H.one, tasks, chunksize=1)
        for r in res:
            g = f's{r["s"]}/s{sd}/{r["k"]}'
            points[g] = dict(seed=sd, s=r['s'], settings=r['pt'], measures=r['meas'], growth_median=r['growth'][0], growth_paths_used=r['growth'][1], p14=r['p14'], seconds=r['seconds'])
            paths |= {f'{g}/{n}': v for n, v in r['paths'].items()}
            series |= {f'q/{g}/{n}': v for n, v in r['q'].items()} | {f'mean/{g}/{n}': v for n, v in r['mean'].items()} | {f'scalar/{g}/{n}': v for n, v in r['sc'].items()}
        secs[sd] = dict(setup=round(t_setup, 1), points=round(time.time() - t0, 1), n_points=len(res))
        print(f'seed {sd}: {len(res)} points, setup {t_setup:.0f} s, points {secs[sd]["points"]:.0f} s', flush=True)
        if sd == seeds[0]:
            for code in codes:
                set_delta(code)
                rows, ferr = RV.factor_rows(code)
                frows += [dict(seed=sd, **r) for r in rows]
                print(f'factors case {code}: identity worst {ferr:.2e}', flush=True)
    meta = dict(commit=commit, paths=A.paths, seeds=seeds, s=codes, xs=xs, arm='household', point=SW.POINT, schedule=SW.SPEC, regime_yield=float(RV.CTX[0].arm['inputs']['yreg']['mid']), workers=A.workers, seconds_total=round(time.time() - T0, 1),
                seconds_by_seed=secs, numpy=np.__version__, npy_disable_cpu_features=os.environ.get('NPY_DISABLE_CPU_FEATURES'), fund_safe_return='held at the 217c value', cases={c: dict(label=LABEL[c], kind=CASES[c][0], target=CASES[c][1], param=PARAM.get(c)) for c in codes},
                share_of_saving_that_is_yield=C.MODE['share'])
    json.dump(dict(meta=meta, points=points), open(f'{A.out}/headline_points.json', 'w'), indent=1, default=float)
    np.savez_compressed(f'{A.out}/headline_paths.npz', **paths)
    np.savez_compressed(f'{A.out}/headline_series.npz', **series)
    json.dump(solve, open(f'{A.out}/solve.json', 'w'), indent=1, default=float)
    if frows:
        with open(f'{A.out}/headline_factors.csv', 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(frows[0]))
            w.writeheader(), w.writerows(frows)
    print(f'headline: {len(points)} points, {time.time() - T0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
