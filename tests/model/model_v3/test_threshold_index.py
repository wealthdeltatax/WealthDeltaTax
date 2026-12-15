"""Tests of the threshold index (brief 424c, model-specs/lever-register.md): the default and an explicit gdp_pc are today's run bit for bit, the asset factor by hand (phases and paths in the right order), the walk batched or by phase gives the same
numbers, a GDP gain that does not reach assets leaves the asset-indexed payers where they were and moves the GDP-indexed ones, and a bad index is refused."""
import numpy as np
import pytest

from model_v3.core import revenue as rv
from model_v3.core import threshold as th
from test_revenue import ROOT, env, full, paths  # noqa: F401  (the fixture)

ASSET = {'path': 'fixed', 'index': 'asset'}


def test_the_default_and_a_gdp_pc_index_are_today_and_the_asset_one_is_a_carrier():
    assert th.setting({}) is None and th.setting({'threshold_path': {'path': 'fixed', 'index': 'gdp_pc'}}) is None
    assert th.setting({'threshold_path': ASSET}) == ASSET and th.setting({'threshold_path': {'path': 'fixed', 'index': 'none'}})['index'] == 'none'
    assert th.index(None) == 'gdp_pc' and th.index(ASSET) == 'asset'
    with pytest.raises(ValueError):
        th.setting({'threshold_path': {'path': 'fixed', 'index': 'gdp'}})
    assert th.control({'path': 'controlled', 'index': 'asset'})['index'] == 'asset'


def test_the_asset_factor_by_hand():
    V, P, L = 2, 3, 4
    rng = np.random.default_rng(424)
    w = rng.uniform(0.5, 2.0, L)
    W1 = rng.uniform(1.0, 5.0, V * P * L)
    il, a1 = np.full(V * P * L, 1.7), {}
    assert rv._threshold(il, W1, w, V, P, L, {}, False) is il                               # not asset: the GDP index itself
    assert np.array_equal(rv._threshold(il, W1, w, V, P, L, a1, True), np.ones(V * P * L))   # year 1 is the base
    grow = np.repeat(rng.uniform(1.0, 1.3, V * P), L)
    f = rv._threshold(il, W1 * grow, w, V, P, L, a1, True)
    for v in range(V):
        for p in range(P):
            s = slice((v * P + p) * L, (v * P + p + 1) * L)
            want = (w * W1[s] * grow[s]).sum() / (w * W1[s]).sum()
            assert np.allclose(f[s], want, rtol=1e-13) and np.allclose(f[s], grow[s][0]), (v, p)


def test_the_batched_walk_equals_the_phases_and_a_gdp_gain_does_not_lift_an_asset_threshold(env):  # noqa: F811
    g, gg = paths(env, 6)
    loop, _ = full(env, g, gg, threshold_path=ASSET, batch=False)
    bat, _ = full(env, g, gg, threshold_path=ASSET, batch=True)
    assert all(np.array_equal(loop[k], bat[k]) for k in loop if k != 'ledger')
    base, _ = full(env, g, gg)
    same, _ = full(env, g, gg, threshold_path={'path': 'fixed', 'index': 'gdp_pc'})
    assert all(np.array_equal(base[k], same[k]) for k in base if k != 'ledger')
    hi = gg + 0.01
    a_lo, a_hi = rv.run_lines(env['b'], env['rate'], g, gg, env['c'], threshold_path=ASSET), rv.run_lines(env['b'], env['rate'], g, hi, env['c'], threshold_path=ASSET)
    g_lo, g_hi = rv.run_lines(env['b'], env['rate'], g, gg, env['c']), rv.run_lines(env['b'], env['rate'], g, hi, env['c'])
    assert np.array_equal(a_lo['payers'], a_hi['payers'])
    assert not np.array_equal(g_lo['payers'], g_hi['payers'])
    assert not np.array_equal(a_lo['payers'], g_lo['payers'])
