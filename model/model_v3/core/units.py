"""
units.py -- the fund's side of the fund units (brief 507c, `results/507c-fund-units/report.md`)
===============================================================================================
Layer L0.5 (numpy only, no project import). Off by default (lever `fund_units`): the waterfall builds nothing and every number is as before.

Units are a claim on the long reserve L. The supply is 1, so a price is billions of pounds per whole supply and the units outside the state are its share. The price of year t is struck on assessment day: L at the end of year t - 1
times (1 + r_t), before the year's tax, refunds and release. The supply is fixed (WDT 7.2, 508c): a refund gets at most the units the state still holds, the rest is cash, and the path is recorded as out of units. The walk (core/kernel.py, 499c) issues and takes back units at that price; no cash moves, and U = outside units x price is what the council may not treat as its own.
The fund starts with a loan the government owes, paid into L as capital; its annuity is a government cost. The supply running out is the fund failing, a management failure (author, 2026-12-30).
"""

from __future__ import annotations

import numpy as np

KEYS = ('loan_gdp', 'loan_years', 'loan_rate_pct')
FLOOR = 1e-9   # the price's floor as a share of the loan: an empty L prices nothing, and the floor keeps the division finite (the year is flagged)


def setting(levers):
    """None for `fund_units` off; else dict(loan_gdp, loan_years, loan_rate_pct)."""
    v = levers.get('fund_units', 'off')
    if v == 'off':
        if levers.get('unit_price_rule', 'fund') != 'fund':
            raise ValueError('unit_price_rule needs fund_units')
        return None
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    if not (isinstance(v, dict) and set(v) == set(KEYS) and all(num(v[k]) for k in KEYS) and v['loan_gdp'] > 0 and v['loan_rate_pct'] >= 0 and isinstance(v['loan_years'], int) and v['loan_years'] >= 1):
        raise ValueError(f'fund_units is off or a dict of {KEYS}: loan_gdp above 0 (% of GDP), loan_years a whole number from 1, loan_rate_pct at least 0 (real): {v!r}')
    if levers.get('refund_form', 'today') != 'units':
        raise ValueError('fund_units needs refund_form units')
    for k in ('return_size_effect', 'debt_paydown_share'):
        if levers.get(k, 0) not in (0, 'off'):
            raise ValueError(f'fund_units strikes the price before the year opens: {k} is not built with it')
    rule = levers.get('unit_price_rule', 'fund')
    if rule not in ('fund', 'return'):
        raise ValueError(f'unit_price_rule is fund or return, not {rule!r}')
    return dict(v) if rule == 'fund' else dict(v, price=rule)                   # 514c


HOLDERS = dict(bill_share=1.0, vesting_years=0, redeem_share=0.0, crash_share=0.0, crash_return_pct=-10.0)


def holders(levers):
    """None for the lever `unit_holders` off (every bill is paid in units first, none is redeemed: 499c); else its dict with the defaults filled in. Behaviour is an input."""
    v, extra = levers.get('unit_holders', 'off'), _takeup(levers)
    if v == 'off':
        if extra:
            raise ValueError(f'the unit levers ({sorted(extra)}) need unit_holders')
        return None
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    if not isinstance(v, dict) or set(v) - set(HOLDERS):
        raise ValueError(f'unit_holders is off or a dict with keys among {sorted(HOLDERS)}: {v!r}')
    c = {**HOLDERS, **v}
    if not (all(num(c[k]) for k in c) and all(0 <= c[k] <= 1 for k in ('bill_share', 'redeem_share', 'crash_share')) and isinstance(c['vesting_years'], int) and c['vesting_years'] >= 0):
        raise ValueError(f'unit_holders: shares in [0, 1], vesting_years a whole number from 0: {c!r}')
    if levers.get('fund_units', 'off') == 'off':
        raise ValueError('unit_holders needs fund_units')
    return {**c, **extra}


def _takeup(levers):
    """514c: the levers that change what a unit is worth to its holder, {} when all are off: `dividend` (a share of the unit's value paid in cash each year), `premium` (a unit pays a bill at (1 + premium) x the price) and `cap` (the most of the
    vested units redeemed in a year, and the return below which the window is closed)."""
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    out = {}
    for key, name in (('unit_dividend', 'dividend'), ('unit_bill_premium', 'premium')):
        v = levers.get(key, 0)
        if not (num(v) and 0 <= v <= 1):
            raise ValueError(f'{key} is a share in [0, 1], not {v!r}')
        if v:
            out[name] = float(v)
    c = levers.get('unit_redemption_cap', 'off')
    if c != 'off':
        if not (isinstance(c, dict) and set(c) == {'share', 'closes_below_pct'} and all(num(x) for x in c.values()) and 0 <= c['share'] <= 1):
            raise ValueError(f'unit_redemption_cap is off or a dict of share (in [0, 1]) and closes_below_pct (the year\'s return, percent): {c!r}')
        out['cap'] = dict(c)
    return out


def limit(out, tt, agg, prev, room, L):
    """508c: the share of the units a year's refunds ask for that the state still holds, by line (one share a path). `room` (P,) is the value it held at the year's opening; this block's and the earlier blocks' issues of the year come off it."""
    def share(book, want):
        d, asked = lambda x, k: x - (prev[k] if len(prev) > k else 0), agg(want)
        left = room - (out['unit_issued'][tt] - out['unit_paid'][tt] - out['unit_redeemed'][tt]) - agg(d(book.u_issued, 0) - d(book.u_paid, 1) - d(book.u_redeemed, 2))
        return np.repeat(np.where(asked > 0, np.clip(left / np.where(asked > 0, asked, 1.0), 0.0, 1.0), 1.0), L)
    return share


class Units:
    """The ledger of one run. `issued` and `paid` are the walk's (T, P) records of units passed to holders and paid back (value, billions); the walk fills year t before `settle(t)` reads it."""

    def __init__(self, spec, gdp0, issued, paid, redeemed=None, dividend=None, short=None):
        T, P = np.shape(issued)
        self.issued, self.paid, self.redeemed = issued, paid, np.zeros((T, P)) if redeemed is None else redeemed
        self.dividend = np.zeros((T, P)) if dividend is None else dividend                  # 514c: cash paid on units, which stay with their holders
        self.short = np.zeros((T, P)) if short is None else short                           # 508c: refused refunds
        self.by_return, self.over = spec.get('price') == 'return', np.zeros((T, P), bool)   # 514c: the price moves with the return only; `over`: the outside claim above L
        self.deferred = np.zeros(P)                              # redemptions L could not pay yet: owed to holders, taken off the price's assets
        self.redeem_paid, self.redeem_deferred = np.zeros((T, P)), np.zeros((T, P))
        self.capital = spec['loan_gdp'] / 100.0 * gdp0
        i, n = spec['loan_rate_pct'] / 100.0, spec['loan_years']
        annuity = self.capital / n if i == 0 else self.capital * i / (1.0 - (1.0 + i) ** -n)
        self.cost, self.owed = np.zeros(T), np.zeros(T)          # the government's payment in the year, and the principal owed at its start
        owed = self.capital
        for t in range(min(n, T)):
            self.owed[t], self.cost[t] = owed, annuity
            owed = owed * (1.0 + i) - annuity
        self.n = np.zeros(P)                                     # outside units, a share of the supply
        self.price, self.outside, self.value, self.growth = (np.zeros((T, P)) for _ in range(4))
        self.no_price = np.zeros((T, P), bool)

    def strike(self, t, L, r):
        """Year t's price (P,) from the opening L (P,) and the year's return r (P,); `growth` is what the price adds to the claim outstanding."""
        p = np.maximum(L - self.deferred, 0.0) * (1.0 + r)
        self.no_price[t] = p <= FLOOR * self.capital
        if self.by_return:                                             # 514c: receipts buy the state units and spending redeems them, so only the return moves the price; an empty L still issues none
            backing, p = p, p if t == 0 else self.price[t - 1] * (1.0 + r)
            self.over[t] = self.n * p > backing
        self.price[t] = np.maximum(p, FLOOR * self.capital)
        if t:
            self.growth[t] = self.n * (self.price[t] - self.price[t - 1])

    def walk_price(self, t):
        """(P,) the price the walk trades at in year t: 0 where there is none (511c: the floor only keeps this ledger's division finite, no unit is issued at it)."""
        return np.where(self.no_price[t], 0.0, self.price[t])

    def room(self, t):   # (P,) the value of the units the state still holds at the year's opening, at the walk's price
        return np.maximum(1.0 - self.n, 0.0) * self.walk_price(t)

    def settle(self, t):
        """(P,) the claim after the year's issues and payments."""
        self.n = self.n + (self.issued[t] - self.paid[t] - self.redeemed[t]) / self.price[t]
        self.outside[t], self.value[t] = self.n, self.n * self.price[t]
        return self.value[t]

    def redeem(self, t, L):
        """(P,) the cash L (P,) pays in year t for redemptions, the deferred first; what it cannot pay is carried and counted. S never pays."""
        owed = self.deferred + self.redeemed[t] + self.dividend[t]
        pay = np.minimum(owed, np.maximum(L, 0.0))
        self.deferred = owed - pay
        self.redeem_paid[t], self.redeem_deferred[t] = pay, self.deferred
        return pay

    def result(self):
        out = self.short > 1e-9                                  # billions: a refund asked for more units than the state held
        if self.by_return:
            out = out | self.over                                # 514c: and the claim passing L, which only this price rule allows
        return dict(units_price=self.price, units_outside=self.outside, units_value=self.value, units_growth=self.growth, units_no_price=self.no_price,
                    units_redeem_paid=self.redeem_paid, units_redeem_deferred=self.redeem_deferred, loan_cost=self.cost, loan_owed=self.owed, units_out_year=np.where(out.any(axis=0), out.argmax(axis=0) + 1, 0))
