"""Brief 505c: the lever `assessment_rule` (core/schedule.py areas, core/kernel.py). The area functions match quadrature; a rise and fall to the same value nets to zero; a flat rate gives the same numbers under both rules above the
threshold (and with no threshold), and differs across it; a rate_fn without an area is taxed end-point as before."""
import numpy as np
import pytest

from model_v3.core import kernel as K
from model_v3.core import revenue as rv
from model_v3.core import schedule as sc

W_MIN = 2.0
KNOTS = ((1, 0.1), (2, 0.3), (10, 0.7), (100, 0.9))
CASES = {'logistic': (sc.tau, (0.4, 0.1, 0.9, W_MIN, 'logistic')), 'logistic_ln': (sc.tau, (1.0, 0.1, 0.9, W_MIN, 'logistic_ln'))}


def area_rate(form):
    k, t0, tm, w, f = CASES[form][1]
    return sc.with_area(sc.rate_function(k, t0, tm, w, f), sc.area_function(k, t0, tm, w, f), tm)


def knots_rate():
    return sc.with_area(sc.knots_function(KNOTS, W_MIN), sc.knots_area(KNOTS, W_MIN), KNOTS[-1][1])


def quad(rate, a, b, n=4000):
    """The integral of rate from a to b (both at or above W_MIN), Gauss on log-spaced steps with the knots as edges."""
    e = np.unique(np.concatenate((np.geomspace(a, b, n), [m * W_MIN for m, _ in KNOTS if a < m * W_MIN < b])))
    x, w = np.polynomial.legendre.leggauss(5)
    h = 0.5 * np.diff(e)[:, None]
    return float((rate(e[:-1, None] + h * (x + 1.0)) * w * h).sum())


@pytest.mark.parametrize('rate', [area_rate('logistic'), area_rate('logistic_ln'), knots_rate()], ids=['logistic', 'logistic_ln', 'knots'])
def test_area_matches_quadrature(rate):
    for b in (2.001, 3.0, 8.0, 100.0, 5000.0):
        assert float(rate.area(b)) == pytest.approx(quad(rate, W_MIN, b), rel=1e-9)
    assert np.all(rate.area(np.array([0.0, 1.0, W_MIN])) == 0.0)


def walk(rate, values):
    """One line on Route A, declared values year by year, nothing paid between: the signed L of each assessment."""
    book = K.Book(1, {'A': 1.0})                  # the values come in by argument
    out = []
    for a, b in zip(values, values[1:]):
        out.append(float(K.assess(book, rate, 1.0, {'A': np.array([b])}, {'A': np.array([a])}).L[0]))
    return out


def test_rise_and_fall_net_to_zero():
    L = walk(area_rate('logistic_ln'), [10.0, 100.0, 10.0])
    assert L[0] > 0 > L[1] and sum(L) == pytest.approx(0.0, abs=1e-12)


def test_flat_rate_same_above_threshold_and_without_one():
    flat = lambda W: np.where(np.asarray(W, float) >= W_MIN, 0.3, 0.0)
    both = sc.with_area(flat, lambda W: 0.3 * np.maximum(np.asarray(W, float) - W_MIN, 0.0), 0.3)
    path = [5.0, 8.0, 100.0, 10.0]
    assert walk(both, path) == pytest.approx(walk(flat, path), rel=1e-12)
    assert walk(both, [1.0, 10.0])[0] == pytest.approx(0.3 * 8.0) and walk(flat, [1.0, 10.0])[0] == pytest.approx(0.3 * 9.0)     # across the threshold the rules differ
    none = lambda W: np.full(np.shape(W), 0.3)
    all_ = sc.with_area(none, lambda W: 0.3 * np.asarray(W, float), 0.3)
    assert walk(all_, [0.0, 10.0, 3.0]) == pytest.approx(walk(none, [0.0, 10.0, 3.0]))


def test_index_factor_and_refund_claim():
    rate = area_rate('logistic_ln')
    assert K.area_tax(rate, 2.0, np.array(16.0), np.array(10.0)) == pytest.approx(2.0 * (rate.area(8.0) - rate.area(5.0)))
    assert K.area_tax(sc.rate_function(1.0, 0.1, 0.9, W_MIN, 'logistic_ln'), 1.0, 16.0, 10.0) is None
    book = K.Book(1, {'A': 10.0})
    book.E_cash = np.array([1e9])
    assert K.refund_claim(book, rate, 1.0, np.array([10.0]), 0.5)[0] == pytest.approx(float(rate.area(10.0) - rate.area(5.0)))


def test_multiplier_scales_the_area_and_refuses_above_the_cap():
    rate = area_rate('logistic_ln')
    f = rv._scaled(rate, np.array([0.5]))
    assert f.area(8.0)[0] == pytest.approx(0.5 * float(rate.area(8.0)))
    with pytest.raises(ValueError):
        rv._scaled(rate, np.array([1.2]))


def test_runner_lever_values():
    from model_v3.runner import runner as rn
    assert rn._area({}) is False and rn._area({'assessment_rule': 'area'}) is True
    with pytest.raises(rn.RunnerError):
        rn._area({'assessment_rule': 'mean'})
