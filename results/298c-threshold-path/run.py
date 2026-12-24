"""298c: a threshold that descends over time, on 268c's council case. Reuses 268c's `core` (results/268c-council-scenario/run.py) as 287c and 296c do.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/298c-threshold-path/run.py --workers 4 --paths 200 --out out    (--smoke: 40 paths)
Situation a (1.1% growth), the 268c council, x = 268c's solved x for the seed 20261118 (`solve_a_20261118.json`). Configs: the fixed threshold, and `descending` with w_start 67 and 20 times the end
threshold, N 20 and 60 years, log_linear. The early checks: a fixed setting (unset, {'path': 'fixed'}) and a degenerate descending path (w_start 1, years 1) give the same arrays; the fixed run gives 268c's stored row."""
import sys, json, argparse, importlib.util, subprocess, os, time, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--seed', type=int, default=20261118)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()

sys.argv = ['x', 'full', '--out', ARGS.out] + (['--smoke'] if ARGS.smoke else [])
_s = importlib.util.spec_from_file_location('cs', 'results/268c-council-scenario/run.py')
cs = importlib.util.module_from_spec(_s)
sys.modules['cs'] = cs
_s.loader.exec_module(cs)
import numpy as np

SIT = 'a'
KEYS = ('payers', 'entries', 'tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D', 'wbase', 'tax_entrants')
CASES = {'fixed': None,
         **{f'w{w}_n{n}': dict(path='descending', w_start=float(w), years=n, shape='log_linear') for w in (67, 20) for n in (20, 60)}}
D5 = dict(g1=cs.G1, s1=cs.HOLD, det=cs.DET)


def run(thr, n, x, council=cs.COUNCIL, adv='none'):
    ctx = cs.context(ARGS.seed, n)[0]
    object.__setattr__(ctx, 'thr', thr)                                        # the frozen Ctx of the cached context carries the lever for this run
    try:
        return cs.core(SIT, 0, n, council, x, adv, seed=ARGS.seed, n_draw=n)
    finally:
        object.__setattr__(ctx, 'thr', None)


def job(j):
    name, n, x = j
    t0 = time.time()
    raw, _ = run(CASES[name], n, x)
    r = raw.run
    out = {k: np.asarray(r[k], np.float32) for k in KEYS if k in r}
    out['adults_k'] = np.float64(r['adults_k'])
    out['payer_share_base'] = np.asarray(raw.base.adults_k * (raw.base.wealth >= raw.base.w_min), np.float64)
    out['w_min'], out['households_k'] = np.float64(raw.base.w_min), np.asarray(raw.base.households_k)
    out['payer_lines'] = np.asarray(raw.base.wealth >= raw.base.w_min)
    print('done', name, f'{time.time() - t0:.0f} s', flush=True)
    return name, out


def checks(n, x):
    """Fixed equals unset equals a degenerate descending path, array for array; and the fixed run gives 268c's stored D5 row (checks.json, 200 paths, x 3)."""
    runs = {k: run(s, n, x)[0].run for k, s in (('unset', None), ('fixed', {'path': 'fixed'}), ('degenerate', dict(path='descending', w_start=1.0, years=1, shape='log_linear')))}
    ref = runs['unset']
    diff = {k: {key: int((~((np.asarray(v[key]) == np.asarray(ref[key])) | (np.isnan(v[key]) & np.isnan(ref[key])))).sum()) for key in ref if key != 'ledger' and key in v and np.asarray(ref[key]).dtype.kind == 'f'} for k, v in runs.items()}
    out = {k: {'cells_differing': int(sum(d.values())), 'keys_differing': [key for key, c in d.items() if c]} for k, d in diff.items()}
    raw, hk = run(None, n, 3, D5)
    c = cs.collect(raw, hk, None)
    stored = json.load(open('results/268c-council-scenario/checks.json'))['272c_D5_n10_m8_a_x3']
    got = dict(success=float(1 - c['political_failure'].mean()), fund_failure=float(c['fund_failure'].mean()), years_six_median=float(np.nanmedian(c['years_six'])),
               phi6_y30_mean=float(c['replaced_six'][2].mean()), phi6_y30_median=float(np.median(c['replaced_six'][2])))
    out['stored_272c_D5_a_x3'] = dict(got=got, stored=stored, max_abs_diff=max(abs(got[k] - stored[k]) for k in stored), paths=n)
    return out


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    n = 40 if ARGS.smoke else ARGS.paths
    x = json.load(open(f'results/268c-council-scenario/solve_{SIT}_20261118.json'))['x_used']
    chk = checks(n, x)
    print(json.dumps(chk, indent=1), flush=True)
    jobs = [(k, n, x) for k in CASES]
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(min(ARGS.workers, len(jobs)), maxtasksperchild=1) as p:
            res = p.map(job, jobs, chunksize=1)
    else:
        res = [job(j) for j in jobs]
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    json.dump(dict(commit=commit, paths=n, seed=ARGS.seed, x=x, sit=SIT, cases={k: v for k, v in CASES.items()}, checks=chk), open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    for name, d in res:
        np.savez_compressed(f'{ARGS.out}/run_{name}.npz', **d)


if __name__ == '__main__':
    main()
