"""Brief 349c: the lever l_bound. Off changes nothing; a3 takes the l A part of L* from the mean refund; a number caps it at that multiple of GDP; n (D + Delta) is not bounded."""
from dataclasses import replace

import numpy as np
import pytest

from model_v3.core import waterfall as wf
from model_v3.runner import fund_switches as fs, runner as R
from test_effects import GD, P2, SPEC
from test_runner import ctx, lv, out, tier1  # noqa: F401  (the fixtures)

col = lambda v: np.array(v, float)[:, None]


def run(cfg, gdp=None):
    return wf.waterfall_fund(col([3.0, 3.0, 3.0]), col([1.0, 1.0, 1.0]), col([0.0, 0.0, 0.0]), gdp=gdp, cfg=dict(cap=False, **cfg))


def test_the_lever_off_is_none_and_bad_values_are_refused():
    assert wf.bound_setting({}) is None and wf.bound_setting(dict(l_bound='off')) is None
    assert wf.bound_setting(dict(l_bound='a3')) == 'a3' and wf.bound_setting(dict(l_bound=2)) == 2.0
    for bad in (0, -1, True, 'A3', None):
        with pytest.raises(ValueError, match='l_bound'):
            wf.bound_setting(dict(l_bound=bad))


def test_a3_takes_the_l_part_from_the_refunds_and_a_multiple_caps_it_at_gdp():
    base, a3 = run({}), run(dict(l_bound='a3'))
    assert np.allclose(base['L_target'][:, 0], 6.0)                                # l A with A2 = 2 (net receipts 3 - 1)
    assert np.allclose(a3['L_target'][:, 0], 3.0)                                  # l A3 = 3 x the mean refund 1
    assert np.allclose(a3['A'], base['A'])                                         # S* and the rest keep their A
    cap = run(dict(l_bound=2.0), col([1.0, 2.0, 4.0]))
    assert np.allclose(cap['L_target'][:, 0], [2.0, 4.0, 6.0])                     # min(6, 2 x GDP)
    assert np.allclose(cap['S_target'], base['S_target'])
    assert np.allclose(run({})['L'], base['L'])


def test_a_multiple_of_gdp_needs_gdp():
    with pytest.raises(ValueError, match='gdp'):
        run(dict(l_bound=2.0))


def test_the_runner_bounds_l_and_needs_the_waterfall(ctx):                          # noqa: F811
    g = np.full((100, 6), 0.05)
    c = replace(ctx, fund=fs.setting('waterfall', P2, {'I-D8s': 0}))
    base, tied = (R.core_run(replace(c, lbound=x), c.centre, SPEC, g, GD, full=True).r['fund'] for x in (None, 1e-6))
    assert (tied['L_target'] <= base['L_target'] + 1e-9).all() and np.isfinite(tied['L_target']).all()      # the bound only lowers; n (D + Delta) may be all that is left, so no strict drop is asserted
    with pytest.raises(R.RunnerError, match='l_bound'):
        R.core_run(replace(ctx, lbound=1.0), ctx.centre, SPEC, np.zeros((100, 6)), GD)
