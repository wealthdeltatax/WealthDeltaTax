"""503c S2: the spending and gift levers on the recommended policy (Fast T2, council runway band 40 to 80). ANALYSIS ONLY. 17 arms x the two centrals x the two assessment rules x 3 seeds of 1,000 paths. The cells are
505c's (its module loads 489c's and 488c's); an arm differs from the control only in `top_spending` or `top_gift`. The control cells repeat 505c's `endpoint` and `area` rows (same seeds): a check.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/503c-spending-gifts/run.py --groups 24 --group K --workers 1 --fresh --out out      (--plan: counts and hours; --paths, --horizon, --only: smoke)"""
import importlib.util
import itertools
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('s505', HERE.parent / '505c-area-rule' / 'run.py')
A = importlib.util.module_from_spec(spec)
sys.modules['s505'] = A
spec.loader.exec_module(A)                                                          # sets E.design_levers (the rule) and E.setup (ctx.area)
C, E, T = A.C, A.E, A.T

RULES = ('endpoint', 'area')
RECIPIENT = {'low': 0.3, 'high': 10.0}                                              # GBP m at the start
SECONDS = 220                                                                       # a cell-seed, 496c's figure
LEVERS, SETUP = E.design_levers, E.setup


def arms():
    out = {'control': {}, 'spend-half-return': dict(top_spending={'return': 0.5}), 'spend-all-return': dict(top_spending={'return': 1.0}),
           'spend-capital-2': dict(top_spending={'return': 1.0, 'capital': 2}), 'spend-capital-5': dict(top_spending={'return': 1.0, 'capital': 5})}
    for n, how, to in itertools.product((1, 3, 9), ('once', 'yearly'), RECIPIENT):
        out[f'gift-{n}-{how}-{to}'] = dict(top_gift=dict(share=10, to=n, every=how, wealth=RECIPIENT[to]))
    return out


def cells():
    have = {c['cell']: c for c in C.cells()}
    return [dict(have[f'{T.POLICY}|{s}'], cell=f'{a}-{r}|{s}', seeds=list(E.SEEDS), rule=r, xfer=lv) for a, lv in arms().items() for r in RULES for s in A.CENTRALS]


def design_levers(c):
    return {**LEVERS(c), **c['xfer']}


def setup(*a, **k):
    R = SETUP(*a, **k)
    from model_v3.runner import transfers as tx
    inner = R.hl.cs.ct.core

    def core(ctx, *x, **y):
        return inner(replace(ctx, xfer=tx.setting(E.ENV['NOW']['lv'] or {})), *x, **y)
    R.hl.cs.ct.core = core
    return R


E.design_levers, E.setup = design_levers, setup

if __name__ == '__main__':
    C.M.selftest()
    a = E.args_parser().parse_args()
    print('503c arms:', ' '.join(arms()), flush=True)
    E.main('503c', cells(), a, lambda j: SECONDS)
