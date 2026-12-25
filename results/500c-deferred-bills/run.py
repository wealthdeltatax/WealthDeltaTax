"""500c S2: Route D reset timing, the death waiver, the forced lien, the floor, lien refunds and a deferred Route B. ANALYSIS ONLY, no default changes. The recommended policy (Fast T2, council runway band 40 to 80) on the two
centrals, 3 seeds of 1,000 paths, under `assessment_rule` area, with end-point beside it for three cases. Reset behaviour is an input: each case is labelled. The cells are 488c's (loaded through 489c's module); nothing but
the named levers differs. The `annual` cells repeat 505c's (same seeds): a check.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/500c-deferred-bills/run.py --groups 24 --group K --workers 1 --fresh --out out      (--plan: counts and hours; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('t489', HERE.parent / '489c-tails' / 'run.py')
T = importlib.util.module_from_spec(spec)
sys.modules['t489'] = T
spec.loader.exec_module(T)
C, E = T.C, T.E

CENTRALS = ('W0-a-r4.74-l1', 'W0-b-r4.74-l1')
RESET = dict(route_d_timing='reset')
CASES = {
    'annual': {},                                                                    # today's Route D
    'reset-death': dict(RESET),                                                      # reset only at death, no waiver
    'reset-soft5-none': dict(RESET, route_d_resets='soft5'),
    'reset-soft5-any': dict(RESET, route_d_resets='soft5', death_waiver='any'),      # the author's waiver
    'reset-soft5-hard': dict(RESET, route_d_resets='soft5', death_waiver='hard'),    # the paper's waiver: a soft reset does not qualify (a check: equals none)
    'reset-hard5-hard': dict(RESET, route_d_resets='hard5', death_waiver='hard'),
    'reset-fall-any': dict(RESET, route_d_resets='fall', death_waiver='any'),        # the refund-seeking case
    'reset-death-lien': dict(RESET, forced_reset_lien='on'),
    'annual-floor': dict(settlement_floor='on'),
    'reset-death-floor': dict(RESET, settlement_floor='on'),
    'annual-lienref': dict(lien_refunds='on'),
    'annual-blien': dict(route_b_payment='lien'),
    'annual-blien-floor': dict(route_b_payment='lien', settlement_floor='on'),
}
ENDPOINT = ('annual', 'reset-death', 'reset-soft5-any')
LEVERS, SETUP, WORK = E.design_levers, E.setup, E.work


def cells():
    have = {c['cell']: c for c in C.cells()}
    one = lambda s, case, rule: dict(have[f'{T.POLICY}|{s}'], cell=f'{case}-{rule}|{s}', seeds=list(E.SEEDS), rule=rule, d=CASES[case])
    return [one(s, case, 'area') for s in CENTRALS for case in CASES] + [one(s, case, 'endpoint') for s in CENTRALS for case in ENDPOINT]


def design_levers(c):
    lv = LEVERS(c)
    lv.update(assessment_rule=c['rule'], **c['d'])
    return lv


def setup(*a, **k):
    R = SETUP(*a, **k)
    from model_v3.runner import switches as sw
    inner = R.hl.cs.ct.core

    def core(ctx, *x, **y):
        lv = E.ENV['NOW']['lv'] or {}
        return inner(replace(ctx, area=lv.get('assessment_rule') == 'area', settle=sw.settlement(lv)), *x, **y)
    R.hl.cs.ct.core = core
    return R


E.design_levers, E.setup = design_levers, setup
E.OWN.update({k: ('float64', 'measure', 'bn', m) for k, m in (
    ('floor_wo_bn_y1_100', '500c: written off by the settlement floor, years 1 to 100, mean over paths'),
    ('lien_wo_bn_y1_100', '500c: pension lien written off (limited recourse and floor), years 1 to 100, mean over paths'),
    ('death_D_bn_y1_100', '500c: Route D balance or forced-lien settlements at death and horizon (under reset the death bill is in death_tax), years 1 to 100, mean over paths'),
    ('receipts_bn_y1_100', '500c: tax less refunds plus death, heir and settlement flows, years 1 to 100, mean over paths'),
    ('receipts_bn_y1_30', '500c: the same, years 1 to 30'))})


def work(item):
    i, row, ser, err = WORK(item)
    if row is not None:
        try:
            r = E.ENV['got']['raw'].run                                                  # revenue.run_lines' flows, (years, paths), billions
            total = lambda x, a=100: float(x[:a].sum(axis=0).mean())
            flows = sum(r[k] for k in ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D'))
            row.update(floor_wo_bn_y1_100=total(r['floor_wo']) if 'floor_wo' in r else 0.0, lien_wo_bn_y1_100=total(r['ledger']['rec']['wo']), death_D_bn_y1_100=total(r['death_D']),
                       receipts_bn_y1_100=total(flows), receipts_bn_y1_30=total(flows, 30))
        except Exception as e:
            import traceback
            return i, None, [], f'{item[1]["cell"]} seed {item[1]["seed"]} 500c measures: {type(e).__name__}: {e}\n{traceback.format_exc()[-2000:]}'
    return i, row, ser, err


E.work = work

if __name__ == '__main__':
    C.M.selftest()
    a = E.args_parser().parse_args()
    E.main('500c', cells(), a, lambda j: 160.0)
