"""427c S1 item 1: one stored run 9 arm cell reproduced on main, the pension-gain lien OFF (run 9 predates the lien; 433c made it the default).
Reads the stored rows (run 49184342133, brief 392c, branch results/288c-49184342133-chunk-1000, `arm_rows.json` of part 0), runs the same cells with results/292c-headline/run.py's arm code (read-only on the model and the drivers)
and compares every field. Exit 1 on any difference. Actions only (1,000 paths, 300 years):
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/427c-pre-run-10/repro_run9.py --stored stored/arm_rows.json --out out [--smoke]"""
import sys, json, argparse, importlib.util, math, time
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--stored', required=True)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='a check that the driver runs: 20 paths, no comparison')
A = ap.parse_args()
CELLS = [('unreactive_pair', 'a', 5.0), ('unreactive_pair', 'b', 5.0), ('unreactive_pair', 'a', 40.0)]
SEED = 20261118
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--mode', 'full', '--confirm-full', '392c', '--suite', 'run9', '--chunk', '1000', '--workers', '1']
s = importlib.util.spec_from_file_location('hr9', 'results/292c-headline/run.py')
hr = importlib.util.module_from_spec(s)
sys.modules['hr9'] = hr
s.loader.exec_module(hr)
sys.argv = _argv
import model_v3.runner.switches as SW
SW.pension_gain_lien = lambda levers: None                       # lien off: run 9's world
SW.lien_netting = lambda levers: None
import numpy as np
OUT = Path(A.out)
OUT.mkdir(parents=True, exist_ok=True)
stored = json.load(open(A.stored))
jobs = hr.make_jobs(hr.settings(False))[0]
res, diffs = [], []
for arm, sit, x in CELLS:
    pay = [j[2] for j in jobs if j[0] == 'arm' and j[2][:3] == (arm, sit, x)]
    assert len(pay) == 1, (arm, sit, x, len(pay))
    t0 = time.time()
    rows = hr.AR.cell_rows(hr, arm, sit, x, pay[0][3], (SEED,), 20 if A.smoke else 1000)
    want = [r for r in stored if r['arm'] == arm and r['sit'] == sit and r['x'] == x and r['seed'] == SEED]
    assert len(rows) == 1 and len(want) == 1, (arm, sit, x, len(rows), len(want))
    got, ref = rows[0], want[0]
    d = {}
    for k in sorted(set(ref) | set(got)):
        a, b = got.get(k), ref.get(k)
        same = (a == b) or (isinstance(a, (int, float)) and isinstance(b, (int, float)) and math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)) or (isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b))
        if not same:
            d[k] = (a, b)
    res.append(dict(cell=[arm, sit, x, SEED], seconds=round(time.time() - t0), fields=len(set(ref) | set(got)), differ=d, got=got, stored=ref))
    print(arm, sit, x, 'fields', len(set(ref) | set(got)), 'differ', len(d), {k: v for k, v in list(d.items())[:8]}, flush=True)
    if d:
        diffs.append((arm, sit, x))
json.dump(res, open(OUT / 'repro_run9.json', 'w'), indent=1, default=str)
if A.smoke:
    print('smoke: the driver runs; no comparison made')
    sys.exit(0)
print('REPRODUCES' if not diffs else f'DIFFERENCE in {diffs}')
sys.exit(1 if diffs else 0)
