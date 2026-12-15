"""Brief 413c: return_size_effect share. Off changes nothing (test_return_size); on, the mean return falls with the fund's share of an external asset base, the spread stays, and a huge base equals off."""
from dataclasses import replace

import numpy as np
import pytest

from model_v3.core import asset_base as ab, waterfall as wf
from model_v3.runner import fund_switches as fs, runner as R
from test_effects import GD, P2, SPEC
from test_runner import ctx, lv, out, tier1  # noqa: F401  (the fixtures)

col = lambda v: np.array(v, float)[:, None]
ON = lambda base, g=0.02, z=1.0: wf.return_size_setting(dict(return_size_effect='share', fund_base_gdp=base, fund_base_growth=g, fund_base_elasticity=z))


def run(cfg=None, r=(0.05, 0.05, 0.05), S0=2.0, L0=2.0):
    T = len(r)
    return wf.waterfall_fund(col([3.0] * T), col([1.0] * T), col(r), gdp=col([1.0] * T), cfg=dict(cap=False, **(cfg or {})), S0=S0, L0=L0)


def test_bad_values_are_refused():
    assert ON(40, 0.025, 0.2) == dict(base=40.0, growth=0.025, z=0.2)
    for bad in ((0, 0.02, 1.0), (True, 0.02, 1.0), (10, 'off', 1.0), (10, -1.0, 1.0), (10, 0.02, 0)):
        with pytest.raises(ValueError, match='return_size'):
            ON(*bad)


def test_the_fall_is_the_yield_times_one_minus_the_remaining_supply():
    on = run(dict(return_size={**ON(8.0), 'r0': 0.05}), r=(0.05, -0.10, 0.05))    # K 4, base 8: s 0.5, y0 0.03, z 1: the fall is 0.015
    assert np.isclose(on['fund_share'][0, 0], 0.5) and np.isclose(on['rr'][0, 0], 0.05 - 0.015)
    assert np.isclose(on['rr'][1, 0], -0.10 - 0.03 * on['fund_share'][1, 0])      # the draw's distance from its mean is kept
    assert np.isclose(on['fund_share'][1, 0], on['stock'][0, 0] / (8.0 * 1.02))    # the base grows at g
    full = ab.step({**ON(1.0), 'r0': 0.05}, np.array([0.05]), np.array([3.0]), np.array([1.0]), 0)
    assert np.isclose(full[1][0], 3.0) and np.isclose(full[0][0], 0.02)            # above the whole base: the return is g, the share is recorded
    assert np.isclose(run(dict(return_size={**ON(8.0, 0.06), 'r0': 0.05}))['rr'][0, 0], 0.05)   # g above r0: no yield to lose


def test_a_very_large_base_equals_off_within_1e_9():
    off, huge = run(), run(dict(return_size={**ON(1e15), 'r0': 0.05}))
    for k in ('S', 'L', 'stock', 'rr', 'unpaid', 'Lt', 'cost_paid'):
        assert np.allclose(off[k], huge[k], rtol=0.0, atol=1e-9), k
    assert 'fund_share' not in off


def test_the_runner_hands_the_mean_return_to_the_fund(ctx):                       # noqa: F811
    g = np.full((100, 6), 0.05)
    c = replace(ctx, fund=fs.setting('waterfall', P2, {'I-D8s': 0}))
    off, huge, tight = (R.core_run(replace(c, rsize=x), c.centre, SPEC, g, GD, full=True).r['fund'] for x in (None, ON(1e15), ON(0.5)))
    assert np.allclose(off['stock'], huge['stock'], rtol=1e-9, atol=1e-9)
    assert (tight['rr'] <= off['rr'] + 1e-12).all() and not np.allclose(tight['rr'], off['rr'])
