"""540c: seconds and peak memory a cell-seed before and after the speedups, on one machine, and whether rows.csv and series.csv are the same.
The cells and the driver are 508c's at SHA (read from its branch, never written), first seed. `before` is that tree; `after` is that tree with what this checkout changed in the model since BASE.
  python -I results/540c-speedups/measure.py --job N [--paths N] --out out"""
import argparse
import csv
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHA = '2828ece381e5f0b707824a34a40987615f5bd37c'          # code/508-new-design
BASE = 'db0bd8d'                                          # the main before 537c
P, S = 'fast-T2-band40-80', 'W0-a-r4.74-l1'
CELLS = (f'endpoint|{P}|{S}', f'area|{P}|X1-1929-y30-a', f'd-annual|{P}|{S}', f'refunds-today|{P}|{S}', f'cap-received|{P}|{S}', f'units-off|{P}|{S}')
COST = {'seconds', 'block_seconds', 'peak_rss_gb'}
RUN = """import sys, importlib.util
sys.path[:0] = ['model', '.']
spec = importlib.util.spec_from_file_location('s508', 'results/508c-new-design/run.py')
S = importlib.util.module_from_spec(spec)
sys.modules['s508'] = S
spec.loader.exec_module(S)
cell, argv = sys.argv[1], sys.argv[2:]
S.C.M.selftest()
names = cell.split(',')
cells = [dict(c, seeds=list(S.E.SEEDS[:1])) for c in S.core_cells() + S.central_cells() if c['cell'] in names]
assert len(cells) == len(names), (names, len(cells))
S.E.main('508c', cells, S.E.args_parser().parse_args(argv), lambda j: 0.0)
"""


def git(*a):
    return subprocess.run(['git', *a], cwd=ROOT, check=True, capture_output=True).stdout


def rows(p):
    return list(csv.DictReader(open(p)))


ap = argparse.ArgumentParser()
ap.add_argument('--job', type=int, required=True, choices=range(len(CELLS) + 1), help='a cell, before and after; the last: two cells at once on two workers, after only')
ap.add_argument('--paths', type=int, default=0)
ap.add_argument('--out', default='out')
a = ap.parse_args()
changed = git('diff', '--name-only', BASE, 'HEAD', '--', 'model/model_v3').decode().split()
patch = git('diff', BASE, 'HEAD', '--', 'model/model_v3')                  # as a patch: 508c has its own changes in some of these files
out = (ROOT / a.out).resolve()
out.mkdir(parents=True, exist_ok=True)
tree = Path(tempfile.mkdtemp()) / 'tree'
git('worktree', 'add', '--detach', str(tree), SHA)
pair = a.job == len(CELLS)
cell = ','.join(CELLS[1:3]) if pair else CELLS[a.job]
res = dict(cell=cell, paths=a.paths or 1000, sha=SHA, changed=changed)
for side in ('after',) if pair else ('before', 'after'):
    if side == 'after':
        subprocess.run(['git', 'apply'], cwd=tree, input=patch, check=True)
    d = out / side
    cmd = [sys.executable, '-I', '-c', RUN, cell, '--out', str(d), '--workers', '2' if pair else '1', '--fresh']
    subprocess.run(cmd + (['--paths', str(a.paths)] if a.paths else []), cwd=tree, check=True, env=dict(os.environ, NPY_DISABLE_CPU_FEATURES='X86_V4'))
    res[side] = [{k: float(r[k]) for k in sorted(COST)} for r in rows(d / 'rows.csv')]
for name in () if pair else ('rows', 'series'):
    x, y = rows(out / 'before' / f'{name}.csv'), rows(out / 'after' / f'{name}.csv')
    assert x and len(x) == len(y) and x[0].keys() == y[0].keys(), name
    res[f'{name}_columns_differing'] = sorted({k for p, q in zip(x, y) for k in p if p[k] != q[k]} - COST)
json.dump(res, open(out / 'result.json', 'w'), indent=1)
print('RESULT', json.dumps(res), flush=True)
sys.exit(1 if res.get('rows_columns_differing') or res.get('series_columns_differing') else 0)
