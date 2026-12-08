"""Brief 311c: the effect levers (core/effects.py). Zero is today's run; each lever moves only its channel; the sizes are refused outside their range; the fund lines and the runner take them."""
import json
import subprocess
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

from model_v3.core import effects as ef, replacement as rp
from model_v3.runner import fund_switches as fs, runner as R
from test_runner import ctx, fake, lv, out, tier1  # noqa: F401  (the fixtures)

ROOT = Path(__file__).parents[3]
P2 = ('income_tax', 'nics', 'vat')
SPEC = dict(tau_0=0.04, tau_m=0.7, k_ln=1, ratio=0.5)
G = np.random.default_rng(3).normal(0.02, 0.12, (100, 6))
GD = np.full(G.shape, 0.015)
ON = lambda **k: ef.setting(k)


def test_E1_zero_is_none_and_the_levers_file_defaults_to_zero(ctx):
    levers = json.loads((ROOT / 'model/model_v3/levers.json').read_text(encoding='utf-8'))
    assert ef.setting({}) is None and ef.setting(levers) is None and ctx.eff is None and ef.label(None) is None
    assert all(levers[k] == ef.DEFAULT.get(k, 0) for k in ef.SIZES) and ef.apply(None, G, GD)[0] is G and ef.levy(None, 2.82, 100) == 2.82 and ef.dampen(None, -0.3) == -0.3 and ef.fund_kw(None, {}) == {}


def test_E2_a_lever_alone_moves_only_its_channels():
    for k, v in (('effect_level_pct', 5), ('effect_growth_pts', 0.5), ('effect_productivity_pct', 5), ('effect_efficiency_pct', 5)):
        g, gd, gh = ef.apply(ON(**{k: v}), G, GD)
        assert np.array_equal(gh, g) and not np.array_equal(gd, GD) and not np.array_equal(g, G)
    for k, v in (('effect_base_pts', 1), ('effect_inflow_pct', 1), ('effect_shock_absorb', 0.5)):
        g, gd, gh = ef.apply(ON(**{k: v}), G, GD)
        assert np.array_equal(g, G) and np.array_equal(gd, GD) and not np.array_equal(gh, G)
    for k, v in (('effect_spend_share', 0.2), ('effect_debt_pct', 0.5)):
        g, gd, gh = ef.apply(ON(**{k: v}), G, GD)
        assert np.array_equal(g, G) and np.array_equal(gd, GD) and np.array_equal(gh, G)


def test_E3_the_level_levers_compound_gdp_and_pass_a_share_to_asset_values():
    g, gd, _ = ef.apply(ON(effect_level_pct=5), G, GD)
    assert np.allclose(np.cumprod(1 + gd, axis=0)[0] / 1.015, 1.05) and np.array_equal(gd[1:], GD[1:]) and np.array_equal(g[1:], G[1:]) and np.allclose((1 + g[0]) / (1 + G[0]), 1.025)
    g, gd, _ = ef.apply(ON(effect_growth_pts=0.5), G, GD)
    assert np.allclose(np.cumprod((1 + gd) / 1.015, axis=0)[:, 0], 1.005 ** np.arange(1, 101)) and np.allclose(np.cumprod((1 + g) / (1 + G), axis=0)[-1], (1 + 0.5 * (1.005 ** 100 - 1)))
    g, gd, _ = ef.apply(ON(effect_productivity_pct=10, effect_ramp_years=10, effect_capital_share=0.4, effect_asset_pass=0.5), G, GD)
    ix = np.cumprod((1 + gd) / 1.015, axis=0)[:, 0]
    assert np.allclose(ix[[0, 4, 9, 50]], [1.01, 1.05, 1.10, 1.10]) and np.allclose(np.cumprod((1 + g) / (1 + G), axis=0)[-1], 1 + 0.2 * 0.1)
    g0, gd0, _ = ef.apply(ON(effect_efficiency_pct=4, effect_asset_pass=0), G, GD)
    assert np.array_equal(g0, G) and np.allclose(np.cumprod((1 + gd0) / 1.015, axis=0)[-1, 0], 1.04)


def test_E4_the_households_own_return_and_the_absorbed_shock():
    _, _, h = ef.apply(ON(effect_base_pts=1), G, GD)
    assert np.allclose(h, (1 + G) * 1.01 - 1)
    _, _, h = ef.apply(ON(effect_inflow_pct=-1, effect_inflow_years=10), G, GD)
    assert np.allclose(h[:10], (1 + G[:10]) * 0.99 - 1) and np.array_equal(h[10:], G[10:])
    _, _, h = ef.apply(ON(effect_shock_absorb=0.5), G, GD)
    assert np.array_equal(h[G > 0], G[G > 0]) and np.allclose(h[G < 0], 0.5 * G[G < 0]) and ef.dampen(ON(effect_shock_absorb=0.5), np.array([-0.3, 0.1])).tolist() == [-0.15, 0.1]


def test_E5_the_fund_lines():
    e = ON(effect_debt_pct=0.4, effect_ramp_years=20)
    x = ef.levy(e, 2.82, 100)['net']
    assert x.shape == (100, 1) and np.isclose(x[9, 0], 2.82 + 0.2) and np.isclose(x[19, 0], 3.22) and np.isclose(x[99, 0], 3.22)
    ln = ef.levy(e, dict(net=np.full((100, 6), 1.0), gross=np.full((100, 6), 2.0), credit=np.ones((100, 6))), 100)
    assert np.allclose(ln['gross'][19], 2.4) and np.allclose(ln['credit'], 1.0) and np.allclose(ln['net'][99], 1.4)
    s = ON(effect_spend_share=0.2)
    assert ef.fund_kw(s, {'repl': {'x': 0.05}}) == {'repl': {'x': 0.05, 'spend': 0.2}} and ef.fund_kw(ON(effect_base_pts=1), {'a': 1}) == {'a': 1}
    with pytest.raises(ValueError, match='replacement rule'):
        ef.fund_kw(s, {})
    r = rp.Replacement({'a': 1.0, 'b': 3.0}, np.full((5, 2), 100.0), dict(spend=0.25))
    assert np.allclose(r.pct, [0.75, 2.25]) and rp.Replacement({'a': 1.0}, np.ones((2, 1))).pct.tolist() == [1.0]
    with pytest.raises(ValueError, match='spend'):
        rp.check(dict(spend=1.0), ['a'])


def test_E6_sizes_and_constants_are_refused_outside_their_range():
    for bad in ({'effect_level_pct': 11}, {'effect_growth_pts': -1.5}, {'effect_shock_absorb': 1.2}, {'effect_spend_share': 0.6}, {'effect_debt_pct': -0.1}, {'effect_base_pts': '1'}, {'effect_inflow_pct': True}):
        with pytest.raises(ValueError, match='out of range'):
            ef.setting(bad)
    for bad in ({'effect_asset_pass': 1.5}, {'effect_capital_share': -0.1}, {'effect_ramp_years': 0}, {'effect_ramp_years': 2.5}, {'effect_inflow_years': 'ten'}):
        with pytest.raises(ValueError, match='constants'):
            ef.setting({'effect_level_pct': 1, **bad})
    assert ef.setting({'effect_asset_pass': 9}) is None      # constants are read only when a size is on
    assert ef.label(ON(effect_level_pct=1))['status'].startswith('assumed, not estimated')


def test_E7_the_runner_takes_the_levers_gdp_and_the_replacement_cost(ctx):
    base = R.core_run(ctx, ctx.centre, SPEC, G, GD)
    up = R.core_run(replace(ctx, eff=ON(effect_level_pct=5)), ctx.centre, SPEC, G, GD)
    assert np.allclose(up.r['gdp'][0] / base.r['gdp'][0], 1.05) and np.allclose(up.gdp_g[1:], GD[1:]) and np.array_equal(base.g, G) and not np.array_equal(up.g, G)
    c = replace(ctx, fund=fs.setting('waterfall', P2))
    a, b = R.core_run(c, c.centre, SPEC, G, GD), R.core_run(replace(c, eff=ON(effect_spend_share=0.5)), c.centre, SPEC, G, GD)
    assert np.isfinite(b.r['M1d']).all() and (b.r['M1d'] >= 0).all() and a.r['M1d'].max() > 0
    d = R.core_run(replace(c, eff=ON(effect_debt_pct=0.5)), c.centre, SPEC, G, GD)
    assert np.allclose(d.r['M1b'][-1] - a.r['M1b'][-1], 0.5) and np.allclose(d.r['M1b'][9] - a.r['M1b'][9], 0.25)


def test_E8_every_size_at_zero_gives_todays_output_byte_for_byte(tmp_path):
    call = "import sys; sys.path.insert(0, 'model'); from model_v3 import run; run.main(sys.argv[1:])"
    args = ['--size', 'rough', '--paths', '2', '--fund', 'waterfall', '--replacement', 'income_tax,nics,vat', '--grid-point', '0.04,0.7,1,0.5']
    zero = [x for k in (*ef.SIZES, 'effect_asset_pass', 'effect_ramp_years') for x in ('--lever', f'{k}={ef.DEFAULT.get(k, 0) if k in ef.SIZES else 0.9 if k.endswith("pass") else 7}')]
    a, b = (subprocess.run([sys.executable, '-I', '-c', call, *args, '--out', str(tmp_path / d), *extra], cwd=ROOT, capture_output=True, text=True) for d, extra in (('a', []), ('b', zero)))
    assert a.returncode == 0 and b.returncode == 0, (a.stderr[-300:], b.stderr[-300:])
    x, y = (json.loads((tmp_path / d / 'outputs.json').read_text(encoding='utf-8')) for d in 'ab')
    assert y['run'].pop('overrides') and x == y


def test_E9_the_book_check_is_relative_to_the_lines_largest_balance_not_its_net_total():   # 311c: E2 1.0, 300 years, situation b, seed 20261125, line 711: net 0.41, pension 6,154, gap 2e-7
    from types import SimpleNamespace as NS; from model_v3.runner.arm import HouseholdHook as HH

    def call(fam, pension, net=0.406, c=None):
        self = NS(q=dict(property=1e-6, net_financial=net, physical=1e-9, pension=pension, debt=0.0), PL=172.0, PK=172.0, c=c, _n=lambda q: q['property'] + q['net_financial'] + q['physical'] + q['debt'])
        HH._check(self, NS(family_true=lambda: net + fam, pen=pension - 172.0))
    call(2.05e-7, 6153.7)                                           # round-off at the pension's scale: passes
    with pytest.raises(ValueError, match='I1'):
        call(2.05e-7, 0.5)                                          # the same gap on a small line: still fails (the absolute floor is not loosened)
    with pytest.raises(ValueError, match='I1'):
        call(1e-3, 6153.7)                                          # a real gap on the large line: still fails


GDPS = 100.0 * 1.0157 ** np.arange(60.0)[:, None] * np.ones((1, 3))                  # constant growth of 1.57% a year (321c)


def test_E10_elasticity_one_is_today_the_base_is_not_touched():                  # 321c: the default 1 is None, the factor is None, the arrays are today's
    assert ef.setting({'effect_spend_elast': 1}) is None and rp.factor(GDPS, 1.0, 20) is None
    r0, r1 = rp.Replacement({'a': 10.0, 'b': 5.0}, GDPS), rp.Replacement({'a': 10.0, 'b': 5.0}, GDPS, dict(elast=1.0, elast_ramp=7))
    assert r0.F is None and r1.F is None and np.array_equal(r0._base(30), r1._base(30)) and np.array_equal(r0._base(30), np.array([[10.0], [5.0]]) / 100 * GDPS[30][None, :])


def test_E11_elasticity_half_grows_the_base_at_half_gdps_rate_after_the_ramp_and_phases_in_before():   # 321c
    r = rp.Replacement({'a': 10.0, 'b': 5.0}, GDPS, dict(elast=0.5, elast_ramp=20))
    b = np.array([r._base(t)[0, 0] for t in range(60)])
    assert b[0] == pytest.approx(0.1 * GDPS[0, 0]) and b[1] / b[0] == pytest.approx(1.0157 ** (1 - 0.5 / 20)) and b[40] / b[39] == pytest.approx(1.0157 ** 0.5) and b[21] / b[20] == pytest.approx(1.0157 ** 0.5)
    assert r._base(40)[1, 0] / r._base(40)[0, 0] == pytest.approx(0.5)             # every tax takes the same factor: the shares and the order are unchanged
    r.PHI[:] = 0.5
    assert np.allclose(r.m1d(), 0.5 * 15.0 * r.F) and np.allclose(r.m1e()['a'], 0.5 * 10.0 * r.F) and r.F[59, 0] == pytest.approx((1.0157 ** 59) ** 0 * np.prod(1.0157 ** (-0.5 * np.minimum(np.arange(1, 60) / 20, 1))))


def test_E12_elasticity_is_refused_outside_its_range_needs_the_rule_and_reaches_it():   # 321c
    with pytest.raises(ValueError, match='out of range'):
        ON(effect_spend_elast=0.4)
    with pytest.raises(ValueError, match='replacement rule'):
        ef.fund_kw(ON(effect_spend_elast=0.8), {})
    with pytest.raises(ValueError, match='elast'):
        rp.check(dict(elast=0.0), ['a'])
    kw = ef.fund_kw(ON(effect_spend_elast=0.8, effect_ramp_years=10), {'repl': {'x': 0.05}})
    assert kw['repl'] == {'x': 0.05, 'spend': 0, 'elast': 0.8, 'elast_ramp': 10} and ef.fund_kw(ON(effect_level_pct=1), {}) == {}
