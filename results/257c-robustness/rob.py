"""257c: the robustness set for the corrected headline cases and the council. A study driver; NOTHING under `model/` changes. One item per run (`--item N`), so the long ones run as parallel jobs on GitHub Actions.
  1  the high overlap reading (254c: the saving rule retains the whole of the yield on net financial, share 1.0 against the 0.1333 run): s recalibrated to 1.1% and 2.1% growth, then the headline boundary at 1,000 paths and three seeds (`255c-headline-corrected/run.py` with the share changed)
  2  council seeds: P0 and G1 at the x and scenarios of 255c stage 2 for the two further seeds 20261125 and 20261202 (s as 255c, solved at seed 1)
  3  G2 (k 3) and G3 at 1,000 paths at x 3 (1.1%) and x 5 (2.1%), none, A1, A2, three seeds
  4  the four-field difference at s = 0 against the stored 217c run: the P0 s = 0 run, 200 paths, seed 20261118, x 5%, per-path fields against `results/217c-screening/household_paths.npz`; run it on main and in a checkout of the commit before 241c
  5  all classes at 2.1%: x 10 to 30 (the extra gain 3.509 pp as 255c, solved again), the share of paths at L zero, the factors and the rate trace by decade
  6  the 10,000-path check at the two net financial and pension boundaries of 255c (3.27 and 5.34): ten independent chunks of 1,000 paths (seeds 20261118 + 7 k) pooled, x* - 0.5, x*, x* + 0.5
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/257c-robustness/rob.py --item N --out DIR [--workers W]  (items 1, 5, 6 take --case for 6: 1 or 2)"""
import sys, json, time, argparse, importlib.util, subprocess, os, pickle, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--item', type=int, required=True)
ap.add_argument('--out', default='results/257c-robustness/out')
ap.add_argument('--workers', type=int, default=2)
ap.add_argument('--case', type=int, default=1, help='item 6: 1 (1.1%) or 2 (2.1%)')
ap.add_argument('--xs', default='', help='override the x grid (tests)')
ap.add_argument('--nseeds', type=int, default=0, help='override the number of seeds (tests)')
ap.add_argument('--paths', type=int, default=1000)
ARGS = ap.parse_args()
os.makedirs(ARGS.out, exist_ok=True)
SEEDS3 = (20261118, 20261125, 20261202)
SEEDS10 = tuple(20261118 + 7 * k for k in range(10))                        # ten weekly seeds; the first three are the 255c seeds


def _load(name, path, argv):
    old = sys.argv
    sys.argv = argv
    try:
        s = importlib.util.spec_from_file_location(name, path)
        m = importlib.util.module_from_spec(s)
        sys.modules[name] = m
        s.loader.exec_module(m)
        return m
    finally:
        sys.argv = old


def commit():
    return subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------- item 4
def item4():
    ct = _load('ct', 'results/253c-council-two/council_two.py', ['x'])
    import numpy as np
    sw = ct.sw
    ctx, th, gr, gd = sw.setup('household', 200)
    ct.DELTA.clear()
    raw = ct.core(ctx, th, gr, gd, 5, council={})
    rec = sw.per_path(raw.r)
    kk = sw.key(dict(x=5, n=3, case=0, p=0.75, o=20.0))
    old = np.load('results/217c-screening/household_paths.npz')
    out = dict(commit=commit(), key=kk, fields_compared=len(rec), differing={})
    for fl, v in rec.items():
        a, b = np.asarray(old[f'{kk}/{fl}']), np.asarray(v)
        d = a != b
        both_nan = (a != a) & (b != b)
        d = d & ~both_nan
        if d.any():
            idx = np.argwhere(d)
            out['differing'][fl] = dict(n_values=int(d.sum()), index=[[int(i) for i in r] for r in idx[:10]], stored=[float(a[tuple(r)]) for r in idx[:10]], now=[float(b[tuple(r)]) for r in idx[:10]],
                                        max_abs=float(np.abs(a[d] - b[d]).max()), max_rel=float((np.abs(a[d] - b[d]) / np.maximum(np.abs(a[d]), 1e-300)).max()))
    out['n_fields_differing'] = len(out['differing'])
    json.dump(out, open(f'{ARGS.out}/item4_{out["commit"]}.json', 'w'), indent=1, default=float)
    print('item 4:', out['commit'], 'fields differing', out['n_fields_differing'], {k: (v['n_values'], v['index'][:3]) for k, v in out['differing'].items()}, flush=True)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------- items 1, 5, 6: 255c-headline-corrected/run.py with a changed setting
def headline(cases, xs, seeds, share=None, out=None, paths=None, workers=None):
    xs = ARGS.xs or xs
    seeds = seeds[:ARGS.nseeds] if ARGS.nseeds else seeds
    paths = paths or ARGS.paths
    argv = ['x', '--cases', cases, '--xs', xs, '--out', out or ARGS.out, '--workers', str(workers or ARGS.workers), '--paths', str(paths), '--seeds', ','.join(str(i) for i in range(len(seeds)))]
    H = _load('hcor', 'results/255c-headline-corrected/run.py', argv)
    H.SEEDS = tuple(seeds)
    if share is not None:
        H.C.MODE['share'] = share
    t0 = time.time()
    H.main()
    print(f'headline {cases} x {xs} seeds {len(seeds)} share {share}: {time.time() - t0:.0f} s', flush=True)


def item1():
    headline('1,2', '1,2,2.5,3,3.5,4,4.5,5,5.5,6,7,8,10', SEEDS3, share=1.0)


def item5():
    headline('4', '5,10,12,15,20,25,30', SEEDS3)


def item6():
    xs, case = {1: ('2.77,3.27,3.77', '1'), 2: ('4.84,5.34,5.84', '2')}[ARGS.case]
    headline(case, xs, SEEDS10)


if __name__ == '__main__':
    t0 = time.time()
    {1: item1, 4: item4, 5: item5, 6: item6}.get(ARGS.item, lambda: (_ for _ in ()).throw(SystemExit(f'item {ARGS.item}: see rob_council.py')))()
    print(f'item {ARGS.item} done: {time.time() - t0:.0f} s', flush=True)
