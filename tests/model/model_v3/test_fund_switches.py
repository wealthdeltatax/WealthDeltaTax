"""Brief 216c: the fund and replacement switches reach the runner from the register rows, and the switched ids come out."""
from dataclasses import replace

import numpy as np
import pytest

from model_v3.runner import fund_switches as fs, out_revenue as orv, runner as R
from test_runner import ctx, fake, lv, out, tier1  # noqa: F401  (the fixtures)

P2 = ('income_tax', 'nics', 'vat')   # a test may name taxes (R11 covers the model's code)
SPEC = dict(tau_0=0.04, tau_m=0.7, k_ln=1, ratio=0.5)
G = np.random.default_rng(3).normal(0.02, 0.12, (100, 6))


def on(c, **k):
    return replace(c, fund=fs.setting(**k))


def test_off_is_none_and_the_refusals(ctx):
    assert fs.setting() is None and fs.kw(ctx) == {} and fs.switches(ctx) is None
    with pytest.raises(ValueError, match='fund mode'):
        fs.setting('hybrid')
    with pytest.raises(ValueError, match='needs the waterfall'):
        fs.setting('capped', P2)


def test_the_rows_are_read_at_central_and_at_a_named_point(ctx):
    k = fs.kw(on(ctx, mode='waterfall', replacement=P2, rows={'I-D8d': 'high', 'I-D8s': 3}))
    assert k['waterfall']['a'] == 'A3' and k['waterfall']['o'] == 20 and 'cap' not in k['waterfall'] and k['repl']['extra'] == 'E3'
    assert k['repl']['m']['vat'] == 0.1 and k['repl']['x'] == 0.05 and set(k['repl']['bases']) == set(P2)
    assert fs.kw(on(ctx, mode='waterfall'))['waterfall']['cap'] is True and set(fs.kw(on(ctx, mode='capped'))) == {'design'}
    assert fs.switches(on(ctx, mode='waterfall', replacement=P2)) == dict(waterfall=True, replacement=True, wealth_link=False)


def test_the_switched_ids_come_out_and_the_samples_accept_them(ctx):
    c = on(ctx, mode='waterfall', replacement=P2)
    ev = R.evaluate(c, c.centre, SPEC, G, np.full(G.shape, c.gdp_g))
    assert {k for k in ev['revenue'] if k in ('P8', 'P9', 'P10', 'P11', 'P12', 'P13')} == {'P8', 'P9', 'P10', 'P11', 'P12', 'P13'}
    smp = R.samples({'s': ev}, c.ids, c.once)
    for oid in orv.IDS[-6:]:
        assert smp[oid] and all(np.shape(v) == (6,) for v in smp[oid].values())
    assert {k[2] for k in smp['OP8']} >= {(('group', 'six'), ('share', 'q50')), (('group', 'vat'), ('share', 'q100'))}


def test_waterfall_alone_has_no_replacement_ids_and_off_has_none(ctx):
    for c, ids in ((on(ctx, mode='waterfall'), {'OP9', 'OP10', 'OP13'}), (ctx, set())):
        ev = R.evaluate(c, c.centre, SPEC, G, np.full(G.shape, c.gdp_g))
        assert {o for o, v in R.samples({'s': ev}, c.ids, c.once).items() if o in orv.IDS[-6:] and v} == ids


def test_the_capped_fund_runs_on_the_legacy_arm_and_differs_from_off(ctx):
    a, b = (R.evaluate(c, c.centre, SPEC, G, np.full(G.shape, c.gdp_g)) for c in (ctx, on(ctx, mode='capped', rows={'I-D8f': 'high', 'I-D8h': 'high'})))
    assert not np.array_equal(a['fill'], b['fill'])


def test_the_waterfall_takes_its_schedule_from_a_named_grid_point_and_refuses_without_one(ctx, lv):
    import types
    from model_v3 import run
    g = types.SimpleNamespace(ctx=on(ctx, mode='waterfall'), lv=lv)
    with pytest.raises(SystemExit, match='needs --grid-point'):
        run.waterfall_named(g, types.SimpleNamespace(grid_point=None))
    assert run.waterfall_named(g, types.SimpleNamespace(grid_point='0.04,0.7,1,0.5'))['S_low'] == dict(tau_0=0.04, tau_m=0.7, k_ln=1, ratio=0.5)


def test_the_lever_file_sets_the_retirement_order(ctx, lv):   # 276c
    assert lv['retirement_order'] == 'parallel' and ctx.order is None and fs.order(dict(lv, retirement_order='ascending')) == dict(order='ascending', pace=lv['retirement_pace'])
    c = on(ctx, mode='waterfall', replacement=P2)
    assert 'order' not in fs.kw(c)['repl'] and fs.kw(replace(c, order=dict(order='ascending', pace='share')))['repl']['pace'] == 'share'


def test_the_lever_file_sets_the_fund_cost(ctx, lv):   # 304c
    assert lv['fund_cost'] == 'own' and ctx.gov is None and fs.cost(lv) is None and 'gov' not in fs.kw(on(ctx, mode='waterfall'))['waterfall']
    g = fs.cost(dict(lv, fund_cost='government', gov_cost_share=0.5, gov_cost_years=5))
    assert g == dict(share=0.5, years=5, floor=0.0, cooperates=True) and fs.kw(replace(on(ctx, mode='waterfall'), gov=g))['waterfall']['gov'] == g
    with pytest.raises(ValueError, match='fund_cost'):
        fs.cost(dict(lv, fund_cost='government', gov_cost_share=1.5))


@pytest.mark.parametrize('over', (dict(retirement_pace='share'), dict(pace_carry='on')))
def test_530c_a_pace_setting_under_the_parallel_order_is_refused(lv, over):
    with pytest.raises(ValueError, match='ascending'):
        fs.order(dict(lv, **over))
    assert fs.order(dict(lv, retirement_order='ascending', **over))['order'] == 'ascending'
