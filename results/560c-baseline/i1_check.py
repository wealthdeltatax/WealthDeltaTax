"""560c S1: the five variants of 554c's attribution that failed I1 at `min_mid`, rerun on the fixed `reconcile`, with the defaults (`all`) and all-off for what the fix moves. ANALYSIS ONLY.
  python -I results/560c-baseline/i1_check.py NAME [--size rough]    one variant (554c's attribution.py names it), level1 and map, quick size; prints the failed points and the S_high tops, and exits 1 on a failed point."""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parents[2]
NAMES = ('without-death_waiver', 'without-route_d_resets', 'without-route_d_timing', 'only-lien_refunds', 'only-lien_refunds_routes', 'all', 'off')

if __name__ == '__main__':
    spec = importlib.util.spec_from_file_location('attr554', ROOT / 'results' / '554c-lien-as-ruled' / 'attribution.py')
    A = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(A)
    name, size = sys.argv[1], sys.argv[sys.argv.index('--size') + 1] if '--size' in sys.argv else 'quick'
    assert name in NAMES
    on = A.variants()[name]
    args = [a for k in A.ON for a in ('--lever', f'{k}={A.ON[k] if k in on else A.OFF[k]}')]
    call = "import sys; sys.path.insert(0, 'model'); from model_v3 import run; run.main(sys.argv[1:])"
    out = ROOT / 'i1-out'
    subprocess.run([sys.executable, '-I', '-c', call, '--size', size, '--parts', 'level1,map', '--workers', '4', '--out', str(out), *args], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    full = json.loads((out / 'outputs.json').read_text())
    failed = full['run']['arm']['failed']
    tops = {f'{o} {c["schedule"]} {c["horizon"]}': c.get('p90') for o in ('O1', 'O2d', 'O3') for c in full['outputs'][o]['cells'] if A.keep(o, c) and c['schedule'] == 'S_high'}
    print(json.dumps(dict(variant=name, size=size, failed=failed, S_high_p90=tops)))
    sys.exit(bool(failed))
