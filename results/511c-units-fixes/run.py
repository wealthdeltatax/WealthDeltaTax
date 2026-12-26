"""511c: 507c's `base`, `bills-half` and `share0` cells again, after its two fixes (no unit issued at no price; units in death and type wealth). ANALYSIS ONLY. 3 seeds of 1,000 paths on the two centrals.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/511c-units-fixes/run.py --groups 6 --group K --workers 1 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('s507', Path(__file__).parent.parent / '507c-fund-units' / 'run.py')
F = importlib.util.module_from_spec(spec)
sys.modules['s507'] = F
spec.loader.exec_module(F)

if __name__ == '__main__':
    F.C.M.selftest()
    F.E.main('511c', [c for c in F.cells() if c['refunds'] in ('base', 'bills-half', 'share0')], F.E.args_parser().parse_args(), lambda j: 160.0)
