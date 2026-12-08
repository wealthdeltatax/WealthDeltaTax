"""Brief 333c: the negative sides of T1 (shock dampening), S1 (spending response) and S1d (debt service). Each is accepted to its bound, moves its output against the positive size, and keeps the fund's books."""
from dataclasses import replace

import numpy as np
import pytest

from model_v3.core import effects as ef, replacement as rp, waterfall as wf
from model_v3.runner import fund_switches as fs, runner as R
from test_effects import G, GD, ON, P2, SPEC
from test_runner import ctx, lv, out, tier1  # noqa: F401  (the fixtures)

BOUNDS = {'effect_shock_absorb': 1, 'effect_spend_share': 0.5, 'effect_debt_pct': 1}


def test_the_negative_bounds_are_accepted_and_beyond_them_refused():
    for k, b in BOUNDS.items():
        assert ef.setting({k: -b})[k] == -b
        for bad in (-b - 0.01, b + 0.01):
            with pytest.raises(ValueError, match='out of range'):
                ef.setting({k: bad})
    assert rp.check(dict(spend=-0.5), ['a'])['spend'] == -0.5
    with pytest.raises(ValueError, match='spend'):
        rp.check(dict(spend=-0.51), ['a'])


def test_T1_below_zero_amplifies_the_loss_only_and_never_clips():
    _, _, h = ef.apply(ON(effect_shock_absorb=-0.5), G, GD)
    assert np.array_equal(h[G > 0], G[G > 0]) and np.allclose(h[G < 0], 1.5 * G[G < 0])
    assert np.allclose(ef.dampen(ON(effect_shock_absorb=-0.5), np.array([-0.3, 0.1])), [-0.45, 0.1])
    for call in (lambda e: ef.household(e, np.full((2, 1), -0.5)), lambda e: ef.dampen(e, -0.5)):
        with pytest.raises(ValueError, match='-100%'):
            call(ON(effect_shock_absorb=-1))


def test_S1_and_the_debt_line_move_against_their_positive_sizes():
    gdp = np.full((5, 1), 100.0)
    demand = []
    for s in (-0.2, 0.0, 0.2):
        r = rp.Replacement({'a': 10.0, 'b': 5.0}, gdp, dict(spend=s))
        r.phi[:] = 0.5
        demand.append(r.demand(0)[0][0])
    assert np.allclose(demand, [9.0, 7.5, 6.0])
    x = ef.levy(ON(effect_debt_pct=-0.4, effect_ramp_years=20), 2.82, 100)['net']
    assert np.isclose(x[9, 0], 2.82 - 0.2) and np.isclose(x[99, 0], 2.42)


def test_receipts_below_zero_are_a_cost_not_an_unpaid_refund():
    one = lambda v: np.array(v, float)[:, None]
    for L0, left, short in ((5.0, 3.0, 0.0), (1.0, 0.0, 1.0)):
        f = wf.waterfall_fund(one([-2.0]), one([0.0]), one([0.0]), cfg=dict(cap=False), A=one([0.0]), L0=L0)
        assert f['L'][0, 0] == pytest.approx(left) and f['cost_unpaid'][0, 0] == pytest.approx(short) and f['unpaid'][0, 0] == 0
        assert f['cost_due'][0, 0] == pytest.approx(2.0) and f['cost_paid'][0, 0] + f['cost_unpaid'][0, 0] == pytest.approx(2.0)


def test_T1_in_the_runner_raises_the_refunds_due_in_a_loss_year(ctx):
    g = np.full((100, 6), 0.10)
    g[10] = -0.04
    c = replace(ctx, arm='legacy', fund=fs.setting('waterfall'))
    lo, base, hi = (R.core_run(replace(c, eff=e), c.centre, SPEC, g, GD, full=True).r['fund'] for e in (ON(effect_shock_absorb=-0.5), None, ON(effect_shock_absorb=0.5)))
    assert lo['due'][10].sum() > base['due'][10].sum() > hi['due'][10].sum()
    assert lo['unpaid'][10].sum() >= base['unpaid'][10].sum() >= hi['unpaid'][10].sum()


def test_the_debt_line_in_the_runner_gives_a_smaller_fund(ctx):
    c = replace(ctx, fund=fs.setting('waterfall'))
    lo, base, hi = (R.core_run(replace(c, eff=e), c.centre, SPEC, G, GD).r for e in (ON(effect_debt_pct=-0.5), None, ON(effect_debt_pct=0.5)))
    assert np.allclose(lo['M1b'][-1] - base['M1b'][-1], -0.5) and lo['fund']['stock'][4].sum() < base['fund']['stock'][4].sum() < hi['fund']['stock'][4].sum()


def test_all_three_below_zero_keep_the_funds_books(ctx):
    c = replace(ctx, fund=fs.setting('waterfall', P2))
    e = ON(effect_shock_absorb=-0.5, effect_spend_share=-0.2, effect_debt_pct=-0.5)
    r = R.core_run(replace(c, eff=e), c.centre, SPEC, G, GD).r
    f = r['fund']
    assert np.isfinite(r['M1']).all() and (f['S_short'] >= -1e-9).all() and (f['L'] >= -1e-9).all() and (f['cap_violations'] == 0).all()
    assert np.allclose(f['due'], f['paidS'] + f['paidL'] + f['unpaid'])
