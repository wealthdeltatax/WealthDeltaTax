"""510c S2: end-point and area side by side, with unit refunds under both, on the two centrals. ANALYSIS ONLY. The recommended policy (505c's cells) under each `assessment_rule` with: today's refunds, units with the cap at receipt, and units with the
lower-of cap (shares sold 3 years after receipt, or never); A and B unit share 0.5, start entry; 3 seeds of 1,000 paths. The unit record of each row is 499c's (its `work`).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/510c-rate-rules/run.py --groups 12 --group K --workers 1 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('s499', HERE.parent / '499c-share-refunds' / 'run.py')
F = importlib.util.module_from_spec(spec)
sys.modules['s499'] = F
spec.loader.exec_module(F)                                                          # keeps its `work` (the unit record); its levers and setup are replaced below
S, C, E = F.S, F.C, F.E

UNITS = dict(refund_form='units', refund_unit_share=0.5)
FORMS = {'today': {}, 'units': UNITS, 'lower-sold3': dict(UNITS, refund_cap_shares='lower', refund_share_sale=3), 'lower-never': dict(UNITS, refund_cap_shares='lower')}
RULES = ('endpoint', 'area')


def cells():
    have = {c['cell']: c for c in C.cells()}
    return [dict(have[f'{S.T.POLICY}|{s}'], cell=f'{f}-{r}|{s}', seeds=list(E.SEEDS), refunds=f, rule=r) for s in S.CENTRALS for r in RULES for f in FORMS]


def design_levers(c):
    return {**S.LEVERS(c), **FORMS[c['refunds']], 'assessment_rule': c['rule']}         # S.LEVERS is the engine's own: it does not set the rule


def setup(*a, **k):
    R = S.SETUP(*a, **k)
    from model_v3.runner import switches as sw                                       # on the path once the engine has loaded the model
    inner = R.hl.cs.ct.core

    def core(ctx, *x, **y):
        lv = E.ENV['NOW']['lv'] or {}
        units = sw.settlement(lv) if lv.get('refund_form') == 'units' else None
        return inner(replace(ctx, area=lv.get('assessment_rule') == 'area', settle={**(ctx.settle or {}), **units} if units else ctx.settle), *x, **y)
    R.hl.cs.ct.core = core
    return R


E.design_levers, E.setup = design_levers, setup

if __name__ == '__main__':
    C.M.selftest()
    E.main('510c', cells(), E.args_parser().parse_args(), lambda j: 170.0)
