"""560c: 508c's full run again on the switched defaults. ANALYSIS ONLY, no model change. Cells, seeds, unit settings, engine and row columns are 508c's (results/508c-new-design/run.py). What differs:
  - A lever value a cell sets counts even when it is the model's old default: 508c's merge kept only values away from each lever's first value, so on the switched levers.json its `d-annual`, `waiver-none`, `floor-off`,
    `refunds-today`, `resets-death` and `cap-received` cells would have run as the central case. The settlement is built here from levers.json with the cell's levers over it.
  - `control` is pinned to the old design (508c's control ran on the old defaults).
  - `forced-lien` is dropped (contrary to WDT.md 4.10).
  - Each declaration cell gains `-entry` (the holder at entry only: persist first) and `-later` (the opening basis honest: open honest) beside it. `--no-decl` drops every declaration cell.
  - The tail scenarios are 508c's and any the worst six of this run's core rows add (rows-core.csv here).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/560c-baseline/run.py --block core|central|tails --groups N --group K --workers 2 --fresh --out out      (--plan; --paths, --horizon, --only: smoke; --no-decl)"""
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
for name in N.DECL:
    lever, drop, other = N.ONE[name]
    for tag, more in (('entry', dict(persist='first')), ('later', dict(open='honest'))):
        N.ONE[f'{name}-{tag}'] = (dict(lever, declaration={**lever['declaration'], **more}), drop, other)
DECL = tuple(n for n in N.ONE if n.startswith('decl'))
BASE_SETUP = E.setup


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
        return inner(replace(ctx, settle=None) if lv.get('route_d_timing') else ctx, *x, **y)
    R.hl.cs.ct.core = core
    return R


E.setup = setup


def core_cells():
    return [N.one(c, arm, 'central', E.SEEDS) for arm in N.ARMS for c in C.cells()]


def central_cells():
    have = {c['cell']: c for c in C.cells()}
    return ([N.one(have[f'{S.T.POLICY}|{s}'], 'area', n, E.SEEDS) for s in S.CENTRALS for n in N.ONE if n != 'central']
            + [N.one(have[f'{S.T.POLICY}|{s}'], 'endpoint', n, E.SEEDS) for s in S.CENTRALS for n in DECL])


def tail_cells(smoke):
    """508c's tail scenarios, then any this run's worst six adds: needs this run's core rows."""
    old = N.chosen()
    new = []
    if (HERE / 'rows-core.csv').exists():
        here, N.HERE = N.HERE, HERE
        new = N.chosen()
        N.HERE = here
    elif not smoke:
        sys.exit('560c tails: results/560c-baseline/rows-core.csv is missing; run and collect the core block first')
    have = {c['cell']: c for c in C.cells()}
    return [N.one(have[f'{S.T.POLICY}|{s}'], arm, 'central', S.T.NEW_SEEDS) for arm in ('area', 'endpoint') for s in dict.fromkeys(old + new)]


def check_cells(cells):
    """Every one-lever cell differs from its arm's central case in what it runs under."""
    from model_v3.core import units as un
    effect = lambda c: (settle_of(c['new']), un.setting({**DEFAULTS, **c['new']}), c['new'].get('declaration'), c.get('sched'), c.get('lam_d'), c.get('couple'), c.get('quarter'), c['new'].get('route_b_payment'))
    central = effect(dict(new=N.ARMS['area'][1]))
    same = sorted({c['one'] for c in cells if c['arm508'] == 'area' and c['one'] != 'central' and effect(c) == central})
    assert not same, f'these cells run as the central case: {same}'
    assert effect(dict(new=N.ARMS['control'][1]))[0] is None, 'the control is not the old design'
    assert all(DEFAULTS[k] in ('off', 0) for k in ('declaration_check', 'inflation_tax', 'unit_bill_premium', 'unit_dividend', 'unit_redemption_cap')), 'a lever the brief keeps off is on'


if __name__ == '__main__':
    C.M.selftest()
    sys.path.insert(0, str(ROOT / 'model'))
    argv = [x for x in sys.argv[1:] if x != '--no-decl']
    block = argv[argv.index('--block') + 1]
    i = argv.index('--block')
    a = E.args_parser().parse_args(argv[:i] + argv[i + 2:])
    cells = {'core': core_cells, 'central': central_cells, 'tails': lambda: tail_cells(a.plan or a.paths)}[block]()
    if '--no-decl' in sys.argv:
        cells = [c for c in cells if not c['one'].startswith('decl')]
    assert len({c['cell'] for c in cells}) == len(cells)
    check_cells(cells)
    E.main('560c', cells, a, lambda j: 870.0)
