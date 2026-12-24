"""292c: the council `full` stage at one chunk size, and the byte comparison of two chunk sizes. Imports the 268c driver (results/268c-council-scenario/run.py, unchanged) and sets its CHUNK, which it fixes at 1,000.
Run from the repo root, on Actions (the workflow headline-chunking.yml):
  python -I results/292c-headline/chunking.py run --size 1000 --workers 4 --out out       # both situations, all 10,000 paths, seed 20261118, the committed solves (x 23.7 and 49.4), scenarios none and A1 to A4
  python -I results/292c-headline/chunking.py compare A_DIR B_DIR... --out out            # every array of A and of the B directories together, joined over chunks as merge.py joins them, equal byte for byte
--size is required (a default would start a 10,000-path run); a size of 1 is refused (279c: a one-path chunk differs in the last bits) and so is one that does not divide 10,000. --smoke is the driver's (40 paths)."""
import sys, os, resource, json, glob, shutil, hashlib, argparse, importlib.util
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument('stage', choices=('run', 'compare'))
ap.add_argument('dirs', nargs='*')
ap.add_argument('--size', type=int)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--sits', default='ab', help='run: the situations to run (a 5,000-path chunk needs memory: one job per situation)')
A = ap.parse_args()
N_ALL = 40 if A.smoke else 10_000
SITS = ('a', 'b')


def driver():
    argv, sys.argv = sys.argv, ['x', 'full', '--workers', str(A.workers), '--out', A.out] + (['--smoke'] if A.smoke else [])
    s = importlib.util.spec_from_file_location('run268', 'results/268c-council-scenario/run.py')
    m = importlib.util.module_from_spec(s)
    sys.modules['run268'] = m
    s.loader.exec_module(m)
    sys.argv = argv
    return m


def run():
    if not A.size or A.size < 2 or N_ALL % A.size:
        sys.exit(f'refused: --size {A.size} (an explicit size of at least 2 that divides {N_ALL})')
    m = driver()
    os.makedirs(A.out, exist_ok=True)
    m.CHUNK = A.size
    for sit in A.sits:
        shutil.copy(f'results/268c-council-scenario/solve_{sit}_20261118.json', A.out)
        m.ARGS.sit = sit
        for k in range(N_ALL // A.size):
            m.ARGS.chunk = k
            m.full()
            print(f'chunk size {A.size}: situation {sit} chunk {k} written; peak memory of this process {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024} MB, of its workers {resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss // 1024} MB', flush=True)
    json.dump(dict(size=A.size, paths=N_ALL, smoke=A.smoke), open(f'{A.out}/chunk_size.json', 'w'))


def joined(ds, sit):
    files = sorted(f for d in ds for f in glob.glob(f'{d}/full_{sit}_*.npz'))
    metas = [json.load(open(f[:-4] + '.json')) for f in files]
    assert metas and [x['chunk'] for x in metas] == list(range(len(metas))), f'{ds} {sit}: chunks {[x["chunk"] for x in metas]}'
    assert sum(x['paths'][1] - x['paths'][0] for x in metas) == N_ALL and len({x['x'] for x in metas}) == 1 and len({x['commit'] for x in metas}) == 1, f'{ds} {sit}: paths, x or commit differ'
    got = {}
    for f in files:
        z = np.load(f)
        for k in z.files:
            got.setdefault(k, []).append(z[k])
    return {k: np.concatenate(v, axis=-1) for k, v in got.items()}, metas[0]


def compare():
    d1, d2 = [A.dirs[0]], A.dirs[1:]
    res, first = {}, None
    for sit in SITS:
        (x, m1), (y, m2) = joined(d1, sit), joined(d2, sit)
        diff = sorted(set(x) ^ set(y)) + [k for k in sorted(set(x) & set(y)) if x[k].dtype != y[k].dtype or x[k].shape != y[k].shape or x[k].tobytes() != y[k].tobytes()]
        h = hashlib.sha256()
        for k in sorted(x):
            h.update(k.encode() + x[k].tobytes())
        res[sit] = dict(arrays=len(x), differing=diff, sha256_of_first=h.hexdigest(), commits=[m1['commit'], m2['commit']], x=[m1['x'], m2['x']], paths=N_ALL)
        first = first or (diff[0] if diff else None) and f'{sit}|{diff[0]}'
        print(sit, res[sit], flush=True)
    os.makedirs(A.out, exist_ok=True)
    json.dump(res, open(f'{A.out}/chunk_proof.json', 'w'), indent=1)
    print('IDENTICAL: every array of both situations equal byte for byte' if not first else f'DIFFERENT: first differing array {first}')
    sys.exit(0 if not first else 1)


{'run': run, 'compare': compare}[A.stage]()
