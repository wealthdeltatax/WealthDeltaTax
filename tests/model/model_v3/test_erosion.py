"""Brief 496c: the rate-dependent base change (core/effects.py `erosion`, applied in core/revenue.py) and the start year of E2. Off is today's run; on, only receipts move; stepped equals passes."""
import dataclasses

import numpy as np
import pytest

from model_v3.core import effects as ef
from model_v3.runner import runner as R
from test_runner import ctx, fake, lv, out, tier1  # noqa: F401  (the fixtures)
from test_stepping import CELLS, built, same

SPEC = dict(tau_0=0.04, tau_m=0.9, k_ln=1.0, ratio=0.5)
G = np.random.default_rng(3).normal(0.02, 0.12, (60, 6))
GD = np.full(G.shape, 0.015)


def test_off_is_none():
    assert ef.erosion({}) is None and ef.erosion(dict(effect_erosion_pct=0, effect_migration_pct=0, effect_erosion_ramp_years=9)) is None
    assert ef.setting(dict(effect_growth_start=20)) is None


@pytest.mark.parametrize('bad', [dict(effect_erosion_pct=-60), dict(effect_erosion_pct=True), dict(effect_migration_pct=6), dict(effect_erosion_pct=5, effect_erosion_ramp_years=0),
                                 dict(effect_erosion_pct=5, effect_erosion_mean_years=1.5)])
def test_refused(bad):
    with pytest.raises(ValueError, match='effect_'):
        ef.erosion(bad)


def test_the_factor():
    s = dict(ef.erosion(dict(effect_erosion_pct=-12)), d=0.12)
    e = ef.Erosion(s, 2, np.array([False, True]))
    assert np.array_equal(e.factor(1), [1.0, 1.0])                                   # no rate seen yet
    e.record(1, np.array([1.0, -1.0]), np.array([100.0, 100.0]))                     # 1% and a refund: floored
    assert np.allclose(e.factor(2), [1.0 - 0.4 * 0.12 / 0.88, 1.0])                  # year 2 of the 5-year phase-in
    for t in range(2, 11):
        e.record(t, np.array([1.0, 1.0]), np.array([100.0, 0.0]))
    assert np.allclose(e.factor(11), [1.0 - 0.12 / 0.88, 1.0])                       # no wealth: rate 0
    up = ef.Erosion(dict(s, pct=12.0, migration=2.0), 2, np.array([False, True]))
    up.hist[:] = 1.0
    assert np.allclose(up.factor(20), [1.0 + 0.12 / 0.88, 1.0 + 0.14 / 0.88])
    deep = ef.Erosion(dict(s, pct=-50.0), 1, np.array([False]))
    deep.hist[:] = 10.0
    assert deep.factor(20)[0] == 0.0


def test_growth_from_a_start_year():
    on = lambda **k: ef.paths(ef.setting(dict(effect_growth_pts=0.25, **k)), G, GD)[1]
    late = on(effect_growth_start=20)
    assert np.array_equal(on(), on(effect_growth_start=1)) and np.array_equal(late[:19], GD[:19])
    assert np.allclose(np.cumprod((1 + late) / (1 + GD), axis=0)[-1], 1.0025 ** 41)


def run(**levers):
    ctx, spec, g, gdp = built({})
    return R.core_run(dataclasses.replace(ctx, step=None, eros=ef.erosion(levers)), ctx.centre, spec, g, gdp, full=True)


def test_only_receipts_move():
    off, down, up = run(), run(effect_erosion_pct=-12), run(effect_erosion_pct=12)
    total = lambda r: sum(r.run[k] for k in ('tax', 'death_tax', 'heir', 'death_B', 'death_D')).sum()
    assert total(down) < total(off) < total(up)
    for k in ('assessed', 'wbase', 'wtau', 'payers'):
        assert np.array_equal(off.run[k], down.run[k]), k
    for k in ('tax', 'refund'):
        assert np.array_equal(off.run[k][0], down.run[k][0]), k                      # year 1: no rate seen yet
    assert total(run(effect_migration_pct=2)) > total(off) > total(run(effect_migration_pct=-2))


def test_the_legacy_arm_is_refused(ctx):
    c = dataclasses.replace(ctx, arm='legacy', eros=ef.erosion(dict(effect_erosion_pct=-12)))
    with pytest.raises(R.RunnerError, match='household arm'):
        R.core_run(c, c.centre, SPEC, G, GD)


@pytest.mark.parametrize('name', ['rate', 'priority'])
def test_stepped_equals_passes(name):
    ctx, spec, g, gdp = built(CELLS[name])
    ctx = dataclasses.replace(ctx, eros=ef.erosion(dict(effect_erosion_pct=-30, effect_migration_pct=2)))
    off, on = (R.core_run(dataclasses.replace(ctx, step=s), ctx.centre, spec, g, gdp) for s in (None, True))
    on.thr.pop('stepping'), on.thr.pop('passes'), off.thr.pop('passes')
    same(off, on, 'raw')
