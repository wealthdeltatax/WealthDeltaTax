"""Brief 563c: assessment_rule `peak`: a change is rated at the higher of the old and new wealth, so rises are end-point's and a fall is refunded at the rate it fell from."""
import numpy as np
import pytest

from model_v3.core import kernel as K
from model_v3.core import revenue as rv
from model_v3.core import schedule as sc

W_MIN = 2.0
END = sc.rate_function(0.4, 0.1, 0.9, W_MIN, 'logistic_ln')
PEAK = sc.with_peak(END)


def walk(rate, values):
    """One line on Route A, its value moved to each of `values` in turn, assessed and settled in units; returns the book and the signed L of each year."""
    book, out = K.Book(1, {'A': float(values[0])}), []
    for v in values[1:]:
        x = book.R['A']
        x['V'] = x['dd'] = np.array([v / x['f'][0]])
        out.append(float(K.assess(book, rate, 1.0).L[0]))
        K.rebase(book)
    return book, out


def one(rate, a, b):
    book = K.Book(1, {'A': 1.0})
    return float(K.assess(book, rate, 1.0, {'A': np.array([b])}, {'A': np.array([a])}).L[0])


def test_hand_cases():
    assert one(PEAK, 10.0, 100.0) == pytest.approx(float(END(100.0)) * 90.0)
    assert one(PEAK, 100.0, 10.0) == pytest.approx(-float(END(100.0)) * 90.0)
    assert one(END, 100.0, 10.0) == pytest.approx(-float(END(10.0)) * 90.0)
    assert one(END, 100.0, 1.0) == 0.0 and one(PEAK, 100.0, 1.0) == pytest.approx(-float(END(100.0)) * 99.0)    # a fall to below the threshold


def test_a_path_that_only_rises_is_end_points():
    path = [1.0, 5.0, 9.0, 40.0, 900.0]
    assert walk(PEAK, path)[1] == walk(END, path)[1]


@pytest.mark.parametrize('top', [5.0, 100.0, 5000.0])
def test_one_rise_and_fall_returns_what_was_paid_from_outside(top):
    """Declared values only: the tax comes from outside the holding, so the record before the fall is the figure that was taxed."""
    assert one(PEAK, 10.0, top + 10.0) == pytest.approx(-one(PEAK, top + 10.0, 10.0), rel=1e-12)
    assert -one(END, top + 10.0, 10.0) < one(END, 10.0, top + 10.0)


def test_tax_paid_from_the_holding_lowers_the_record_so_the_fall_is_rated_a_little_lower():
    """The bill leaves the holding, the record is the value after it, and an equal fall from there is rated at that lower wealth."""
    book, out = walk(PEAK, [10.0, 15.0])
    after = float(book.family_true()[0])
    back = float(K.assess(book, PEAK, 1.0, {'A': np.array([after - 5.0])}, {'A': np.array([after])}).L[0])
    assert after < 15.0 and -back == pytest.approx(float(END(after)) * 5.0) and -back < out[0]


def test_the_promised_refund_claim_reads_the_wealth_before_the_fall():
    book = K.Book(1, {'A': 100.0})
    book.E_cash = np.array([1e9])
    W = np.array([100.0])
    assert K.refund_claim(book, PEAK, 1.0, W, 0.5)[0] == pytest.approx(float(END(100.0)) * 50.0)
    assert K.refund_claim(book, END, 1.0, W, 0.5)[0] == pytest.approx(float(END(50.0)) * 50.0)


def test_the_rate_multiplier_and_the_window_base_keep_the_rule():
    assert rv._scaled(PEAK, 0.5).peak
    fl = K.Flows(1, rate=np.array([0.0]), W_new=np.array([10.0]))
    assert rv._window_rate(PEAK, 1.0, fl, np.array([-90.0]))[0] == pytest.approx(float(END(100.0)))
    assert rv._window_rate(PEAK, 1.0, fl, np.array([8.0]))[0] == pytest.approx(float(END(10.0)))
