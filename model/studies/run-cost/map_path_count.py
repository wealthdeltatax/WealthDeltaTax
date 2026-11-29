"""map_path_count.py -- brief 197c: one grid point of the feasibility map on 1, 2, 20, 50, 200 and 1,000 paths: seconds, the number of distinct per-path values, and whether the bytes equal the 1,000-path ones.

    python -I model/studies/run-cost/map_path_count.py SCRATCH_DIR     (SCRATCH_DIR: where the throwaway plan partial of the set-up goes)"""
import sys, time, json, numpy as np
sys.path.insert(0, 'model')
from model_v3 import run, numerics
from model_v3.runner import runner as R, sweeps as S
cap = {}
def fake(ev, specs, workers=1):
    cap['ev'], cap['specs'] = ev, specs
    raise SystemExit
S0 = run.S.feasibility; run.S.feasibility = fake
try: run.main(['--size','rough','--unit','plan','--out',sys.argv[1]])
except SystemExit: pass
ev = cap['ev']; cl = {n: c.cell_contents for n, c in zip(ev.__code__.co_freevars, ev.__closure__)}
ctx = cl['ctx']; spec = cap['specs'][13]
def go(P, seed=1):
    eps = np.random.default_rng(seed).standard_normal((R.T, P))
    e = R.make_ev(ctx, eps, only=('sweeps',))
    t = time.time(); r = e(spec); dt = time.time() - t
    k = r['sweeps']['of1']
    return dt, {(m, hz): {q: np.asarray(v) for q, v in d.items()} for (m, hz), d in k.items()}
res = {}
for P in (1, 2, 20, 50, 200, 1000):
    dt, k = go(P); res[P] = k
    key = next(iter(k)); u = {q: len({float(x).hex() for x in np.ravel(v)}) for q, v in k[key].items()}
    print('P', P, 'time %.2f' % dt, 'unique per path', u, 'M2', float(k[key]['M2'][0]).hex(), flush=True)
a, b = go(20, 2)[1], res[20]
print('eps changes nothing at P=20:', all(np.array_equal(a[x][q], b[x][q]) for x in a for q in a[x]))
for P in (1, 2, 20, 50, 200):
    print('P', P, 'equals P=1000 bitwise:', all(np.array_equal(res[P][x][q][:1], res[1000][x][q][:1]) for x in res[P] for q in res[P][x]))
