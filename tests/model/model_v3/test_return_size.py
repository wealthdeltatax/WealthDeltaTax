"""Brief 401c: the lever return_size_effect. Off changes nothing; on, the year's return is r_floor + (r - r_floor) / (1 + (K / (M GDP))^q) on the opening fund K = S + L; a very large M equals off."""
from dataclasses import replace

import numpy as np
import pytest

from model_v3.core import waterfall as wf
from model_v3.runner import fund_switches as fs, runner as R
from test_effects import GD, P2, SPEC
from test_runner import ctx, lv, out, tier1  # noqa: F401  (the fixtures)

col = lambda v: np.array(v, float)[:, None]
ON = lambda m, fl=0.02, q=1: wf.return_size_setting(dict(return_size_effect='on', return_size_base=m, return_size_floor=fl, return_size_q=q))


def run(cfg=None, r=0.05, S0=2.0, L0=2.0, T=3):
    one = [1.0] * T
    return wf.waterfall_fund(col([3.0] * T), col([1.0] * T), col([r] * T), gdp=col(one), cfg=dict(cap=False, **(cfg or {})), S0=S0, L0=L0)


def test_the_lever_off_is_none_and_bad_values_are_refused():
    assert wf.return_size_setting({}) is None and wf.return_size_setting(dict(return_size_effect='off')) is None
    assert ON(2.0, 0.02, 2) == dict(base=2.0, floor=0.02, q=2.0)
    for bad in (dict(return_size_effect='yes'), dict(return_size_effect='on'), dict(return_size_effect='on', return_size_base=0, return_size_floor=0.0, return_size_q=1),
                dict(return_size_effect='on', return_size_base=1, return_size_floor=0.0, return_size_q=0), dict(return_size_effect='on', return_size_base=True, return_size_floor=0.0, return_size_q=1),
                dict(return_size_effect='on', return_size_base=1, return_size_floor='off', return_size_q=1)):
        with pytest.raises(ValueError, match='return_size'):
            wf.return_size_setting(bad)


def test_the_return_falls_smoothly_with_the_opening_fund():
    base = run()
    assert np.allclose(base['rr'], 0.05)                                           # off: the drawn return, as before
    on = run(dict(return_size=ON(4.0)))                                            # opening K = 4, GDP 1, M 4: x = 1, so r_eff = floor + (r - floor) / 2
    assert np.isclose(on['rr'][0, 0], 0.02 + 0.03 / 2)
    big, small = run(dict(return_size=ON(4.0)), S0=20.0, L0=20.0), run(dict(return_size=ON(4.0)), S0=0.2, L0=0.2)
    assert big['rr'][0, 0] < on['rr'][0, 0] < small['rr'][0, 0]                    # the larger the fund, the lower the return, between floor and r
    assert 0.02 < big['rr'][0, 0] and small['rr'][0, 0] < 0.05
    q2 = run(dict(return_size=ON(4.0, 0.02, 2)))
    assert np.isclose(q2['rr'][0, 0], 0.02 + 0.03 / 2) and np.isclose(run(dict(return_size=ON(4.0, 0.02, 2)), S0=40.0, L0=40.0)['rr'][0, 0], 0.02 + 0.03 / (1 + 400.0))      # q 2: x = 1 at M, and 20 at K = 80 (x^2 = 400)


def test_a_very_large_base_equals_off_within_1e_9():
    off, huge = run(), run(dict(return_size=ON(1e15)))
    for k in ('S', 'L', 'stock', 'rr', 'unpaid', 'Lt', 'cost_paid'):
        assert np.allclose(off[k], huge[k], rtol=0.0, atol=1e-9), k


def test_it_needs_gdp_and_the_waterfall(ctx):                                      # noqa: F811
    with pytest.raises(ValueError, match='gdp'):
        wf.waterfall_fund(col([3.0] * 3), col([1.0] * 3), col([0.0] * 3), cfg=dict(cap=False, return_size=ON(2.0)))
    with pytest.raises(R.RunnerError, match='return_size_effect'):
        R.core_run(replace(ctx, rsize=ON(2.0)), ctx.centre, SPEC, np.zeros((100, 6)), GD)


def test_the_runner_records_the_earned_return_and_a_huge_base_equals_off(ctx):     # noqa: F811
    g = np.full((100, 6), 0.05)
    c = replace(ctx, fund=fs.setting('waterfall', P2, {'I-D8s': 0}))
    off, huge, tight = (R.core_run(replace(c, rsize=x), c.centre, SPEC, g, GD, full=True).r['fund'] for x in (None, ON(1e15), ON(1.0)))
    assert np.allclose(off['stock'], huge['stock'], rtol=1e-9, atol=1e-9) and np.allclose(off['rr'], huge['rr'], rtol=0.0, atol=1e-9)
    lo, hi = np.minimum(off['rr'], 0.02), np.maximum(off['rr'], 0.02)
    assert (tight['rr'] >= lo - 1e-12).all() and (tight['rr'] <= hi + 1e-12).all() and not np.allclose(tight['rr'], off['rr'])      # the earned return lies between the floor and the drawn one; M1c reads it as `rr`
