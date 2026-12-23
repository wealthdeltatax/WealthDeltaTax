"""487c: Run 3 of the council design: add one, leave one out (brief 487c, `results/479c-council-design/design.md` sections 4 and 6.2 R3). ANALYSIS ONLY: nothing under `model/` changes.
The cells are 486c's (`results/486c-policies/run.py`, its centre settings, x_max 30%) on 484c's engine, 1,000 paths, one seed. Instruments: P pace (never out), R rate, H threshold calendar, L levy top-up, C release, G the T2 target.
  stack  12 arms x {Fast, Light-75} x the eight scenarios of 485c = 192. Two readings, forced by the code: release needs a target (core/council_policy.py `setting`), so C is added as GC against G, and leaving G out leaves C out too.
         Light never releases (`Policy.decide`), so its C arms repeat their partners; they are run and serve as a check.
  gate   the step gate (431c) on the pace-only arm, one extra comparison arm per class x eight = 16. The envelope is 456c's break_even: the runway envelope reads whole-run GDP growth (core/architecture.py `Waterfall.__init__`).
  probe  the levers design.md section 4 reads that the 12 arms do not move: x_max, the reserve floor s (I-D8f, 3 against the arm's 6), the lag, the foreign share (I-D7j).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/487c-stack/run.py --groups 48 --group K --workers 1 --fresh --out out      (--plan: counts and hours; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / '484c-pilot'))
import engine as E

_s = importlib.util.spec_from_file_location('run486', HERE.parent / '486c-policies' / 'run.py')
B = importlib.util.module_from_spec(_s)
_s.loader.exec_module(B)

STACK8 = list(B.SCEN)                                                               # 486c's eight
B.SCEN['W0-a-r3.5-l3'] = ('a', 'W0', 3.5, 3, None)                                  # probe only: W5-a-r3.5-l3 without its windows
CLASSES = ('fast', 'light75')
FULL = 'RHLCG'
ARMS = {'P': '', 'P+R': 'R', 'P+H': 'H', 'P+L': 'L', 'P+G': 'G', 'P+GC': 'GC', 'full': FULL, 'full-R': 'HLCG', 'full-H': 'RLCG', 'full-L': 'RHCG', 'full-C': 'RHLG', 'full-GC': 'RHL'}
GATE = dict(sustain_gate='on', gate_basis='break_even')


def arm_cell(cls, arm, scen, variant='', group='stack', x_max=None, lag=None, **extra):
    """One cell: the instruments of `arm` (a key of ARMS, or 'gate') at 486c's centre settings; `extra`: gate, s, foreign (the probe's levers)."""
    on = ARMS.get(arm, '')
    sit, window, ret, slag, stress = B.SCEN[scen]
    c = E.cell(f'{cls}:{arm}{":" + variant if variant else ""}|{scen}', group, sit=sit, window=window, ret=ret, lag=slag if lag is None else lag, stress=stress,
               policy=dict(B.CLASSES[cls], **({'x_max': x_max} if x_max else {})), target=dict(form='T2', k=1.0) if 'G' in on else None, rate='R' in on, levy_topup={} if 'L' in on else None,
               release=0.25 if cls == 'fast' and 'C' in on else 0, calendar=dict(B.CAL) if 'H' in on else None, block=False, band=(10, 30))
    if stress and stress.startswith('X5'):
        c['window_label'] = 'W4'
    return dict(c, extra=extra)


def cells():
    out = [arm_cell(c, a, s) for c in CLASSES for a in ARMS for s in STACK8]
    out += [arm_cell(c, 'gate', s, group='gate', gate=True) for c in CLASSES for s in STACK8]
    probe = []
    for c in CLASSES:                                                               # synchronised windows x large x: full stack, x_max 5, 10, 30 on W0 and W5 (30 on W5 is a stack cell)
        probe += [arm_cell(c, 'full', 'W0-a-r3.5-l3', 'xmax30', 'probe')]
        probe += [arm_cell(c, 'full', s, f'xmax{x}', 'probe', x_max=x / 100) for s in ('W0-a-r3.5-l3', 'W5-a-r3.5-l3') for x in (5, 10)]
    probe += [arm_cell('fast', a, s, 's3', 'probe', s=3) for a in ('full', 'full-C') for s in ('W0-a-r4.74-l1', 'W0-b-r4.74-l1', 'W2-a-r3.5-l3', 'X5-y30-a')]      # release x reserve floor s (6 is the arm's, run 10's)
    probe += [arm_cell('fast', a, s, f'lag{g}', 'probe', lag=g) for a in ('full', 'full-C') for s in ('W0-a-r4.74-l1', 'W0-b-r4.74-l1', 'W2-a-r3.5-l3') for g in (1, 2, 3) if g != B.SCEN[s][3]]      # release x lag
    probe += [arm_cell(c, a, s, 'foreign46', 'probe', foreign=46.3) for c in CLASSES for a in ('full', 'full-L') for s in ('W0-a-r4.74-l1', 'W0-b-r4.74-l1', 'W2-a-r3.5-l3', 'X5-y30-a')]      # levy x foreign share (I-D7j, its high)
    return out + probe


OWN = {'arm': ('str', 'key', '-', 'instrument arm'), 'foreign_share': ('float64', 'key', '%', 'I-D7j'), 'reserve_s': ('float64', 'key', 'x A', 'I-D8f'), 'x_max': ('float64', 'key', 'share', 'pace cap, 0 the 30% of the job'),
       'gate': ('bool', 'key', '-', 'step gate on'), 'stepping': ('str', 'cost', '-', 'stepped, or why it walked in passes; none: no walk-side instrument'),
       'release_years': ('float64', 'action', 'years', 'mean over paths of years with a council release (release_changes misses release_cut)'), 'gate_shut_years': ('float64', 'action', 'years', 'mean over paths of years the gate was shut')}
EXTRA = {}
_work, _setup, _levers = E.work, E.setup, E.design_levers


def design_levers(c):
    return {**_levers(c), **(GATE if c['extra'].get('gate') else {})}


def setup(*a, **k):
    R = _setup(*a, **k)
    from model_v3.core import architecture, scenarios as scn
    import json
    levers = json.load(open('model/model_v3/levers.json'))
    inner = R.hl.cs.ct.core

    def core(ctx, theta, *args, **kw):
        if E.ENV['NOW']['lv']:
            if EXTRA.get('gate'):
                ctx = replace(ctx, arch=architecture.setting(scn.expand({**levers, **E.ENV['NOW']['lv']}, E.MEAN)))
            if EXTRA.get('foreign'):
                theta = {**theta, 'I-D7j': EXTRA['foreign']}
        EXTRA['seen'] = float(theta['I-D7j'])
        return inner(ctx, theta, *args, **kw)
    R.hl.cs.ct.core = core
    from model_v3.runner import fund_switches as fsw
    design = fsw.design

    def reserve(ctx):                                                               # the rows are filled after `core`, so the floor is set where the fund reads it
        d = design(ctx)
        if E.ENV['NOW']['lv'] and EXTRA.get('s'):
            d = {**d, 's': float(EXTRA['s'])}
        EXTRA['seen_s'] = d['s']
        return d
    fsw.design = reserve
    return R


def work(item):
    c = item[1]
    EXTRA.clear()
    EXTRA.update(c['extra'])
    i, row, ser, err = _work(item)
    if row:
        import numpy as np
        raw = E.ENV['got']['raw']
        fund = raw.r['fund']
        years = lambda k: float(np.mean((np.asarray(fund[k], float) > 0).sum(axis=0))) if k in fund else 0.0
        row.update(arm=c['cell'].split('|')[0].split(':')[1], foreign_share=EXTRA['seen'], reserve_s=EXTRA['seen_s'], x_max=(c['policy'] or {}).get('x_max') or 0, gate=bool(c['extra'].get('gate')),
                   stepping=(raw.thr or {}).get('stepping', 'none'), release_years=years('release_cut'), gate_shut_years=years('gate_shut'))
    return i, row, ser, err


E.work, E.setup, E.design_levers = work, setup, design_levers
E.OWN.update(OWN)


def sec(j):
    return 250.0                                                                    # 491c's estimate of a stepped cell, rounded up


if __name__ == '__main__':
    a = E.args_parser().parse_args()
    E.main('487c', cells(), a, sec)
