"""Brief 499c: the lever `refund_form` (core/kernel.py). Refunds never exceed what the fund got from the holder, units count in net worth and pay
later tax first, the heir inherits them. 510c: the end-point floor and the lower-of cap."""
import numpy as np
import pytest

from model_v3.core import kernel as K
from model_v3.core import schedule as sc

PARAMS = (1.0, 0.04, 0.9, 0.15, 'logistic_ln')


def rate():
    return sc.with_area(sc.rate_function(*PARAMS), sc.area_function(*PARAMS), 0.9)


def walk(growth, share=1.0, start='entry', V0=10.0, n=1):
    book = K.Book(n, {'A': V0}, refund_units=True, unit_share=share, unit_start=start)
    for t, g in enumerate(growth):
        K.step_year(book, rate(), 1.0, g, 0.0, t=t)
        assert np.all(book.refunded <= book.paid + 1e-9) and np.all(book.U >= -1e-12)
    return book


@pytest.mark.parametrize('share', [0.0, 0.5, 1.0])
@pytest.mark.parametrize('start', ['entry', 'low'])
def test_refunds_never_exceed_what_the_fund_got(share, start):
    rng = np.random.default_rng(499)
    walk(rng.lognormal(0.0, 0.9, (40, 200)) - 1.0, share, start, n=200)


def test_units_count_in_net_worth_and_pay_the_next_tax():
    book = walk([9.0, -0.9])
    held = K.unit_value(book)[0]
    assert held > 0 and held == pytest.approx(book.refunded[0])
    assert K.net_worth(book)[0] == pytest.approx(book.family_true()[0] + held)
    family, paid = book.family_true()[0], book.paid[0]
    K.step_year(book, rate(), 1.0, 0.5, 0.0, t=2)
    assert book.u_paid[0] > 0 and book.paid[0] > paid
    assert book.family_true()[0] == pytest.approx(1.5 * family) and K.unit_value(book)[0] < 1.5 * held      # the bill came out of the units


def test_heir_keeps_the_units_and_starts_the_floor_afresh():
    book = walk([9.0, -0.9])
    U = book.U.copy()
    K.step_death(book, rate(), 1.0)
    assert np.all((book.U > 0) & (book.U <= U)) and np.all(book.start == 0.0)     # the heir paid the receipt tax from them


@pytest.mark.parametrize('area', [True, False])
@pytest.mark.parametrize('sale', [0, 3, None])
def test_the_lower_cap_is_never_exceeded(area, sale):
    rng = np.random.default_rng(510)
    fn = rate() if area else sc.rate_function(*PARAMS)
    book = K.Book(200, {'C': 10.0}, refund_units=True, cap_shares='lower', share_sale=sale)
    other = K.Book(200, {'C': 10.0}, refund_units=True)
    for t, g in enumerate(rng.lognormal(0.0, 0.9, (40, 200)) - 1.0, 1):
        before = book.refunded.copy()
        K.step_year(book, fn, 1.0, g, 0.0, t=t)
        K.step_year(other, fn, 1.0, g, 0.0, t=t)
        made = book.refunded > before + 1e-12
        assert np.all((book.E_cash + book.EC - book.cut)[made] >= -1e-6)      # what is left of the cap after the refund
        if sale == 0:
            assert np.allclose(book.U, other.U)                               # sold at receipt: today's build


def test_a_fall_cuts_what_unsold_shares_count_for():
    def refunded(**kw):
        book = K.Book(1, {'C': 5.0}, refund_units=True, **kw)
        for t, g in enumerate((2.0, -0.6), 1):
            K.step_year(book, rate(), 1.0, g, 0.0, t=t)
        return float(book.refunded[0])
    assert 0 < refunded(cap_shares='lower') < refunded()


@pytest.mark.parametrize('start', ['entry', 'low'])
def test_a_declared_spike_gains_nothing_on_a_rise(start):
    def end(growth, multiple):
        book = K.Book(1, {'C': 5.0}, refund_units=True, unit_start=start)
        K.step_year(book, rate(), 1.0, growth - 1.0, 0.0, alpha_C=multiple, t=1)
        K.step_year(book, rate(), 1.0, 0.0, 0.0, alpha_C=1.0, t=2)
        return float(book.family_true()[0] + K.unit_value(book)[0])
    for growth in (0.8, 1.25, 2.0, 4.0):
        for multiple in (1.5, 3.0, 10.0, 30.0):
            assert end(growth, multiple) <= end(growth, 1.0) + 1e-9
