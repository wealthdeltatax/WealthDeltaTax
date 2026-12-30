"""Brief 507c: the lever `fund_units` (core/units.py): the fund's ledger of outside units, priced on L."""
import dataclasses

import numpy as np
import pytest

from model_v3.core import kernel as K
from model_v3.core import units as un
from model_v3.runner import arm
from model_v3.runner import runner as R
from test_stepping import CELLS, built

LOAN = dict(loan_gdp=5.0, loan_years=20, loan_rate_pct=1.5)
UNITS = dict(CELLS['priority'], assessment_rule='area', refund_form='units', refund_unit_share=1.0)


def go(levers):
    ctx, spec, g, gdp = built(levers)
    return R.core_run(ctx, ctx.centre, spec, g, gdp)


def test_the_ledger_matches_what_the_holders_hold():
    raw = go(dict(UNITS, fund_units=LOAN))
    f, held = raw.r['fund'], raw.run['unit_held']
    assert raw.run['unit_issued'].sum() > 0
    np.testing.assert_allclose(f['units_value'], held, rtol=1e-6, atol=1e-2)                 # outside units x price = what the lines hold: nothing lost between the two books
    np.testing.assert_allclose(f['loan_cost'][:20].sum(), 20 * f['loan_cost'][0])
    assert np.all(f['loan_cost'][20:] == 0)


def test_supply_is_conserved_and_the_loan_is_in_the_fund():
    raw = go(dict(UNITS, fund_units=LOAN))
    f = raw.r['fund']
    net = np.cumsum((raw.run['unit_issued'] - raw.run['unit_paid']) / f['units_price'], axis=0)
    np.testing.assert_allclose(f['units_outside'], net, rtol=1e-12)                           # state = supply - outside
    assert np.all(f['units_price'][0] > 0)


def test_the_loan_stays_in_the_long_reserve():
    f = go(dict(UNITS, fund_units=LOAN)).r['fund']
    assert not f['units_no_price'].any()                                                      # the S top-up must not empty L and leave the units unpriced
    assert np.all(f['units_outside'] > -1e-9)


def test_the_units_cost_relief_and_the_council_reads_free_reserve():
    off, on = go(UNITS), go(dict(UNITS, fund_units=LOAN))
    assert 'units_value' not in off.r['fund'] and not np.array_equal(off.r['M1'], on.r['M1'])


def test_setting():
    assert un.setting({}) is None
    with pytest.raises(ValueError):
        un.setting(dict(fund_units=LOAN))
    with pytest.raises(ValueError):
        un.setting(dict(fund_units=dict(LOAN, loan_gdp=0), refund_form='units'))


def test_annuity_repays_the_loan():
    u = un.Units(LOAN, 100.0, np.zeros((30, 1)), np.zeros((30, 1)))
    owed = u.capital
    for c in u.cost:
        owed = owed * 1.015 - c if c else owed
    assert owed == pytest.approx(0.0, abs=1e-9)


@pytest.mark.parametrize('resets,forcing,chooses', [('soft5', False, False), ('fall', False, False), ('hard5', False, True), ('soft5', True, True)])
def test_route_d_chooses_after_a_hard_reset_or_a_death_auction_only(resets, forcing, chooses):
    book = K.Book(1, {'D': 10.0}, refund_units=True, unit_share=0.0, d_timing='reset', d_resets=resets)
    book.E_cash, book.forcing = np.array([5.0]), forcing
    fl = K.Flows(1)
    K._refund_cash(book, fl, 'D', np.array([2.0]))
    assert K.unit_value(book)[0] == pytest.approx(0.0 if chooses else 2.0)


def test_a_unit_refund_pays_the_lien_before_it_issues_units():
    book = K.Book(1, {'C': 10.0}, refund_units=True)
    book.EC, book.lien_room = np.array([5.0]), np.array([1.5])
    K._refund_units(book, K.Flows(1), 'C', np.array([2.0]))
    assert (book.to_lien[0], K.unit_value(book)[0], book.refunded[0]) == pytest.approx((1.5, 0.5, 2.0))


def test_508c_no_more_units_are_issued_than_the_state_holds_and_the_rest_of_the_refund_is_cash():
    out = {k: np.zeros((1, 2)) for k in ('unit_issued', 'unit_paid', 'unit_redeemed')}
    agg = lambda x: (np.zeros(4) + x).reshape(2, 2).sum(axis=1)                        # two paths of two lines
    book = K.Book(4, {'C': np.full(4, 10.0)}, refund_units=True)
    book.EC = np.full(4, 5.0)
    book.unit_limit = un.limit(out, 0, agg, (0.0, 0.0), np.array([1.0, 100.0]), 2)     # path 0: the state holds 1.0 of units' value; path 1: plenty
    K._refund_units(book, K.Flows(4), 'C', np.full(4, 2.0))
    np.testing.assert_allclose(K.unit_value(book), [0.5, 0.5, 2.0, 2.0])
    np.testing.assert_allclose(book.u_short, [1.5, 1.5, 0.0, 0.0])
    np.testing.assert_allclose(book.refunded, 2.0)                                     # the rest is paid in cash, within the cap
    np.testing.assert_allclose(book.EC, 3.0)


def test_508c_a_refund_that_the_fund_had_no_units_for_marks_the_path():
    u = un.Units(LOAN, 100.0, np.zeros((2, 2)), np.zeros((2, 2)), short=np.array([[0.0, 0.0], [0.0, 3.0]]))
    np.testing.assert_array_equal(u.result()['units_out_year'], [0, 2])


@pytest.mark.parametrize('lam', [dict(route_b_payment='lien'), dict(route_d_timing='reset', route_d_resets='hard5')])
def test_the_household_arm_runs_with_the_rules(lam):
    raw = go(dict(UNITS, fund_units=LOAN, lien_refunds='on', **lam))                           # the arm's own checks fail on a lien or unit that does not add up
    np.testing.assert_allclose(raw.r['fund']['units_value'], raw.run['unit_held'], rtol=1e-6, atol=1e-2)


def test_redemption_waits_for_vesting_and_a_crash_raises_it():
    h = dict(un.HOLDERS, vesting_years=2, redeem_share=0.25, crash_share=1.0)
    book = K.Book(1, {'A': 10.0}, refund_units=True, holders=h)
    book.U, book.vint = np.array([4.0]), [np.array([1.0]), np.array([1.0])]
    assert K.redeem(book, 0.05)[0] == pytest.approx(0.5) and K.redeem(book, -0.3)[0] == pytest.approx(1.5) and book.U[0] == pytest.approx(2.0)


def test_redemption_is_paid_from_the_long_reserve_or_deferred():
    u = un.Units(LOAN, 100.0, np.zeros((2, 1)), np.zeros((2, 1)), np.array([[3.0], [0.0]]))
    assert u.redeem(0, np.array([1.0]))[0] == 1.0 and u.deferred[0] == 2.0 and u.redeem(1, np.array([5.0]))[0] == 2.0


@pytest.mark.parametrize('vesting', [0, 5])
def test_redemption_keeps_the_two_books_together(vesting):
    raw = go(dict(UNITS, fund_units=LOAN, unit_holders=dict(vesting_years=vesting, redeem_share=0.5, crash_share=1.0, bill_share=0.5)))
    assert raw.run['unit_redeemed'].sum() > 0
    np.testing.assert_allclose(raw.r['fund']['units_value'], raw.run['unit_held'], rtol=1e-6, atol=1e-2)


def test_a_unit_refund_against_the_netted_lien_raises_the_route_units():
    book = K.Book(1, {'A': 9.0})
    h = object.__new__(arm.HouseholdHook)
    h.book, h.c, h.q = book, None, dict(property=10.0, net_financial=0.0, physical=0.0, pension=0.0)
    h.PL, h.PK, h.PG, h.set_c, h.wo = np.array([1.0]), np.array([0.0]), np.array([0.0]), 0.0, 0.0       # a lien of 1, all of it netted from the units
    h._check = lambda b: None
    book.to_lien = np.array([1.0])
    h._unit_lien(book)
    assert book.family_true()[0] == pytest.approx(10.0) and h.PL[0] == 0.0 and h.wo[0] == 1.0


@pytest.mark.parametrize('rule', ['endpoint', 'area'])
@pytest.mark.parametrize('sale', ['never', 3])
def test_the_ledger_holds_under_both_rules_with_the_lower_cap(rule, sale):
    raw = go(dict(UNITS, assessment_rule=rule, fund_units=LOAN, refund_cap_shares='lower', refund_share_sale=sale, lien_refunds='on'))
    f = raw.r['fund']
    assert raw.run['unit_issued'].sum() > 0 and not f['units_no_price'].any()
    np.testing.assert_allclose(f['units_value'], raw.run['unit_held'], rtol=1e-6, atol=1e-2)
    np.testing.assert_allclose(f['units_outside'], np.cumsum((raw.run['unit_issued'] - raw.run['unit_paid']) / f['units_price'], axis=0), rtol=1e-12)


def test_the_funds_price_is_not_the_price_of_a_share_held_for_the_cap():
    book = K.Book(1, {'C': 10.0}, refund_units=True, cap_shares='lower')
    book.t, book.EC = 0, np.array([1.0])
    K._share_receipt(book, book.EC)
    book.price, book.price_given = np.array([1e-6]), True                                      # the fund's price falls; the share received has not moved
    K._share_cut(book)
    assert book.cut[0] == pytest.approx(0.0)
