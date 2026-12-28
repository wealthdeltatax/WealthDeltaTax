"""508c S3.2 test (not a study run, nothing here is a result): rerun one cell that failed I1 in core run 52176463481 at 1,000 paths, on the model as it is (diag_cells.txt: cell seed).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/508c-new-design/diag.py --job N --out out"""
import json
import runpy
import sys
from pathlib import Path


here = Path(__file__).parent
job = int(sys.argv[sys.argv.index('--job') + 1])
out = Path(sys.argv[sys.argv.index('--out') + 1])
out.mkdir(parents=True, exist_ok=True)
cell, seed = (here / 'diag_cells.txt').read_text().split('\n')[job].rsplit(' ', 1)
sys.argv = ['x', '--block', 'core']
g = runpy.run_path(str(here / 'run.py'), run_name='diag')
E = g['E']
E.setup(str(out), 0, 0)
c = dict(next(c for c in g['core_cells']() if c['cell'] == cell), seed=int(seed), n=1000)
_, row, _, err = E.work((0, c))
result = dict(cell=cell, seed=seed, completed=row is not None, floor_written_off_bn_p50=row.get('floor_written_off_bn_p50') if row else None, error=None if row else err.strip()[-600:])
(out / 'diag.json').write_text(json.dumps(result))
print('DIAG', json.dumps(result), flush=True)
