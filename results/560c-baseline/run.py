"""560c: 508c's full run again on the switched defaults. ANALYSIS ONLY, no model change. Cells, seeds, unit settings, engine and row columns are 508c's (results/508c-new-design/run.py). What differs:
  - A lever value a cell sets counts even when it is the model's old default: 508c's merge kept only values away from each lever's first value, so on the switched levers.json its `d-annual`, `waiver-none`, `floor-off`,
    `refunds-today`, `resets-death` and `cap-received` cells would have run as the central case. The settlement is built here from levers.json with the cell's levers over it.
  - `control` is pinned to the old design (508c's control ran on the old defaults).
  - `forced-lien` is dropped (contrary to WDT.md 4.10).
  - No declaration cells, 508c's included: declarations are studied apart in 562c.
  - The tail scenarios are 508c's (`tails`) and any the worst six of this run's core rows add (`tails-new`, needs rows-core.csv here).
  - `peak` (563c) is a third rule, run beside core and tails under the same settings, in its own blocks (`peak`, `peak-tails`, `peak-tails-new`). Every job asserts the walk got the rule its cell asks for.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/560c-baseline/run.py --block core|central|tails|tails-new|peak|peak-tails|peak-tails-new --groups N --group K --workers 2 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import importlib.util
import json
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location('n508', HERE.parent / '508c-new-design' / 'run.py')
N = importlib.util.module_from_spec(spec)
sys.modules['n508'] = N
spec.loader.exec_module(N)
C, E, S = N.C, N.E, N.S

DEFAULTS = {k: v for k, v in json.loads((ROOT / 'model' / 'model_v3' / 'levers.json').read_text()).items() if not k.endswith('_note')}
OLD = dict(route_d_timing='annual', route_d_resets='death', death_waiver='none', settlement_floor='off', lien_refunds='off', lien_refunds_routes='off', estate_refund='off', refund_form='today',
           refund_start='entry', refund_cap_shares='received', lien_falls_pension='off', lien_rate_fund='off')                                      # as 554c's attribution.py
# 508c's cells drop a lever to switch it off; on the switched defaults a dropped lever stays on, so the old value is set (fund_units and unit_holders are off by default: dropping them still works)
N.ONE['refunds-today'] = ({k: OLD[k] for k in ('refund_form', 'refund_start', 'refund_cap_shares')} | dict(refund_unit_share=0.5), ('fund_units', 'unit_holders'), {})
N.ARMS['control'] = ('endpoint', dict(OLD))
del N.ONE['forced-lien']
for name in N.DECL:                                                                  # no declaration cells: studied apart in 562c (author, 2027-01-01)
    del N.ONE[name]
N.ARMS['peak'] = ('peak', N.NEW)
RULE = {}
BASE_SETUP, BASE_WORK = E.setup, E.work


def settle_of(lv):
    """The book keywords a cell with the levers `lv` runs under."""
    from model_v3.runner import switches as sw
    return sw.settlement({**DEFAULTS, **lv})


def setup(*a, **k):
    from model_v3.runner import switches as sw
    orig = sw.settlement
    sw.settlement = lambda lv: orig({**DEFAULTS, **lv})
    R = BASE_SETUP(*a, **k)                                                          # 508c's: its core merges the context's settlement with the cell's
    inner = R.hl.cs.ct.core

    def core(ctx, *x, **y):
        lv = E.ENV['NOW']['lv'] or {}
        if lv.get('route_d_timing'):
            ctx = replace(ctx, settle=None)
        return inner(replace(ctx, peak=lv.get('assessment_rule') == 'peak'), *x, **y)          # 505c's wrapper sets `area` only; without this a peak cell runs as end-point
    R.hl.cs.ct.core = core
    watch_rule()
    return R


def watch_rule():
    from model_v3.core import revenue as rv
    if getattr(rv, 'c560', False):
        return
    rv.c560 = True
    walk = rv.run_lines

    def run_lines(base, rate_fn, g, *a, **k):
        RULE.update(area=getattr(rate_fn, 'area', None) is not None and rate_fn.area is not False, peak=bool(getattr(rate_fn, 'peak', False)))
        return walk(base, rate_fn, g, *a, **k)
    rv.run_lines = run_lines


def work(item):
    RULE.clear()
    i, row, ser, err = BASE_WORK(item)
    if not err:
        want = dict(area=item[1]['rule'] == 'area', peak=item[1]['rule'] == 'peak')
        if RULE != want:
            return i, None, [], f"{item[1]['cell']} seed {item[1]['seed']} 560c: the walk ran {RULE}, the cell asks for {want}"
    return i, row, ser, err


E.setup, E.work = setup, work


def core_cells(arms=('control', 'area', 'endpoint')):
    return [N.one(c, arm, 'central', E.SEEDS) for arm in arms for c in C.cells()]


def central_cells():
    have = {c['cell']: c for c in C.cells()}
    return [N.one(have[f'{S.T.POLICY}|{s}'], 'area', n, E.SEEDS) for s in S.CENTRALS for n in N.ONE if n != 'central']


def tail_cells(new, arms=('area', 'endpoint')):
    """508c's tail scenarios, or (`new`) those this run's worst six adds to them: needs this run's core rows."""
    names = N.chosen()
    if new:
        if not (HERE / 'rows-core.csv').exists():
            sys.exit('560c: results/560c-baseline/rows-core.csv is missing; run and collect the core block first')
        here, N.HERE = N.HERE, HERE
        names = [s for s in N.chosen() if s not in names]
        N.HERE = here
    have = {c['cell']: c for c in C.cells()}
    return [N.one(have[f'{S.T.POLICY}|{s}'], arm, 'central', S.T.NEW_SEEDS) for arm in arms for s in names]


BLOCKS = {'core': core_cells, 'central': central_cells, 'tails': lambda: tail_cells(False), 'tails-new': lambda: tail_cells(True),
          'peak': lambda: core_cells(('peak',)), 'peak-tails': lambda: tail_cells(False, ('peak',)), 'peak-tails-new': lambda: tail_cells(True, ('peak',))}


def check_cells(cells):
    """Every one-lever cell differs from its arm's central case in what it runs under."""
    from model_v3.core import units as un
    effect = lambda c: (settle_of(c['new']), un.setting({**DEFAULTS, **c['new']}), c.get('sched'), c.get('lam_d'), c.get('couple'), c.get('quarter'), c['new'].get('route_b_payment'))
    central = effect(dict(new=N.ARMS['area'][1]))
    same = sorted({c['one'] for c in cells if c['arm508'] == 'area' and c['one'] != 'central' and effect(c) == central})
    assert not same, f'these cells run as the central case: {same}'
    assert effect(dict(new=N.ARMS['control'][1]))[0] is None, 'the control is not the old design'
    assert all(DEFAULTS[k] in ('off', 0) for k in ('declaration_check', 'inflation_tax', 'unit_bill_premium', 'unit_dividend', 'unit_redemption_cap')), 'a lever the brief keeps off is on'


if __name__ == '__main__':
    C.M.selftest()
    sys.path.insert(0, str(ROOT / 'model'))
    argv = sys.argv[1:]
    block = argv[argv.index('--block') + 1]
    i = argv.index('--block')
    a = E.args_parser().parse_args(argv[:i] + argv[i + 2:])
    cells = BLOCKS[block]()
    assert len({c['cell'] for c in cells}) == len(cells)
    check_cells(cells)
    E.main('560c', cells, a, lambda j: 870.0)
