"""500c: Route D under `reset` timing, the forced-reset lien, the settlement floor and the levers that select them."""
import numpy as np
import pytest

from model_v3.core import kernel as K, schedule as sc
from model_v3.runner import switches as sw

W_MIN = 0.15
ARGS = (1.0, 0.04, 0.9, W_MIN, 'logistic_ln')
END = sc.rate_function(*ARGS)
F = sc.area_function(*ARGS)
AREA = sc.with_area(END, F, 0.9)
RESET = dict(d_timing='reset')


def walk(book, values, rate=AREA):
    for t, (a, b) in enumerate(zip(values, values[1:]), 1):
        K.step_year(book, rate, 1.0, b / a - 1.0, 0.0, t=t)
    return book


def v(x):
    return float(np.asarray(x).reshape(-1)[0])


def test_no_reset_owes_nothing():
    for rate in (AREA, END):
        book = walk(K.Book(1, {'D': 10.0}, **RESET), [10, 100, 10], rate)
        K.settle_terminal(book)
        assert v(book.paid) == v(book.refunded) == v(book.A_D) == 0.0
        assert v(book.family_true()) == pytest.approx(10.0)


def test_reset_bill_is_the_change_from_the_basis_and_due_at_once():
    book = walk(K.Book(1, {'D': 10.0}, d_resets='soft5', **RESET), [10, 20, 30, 40, 50, 100])
    assert v(book.paid) == pytest.approx(v(F(100.0) - F(10.0)))
    assert v(book.A_D) == 0.0


@pytest.mark.parametrize('waiver,resets,waived', [('none', 'soft5', False), ('hard', 'soft5', False), ('hard', 'hard5', True), ('any', 'soft5', True)])
def test_death_waiver(waiver, resets, waived):
    book = walk(K.Book(1, {'D': 10.0}, d_resets=resets, death_waiver=waiver, **RESET), [10] * 5 + [10, 100])     # reset in year 5 at 10, death in year 6 at 100
    ops = dict(K.step_death(book, AREA, 1.0))
    assert (v(ops['tax_death'].L) == 0.0) is waived


def test_forced_reset_lien_accrues_and_is_settled():
    book = walk(K.Book(1, {'D': 10.0}, forced_lien=True, r_def=0.02, **RESET), [10, 100])
    ops = dict(K.step_death(book, AREA, 1.0))
    due, heir = v(book.LD), v(ops['tax_heir'].L)
    assert due == pytest.approx(v(F(100.0) - F(10.0)))
    assert v(book.paid) == pytest.approx(heir)                      # the death bill is a lien; only the heir's tax was paid, at once
    K.settle_terminal(book)
    assert v(book.paid) == pytest.approx(heir + due) and v(book.LD) == 0.0


@pytest.mark.parametrize('kw,path', [(dict(b_mode='sale'), [10, 100, 100]), (dict(b_mode='lien'), [10, 100, 100])])
def test_constant_value_lien_and_payer_match(kw, path):
    book = walk(K.Book(1, {'B': 10.0}, **kw), path)
    assert v(book.family_true() - book.LB) == pytest.approx(100.0 - v(F(100.0) - F(10.0)))


@pytest.mark.parametrize('mode', ['lien', 'annual_d', 'forced'])
def test_floor_never_ends_below_the_threshold(mode):
    kw, route = dict(lien=(dict(b_mode='lien'), 'B'), annual_d=({}, 'D'), forced=(dict(forced_lien=True, **RESET), 'D'))[mode]
    book = K.Book(1, {route: 10.0}, floor=True, **kw)
    book.floor_w = W_MIN
    walk(book, [10, 100] if mode == 'forced' else [10, 100, 10], END)
    if mode == 'forced':
        K.step_death(book, END, 1.0)
        walk(book, [100, 10], END)
    K.settle_terminal(book)
    assert v(book.family_true()) >= W_MIN - 1e-9
    assert v(book.written_off) >= 0.0


def test_floor_records_what_it_writes_off():
    book = K.Book(1, {'D': 10.0}, floor=True)
    book.floor_w = W_MIN
    walk(book, [10, 100, 10], END)
    owed = v(book.A_D)
    K.settle_terminal(book)
    assert v(book.written_off) == pytest.approx(owed - (10.0 - W_MIN))
    assert v(book.family_true()) == pytest.approx(W_MIN)


def test_levers():
    assert sw.settlement({}) is None
    assert sw.settlement(dict(route_d_timing='annual', death_waiver='none', waiver_years=5, settlement_floor='off')) is None
    assert sw.settlement(dict(route_d_timing='reset', settlement_floor='on', route_b_payment='lien', waiver_years=3)) == dict(d_timing='reset', floor=True, b_mode='lien', waiver_years=3)
    for bad in (dict(route_d_timing='yearly'), dict(settlement_floor=True), dict(waiver_years=-1)):
        with pytest.raises(ValueError):
            sw.settlement(bad)
