"""549c S3: what taxing inflation would do. ANALYSIS ONLY, no model change. 508c's two new arms (area and end-point) on the two central scenarios, at inflation_tax p = 0, 2 and 4% a year, 488c's seeds; cells are 508c's, loaded from its driver.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/549c-inflation/run.py --groups N --group K --workers 2 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('s508', HERE.parent / '508c-new-design' / 'run.py')
N = importlib.util.module_from_spec(spec)
sys.modules['s508'] = N
spec.loader.exec_module(N)
S, C, E = N.S, N.C, N.E

P = (0.0, 0.02, 0.04)
SETUP = E.setup                                                                       # 508c's


def cells():
    have = {c['cell']: c for c in C.cells()}
    out = []
    for arm in ('area', 'endpoint'):
        for s in S.CENTRALS:
            for p in P:
                c = N.one(have[f'{S.T.POLICY}|{s}'], arm, 'central', E.SEEDS)
                tail = c['cell'].split('|', 1)[1]
                out.append(dict(c, cell=f'{arm}-p{round(100 * p)}|{tail}', new={**c['new'], **({'inflation_tax': p} if p else {})}))
    return out


def setup(*a, **k):
    R = SETUP(*a, **k)
    inner = R.hl.cs.ct.core

    def core(ctx, *x, **y):
        p = (E.ENV['NOW']['lv'] or {}).get('inflation_tax')                           # ctx was built from the committed levers: set the field, as 508c does its own
        return inner(replace(ctx, infl=p) if p else ctx, *x, **y)
    R.hl.cs.ct.core = core
    return R


E.setup = setup

if __name__ == '__main__':
    C.M.selftest()
    a = E.args_parser().parse_args()
    got = cells()
    assert len({c['cell'] for c in got}) == len(got) == 12
    E.main('549c', got, a, lambda j: 870.0)
