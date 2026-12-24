"""484c: off equals run 11 at full size. Two cells run 11 has (arm U a x 30, arm C a x 15; 1,000 paths, 300 years, 10 death phases), every design lever off, run by run 10's driver unchanged on this checkout and on a worktree of main at 0010236 (the commit 480c compared with):
every row value but the run time, and every array, must be equal. ANALYSIS ONLY.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/484c-pilot/equal.py --out out      (--paths, --horizon: smoke)"""
import argparse
import importlib.util
import json
import pickle
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BASE = '0010236'
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=0)
ap.add_argument('--horizon', type=int, default=0)
ap.add_argument('--dump', default='', help='internal: run the two cells in the current directory and pickle them here')
ap.add_argument('--out', default='out')
a = ap.parse_args()
size = (['--paths', str(a.paths)] if a.paths else []) + (['--horizon', str(a.horizon)] if a.horizon else [])

if a.dump:
    sys.argv = ['x', '--dry', '--out', str(Path(a.dump).parent / '_unused')] + size
    spec = importlib.util.spec_from_file_location('run10', 'results/415c-run10/run.py')
    R = importlib.util.module_from_spec(spec)
    sys.modules['run10'] = R
    spec.loader.exec_module(R)
    jobs = [('U-a-x30', R.job('U', 'a', 30, 20261118)), ('C-a-x15', R.job('C', 'a', 15, 20261118, ctl=dict(R.BASE_CTL)))]
    pickle.dump({n: R.run_job(j) for n, j in jobs}, open(a.dump, 'wb'))
    sys.exit(0)

import numpy as np

tmp = Path(tempfile.mkdtemp())
subprocess.run(['git', 'worktree', 'add', '--detach', str(tmp / 'base'), BASE], check=True)
got = {}
try:
    for name, cwd in (('head', Path.cwd()), ('base', tmp / 'base')):
        subprocess.run([sys.executable, '-I', str(Path(__file__).resolve()), '--dump', str(tmp / f'{name}.pkl')] + size, cwd=cwd, check=True)
        got[name] = pickle.load(open(tmp / f'{name}.pkl', 'rb'))
finally:
    subprocess.run(['git', 'worktree', 'remove', '--force', str(tmp / 'base')], check=False)
out, ok = dict(base=BASE, paths=a.paths or 1000, horizon=a.horizon or 300), True
for cell, (row, arrays) in got['head'].items():
    brow, barr = got['base'][cell]
    same = lambda u, v: u == v or (u != u and v != v)
    rows_differ = sorted(k for k in set(row) | set(brow) if k != 'seconds' and not same(row.get(k), brow.get(k)))
    arr_differ = sorted(k for k in set(arrays) | set(barr) if k not in arrays or k not in barr or not np.array_equal(arrays[k], barr[k], equal_nan=True))
    out[cell] = dict(row_columns=len(row) - 1, arrays=len(arrays), row_columns_differing=rows_differ, arrays_differing=arr_differ, seconds_head=row['seconds'], seconds_base=brow['seconds'])
    ok = ok and not rows_differ and not arr_differ
out['equal'] = ok
Path(a.out).mkdir(parents=True, exist_ok=True)
json.dump(out, open(Path(a.out) / 'equal.json', 'w'), indent=1)
print(json.dumps(out, indent=1), flush=True)
shutil.rmtree(tmp, ignore_errors=True)
sys.exit(0 if ok else 1)
