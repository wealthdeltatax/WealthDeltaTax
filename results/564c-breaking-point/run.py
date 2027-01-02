"""564c: how large a behavioural loss before the policy fails (design: results/564c-breaking-point/design.md). ANALYSIS ONLY: sizes are pushed until a threshold is crossed; none is claimed likely.
Cells are 560c's (results/560c-baseline/run.py): the recommended policy under one rating rule, two centrals, the low-return and the 1929 scenario, 3 seeds of 1,000 paths. The control arm is 560c's cell untouched. Every other arm
is the control with one loss (`--pair`: two) set to a size on a fixed ladder (538c: no coarse-to-fine driver):
  launch     I-D5a: the share of each payer holder's wealth gone at launch (control 12%). It removes the wealth itself, so households, fund and council agree. Top size 99: at 100 the household arm cannot start.
  exit       effect_exit_pct: the share of the holders who pay at launch gone from year 1, on top of the control's 12%; each who stays is unchanged.
  rate       effect_erosion_pct: the base lost at a 1% effective rate, on top of the control's 12%; effect_erosion_household on.
  migration  effect_migration_pct: the percent of the top band gone a point of effective rate; effect_erosion_household on.
  rate-off, migration-off: one size each as 496c ran them (household off), to show what the household side does.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/564c-breaking-point/run.py --rule area|endpoint|peak --groups N --group K --workers 2 --fresh --out out      (--plan; --lines, --pair; --paths, --horizon, --only: smoke)"""
import argparse
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location('b560', HERE.parent / '560c-baseline' / 'run.py')
B = importlib.util.module_from_spec(spec)
sys.modules['b560'] = B
spec.loader.exec_module(B)
N, C, E, S = B.N, B.C, B.E, B.S

RULES = ('area', 'endpoint', 'peak')
SCENARIOS = ('W0-a-r4.74-l1', 'W0-b-r4.74-l1', 'W0-a-r3.5-l3', 'X1-1929-y30-a')
LADDER = {'launch': (30, 40, 50, 60, 70, 80, 90, 99), 'exit': (10, 20, 30, 40, 50, 60, 70, 80, 90, 99, 100),
          'rate': (10, 20, 30, 40, 50, 60, 70, 80, 90, 99, 100), 'migration': (5, 10, 20, 30, 40, 60, 80, 100),
          'rate-off': (40,), 'migration-off': (5,)}
SHORT = 0.5                                                                         # % of GDP (brief 564c): a path is short when a year's unpaid amount is above this
FAIL_SHORT, FAIL_UNFINISHED = 5.0, 10.0                                             # % of paths (author, 2027-01-01)


def loss(line, size):
    """What one arm sets: dict(d5a=) or dict(levers=)."""
    if line == 'launch':
        return dict(d5a=float(size))
    if line == 'exit':
        return dict(levers={'effect_exit_pct': size, 'effect_erosion_household': 'on'})
    key = 'effect_erosion_pct' if line.startswith('rate') else 'effect_migration_pct'
    return dict(levers={key: -size, **({} if line.endswith('-off') else {'effect_erosion_household': 'on'})})


def merge(parts):
    """The losses of `parts` [(line, size)] in one arm."""
    out = dict(d5a=None, levers={})
    for line, size in parts:
        k = loss(line, size)
        out['d5a'] = k.get('d5a', out['d5a'])
        out['levers'].update(k.get('levers', {}))
    if out['levers'] and out['d5a'] is not None and out['d5a'] >= 100:
        sys.exit('564c: an exit, rate or migration loss on a base wholly gone at launch is not defined')
    return out


def cells(rule, lines, pairs=()):
    have = {c['cell']: c for c in C.cells()}
    arms = [('control', ())] + ([('pair', tuple(p)) for p in pairs] if pairs else [(ln, ((ln, x),)) for ln in lines for x in LADDER[ln]])
    out = []
    for sn in SCENARIOS:
        for line, parts in arms:
            c = N.one(have[f'{S.T.POLICY}|{sn}'], rule, 'central', E.SEEDS)
            size = '+'.join(f'{ln}:{x:g}' for ln, x in parts) or '-'
            if parts:
                c.update(cell=f'{size}|{c["cell"]}', loss564=merge(parts))
            c.update(line564=line, size564=size)
            out.append(c)
    return out


NOW = {}
BASE_SETUP, BASE_WORK = E.setup, E.work                                             # 560c's


def setup(*a, **k):
    R = BASE_SETUP(*a, **k)
    import json
    from model_v3.core import effects as ef
    base = json.load(open('model/model_v3/levers.json'))
    inner = R.hl.cs.ct.core

    def core(ctx, theta, *x, **y):
        s = NOW['c'].get('loss564')
        if s:
            if s['levers']:
                ctx = replace(ctx, eros=ef.erosion({**base, **s['levers']}))
            if s['d5a'] is not None:
                theta = {**theta, 'I-D5a': s['d5a']}
            NOW['ran'] = True
        return inner(ctx, theta, *x, **y)
    R.hl.cs.ct.core = core
    return R


def work(item):
    NOW.clear()
    NOW['c'] = item[1]
    i, row, ser, err = BASE_WORK(item)
    if err:
        return i, row, ser, err
    c = item[1]
    if c.get('loss564') and not NOW.get('ran'):
        return i, None, [], f"{c['cell']} seed {c['seed']} 564c: the walk did not get the cell's loss"
    import numpy as np
    raw = E.ENV['got']['raw']
    gdp = np.asarray(raw.r['gdp'], float)
    T = len(gdp)
    short = 100.0 * np.asarray(raw.r['fund']['unmet'], float) / gdp
    cum = 100.0 * np.maximum.accumulate(short > SHORT, axis=0).mean(axis=1)          # % of paths short in any year so far
    over = np.flatnonzero(cum > FAIL_SHORT)
    base = 100.0 * np.asarray(raw.run['wbase'], float)[:T] / gdp                     # the taxed wealth: what of the base is still there
    row.update(line564=c['line564'], size564=c['size564'], short_fail_year=int(over[0]) + 1 if over.size else 9999,
               **{f'taxed_base_pct_gdp_y{lo}_{hi}': round(float(base[lo - 1:hi].mean()), 3) for lo, hi in ((1, 30), (31, 100), (101, 300)) if hi <= T})
    for s in ser:
        s['short_gt_0p5_cum_pct'] = float(cum[s['year'] - 1])
    return i, row, ser, None


E.setup, E.work = setup, work
E.KEYS.update(line564=('str', 'key', '-', '564c: which loss (control, launch, exit, rate, migration, rate-off, migration-off, pair)'), size564=('str', 'key', '-', '564c: line:size of each loss in the arm'))
E.OWN.update(short_fail_year=('float64', 'shortfall', 'year', 'first year by which over 5% of paths have been short by over 0.5% of GDP; 9999 never'),
             **{f'taxed_base_pct_gdp_y{lo}_{hi}': ('float64', 'path', '% GDP', f'taxed wealth, mean over paths and years {lo} to {hi}') for lo, hi in ((1, 30), (31, 100), (101, 300))})
E.SERIES_OWN.update(short_gt_0p5_cum_pct=('float64', 'shortfall', '% of paths', 'paths short by over 0.5% of GDP in any year so far'))

if __name__ == '__main__':
    C.M.selftest()
    sys.path.insert(0, str(ROOT / 'model'))
    pre = argparse.ArgumentParser(add_help=False)
    pre.add_argument('--rule', required=True, choices=RULES)
    pre.add_argument('--lines', default=','.join(LADDER))
    pre.add_argument('--pair', default='', help="two losses together, e.g. rate:40,migration:20; several pairs split by ; (the control runs beside them, the ladders do not)")
    mine, rest = pre.parse_known_args()
    a = E.args_parser().parse_args(rest)
    pairs = [[(x.split(':')[0], float(x.split(':')[1])) for x in p.split(',')] for p in mine.pair.split(';') if p]
    assert all(len(p) == 2 and p[0][0] != p[1][0] and all(ln in LADDER for ln, _ in p) for p in pairs), mine.pair
    todo = cells(mine.rule, mine.lines.split(','), pairs)
    assert len({c['cell'] for c in todo}) == len(todo)
    E.main('564c', todo, a, lambda j: 400.0)
