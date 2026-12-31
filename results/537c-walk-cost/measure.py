"""537c: seconds a cell-seed before and after the change of core/kernel.py, both on this machine, and whether rows.csv and series.csv are the same.
The cell and the driver are 508c's at SHA (read from its branch, never written). `before` is that tree; `after` is that tree with this checkout's kernel.py.
  python -I results/537c-walk-cost/measure.py --arm area|control [--paths N] --out out"""
import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHA = '2828ece381e5f0b707824a34a40987615f5bd37c'          # code/508-new-design
BASE = 'db0bd8d'                                          # the main this change was made on
KERNEL = 'model/model_v3/core/kernel.py'
CELL = 'fast-T2-band40-80|W0-a-r4.74-l1'
COST = {'seconds', 'block_seconds', 'peak_rss_gb'}
RUN = ("import sys,runpy; sys.path[:0]=['model','.']; sys.argv=['results/508c-new-design/run.py']+sys.argv[1:]; "
       "runpy.run_path(sys.argv[0], run_name='__main__')")


def git(*a):
    return subprocess.run(['git', *a], cwd=ROOT, check=True, capture_output=True).stdout


def rows(p):
    return list(csv.DictReader(open(p)))


ap = argparse.ArgumentParser()
ap.add_argument('--arm', choices=('area', 'control'), required=True)
ap.add_argument('--paths', type=int, default=0)
ap.add_argument('--out', default='out')
a = ap.parse_args()
assert git('show', f'{SHA}:{KERNEL}') == git('show', f'{BASE}:{KERNEL}'), '508c has its own kernel.py: this comparison would drop it'
out = (ROOT / a.out).resolve()
out.mkdir(parents=True, exist_ok=True)
tree = Path(tempfile.mkdtemp()) / 'tree'
git('worktree', 'add', '--detach', str(tree), SHA)
res = dict(arm=a.arm, paths=a.paths or 1000, sha=SHA)
for side in ('before', 'after'):
    if side == 'after':
        shutil.copy(ROOT / KERNEL, tree / KERNEL)
    d = out / side
    cmd = [sys.executable, '-I', '-c', RUN, '--block', 'time', '--only', f'{a.arm}|{CELL}', '--out', str(d), '--workers', '1', '--fresh']
    subprocess.run(cmd + (['--paths', str(a.paths)] if a.paths else []), cwd=tree, check=True, env=dict(os.environ, NPY_DISABLE_CPU_FEATURES='X86_V4'))
    r = rows(d / 'rows.csv')[0]
    res[side] = {k: float(r[k]) for k in sorted(COST)}
for name in ('rows', 'series'):
    x, y = rows(out / 'before' / f'{name}.csv'), rows(out / 'after' / f'{name}.csv')
    assert x and len(x) == len(y) and x[0].keys() == y[0].keys(), name
    res[f'{name}_columns_differing'] = sorted({k for p, q in zip(x, y) for k in p if p[k] != q[k]} - COST)
json.dump(res, open(out / 'result.json', 'w'), indent=1)
print('RESULT', json.dumps(res), flush=True)
sys.exit(1 if res['rows_columns_differing'] or res['series_columns_differing'] else 0)
