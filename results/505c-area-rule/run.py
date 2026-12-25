"""505c S2: the area rule beside the end-point rule. ANALYSIS ONLY. The recommended policy (Fast T2, council runway band 40 to 80) on the two centrals and 489c's six scenarios, 3 seeds of 1,000 paths, under `assessment_rule` endpoint and
area; the scenarios with windows also under `area` on the `delta` window base (the other cells use overlay); and, on the two centrals, `area` with changed rate parameters for the recalibration read-out. The cells are 488c's (loaded through
489c's module); nothing but the rule, the window base and the named schedule values differs. The endpoint cells repeat 488c's rows (same seeds): a check.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/505c-area-rule/run.py --groups 24 --group K --workers 1 --fresh --out out      (--plan: counts and hours; --paths, --horizon, --only: smoke)"""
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
VARIANTS = {'k1p5': dict(k_ln=1.5), 'k2': dict(k_ln=2.0), 't0-0p08': dict(tau_0=0.08), 't0-0p12': dict(tau_0=0.12), 'k2-t0-0p08': dict(k_ln=2.0, tau_0=0.08)}   # recalibration options under area (the policy's tau_m is already 0.9); none is chosen
LEVERS, SETUP = E.design_levers, E.setup


def scenarios():
    return list(CENTRALS) + [s for s in T.chosen() if s not in CENTRALS]


def cells():
    have = {c['cell']: c for c in C.cells()}
    one = lambda s, tag, **k: dict(have[f'{T.POLICY}|{s}'], cell=f'{tag}|{s}', seeds=list(E.SEEDS), **k)
    out = []
    for s in scenarios():
        out += [one(s, 'endpoint', rule='endpoint'), one(s, 'area', rule='area')]
        if have[f'{T.POLICY}|{s}']['window'] != 'W0':
            out += [one(s, f'{r}-delta', rule=r, base='delta') for r in ('endpoint', 'area')]
    out += [one(s, f'area-{v}', rule='area', sched=kw) for s in CENTRALS for v, kw in VARIANTS.items()]
    return out


def window_cells():
    """The two window bases (brief 505c, windows): none of the eight scenarios sets a window of its own that the base can be changed on, so the first central takes the even staggered mix (W2), each rule on each base."""
    have = {c['cell']: c for c in C.cells()}
    c = have[f'{T.POLICY}|{CENTRALS[0]}']
    return [dict(c, cell=f'{r}-{b}|W2-{CENTRALS[0]}', window='W2', seeds=list(E.SEEDS), rule=r, base=b) for r in ('endpoint', 'area') for b in ('overlay', 'delta')]


def design_levers(c):
    lv = LEVERS(c)
    if c.get('base'):
        assert lv.get('assessment_window'), c['cell']
        lv['window_base'] = c['base']
    lv['assessment_rule'] = c['rule']                                                # always set: the wrapper below reads it, and NOW['lv'] is never empty
    if c.get('sched'):
        lv['_sched'] = dict(c['sched'])
    return lv


def setup(*a, **k):
    R = SETUP(*a, **k)
    inner = R.hl.cs.ct.core

    def core(ctx, *x, **y):
        lv = E.ENV['NOW']['lv'] or {}
        if lv.get('_sched'):
            y = dict(y, spec={**y['spec'], **lv['_sched']})                          # a KeyError here means the schedule is passed another way: fail, do not run the default
        return inner(replace(ctx, area=lv.get('assessment_rule') == 'area'), *x, **y)
    R.hl.cs.ct.core = core
    return R


E.design_levers, E.setup = design_levers, setup

if __name__ == '__main__':
    C.M.selftest()
    windows = '--windows' in sys.argv
    a = E.args_parser().parse_args([x for x in sys.argv[1:] if x != '--windows'])
    print('505c scenarios:', ' '.join(scenarios()), flush=True)
    E.main('505c', window_cells() if windows else cells(), a, lambda j: 150.0)
