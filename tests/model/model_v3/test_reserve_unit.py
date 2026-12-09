"""Brief 320c: the lever reserve_unit_gdp. Off changes nothing; on, A is a fixed share of GDP in every year and the targets follow it."""
from dataclasses import replace

import numpy as np
import pytest

from model_v3.core import waterfall as wf
from model_v3.runner import fund_switches as fs, runner as R
from test_effects import GD, P2, SPEC
from test_runner import ctx, lv, out, tier1  # noqa: F401  (the fixtures)

col = lambda v: np.array(v, float)[:, None]


def run(cfg, gdp=None, **kw):
    return wf.waterfall_fund(col([3.0, 3.0, 3.0]), col([1.0, 1.0, 1.0]), col([0.0, 0.0, 0.0]), gdp=gdp, cfg=dict(cap=False, **cfg), **kw)


def test_the_lever_off_is_none_and_bad_values_are_refused():
    assert wf.unit_setting({}) is None and wf.unit_setting(dict(reserve_unit_gdp='off')) is None
    assert wf.unit_setting(dict(reserve_unit_gdp=2)) == 2.0
    for bad in (0, -1, True, '2', None):
        with pytest.raises(ValueError, match='reserve_unit_gdp'):
            wf.unit_setting(dict(reserve_unit_gdp=bad))


def test_off_is_the_receipts_a_and_on_is_a_share_of_gdp():
    gdp = col([100.0, 200.0, 400.0])
    base, on = run({}, gdp), run(dict(reserve_gdp=1.5), gdp)
    assert np.allclose(on['A'][:, 0], [1.5, 3.0, 6.0])
    assert np.allclose(on['S_target'][:, 0], 3.0 * on['A'][:, 0]) and np.allclose(on['L_target'][:, 0], 3.0 * on['A'][:, 0])
    assert not np.allclose(base['A'], on['A'])
    assert np.allclose(run({}, gdp)['L'], base['L'])                                # off twice: the same run


def test_it_needs_gdp_and_refuses_a_given_a():
    with pytest.raises(ValueError, match='reserve_unit_gdp'):
        run(dict(reserve_gdp=1.0))
    with pytest.raises(ValueError, match='reserve_unit_gdp'):
        run(dict(reserve_gdp=1.0), col([100.0] * 3), A=col([1.0] * 3))


def test_the_runner_ties_the_targets_to_gdp_and_needs_the_waterfall(ctx):                      # noqa: F811
    g = np.full((100, 6), 0.05)
    c = replace(ctx, fund=fs.setting('waterfall', P2, {'I-D8s': 0}))
    base, tied = (R.core_run(replace(c, runit=x), c.centre, SPEC, g, GD, full=True).r for x in (None, 1.0))
    f = tied['fund']
    assert np.allclose(f['A'], 0.01 * tied['gdp']) and not np.allclose(base['fund']['A'], f['A'])
    assert np.isfinite(tied['M1']).all() and (f['unmet'] >= 0).all()
    with pytest.raises(R.RunnerError, match='reserve_unit_gdp'):
        R.core_run(replace(ctx, runit=1.0), ctx.centre, SPEC, np.zeros((100, 6)), GD)
