"""554c S2: 508c's central cells with the two lien levers, one at a time and together, same seeds. ANALYSIS ONLY. Cells, engine and row columns are 508c's; only the levers below differ.
  check: 552c's local check (seed 20261118, 100 paths, 100 years, fast-T2-band40-80) with the levers. study: the central scenarios, both new arms, three seeds, full size.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/554c-lien-as-ruled/run.py --block check|study --groups N --group K --workers 2 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('s508', HERE.parent / '508c-new-design' / 'run.py')
N = importlib.util.module_from_spec(spec)
sys.modules['s508'] = N
spec.loader.exec_module(N)
C, E, S = N.C, N.E, N.S

FALLS, RATE = dict(lien_falls_pension='on'), dict(lien_rate_fund='on')
VARIANTS = {'base': {}, 'falls': FALLS, 'rate': RATE, 'both': {**FALLS, **RATE}}
CHECK = ('W0-a-r4.74-l1', 'W0-a-r3.5-l3')                                           # 552c's three rows: area and end-point at r4.74, area at r3.5-l3
WORK = E.work


def cells(scenarios, seeds):
    have = {c['cell']: c for c in C.cells()}
    out = []
    for arm in ('area', 'endpoint'):
        for s in scenarios:
            for name, lever in VARIANTS.items():
                c = N.one(have[f'{S.T.POLICY}|{s}'], arm, 'central', seeds)
                out.append(dict(c, cell=f'{name}-{arm}|{S.T.POLICY}|{s}', one=name, new={**c['new'], **lever}))
    return out


def work(item):
    i, row, ser, err = WORK(item)
    if err:
        return i, row, ser, err
    import numpy as np
    m = np.asarray(E.ENV['got']['raw'].r['M1a'], float)
    for k, w in (('y31_100', slice(30, 100)), ('y91_100', slice(90, 100))):
        row[f'receipts_pct_gdp_{k}'] = round(float(np.mean(m[w])), 5) if len(m) >= 100 else float('nan')
    return i, row, ser, None


E.work = work
for k, t in (('y31_100', 'years 31 to 100'), ('y91_100', 'years 91 to 100')):
    E.OWN[f'receipts_pct_gdp_{k}'] = ('float64', 'chart', '% of GDP', f'wealth tax receipts net of refunds, mean over paths and {t}')

if __name__ == '__main__':
    C.M.selftest()
    block = sys.argv[sys.argv.index('--block') + 1]
    a = E.args_parser().parse_args([x for n, x in enumerate(sys.argv[1:], 1) if x != '--block' and sys.argv[n - 1] != '--block'])
    todo = cells(CHECK, E.SEEDS[:1]) if block == 'check' else cells(S.CENTRALS, E.SEEDS)
    assert len({c['cell'] for c in todo}) == len(todo)
    E.main('554c', todo, a, lambda j: 870.0)
