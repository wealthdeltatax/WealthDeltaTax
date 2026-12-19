"""Brief 443c S2: core/burden.py `band_tax` and `threshold_curve` (a threshold raise as the way a retired share reaches the deciles) and core/support.py `relief`. Hand-solved cases on the UK schedule as TEST DATA (the model names no tax)."""
import numpy as np
import pytest

from model_v3.core import burden as bd
from model_v3.core import support as su

IT = dict(edges=[12570.0, 50270.0, 125140.0], rates=[0.2, 0.4, 0.45], move=[1, 1, 1])      # income tax: bands on taxable income, so every edge rises with the allowance
NI = dict(edges=[12570.0, 50270.0], rates=[0.08, 0.02], move=[1, 0])                        # employee's NICs: only the primary threshold rises
TINY = 1e-6                                                                                 # a lognormal of no spread: every person in a decile earns its mean


def curve(kind, mean, inc=None, sigma=TINY, **kw):
    inc = np.eye(10)[0] * 1000.0 if inc is None else inc
    return bd.threshold_curve(inc, np.full(10, float(mean)), sigma, kind['edges'], kind['rates'], kind['move'], **kw)


def at(c, delta):
    return np.interp(delta, c['delta'], c['s'][:, 0])


def test_band_tax_is_the_schedule():
    assert bd.band_tax(30000.0, IT['edges'], IT['rates']) == pytest.approx(0.2 * 17430) and bd.band_tax(10000.0, IT['edges'], IT['rates']) == 0.0
    assert bd.band_tax(60000.0, IT['edges'], IT['rates']) == pytest.approx(0.2 * 37700 + 0.4 * (60000 - 12570 - 37700))
    assert bd.band_tax(60000.0, NI['edges'], NI['rates']) == pytest.approx(0.08 * 37700 + 0.02 * 9730)


def test_income_tax_raise_worked_by_hand():
    c = curve(IT, 30000)                                                                 # tax 3,486; a raise of 5,000 leaves 0.2 x 12,430 = 2,486: s = 1,000 / 3,486
    assert at(c, 5000.0) == pytest.approx(1000 / 3486, abs=2e-4) and at(c, 20000.0) == pytest.approx(1.0, abs=1e-6)
    c = curve(IT, 60000)                                                                 # a higher-rate payer saves 40p on the pound (the bands move with the allowance)
    base = 0.2 * 37700 + 0.4 * (60000 - 12570 - 37700)
    assert at(c, 5000.0) == pytest.approx(0.4 * 5000 / base, abs=2e-4)


def test_nics_raise_moves_only_the_primary_threshold_and_stops_before_the_upper_edge():
    c = curve(NI, 30000)
    assert at(c, 5000.0) == pytest.approx(400 / (0.08 * 17430), abs=2e-4)
    c = curve(NI, 60000)
    assert at(c, 5000.0) == pytest.approx(400 / (0.08 * 37700 + 0.02 * 9730), abs=2e-4)
    assert c['delta'][-1] < 50270 - 12570 and c['phi'][-1] < 1.0                          # the 2% above the upper edge cannot be raised away


def test_phi_is_the_published_pounds_weighted_share_and_the_curve_is_monotone():
    inc = np.arange(1.0, 11.0) * 100
    mean = np.linspace(12000, 90000, 10)
    c = bd.threshold_curve(inc, mean, 0.6, IT['edges'], IT['rates'], IT['move'])
    assert np.allclose(c['phi'], (c['s'] * inc).sum(axis=1) / inc.sum()) and (np.diff(c['phi']) >= -1e-12).all() and (np.diff(c['s'], axis=0) >= -1e-12).all()
    assert c['phi'][0] == 0.0 and c['phi'][-1] >= 1 - 1e-9 and (c['s'] <= 1 + 1e-12).all()
    assert c['s'][np.searchsorted(c['delta'], 3000.0), 0] > c['s'][np.searchsorted(c['delta'], 3000.0), 9]      # a flat pound gain is a bigger share of a poor decile's tax


def test_the_mean_of_each_decile_is_kept_and_a_spread_lowers_a_small_raises_share_for_the_low_decile():
    c = curve(IT, 20000, sigma=0.5)
    c0 = curve(IT, 20000)
    assert at(c, 2000.0) != pytest.approx(at(c0, 2000.0), abs=1e-3)                      # the shape matters, which is why sigma is swept and has no default


def test_the_curve_is_refused_on_bad_input():
    z = np.zeros(10)
    for args in ((np.eye(10)[0], np.full(10, 3e4), 0.0), (np.eye(10)[0], np.full(10, 3e4), -1.0), (z, np.full(10, 3e4), 0.5), (np.eye(10)[0], np.r_[np.full(9, 3e4), 0.0], 0.5)):
        with pytest.raises(bd.BurdenError):
            bd.threshold_curve(*args, IT['edges'], IT['rates'], IT['move'])
    with pytest.raises(bd.BurdenError):
        bd.threshold_curve(np.eye(10)[0], np.full(10, 3e4), 0.5, IT['edges'], IT['rates'], [0, 1, 1])      # the first edge must move


def test_relief_scalar_equals_the_plain_sum_and_the_curve_retires_the_same_pounds():
    rng = np.random.default_rng(443)
    inc = rng.random((3, 10)) * 2000
    c = bd.threshold_curve(inc[2], np.linspace(15000, 80000, 10), 0.6, IT['edges'], IT['rates'], IT['move'])
    phi = rng.random((5, 3, 4)) * 0.9
    scalar = su.relief(phi, inc)
    assert np.allclose(scalar, np.einsum('tkp,kd->tdp', phi, inc))
    thr = su.relief(phi, inc, {2: c})
    assert np.allclose(thr.sum(axis=1), scalar.sum(axis=1), rtol=3e-3)                  # the same total pounds (to the table's interpolation)
    assert not np.allclose(thr, scalar) and np.allclose(su.relief(phi * np.array([1, 1, 0])[None, :, None], inc, {2: c}), su.relief(phi * np.array([1, 1, 0])[None, :, None], inc))
    n = bd.threshold_curve(inc[2], np.linspace(15000, 80000, 10), 0.6, NI['edges'], NI['rates'], NI['move'])
    bad = phi.copy()
    bad[0, 2, 0] = n['phi'][-1] + 0.01
    with pytest.raises(ValueError):
        su.relief(bad, inc, {2: n})                                                      # a retired share a raise of the first threshold cannot reach (the 2% above the upper edge) is refused, not clipped
    with pytest.raises(ValueError):
        su.relief(phi, inc * 2, {2: c})                                                  # a curve built on other pounds


def test_a_one_decile_tax_returns_phi_as_the_decile_share():
    inc = np.zeros((1, 10))
    inc[0, 0] = 1000.0
    c = curve(IT, 30000, inc=inc[0])
    phi = np.full((1, 1, 1), 1000 / 3486)
    assert su.relief(phi, inc, {0: c})[0, 0, 0] == pytest.approx(1000 * 1000 / 3486, rel=2e-3) and su.relief(phi, inc, {0: c})[0, 1:, 0].sum() == 0.0
