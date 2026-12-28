"""541c prototype: one cell-seed as path slices in separate processes, patched in memory. The parent works r and gdp out from the draws, walks the first slice itself, joins the others' walks to it and lets the existing code make the row and the series.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/541c-path-slices/split.py TREE OUT --cell NAME --parts 5,7 [--horizon 120]      (--parts 12: the whole run)"""
import argparse
import csv
import json
import pickle
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common as K
import merge as M

ap = argparse.ArgumentParser()
ap.add_argument('tree')
ap.add_argument('out')
ap.add_argument('--cell', default='W0-a-r4.74-l1')
ap.add_argument('--parts', default='5,7')
ap.add_argument('--horizon', type=int, default=120)
ap.add_argument('--no-handover', action='store_true', help='negative control: each slice reads only its own r and gdp')
ap.add_argument('--child', type=int, default=0, help='this process walks slice N and saves it (set by the parent)')
a = ap.parse_args()
t0 = time.time()
tree, out = str(Path(a.tree).resolve()), Path(a.out).resolve()
out.mkdir(parents=True, exist_ok=True)
sizes = [int(v) for v in a.parts.split(',')]
P, start = sum(sizes), [sum(sizes[:i]) for i in range(len(sizes))]
S = K.load(tree)
R = S.E.setup(str(out), P, a.horizon)
import numpy as np
from model_v3.core import council_policy as cp
from model_v3.runner import runner as rn
name = K.SEED_CELLS.get(a.cell, a.cell)
job = K.job(S, name)


class Stop(Exception):
    pass


def whole_reads():
    """r and gdp of the whole run, saved before any walk."""
    got = {}
    core_pass = rn._core_pass

    def stop(ctx, theta, spec, g, gdp_g, *x, **y):
        got['r'], got['gdp'] = K.from_draws(ctx, theta, g, gdp_g)
        raise Stop
    rn._core_pass = stop
    err = S.E.work((0, job))[3]
    rn._core_pass = core_pass
    assert 'r' in got, err
    np.savez(out / 'reads.npz', **got)


if not a.child and len(sizes) > 1:
    whole_reads()
if len(sizes) > 1 and not a.no_handover:
    W = np.load(out / 'reads.npz')
    R_w, gdp_w, see = W['r'], W['gdp'], cp.Policy.see

    def handed(self, t, S_, L, D, delta, full, A, St, net, r, gdp, o, failed):
        return see(self, t, S_, L, D, delta, full, A, St, net, R_w, gdp_w, o, failed)
    cp.Policy.see = handed
run_job = sys.modules['run10'].job
sys.modules['run10'].job = lambda *x, **y: dict(run_job(*x, **y), a=start[a.child])
sys.modules['run10'].A_.paths = sizes[a.child]
NOW, got, engine_run_cell = S.E.ENV['NOW'], S.E.ENV['got'], R.hl.run_cell


def walk_objects(res):
    raw, hk, ctx0, th2, x = res
    return dict(raw=raw, hk=hk, ctx=NOW['ctx'])


report = dict(differs=[], missing=[])
np_joined = [0]
if a.child:
    def save(*x, **y):
        with open(out / f'slice{a.child}.pkl', 'wb') as fh:
            pickle.dump(M.collect(walk_objects(engine_run_cell(*x, **y))), fh, protocol=5)
        raise Stop
    R.hl.run_cell = save
    S.E.work((0, job))
    sys.exit(0 if (out / f'slice{a.child}.pkl').exists() else 1)
kids = [subprocess.Popen([sys.executable, '-I', str(Path(__file__).resolve()), tree, str(out), '--cell', a.cell, '--parts', a.parts, '--horizon', str(a.horizon), '--child', str(i)] + (['--no-handover'] if a.no_handover else [])) for i in range(1, len(sizes))]
serial = {}


def joined(*x, **y):
    res = engine_run_cell(*x, **y)
    serial['walk0'] = time.time() - t0
    assert all(k.wait() == 0 for k in kids), 'a slice failed'
    serial['all_walked'] = time.time() - t0
    others = []
    for i in range(1, len(sizes)):
        with open(out / f'slice{i}.pkl', 'rb') as fh:
            others.append(pickle.load(fh))
        (out / f'slice{i}.pkl').unlink()
    mine = M.collect(walk_objects(res))
    np_joined[0] = sum(isinstance(v, np.ndarray) and any(np.shape(o.get(at)) != v.shape for o in others) for at, v in mine.items())
    objs = M.join(walk_objects(res), others, sizes, report)
    got.update(raw=objs['raw'], hk=objs['hk'])
    NOW['ctx'] = objs['ctx']
    serial['joined'] = time.time() - t0
    return (objs['raw'], objs['hk']) + res[2:]


if kids:
    R.hl.run_cell = joined
_, row, ser, err = S.E.work((0, job))
if err:
    print(err)
    sys.exit(1)
for n, rows in (('rows', [row]), ('series', ser)):
    with open(out / f'{n}.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=sorted({k for r in rows for k in r}))
        w.writeheader()
        w.writerows([{k: S.E.num(v) if hasattr(S.E, 'num') else v for k, v in r.items()} for r in rows])
json.dump(dict(cell=name, joined_arrays=np_joined[0], parts=sizes, horizon=a.horizon, wall=time.time() - t0, **serial, differs=[[list(map(str, at)), str(v)[:200]] for at, v in report['differs']], missing=[list(map(str, at)) for at in report['missing']]), open(out / 'split.json', 'w'), indent=1)
print(f'{name} parts {sizes}: wall {time.time() - t0:.0f} s; places differing {len(report["differs"])}, missing {len(report["missing"])}')
