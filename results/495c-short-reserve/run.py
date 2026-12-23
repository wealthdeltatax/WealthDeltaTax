"""495c S2: the short reserve's return compared: the three 488c policies (Fast-T2, Fast-T2 with the council's band at 40 to 80, Light-75-T2) on W0-a, W0-b, W5 and X5, the first seed, 1,000 paths, with `short_reserve_return`
off, flat 1.46 and floor 1.46: 36 cells. ANALYSIS ONLY. The cells are 486c's (results/486c-policies/run.py); the engine is 484c's, wrapped here to set the lever and to record whether the walk was stepped.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/495c-short-reserve/run.py --groups 36 --group K --workers 1 --fresh --out out      (--plan: counts and hours; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / '484c-pilot'))
import engine as E

spec = importlib.util.spec_from_file_location('run486', HERE.parent / '486c-policies' / 'run.py')
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)

POLICIES = {'fast-T2': ('fast', (10, 30)), 'fast-T2-band40-80': ('fast', (40, 80)), 'light75-T2': ('light75', (10, 30))}
SCEN = ('W0-a-r4.74-l1', 'W0-b-r4.74-l1', 'W5-a-r3.5-l3', 'X5-y30-a')
MODES = {'off': 'off', 'flat': 1.46, 'floor': {'floor': 1.46}}
E.KEYS['short_return'] = ('str', 'key', '-', 'short_reserve_return: off, flat (1.46% a year) or floor (the lower of the drawn return and 1.46%)')
E.OWN['stepped'] = ('str', 'cost', '-', "the walk's record: raw.thr['stepping'] (491c)")
NOW = dict(mode='off')
SETUP, WORK = E.setup, E.work


def cells():
    out = []
    for name, (cls, band) in POLICIES.items():
        for s in SCEN:
            for mode in MODES:
                c = P.policy_cell(cls, 'T2', s, mode, band=band)
                out.append(dict(c, cell=f'{name}-{mode}|{s}', group='core', mode=mode))
    return out


def setup(*a, **k):
    R = SETUP(*a, **k)
    from model_v3.runner import fund_switches as fsw
    inner = R.hl.cs.ct.core

    def core(ctx, *x, **y):
        return inner(replace(ctx, sret=fsw.short_return({'short_reserve_return': MODES[NOW['mode']]})), *x, **y)
    R.hl.cs.ct.core = core
    return R


def work(item):
    NOW['mode'] = item[1]['mode']
    i, row, ser, err = WORK(item)
    if row is not None:
        raw = E.ENV['got']['raw']
        row.update(short_return=item[1]['mode'], stepped=str((raw.thr or {}).get('stepping')))
    return i, row, ser, err


E.setup, E.work = setup, work

if __name__ == '__main__':
    E.main('495c', cells(), E.args_parser().parse_args(), P.sec)
