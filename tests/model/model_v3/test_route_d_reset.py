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


@pytest.mark.parametrize('first', (False, True))
def test_forced_reset_lien_is_repaid_at_the_death_that_bills_it(first):
    """563c, WDT 4.10: repaid when the asset changes owner, death included, whichever way `lien_refunds_routes` is set."""
    book = walk(K.Book(1, {'D': 10.0}, forced_lien=True, r_def=0.02, lien_refunds_routes=first, **RESET), [10, 100])
    ops = dict(K.step_death(book, AREA, 1.0))
    due, heir = v(F(100.0) - F(10.0)), v(ops['tax_heir'].L)
    assert v(book.LD) == 0.0 and v(book.LDp) == 0.0
    assert v(book.paid) == pytest.approx(heir + due)


@pytest.mark.parametrize('kw,route,lien', [(dict(b_mode='lien'), 'B', 'LB'), (dict(forced_lien=True, **RESET), 'D', 'LD')])
def test_lien_interest_is_part_of_the_bill_and_no_fall(kw, route, lien):
    """563c, route-moves.md A3: a lien of 1 at 3% is 1.03 a year later; the 0.03 is neither a fall nor refunded."""
    book = K.Book(1, {route: 10.0}, r_def=0.03, **kw)
    setattr(book, lien, np.array([1.0]))
    setattr(book, lien + 'p', np.array([1.0]))
    fl = K.step_year(book, AREA, 1.0, np.zeros(1), 0.0, t=1)[-1][1]
    assert v(getattr(book, lien)) == pytest.approx(1.03)
    assert v(fl.delta) == pytest.approx(0.0, abs=1e-12) and v(book.refunded) == 0.0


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
