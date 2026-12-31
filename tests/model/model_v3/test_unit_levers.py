"""Brief 514c: the levers on what a fund unit is worth to its holder (a redemption cap with a crash gate, a dividend, a premium on bills) and the return-only price arm; each off by default."""
import numpy as np
import pytest

from model_v3.core import kernel as K
from model_v3.core import units as un

LOAN = dict(loan_gdp=5.0, loan_years=20, loan_rate_pct=1.5)
ON = dict(fund_units=LOAN, refund_form='units', unit_holders=dict(redeem_share=0.5, crash_share=1.0))
FLAT = lambda w: 0.5 + 0.0 * w


def test_every_lever_is_off_by_default_and_changes_nothing_in_the_settings():
    off = dict(ON, unit_dividend=0, unit_bill_premium=0.0, unit_redemption_cap='off', unit_price_rule='fund')
    assert un.holders(off) == un.holders(ON) and set(un.holders(ON)) == set(un.HOLDERS) and un.setting(off) == un.setting(ON) == LOAN
    assert un.setting(dict(ON, unit_price_rule='return')) == dict(LOAN, price='return')
    for bad in (dict(unit_dividend=2), dict(unit_redemption_cap=dict(share=0.1)), dict(unit_price_rule='x')):
        with pytest.raises(ValueError):
            un.holders(dict(ON, **bad)), un.setting(dict(ON, **bad))
    with pytest.raises(ValueError, match='unit_holders'):
        un.holders(dict(unit_dividend=0.02))


def units_book(**h):
    b = K.Book(1, {'A': np.array([10.0])}, refund_units=True, holders={**un.HOLDERS, **h})
    b.U = np.array([2.0])
    return b


def test_the_cap_limits_a_years_redemption_and_the_gate_closes_the_window_in_a_crash():
    cap = dict(share=0.1, closes_below_pct=-10.0)
    assert K.redeem(units_book(redeem_share=0.5), 0.0)[0] == 1.0
    assert K.redeem(units_book(redeem_share=0.5, cap=cap), 0.0)[0] == pytest.approx(0.2)
    b = units_book(redeem_share=0.5, crash_share=1.0, cap=cap)
    assert K.redeem(b, -0.2)[0] == 0.0 and b.U[0] == 2.0                                    # closed: the holder keeps the units


def test_a_unit_pays_a_bill_at_a_premium():
    """A bill of 1 at a premium of 25%: 0.8 of units (price 1) settles it; without the premium 1. The refund cap rises by the units' worth (548c)."""
    for prem, left in ((0.0, 1.0), (0.25, 1.2)):
        b = units_book(**(dict(premium=prem) if prem else {}))
        b.R['A']['V'] = np.array([12.0])
        b.R['A']['dd'] = b.R['A']['V']
        b.Up = K.unit_value(b)                                                              # the units were on the last record
        K.assess(b, FLAT, 1.0)
        assert b.U[0] == pytest.approx(left) and b.paid[0] == b.E_cash[0] == b.u_paid[0] == pytest.approx(2.0 - left)


def test_a_dividend_is_cash_on_the_units_and_a_gain_at_the_next_assessment():
    class Hook:
        def redeem(self, book, val):
            for x in book.R.values():                                                       # as the household hook: prices and the record both rise with the cash
                f = (book.family_true() + val) / book.family_true()
                x.update(V=x['V'] * f, dd=x['dd'] * f, Wp=x['Wp'] * f)
            return val
    b = units_book(dividend=0.1)
    K.pay_dividend(b, Hook())
    assert b.u_dividend[0] == pytest.approx(0.2) and b.U[0] == 2.0 and b.R['A']['Wp'][0] == 10.0 and b.family_true()[0] == pytest.approx(10.2)


@pytest.mark.parametrize('rule', ('fund', 'return'))
def test_the_funds_ledger_pays_the_dividend_from_l_and_the_return_arm_ignores_receipts(rule):
    z = np.zeros((2, 1))
    u = un.Units(LOAN if rule == 'fund' else dict(LOAN, price=rule), 100.0, z, z, dividend=np.full((2, 1), 0.3))
    u.strike(0, np.array([5.0]), np.array([0.1]))
    u.strike(1, np.array([50.0]), np.array([0.1]))                                          # L grown tenfold by receipts
    assert u.price[1, 0] == pytest.approx(55.0 if rule == 'fund' else 5.5 * 1.1)
    assert u.redeem(0, np.array([5.0]))[0] == pytest.approx(0.3) and u.n[0] == 0.0


def test_the_price_rule_is_refused_without_fund_units():
    for rule in ('return', 'nonsense'):
        with pytest.raises(ValueError, match='fund_units'):
            un.setting(dict(fund_units='off', unit_price_rule=rule))
    assert un.setting(dict(fund_units='off', unit_price_rule='fund')) is None


def test_out_of_units_keeps_both_signals():
    """Merge of 508c and 514c: refused refunds count under either price rule; a claim above L counts under `return` only."""
    spec = dict(loan_gdp=10.0, loan_years=10, loan_rate_pct=2.0)
    for price, want in ((None, [1, 0]), ('return', [1, 2])):
        u = un.Units(spec if price is None else dict(spec, price=price), 100.0, np.zeros((2, 2)), np.zeros((2, 2)))
        u.short[0, 0] = 1.0
        u.over[1, 1] = True
        np.testing.assert_array_equal(u.result()['units_out_year'], want)
