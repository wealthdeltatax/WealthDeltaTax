"""540c: seconds and peak memory a cell-seed before and after the speedups, on one machine, and whether rows.csv and series.csv are the same.
The cells and the driver are 508c's at SHA (read from its branch, never written), first seed. `before` is that tree; `after` is that tree with the model files this checkout changed since BASE.
  python -I results/540c-speedups/measure.py --job N [--paths N] --out out"""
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
cells = [dict(c, seeds=list(S.E.SEEDS[:1])) for c in S.core_cells() + S.central_cells() if c['cell'] == cell]
assert len(cells) == 1, (cell, len(cells))
S.E.main('508c', cells, S.E.args_parser().parse_args(argv), lambda j: 0.0)
"""


def git(*a):
    return subprocess.run(['git', *a], cwd=ROOT, check=True, capture_output=True).stdout


def rows(p):
    return list(csv.DictReader(open(p)))


ap = argparse.ArgumentParser()
ap.add_argument('--job', type=int, required=True, choices=range(len(CELLS)))
ap.add_argument('--paths', type=int, default=0)
ap.add_argument('--out', default='out')
a = ap.parse_args()
changed = git('diff', '--name-only', BASE, 'HEAD', '--', 'model/model_v3').decode().split()
for f in changed:
    assert git('show', f'{SHA}:{f}') == git('show', f'{BASE}:{f}'), f'508c has its own {f}: this comparison would drop it'
out = (ROOT / a.out).resolve()
out.mkdir(parents=True, exist_ok=True)
tree = Path(tempfile.mkdtemp()) / 'tree'
git('worktree', 'add', '--detach', str(tree), SHA)
res = dict(cell=CELLS[a.job], paths=a.paths or 1000, sha=SHA, changed=changed)
for side in ('before', 'after'):
    if side == 'after':
        for f in changed:
            shutil.copy(ROOT / f, tree / f)
    d = out / side
    cmd = [sys.executable, '-I', '-c', RUN, CELLS[a.job], '--out', str(d), '--workers', '1', '--fresh']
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
