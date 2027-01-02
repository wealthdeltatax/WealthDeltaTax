"""
kernel.py -- the route-settlement kernel (model v3, ported from model_v2/wdt_kernel.py)
=======================================================================================
One implementation of the per-line yearly mechanics of the routes, vectorised over a line axis (shape (n,);
a scalar run is n = 1). The runner folds paths into the line axis, so n = lines x paths and the growth input
is a (T, n) matrix:

    growth -> consumption -> declared price -> verification -> ONE assessment on total declared W
    -> allocation of the tax / refund across routes -> settlement per route -> death and heir

LAYER (R4)
----------
L1. Imports numpy and the standard library only; no project module, not even schedule.py. The rate schedule
arrives as a callable rate_fn(x) -> tau, called with declared wealth divided by the index factor. No file is
read and nothing runs at import (R8).

CONVENTIONS (R6)
----------------
Arithmetic basis: growth g is the arithmetic return of one year, V -> V (1 + g); the caller supplies it.
Pounds are millions. + means family -> state in every flow.
Refund = tau x loss (C1 item 9): a fall in declared wealth is refunded at the marginal rate on an equivalent
gain, L = rate x delta for either sign. (v2 multiplied a loss by W_new / W_prev; v3 does not.) The rate is
read at the new declared wealth, as in v2.
Area rule (505c): a rate_fn that carries `area` (schedule.with_area, F(x) the area under the rate up to x) is charged L = idx x (F(W_new / idx) - F(W_prev / idx)) instead: a loss is refunded by the same area, under the same caps.
Peak rule (563c): a rate_fn that carries `peak` (schedule.with_peak) charges the end-point form at the rate of the higher of the old and new wealth; the refund floor keeps the end-point form.
Refunds in fund units (499c, `refund_units`; either rate rule, 510c): a refund passes units to the holder at the unit price instead of moving value back. Routes C and D always; A and B take the share `unit_share` as units, the
rest in cash. The cap is what the fund received from the holder (E_cash + EC, pooled; shares at their true value when received), not the value of the state's units, and the fund keeps at least F(W_new + held) - F(start) (held: paid and not refunded), start being the
opening total declared wealth (`unit_start` entry) or the lowest assessed since (low); an heir's start is zero. Units count in net worth at the price, which moves with the path's return g; they pay the holder's later tax before
any route does, and that brings in no value. Route C shares paid are not returned. Under the end-point rule (510c) the floor keeps (W_new + held - start) x tau(W_new + held), when positive. `cap_shares` 'lower' (510c) counts
shares not yet sold at the lower of their value when received and at the refund, shares sold at their proceeds; the state sells them `share_sale` years after receipt (None: never). The state's supply of units is not capped here (507c keeps the fund's side).
Envelope resets at death (C1 item 10): the refund envelopes E_cash, EC, uo and the income envelope reset at
death, as in v2. The cumulative payer record (paid, refunded, lost_refund) is a lifetime record and does not.
The heir is taxed on the receipt as a delta from zero (the only heir rule; v2's 'fresh_entrant' is dropped).
Cumulative state per line (C1 item 5): book.paid is the sum of credited pounds that reached the state as tax
(in kind, in cash, or from external income); book.refunded the sum paid back; book.lost_refund the refund
that a cap held back. A refund that only cancels a deferred balance (lien, Route D accrual) is neither.

WHAT IT OWNS
------------
Settlement (D4a): A, B and D settle in cash-equivalent units at the true price; C settles in kind at the
declared price; B has three payment modes (D4b):
    sale    units sold at the true price (default pro-rata sale of holdings)
    lien    the tax is added to a deferred balance LB accruing at r_def, settled by sale at death and at the
            horizon; declared wealth is net of LB
    income  paid from external income up to the year's allowance, the shortfall by sale
Refunds (D5), capped by what was paid. C: units paid (uo), plus value paid under c_cap = 'units_and_value'.
A / B / D: the pooled cash envelope E_cash and the state's stake. Route D accrues liability and settles at the
true price at a voluntary reset, at death and at the horizon.
Verification (D6): independent hazards lam_C and lam_D; death verifies Route C with certainty (death_verify).
A Route D reset is an action the caller passes (reset_D), not a clock.

WHAT IT DOES NOT OWN
--------------------
Strategies (what alpha_C and alpha_D are each year), the ledger, the fund, the levy, the population, the
verdict tests: they stay in the callers.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

ZERO_TOL = 1e-9   # |x| below it is zero in a count or share (171c): the rounding noise of a zero-in-theory value is at most 1e-12, a real value is at least 1e-9
SHARE_YEARS = 402        # 510c: the columns of the share tranches, one a year
DUST_REL = 1e-12   # 280c: a route change below it times (W_new + W_prev) did not move, so it takes no share of an allocation; set by the last-bit rounding of a sum, not by any rate


def neg(x):
    """x < 0 beyond ZERO_TOL (nan is False). The one test for a share or count of negatives."""
    return np.asarray(x) < -ZERO_TOL


def pos(x):
    """x > 0 beyond ZERO_TOL (nan is False). The one test for a share or count of payers."""
    return np.asarray(x) > ZERO_TOL


ROUTES = ('A', 'B', 'C', 'D', 'Cv')       # allocation order matters: E_cash and EC are pooled
B_MODES = ('sale', 'lien', 'income')
C_CAPS = ('units', 'units_and_value')
D_TIMINGS = ('annual', 'reset')                                   # 500c
D_RESETS = ('death', 'soft5', 'hard5', 'fall')                    # 500c: when the owner resets under 'reset' timing (an input, not behaviour the model chooses)
D_WAIVERS = ('none', 'hard', 'any')
_INK = ('C', 'Cv')                        # routes paid in kind, each with its own units-paid cap


def _arr(x, n):
    a = np.asarray(x, dtype=float)
    return np.broadcast_to(a, (n,)).copy() if a.shape != (n,) else a.copy()


def _div(a, b):
    """a / b where b > 0, else 0 (no warning)."""
    b = np.asarray(b, dtype=float)
    return np.where(b > 0.0, a / np.where(b > 0.0, b, 1.0), 0.0)


# ─────────────────────────────────────────────────────────────
# FLOWS: what one operation moved
# ─────────────────────────────────────────────────────────────

@dataclass
class Flows:
    """Per-line results of one operation. value / credited / units are signed: + = family -> state.
    value is TRUE value moved, credited is the tax in credited pounds, units the units moved."""
    n: int
    value: dict = field(default_factory=dict)
    credited: dict = field(default_factory=dict)
    units: dict = field(default_factory=dict)
    income: np.ndarray = None            # net external income paid to the state (income mode)
    rate: np.ndarray = None
    delta: np.ndarray = None
    W_new: np.ndarray = None             # total declared wealth assessed (505c: the window reads it)
    L: np.ndarray = None                 # total tax (+) or refund (-) assessed, credited pounds
    growth_family: dict = field(default_factory=dict)
    growth_state: dict = field(default_factory=dict)
    consumed: dict = field(default_factory=dict)       # true value of units sold to consume
    verify_family: np.ndarray = None     # units moved C -> Cv, family and state
    verify_state: np.ndarray = None

    def __post_init__(self):
        if self.income is None:
            self.income = np.zeros(self.n)

    def add(self, r, value=0.0, credited=0.0, units=0.0):
        for d, v in ((self.value, value), (self.credited, credited), (self.units, units)):
            d[r] = d.get(r, 0.0) + v


# ─────────────────────────────────────────────────────────────
# BOOK: the state of n lines
# ─────────────────────────────────────────────────────────────

class Book:
    """
    State of n family lines over the routes in `routes`.

    V0      dict route -> initial value of that route (share x V0), scalar or length n. 'Cv' is added
            automatically (value = that of C, no units) when has_cv.
    alpha0  dict {'C': .., 'D': ..} initial declared ratios (default 1).
    inc_allow  external income available to the WDT per year at t = 0 (income_cap x income_ratio x V0), grows with idx.
    paid, refunded, lost_refund  the cumulative payer record per line (see the module docstring).
    """

    def __init__(self, n, V0, alpha0=None, has_cv=False, b_mode='sale', c_cap='units', verify_down='allow',
                 r_def=0.0, inc_allow=0.0, d_timing='annual', d_resets='death', death_waiver='none', waiver_years=5, forced_lien=False, floor=False,
                 lien_refunds=False, estate_refund=False, auctions=False, refund_units=False, unit_share=0.0, unit_start='entry', holders=None, cap_shares='received', share_sale=None, lien_refunds_routes=False, auction_fall=False, units_in_base=False, b_to_d=0.0, d_sale=0.0, inflation=0.0, pg_falls=False, lien_fund=False, check=None, death_gift=0.0):
        if not 0.0 <= inflation < 1.0:
            raise ValueError(f'inflation must lie in [0, 1), not {inflation!r}')
        if refund_units and b_mode == 'income':
            raise ValueError("refund_units is not built for b_mode 'income'")
        if unit_start not in ('entry', 'low') or not 0.0 <= unit_share <= 1.0:
            raise ValueError(f'unit_start must be entry or low and unit_share in [0, 1], not {unit_start!r}, {unit_share!r}')
        if b_mode not in B_MODES:
            raise ValueError(f'b_mode must be one of {B_MODES}, got {b_mode!r}')
        if c_cap not in C_CAPS:
            raise ValueError(f'c_cap must be one of {C_CAPS}, got {c_cap!r}')
        if verify_down not in ('allow', 'reset'):
            raise ValueError(f"verify_down must be 'allow' or 'reset', got {verify_down!r}")
        if r_def <= -1.0:
            raise ValueError(f'r_def must be > -1, got {r_def!r}')
        if d_timing not in D_TIMINGS or d_resets not in D_RESETS or death_waiver not in D_WAIVERS:
            raise ValueError(f'd_timing {d_timing!r}, d_resets {d_resets!r} or death_waiver {death_waiver!r} is not one of {D_TIMINGS}, {D_RESETS}, {D_WAIVERS}')
        self.n = n
        self.death_gift = float(death_gift)                              # 561c: lever death_gift_share
        self.inflation = float(inflation)                               # 549c: lever inflation_tax
        self.d_timing, self.d_resets, self.death_waiver, self.waiver_years = d_timing, d_resets, death_waiver, waiver_years
        self.forced_lien, self.floor, self.lien_refunds = bool(forced_lien), bool(floor), bool(lien_refunds)
        self.floor_w, self.floor_now = None, None      # 500c: the threshold at the base year (the caller sets it when `floor` is on) and this year's
        self.estate_refund, self.auctions = bool(estate_refund), bool(auctions)   # 518c: levers estate_refund, route_d_auctions
        self.forcing, self.t = False, 0                # 500c: inside the death auction; the current year
        self.lien_refunds_routes, self.auction_fall, self.units_in_base, self.pg_falls, self.lien_fund = map(bool, (lien_refunds_routes, auction_fall, units_in_base, pg_falls, lien_fund))   # 534c, 554c
        self.b_to_d, self.d_sale = float(b_to_d), float(d_sale)                                # 536c: shares of holdings moving B to D and sold, each year
        if (self.b_to_d or self.d_sale) and d_timing != 'reset':
            raise ValueError('route_b_to_d_share and route_d_sale_share need route_d_timing reset: Route D must carry a basis')
        base = [r for r in ROUTES[:4] if r in V0 and np.any(np.asarray(V0[r]) > 0.0)]
        if not base:
            raise ValueError('no route has a positive value')
        if has_cv and 'C' not in base:
            raise ValueError('verification needs Route C')
        self.routes = base + (['Cv'] if has_cv else [])
        self.b_mode, self.c_cap, self.verify_down = b_mode, c_cap, verify_down
        self.r_def = float(r_def)
        self.inc_allow = _arr(inc_allow, n)
        a0 = {'A': 1.0, 'B': 1.0, 'C': 1.0, 'D': 1.0, 'Cv': 1.0}
        a0.update(alpha0 or {})
        self.R = {}
        for r in self.routes:
            if r == 'Cv':
                v0 = _arr(V0['C'], n)
                self.R[r] = dict(V=v0, f=np.zeros(n), s=np.zeros(n), sold=np.zeros(n), tot=np.zeros(n),
                                 dd=v0.copy(), Wp=np.zeros(n), ppu=v0.copy())
                continue
            v0 = _arr(V0[r], n)
            dd = _arr(a0[r], n) * v0
            self.R[r] = dict(V=v0, f=np.ones(n), s=np.zeros(n), sold=np.zeros(n), tot=np.ones(n),
                             dd=dd, Wp=dd.copy(), ppu=dd.copy())
        z = lambda: np.zeros(n)
        self.E_cash, self.A_D, self.EC = z(), z(), z()
        self.uo = {'C': z(), 'Cv': z()}
        self.LB, self.LBp = z(), z()
        self.LD, self.LDp = z(), z()                   # 500c: the lien on a forced Route D reset (forced_lien)
        self.written_off = z()                         # 500c: what the floor wrote off, cumulative
        self.t_reset = np.full(n, -np.inf)             # 500c: the year of the last Route D reset
        k = int(self.waiver_years) + 1 if self.b_to_d and death_waiver == 'any' else 0      # 557c: the B to D moves within grace, lines by year (arrays, so a phase batch cuts them):
        self.moved_t, self.moved_q, self.moved_b = (np.full((n, k), -np.inf), np.zeros((n, k)), np.zeros((n, k))) if k else (None,) * 3     # year, share of the D holding, basis per unit
        if 'D' in self.R:
            self.R['D']['bp'], self.R['D']['v0'] = self.R['D']['dd'].copy(), self.R['D']['V'].copy()   # 500c: the basis per unit
        self.inc_left, self.inc_paid, self.inc_total = z(), z(), z()
        self.state_cash = z()
        self.lost_refund, self.unpaid_D, self.unpaid_B = z(), z(), z()
        self.paid, self.refunded = z(), z()
        self.ledger = None                 # household arm (120c): per line, the state's stake by class, kept by revenue.run_lines; None (the legacy arm) leaves the stake as units
        self.owed_u, self.owed_p = z(), z()          # 563c: this year's interest on the pension lien (set by the household hook): the part netted from the units, the part netted from the pension
        self.pen, self.penp = z(), z()     # the pension: a class balance in the assessed base, never a unit (it is not sold), and its value at the last assessment
        self.vD, self.t_fig, self.looks = z(), z(), check   # 543c: the year the Route D figure was declared (0: at entry), the check (core/check.py). share of Route D already auctioned at the true price (hazard lam_D)
        self.refund_units, self.unit_share, self.unit_start = bool(refund_units), float(unit_share), unit_start
        if cap_shares not in ('received', 'lower'):
            raise ValueError(f'cap_shares must be received or lower, not {cap_shares!r}')
        lower = self.refund_units and cap_shares == 'lower' and share_sale != 0      # 510c: sold at receipt, a share counts at what was received
        self.share_sale, self.cut = share_sale, z()                                  # what the cap loses on the shares received: unsold below receipt, sold below (or above) it
        self.tr_R, self.tr_p, self.sold = (np.zeros((n, SHARE_YEARS), np.float32), np.ones((n, SHARE_YEARS), np.float32), z()) if lower else (None, None, None)
        self.U, self.price, self.Up = z(), z() + 1.0, z()    # 499c: fund units held, their price, their value at the last assessment
        self.lien_room, self.to_lien = z(), z()              # 507c lien_refunds: the pension lien a unit refund may pay down (the household hook sets it) and what it has paid, not yet taken off
        self.holders, self.u_redeemed, self.vint = holders, z(), []   # 507c: units.holders' dict or None; cumulative value redeemed; units issued in each of the last vesting_years years
        self.u_dividend = z()                                # 514c: cumulative cash paid on units held
        self.asset_p = z() + 1.0                             # 510c: what a share received in tax is worth, moving with the path's return; the fund's unit price (507c) is not an asset's price
        self.price_given = False                             # 507c: the fund strikes the price (revenue.run_lines sets it each year); off, it moves with the path's return
        self.start, self.keep = None, z()                    # 499c: the floor's starting wealth (set at the first assessment) and what the fund keeps
        self.u_issued, self.u_paid, self.u_short, self.unit_limit = z(), z(), z(), None      # 499c: cumulative value of units passed to the holder and paid back as tax; 508c: refused for want of units, and the walk's (book, value) -> share it has units for
        self.pg_lien = False               # 425c: the household arm's pension_gain_lien switch (set by the hook): assess hands the tax no route can carry to cap_cb
        self.cap_cb = None                 # household arm (133c): a callback (book, excess) that carries the tax a route cannot pay as a lien; None (the default) records it in unpaid_B

    # ── readouts ─────────────────────────────────────────────
    def family_true(self):
        return sum(x['f'] * x['V'] for x in self.R.values())

    def state_true(self):
        return sum(x['s'] * x['V'] for x in self.R.values()) + self.state_cash if self.ledger is None else sum(self.ledger.values())

    def declared(self):
        return {r: x['f'] * x['dd'] for r, x in self.R.items()}

    def check(self):
        """Worst-case invariant errors (should all be ~0 / non-negative)."""
        out = {'units': 0.0, 'min_E_cash': float(self.E_cash.min()), 'min_A_D': float(self.A_D.min()),
               'min_EC': float(self.EC.min()), 'min_state_units': 0.0, 'min_uo': 0.0, 'uo_excess': 0.0}
        for r, x in self.R.items():
            out['units'] = max(out['units'], float(np.abs(x['f'] + x['s'] + x['sold'] - x['tot']).max()))
            out['min_state_units'] = min(out['min_state_units'], float(x['s'].min()))
        for r in _INK:
            if r in self.R:
                out['min_uo'] = min(out['min_uo'], float(self.uo[r].min()))
                out['uo_excess'] = max(out['uo_excess'], float((self.uo[r] - self.R[r]['s']).max()))
        return out


def deflate(book):
    """549c (results/549c-inflation/list.md): a new year under `inflation` p. Every stored sum a nominal law would read unchanged (the basis, the refund caps, the floor's start, unpaid accruals) is divided by 1 + p; values, quantities, liens (they carry a real rate) and records are not. p = 0: nothing is touched."""
    if not book.inflation:
        return
    k = 1.0 + book.inflation
    for x in book.R.values():
        x.update({key: x[key] / k for key in ('Wp', 'ppu', 'bp') if key in x})
    for a in ('penp', 'Up', 'LBp', 'LDp', 'E_cash', 'EC', 'inc_paid', 'A_D'):
        setattr(book, a, getattr(book, a) / k)
    if book.moved_b is not None:
        book.moved_b = book.moved_b / k
    if book.start is not None:
        book.start = book.start / k
    if book.tr_R is not None:                                      # the tranches: value received and price at receipt, both in today's money
        book.tr_R, book.tr_p, book.sold = book.tr_R / k, book.tr_p / k, book.sold / k


# ─────────────────────────────────────────────────────────────
# PRIMITIVES
# ─────────────────────────────────────────────────────────────

def _move(book, fl, r, units):
    """units > 0 family -> state, < 0 state -> family. Records value and units. Returns true value moved."""
    x = book.R[r]
    if r == 'D' and book.moved_q is not None:
        _dilute(book, x['f'], x['f'] - units)
    x['f'] = x['f'] - units
    x['s'] = x['s'] + units
    val = units * x['V']
    fl.add(r, value=val, units=units)
    return val


def _credit(book, fl, r, c):
    """Record credited pounds c (+ tax reaching the state, - refund paid back) in the flow and the payer record."""
    fl.add(r, credited=c)
    book.paid = book.paid + np.maximum(c, 0.0)
    book.refunded = book.refunded + np.maximum(-c, 0.0)


def unit_value(book):
    """499c: the value of the fund units a line holds, at the price (zeros with refunds as today)."""
    return book.U * book.price


def _room(book):
    """499c: what may still be refunded: within the cap (what the fund received; 510c: less `cut`) and above the floor (the fund keeps `keep` of what was paid). Two limits, the tighter binds."""
    return np.maximum(book.E_cash + book.EC - np.maximum(book.cut, book.keep), 0.0)


def _share_cut(book):
    """510c: this year's `cut`, the share envelope EC less what the shares not yet refunded count for: the tranches `share_sale` years old are sold at the year's price (into `sold`), the unsold count at the lower of receipt and now."""
    k, p = book.t + 1, book.asset_p[:, None]
    old = book.t - book.share_sale if book.share_sale is not None else -1
    if old >= 0:
        book.sold = book.sold + book.tr_R[:, old] * (book.asset_p / book.tr_p[:, old])
        book.tr_R[:, old] = 0.0
    book.cut = book.EC - book.sold - (book.tr_R[:, :k] * np.minimum(p / book.tr_p[:, :k], 1.0)).sum(axis=1)


def _share_receipt(book, val):
    """510c: record the value of shares received this year, with the price they came at."""
    book.tr_R[:, book.t] += val
    book.tr_p[:, book.t] = np.where(val > 0.0, book.asset_p, book.tr_p[:, book.t])


def _spend(book, val):
    """499c: take a refund off the two envelopes, cash first."""
    a = np.minimum(val, np.maximum(book.E_cash, 0.0))
    e = val - a
    if book.tr_R is not None:                                  # 510c: a refund uses up shares at what they count for now, sold and unsold alike
        left = 1.0 - np.clip(_div(e, book.EC - book.cut), 0.0, 1.0)
        i = np.flatnonzero(left != 1.0)                        # 537c: only the lines whose shares a refund used, and the years filled so far (the rest are zeros)
        if i.size:
            book.tr_R[i, :book.t + 1] = book.tr_R[i, :book.t + 1] * left[i, None]
            book.sold = book.sold * left
    book.E_cash, book.EC = book.E_cash - a, book.EC - e


def _refund_units(book, fl, r, rest):
    """499c: refund `rest` (>= 0) in fund units at the price, within the cap and floor. No value moves. 508c (WDT 7.2, fixed supply): no more units than the state holds; the rest of the refund is cash."""
    val = np.minimum(rest, _room(book))
    book.lost_refund = book.lost_refund + (rest - val)
    a = np.minimum(val, np.maximum(book.lien_room, 0.0))                           # 507c: a unit refund pays the lien first; no units for that part
    over = 0.0 * val if book.unit_limit is None else (val - a) * (1.0 - book.unit_limit(book, val - a))
    _spend(book, val - over)
    book.lien_room, book.to_lien, book.U = book.lien_room - a, book.to_lien + a, book.U + _div(val - a - over, book.price)
    book.u_issued, book.refunded = book.u_issued + (val - a - over), book.refunded + (val - over)
    if np.any(over > 0.0):
        book.u_short = book.u_short + over; _pay_cash(book, fl, r, over)


def _pay_cash(book, fl, r, want):
    """The cash part of a refund beside units: within the cap and floor, no stake cap."""
    cash = np.minimum(want, _room(book)); book.lost_refund = book.lost_refund + (want - cash)
    _move(book, fl, r, -_div(cash, book.R[r]['V']))
    _spend(book, cash)
    _credit(book, fl, r, -cash)


def _refund_cash(book, fl, r, rest):
    """Refund `rest` (>= 0) to the family in units at the true price: capped by the pooled cash envelope and the state's stake."""
    x = book.R[r]
    if book.refund_units:                                                          # 499c: A and B split the refund, C and D take units; the cash part has no stake cap
        chooses = r in ('A', 'B') or (r == 'D' and book.d_timing == 'reset' and (book.forcing or book.d_resets == 'hard5'))    # 507c: D chooses after a hard reset or a death auction, units only after a soft reset
        share = np.where(book.price > 0.0, book.unit_share if chooses else 1.0, 0.0)          # 511c: no price (the fund's L is empty), no units: the refund is cash
        _pay_cash(book, fl, r, rest * (1.0 - share))
        _refund_units(book, fl, r, rest * share)
        return
    stake = x['s'] * x['V']
    if book.ledger is not None:                                                    # the ledger's value of the route's stake: the route's share of the state's units value (120c)
        tot = sum(y['s'] * y['V'] for y in book.R.values())
        stake = np.maximum(np.where(tot > 0, sum(book.ledger.values()) * stake / np.where(tot > 0, tot, 1.0), 0.0), 0.0)      # a refund is at least zero: a negative stake is not a charge (223c)
    else: stake = np.maximum(stake, 0.0)                                           # the legacy arm too (224c)
    val = np.minimum(np.minimum(rest, book.E_cash), stake)
    book.lost_refund = book.lost_refund + (rest - val)
    u = _div(val, x['V'])
    _move(book, fl, r, -u)
    book.E_cash = book.E_cash - val
    _credit(book, fl, r, -val)


def refund_cap(book):
    """313c: the cash envelope that caps a refund, per line, as the kernel holds it: the pooled `E_cash` (tax paid in cash less refunds paid, reset at death). `_refund_cash` pays a refund at most this."""
    return np.maximum(book.E_cash, 0.0)


def refund_claim(book, rate_fn, idx, W, phi):
    """313c: per line, the refund owed if wealth W fell by the share phi at the start of the year: tau(W (1 - phi) / idx) x phi x W (the rate at the fallen wealth, zero below the threshold), capped by `refund_cap`. `idx` is the factor the rate reads in `assess`."""
    p = book.inflation                                                             # 549c: the taxed fall is the real fall less p / (1 + p)
    fall = max(phi - p / (1.0 + p), 0.0) if p else phi
    due = area_tax(rate_fn, idx, W * (1.0 - phi + fall) if p else W, W * (1.0 - phi))   # 505c: under the area rule, the area of the fall
    if due is None:
        due = np.asarray(rate_fn(rated_at(rate_fn, W * (1.0 - phi), W) / idx), dtype=float) * fall * W   # 563c, peak: the rate at the wealth before the fall
    return np.minimum(due, refund_cap(book))


def _cap(book, Lp, hold):
    """A payment Lp (credited pounds) capped at what the line holds on its route; the excess beyond 1e-9 is recorded in unpaid_B, never raised, or, when the hook supplies `book.cap_cb`, handed to it (133c). Returns the payment."""
    pay = np.where(Lp > hold + 1e-9, np.maximum(hold, 0.0), Lp)
    if book.cap_cb is None:
        book.unpaid_B = book.unpaid_B + (Lp - pay)
    else:
        book.cap_cb(book, Lp - pay)
    return pay


def net_worth(book):
    """500c: net worth over all routes at true prices, pension included, liens taken off."""
    return book.family_true() + book.pen + unit_value(book) - book.LB - book.LD


def _floored(book, due, liability=0.0):
    """500c, the floor: the part of `due` that keeps net worth at or above the threshold; the rest is written off and recorded. `liability` is the balance `due` settles when it is already taken off net worth. Off (no floor): `due`."""
    if not book.floor or book.floor_now is None:
        return due
    room = np.maximum(net_worth(book) + liability - book.floor_now, 0.0)
    pay = np.minimum(due, room)
    book.written_off = book.written_off + (due - pay)
    return pay


def shortfall_lines(book):
    """How many lines have a payment shortfall (unpaid_B > 0): a tax the line could not pay from its non-pension wealth. Zero when the model is right."""
    return int(np.count_nonzero(book.unpaid_B > 0.0))


def _shift(book, src, dst, share):
    """536c (route-moves.md 1.6): the share `share` of the holding on `src` moves to `dst` at its true value, taking that share of the last record with it. Returns (lines that moved, the value moved, the record moved)."""
    a, b = book.R[src], book.R[dst]
    ok = (a['f'] > 0.0) & (a['V'] > 0.0) & (b['V'] > 0.0)
    m = np.where(ok, share * a['f'], 0.0)
    val, rec = m * a['V'], np.where(ok, share * a['Wp'], 0.0)
    u = _div(val, b['V'])
    a['f'], a['tot'], a['Wp'] = a['f'] - m, a['tot'] - m, a['Wp'] - rec
    b['f'], b['tot'], b['Wp'] = b['f'] + u, b['tot'] + u, b['Wp'] + rec
    return ok, val, rec


def _dilute(book, f0, f1):
    """557c: units added to Route D were not moved, so the moved shares shrink; units leaving take moved and other pro rata."""
    k = np.where(f1 > f0, _div(f0, f1), 1.0)
    book.moved_q = book.moved_q * k[:, None]


def move_b_to_d(book):
    """536c, WDT 4.4 (route-moves.md 1.3): a share of Route B moves to D at the window, declaring the previous record: nothing is due on the part moved, its basis is that record, and the gain since is billed when a price is realised. A lien stays (A8).
    557c, WDT 4.8: the move is a soft reset, so the part moved, and only it, starts the grace period (read at death by `death_waiver any`)."""
    if not (book.b_to_d and 'B' in book.R and 'D' in book.R):
        return
    x = book.R['D']
    old, f0 = x['f'] * x['bp'], x['f']
    ok, val, rec = _shift(book, 'B', 'D', book.b_to_d)
    if book.moved_q is not None:
        _dilute(book, f0, x['f'])
        i = book.t % book.moved_q.shape[1]                                    # the slot's last move is out of grace by now
        for a, v in ((book.moved_t, book.t), (book.moved_q, _div(x['f'] - f0, x['f'])), (book.moved_b, _div(rec, x['f'] - f0))):
            a[:, i] = v
    x['bp'] = np.where(ok & (x['f'] > 0.0), _div(old + rec, x['f']), x['bp'])


def sell(book):
    """536c (route-moves.md 3.1): a share of the Route D holding is sold at its true value and joins Route A with its record, so price less basis is in this assessment's change, billed or refunded on A. The same share of Route B is sold.
    Returns the proceeds that make the Route B lien due, per line: the B sale's, and the D sale's where B moves to D (548c, A4: the lien stays with the person).
    With refunds as today the state's stake on the sold share goes to A with it, so a loss is not refused for want of a stake there (548c)."""
    if not (book.d_sale and 'A' in book.R):
        return np.zeros(book.n)
    proceeds = np.zeros(book.n)
    for r in ('D', 'B'):
        if r in book.R:
            ok, val, _ = _shift(book, r, 'A', book.d_sale)
            if not book.refund_units:
                _shift_stake(book, r, 'A', np.where(ok, book.d_sale, 0.0))
            if r == 'B' or book.b_to_d:
                proceeds = proceeds + val
    return proceeds


def _shift_stake(book, src, dst, share):
    """The share `share`, per line, of the state's units on `src` moves to `dst` at its true value."""
    a, b = book.R[src], book.R[dst]
    m = np.where(b['V'] > 0.0, share * a['s'], 0.0)
    u = _div(m * a['V'], b['V'])
    a['s'], a['tot'] = a['s'] - m, a['tot'] - m
    b['s'], b['tot'] = b['s'] + u, b['tot'] + u


def _lien_at_sale(book, fl, proceeds):
    """536c (route-moves.md 2.3, A4): a realised price makes the Route B lien due: it is paid from the proceeds as far as they go, out of Route A, down to the threshold. The payment is a WDT receipt and is left out of the change."""
    x = book.R['A']
    due = np.minimum(np.minimum(book.LB, proceeds), x['f'] * x['V'])
    if not np.any(due):
        return
    pay = _floored(book, due, due)
    _move(book, fl, 'A', _div(pay, x['V']))
    book.E_cash = book.E_cash + pay
    _credit(book, fl, 'A', pay)
    book.LB = book.LB - due


def _liens_first(book, due):
    """534c, WDT 5.1: a refund (`due` below 0) on any route reduces the Route B lien, then the forced Route D lien, before any route pays it. Not limited by the cap or floor: no money moves and nothing is added to the cap."""
    back = np.maximum(-due, 0.0)
    a = np.minimum(back, book.LB)
    b = np.minimum(back - a, book.LD)
    book.LB, book.LD = book.LB - a, book.LD - b
    return due + a + b


def _route_tax(book, fl, r, Lr):
    """Settle route r's share Lr of the year's tax (+) or refund (-)."""
    x = book.R[r]
    Lp = np.where(Lr > 0.0, Lr, 0.0)
    Ln = np.where(Lr < 0.0, -Lr, 0.0)
    if r == 'B' and book.b_mode == 'lien':
        book.LB = book.LB + Lp
        red = np.minimum(Ln, book.LB)
        book.LB = book.LB - red
        _refund_cash(book, fl, r, Ln - red)
    elif r == 'B' and book.b_mode == 'income':
        pay = np.minimum(Lp, book.inc_left)
        book.inc_left = book.inc_left - pay
        book.inc_paid = book.inc_paid + pay
        book.inc_total = book.inc_total + pay
        book.paid = book.paid + pay
        fl.income = fl.income + pay
        short = _cap(book, Lp - pay, x['f'] * x['V'])
        _move(book, fl, r, _div(short, x['V']))
        book.E_cash = book.E_cash + short
        _credit(book, fl, r, short)
        ret = np.minimum(Ln, book.inc_paid)
        fl.income = fl.income - ret
        book.inc_paid = book.inc_paid - ret
        book.refunded = book.refunded + ret
        _refund_cash(book, fl, r, Ln - ret)
    elif r in ('A', 'B'):
        Lp = _cap(book, Lp, x['f'] * x['V'])
        _move(book, fl, r, _div(Lp, x['V']))
        book.E_cash = book.E_cash + Lp
        _credit(book, fl, r, Lp)
        _refund_cash(book, fl, r, Ln)
    elif r in _INK:
        Lp = _cap(book, Lp, x['f'] * x['dd'])
        u_pay = _div(Lp, x['dd'])
        val = _move(book, fl, r, u_pay)
        book.uo[r] = book.uo[r] + u_pay
        book.EC = book.EC + val
        _credit(book, fl, r, Lp)
        if book.tr_R is not None:
            _share_receipt(book, val)
        if book.refund_units:                                  # 499c: the shares are not returned
            if np.all(book.price > 0.0):
                _refund_units(book, fl, r, Ln)
            else:
                _refund_cash(book, fl, r, Ln)                  # 511c: lines with no price take cash, the rest units
            return
        cap_u = _div(book.EC, x['V']) if book.c_cap == 'units_and_value' else np.full(book.n, np.inf)
        u_ref = np.minimum(np.minimum(_div(Ln, x['dd']), book.uo[r]), np.minimum(x['s'], cap_u))
        u_ref = np.maximum(u_ref, 0.0)
        book.lost_refund = book.lost_refund + (Ln - u_ref * x['dd'])
        val = _move(book, fl, r, -u_ref)
        book.uo[r] = book.uo[r] - u_ref
        book.EC = book.EC + val
        _credit(book, fl, r, -u_ref * x['dd'])
    elif book.d_timing == 'reset':  # 500c: a reset bill is due at once; refunds reduce the forced lien first
        red = np.minimum(Ln, book.LD)
        book.LD = book.LD - red
        if book.forcing:
            Lp = _floored(book, Lp)
        if book.forcing and book.forced_lien:
            book.LD = book.LD + Lp
        else:
            Lp = _cap(book, Lp, x['f'] * x['V'])
            _move(book, fl, r, _div(Lp, x['V']))
            book.E_cash = book.E_cash + Lp
            _credit(book, fl, r, Lp)
        _refund_cash(book, fl, r, Ln - red)
    else:  # D: liability accrues; a refund cancels it first
        book.A_D = book.A_D + Lp
        red = np.minimum(Ln, book.A_D)
        book.A_D = book.A_D - red
        _refund_cash(book, fl, r, Ln - red)


def rated_at(rate_fn, W_new, W_prev):
    """563c: the wealth whose marginal rate a change is charged at: the new, or, when rate_fn carries `peak`, the higher of old and new (a fall is refunded at the rate it fell from)."""
    return np.maximum(W_new, W_prev) if getattr(rate_fn, 'peak', False) else W_new


def area_tax(rate_fn, idx, W_new, W_prev):
    """505c: the area under the rate between W_prev and W_new at index idx (signed, credited pounds); None when rate_fn carries no area (end-point rule)."""
    F = getattr(rate_fn, 'area', None)
    return None if F is None else idx * (F(W_new / idx) - F(W_prev / idx))


# ─────────────────────────────────────────────────────────────
# THE ASSESSMENT
# ─────────────────────────────────────────────────────────────

def assess(book, rate_fn, idx, Wn=None, Wp=None):
    """
    One assessment on TOTAL declared wealth (D7), then the tax / refund is allocated across routes by the
    positive-delta (tax) or negative-delta (refund) shares (D21). L = rate x delta for either sign: a loss is
    refunded at tau x loss (C1 item 9), capped by what was paid (per route, in _route_tax).

    Wn, Wp   dict route -> declared value now / at the last assessment (default: f x dd, and the stored Wp). The pension (`book.pen`, `book.penp`) is added to W_new and W_prev.
    Returns Flows with rate, delta and L (+ tax, - refund) per line. Does NOT rebase: call rebase() after
    (the post-settlement basis).
    """
    R, n = book.R, book.n
    Wn = Wn if Wn is not None else {r: R[r]['f'] * R[r]['dd'] for r in book.routes}
    Wp = Wp if Wp is not None else {r: R[r]['Wp'].copy() for r in book.routes}
    lien = book.b_mode == 'lien' and 'B' in R
    adj_n = book.LB if lien else 0.0
    adj_p = book.LBp if lien else 0.0
    if book.forced_lien:
        adj_n, adj_p = adj_n + book.LD, adj_p + book.LDp
    W_new = np.maximum(sum(Wn[r] for r in book.routes) + book.pen - adj_n, 0.0)
    W_prev = np.maximum(sum(Wp[r] for r in book.routes) + book.penp - adj_p, 0.0)
    if book.refund_units:                                                          # 499c: units are part of net worth
        W_new, W_prev = W_new + unit_value(book), W_prev + book.Up
    rate = np.asarray(rate_fn(rated_at(rate_fn, W_new, W_prev) / idx), dtype=float)
    delta = W_new - W_prev
    d = {r: Wn[r] - Wp[r] for r in book.routes}
    if lien:
        d['B'] = d['B'] - (book.LB - book.LBp)
    if book.forced_lien and 'D' in d:
        d['D'] = d['D'] - (book.LD - book.LDp)
    d = {r: np.where(np.abs(v) < DUST_REL * (W_new + W_prev), 0.0, v) for r, v in d.items()}
    up = delta > 0.0
    down = delta < 0.0
    L = area_tax(rate_fn, idx, W_new, W_prev)
    if L is None:
        L = rate * delta
        if book.floor and book.floor_now is not None:                             # 519c, WDT 3.6: an end-point bill stops at the threshold, the rest is written off (the area rule's stays below it by construction)
            cut = np.maximum(L - np.maximum(net_worth(book) - book.floor_now, 0.0), 0.0)
            L, book.written_off = L - cut, book.written_off + cut
    due = L                                                                        # what the routes settle
    if book.refund_units:
        if book.start is None:
            book.start = W_prev.copy()
        if book.unit_start == 'low':
            book.start = np.minimum(book.start, W_new + np.maximum(book.E_cash + book.EC, 0.0))
        X = W_new + np.maximum(book.E_cash + book.EC, 0.0)                         # what he has paid and not had back still counts in F(now)
        floor = area_tax(rate_fn, idx, X, book.start)
        if floor is None:                                                          # 510c, end-point: the tax on the gain still left over the start
            floor = (X - book.start) * np.asarray(rate_fn(X / idx), dtype=float)
        book.keep = np.maximum(floor, 0.0)
        if book.tr_R is not None:
            _share_cut(book)
        prem = 1.0 + (0.0 if book.holders is None else book.holders.get('premium', 0.0))       # 514c: a unit pays a bill at prem x its price
        pay = np.minimum(np.maximum(L, 0.0) * (1.0 if book.holders is None else book.holders['bill_share']), unit_value(book) * prem)   # units pay the bill first; they come back to the state (507c: the share of a bill paid in units)
        book.U = book.U - _div(pay, book.price * prem)
        book.u_paid, book.paid, book.E_cash = (x + pay / prem for x in (book.u_paid, book.paid, book.E_cash))     # 548c: the cap rises by what the units are worth, not by the bill
        due = L - pay
    w = {r: np.where(up, np.maximum(d[r], 0.0), np.where(down, np.maximum(-d[r], 0.0), 0.0)) for r in book.routes}
    tot = sum(w.values())
    fb = (tot <= 0.0) & (delta != 0.0) & ((book.pen != 0.0) | (book.penp != 0.0) | (book.U != 0.0) | (book.Up != 0.0))     # the pension moved the base and no route did: settle by route value shares
    if np.any(fb):
        w = {r: np.where(fb, np.maximum(Wn[r], 0.0), w[r]) for r in book.routes}
        tot = sum(w.values())
    if book.lien_refunds_routes:
        due = _liens_first(book, due)
    if book.pg_falls:                                                              # 554c, WDT 5.1: before any route, so a line with none is reached; no cash, cap or floor
        a = np.clip(-due, 0.0, np.maximum(book.lien_room, 0.0)); due, book.lien_room, book.to_lien = due + a, book.lien_room - a, book.to_lien + a
    fl = Flows(n, rate=rate, delta=delta, W_new=W_new, L=L)
    for r in book.routes:                           # ROUTES order: pooled E_cash / EC depend on it
        Lr = due * _div(w[r], tot)
        if np.any(Lr != 0.0):
            _route_tax(book, fl, r, Lr)
    if book.pg_lien and book.cap_cb is not None:    # 425c: a line with no units on any route (tot 0 even after the fallback) is assessed a gain tax no route carries: it was charged to nothing; now it is a lien, as a route's excess is (_cap)
        un = np.where((tot <= 0.0) & (due > 0.0), due, 0.0)
        if np.any(un):
            book.cap_cb(book, un)
    book.LBp, book.LDp = book.LB.copy(), book.LD.copy()
    book.state_cash = book.state_cash + fl.income
    return fl


def rebase(book):
    """Post-settlement basis: the last declared value becomes f x dd."""
    for x in book.R.values():
        x['Wp'] = x['f'] * x['dd']
        x['ppu'] = x['dd'].copy()
    book.penp = book.pen.copy()
    book.Up = unit_value(book)


# ─────────────────────────────────────────────────────────────
# YEARLY OPERATIONS
# ─────────────────────────────────────────────────────────────

def grow_and_consume(book, g, consumption, share=None):
    """Growth of every route at g (scalar or per line), then consumption (units sold). `share`, when given, is the signed flow share x of the family's
    units in place of `consumption` (c = -x): a negative x sells units as consumption does, a positive x buys units (sold falls). Returns Flows with
    growth_family / growth_state / consumed (true values)."""
    fl = Flows(book.n)
    g = _arr(g, book.n)
    c = _arr(consumption, book.n) if share is None else -_arr(share, book.n)
    for r in book.routes:
        x = book.R[r]
        Vn = x['V'] * (1.0 + g)
        fl.growth_family[r] = x['f'] * (Vn - x['V'])
        fl.growth_state[r] = x['s'] * (Vn - x['V'])
        x['V'] = Vn
        cu = x['f'] * c
        if r == 'D' and book.d_timing == 'reset':          # 500c: units bought by saving enter the basis at this year's price; units sold leave it pro rata
            f1 = x['f'] - cu
            if book.moved_q is not None:
                _dilute(book, x['f'], f1)
            bought = np.maximum(-cu, 0.0)
            x['bp'] = np.where((bought > 0) & (f1 > 0), _div(x['f'] * x['bp'] + bought * Vn, f1), x['bp'])
        fl.consumed[r] = cu * Vn
        x['f'] = x['f'] - cu
        x['sold'] = x['sold'] + cu
    return fl


def declare(book, alpha_C, alpha_D, lam_D=0.0, reset_D=False):
    """
    Set the declared price per unit of each route for this year. A, B, Cv at the true price; C at alpha_C x V;
    D at alpha_D x V, except that a share vD has been auctioned at the true price (hazard lam_D) and that a
    reset year declares the true price. Under `d_timing reset` D keeps its basis; a reset declares alpha_D x V (518c).
    With `auctions` (518c) the hazard moves a low value up, under either timing, and never a high one down
    (WDT.md 4.7). Returns D_excl (the auction correction) per line.
    """
    n = book.n
    for r in book.routes:
        x = book.R[r]
        if r == 'D':
            continue
        x['dd'] = (_arr(alpha_C, n) if r == 'C' else 1.0) * x['V']
    D_excl = np.zeros(n)
    if 'D' in book.R:
        x = book.R['D']
        if book.d_timing == 'reset':                       # 500c: D is carried at its basis until a reset (518c: declared at alpha_D x V)
            m = _reset_mask(book, x)
            x['bp'] = np.where(m, _arr(alpha_D, n) * x['V'], x['bp'])
            if book.looks is not None: lam_D = book.looks(book, x, m)          # 543c: the chance of a call follows the figure's ratio, not I-D14b
            if book.auctions:                              # 518c: the auctioned share of the holding is re-priced, up only
                x['bp'] = x['bp'] + lam_D * np.maximum(x['V'] - x['bp'], 0.0)
                if book.moved_b is not None:
                    book.moved_b = book.moved_b + _arr(lam_D, n)[:, None] * np.maximum(x['V'][:, None] - book.moved_b, 0.0)
            if book.auction_fall:                          # 534c, WDT 4.7: a lower bid moves the basis down; the fall leaves the last record too, so it is not refunded
                fall = lam_D * np.maximum(x['bp'] - x['V'], 0.0)
                x['bp'], x['Wp'] = x['bp'] - fall, x['Wp'] - x['f'] * fall
                if book.moved_b is not None:
                    book.moved_b = book.moved_b - _arr(lam_D, n)[:, None] * np.maximum(book.moved_b - x['V'][:, None], 0.0)
            book.t_reset = np.where(m, book.t, book.t_reset)
            x['dd'] = x['bp'].copy()
            return D_excl
        aD = _arr(alpha_D, n)
        v_prev = book.vD
        v_new = 1.0 - (1.0 - lam_D) * (1.0 - v_prev)
        dd_nr = x['V'] * (1.0 + (aD - 1.0) * (1.0 - v_prev))
        dd_act = x['V'].copy() if reset_D else x['V'] * (1.0 + (aD - 1.0) * (1.0 - v_new))
        if book.auctions and not reset_D:                  # 518c: an auction never lowers a value
            high = aD > 1.0
            if book.auction_fall:                          # 534c: the bid is taken, and the fall leaves the last record
                x['Wp'] = x['Wp'] + np.where(high, x['f'] * (dd_act - dd_nr), 0.0)
            else:
                dd_nr, dd_act = np.where(high, aD * x['V'], dd_nr), np.where(high, aD * x['V'], dd_act)
        x['dd'] = dd_act
        D_excl = x['f'] * (dd_act - dd_nr)
        book.vD = v_new
    return D_excl


def _reset_mask(book, x):
    """500c: the lines that reset Route D this year (the lever `route_d_resets`)."""
    if book.d_resets in ('soft5', 'hard5'):
        return np.full(book.n, book.t % 5 == 0)
    return x['V'] < x['bp'] if book.d_resets == 'fall' else np.zeros(book.n, bool)


def _waived(book):
    """500c: the lines whose last reset is taken as the basis at death: within the grace period and of a kind the waiver accepts."""
    ok = book.death_waiver == 'any' or (book.death_waiver == 'hard' and book.d_resets == 'hard5')
    return (book.t - book.t_reset <= book.waiver_years) if ok else np.zeros(book.n, bool)


def settle_forced(book):
    """500c: settle the lien on a forced Route D reset by selling Route D units (at the death that billed it, the horizon). The payment is left out of the change in wealth."""
    fl = Flows(book.n)
    if 'D' not in book.R or not np.any(book.LD):
        return fl
    x = book.R['D']
    due = _floored(book, book.LD, book.LD)
    units = np.minimum(_div(due, x['V']), x['f'])
    val = _move(book, fl, 'D', units)
    book.E_cash = book.E_cash + val
    book.unpaid_D = book.unpaid_D + (due - val)
    _credit(book, fl, 'D', val)
    x['Wp'] = x['Wp'] - units * x['dd']
    book.LD, book.LDp = np.zeros(book.n), np.zeros(book.n)
    return fl


def verify_C(book, lam):
    """
    Expected-value verification of Route C (D6): a share lam of the unverified C units, the family's and the
    state's, moves to the verified tranche Cv, declared at the true price. The prior declared value and the
    units paid move with the units, so the correction shows up as a delta in the next assessment.
    With verify_down = 'reset', correcting an own overstatement carries no write-down credit for the price excess.
    Returns Flows with verify_family / verify_state (units moved).
    """
    C, Cv = book.R['C'], book.R['Cv']
    lam = _arr(lam, book.n)
    mf, ms = lam * C['f'], lam * C['s']
    C['f'] = C['f'] - mf
    C['s'] = C['s'] - ms
    Cv['f'] = Cv['f'] + mf
    Cv['s'] = Cv['s'] + ms
    C['tot'] = C['tot'] - (mf + ms)
    Cv['tot'] = Cv['tot'] + (mf + ms)
    moved_wp = lam * C['Wp']
    C['Wp'] = C['Wp'] - moved_wp
    adj = moved_wp
    if book.verify_down == 'reset':
        adj = moved_wp - mf * np.maximum(0.0, C['ppu'] - C['V'])
    Cv['Wp'] = Cv['Wp'] + adj
    moved_uo = lam * book.uo['C']
    book.uo['C'] = book.uo['C'] - moved_uo
    book.uo['Cv'] = book.uo['Cv'] + moved_uo
    fl = Flows(book.n)
    fl.verify_family, fl.verify_state = mf, ms
    return fl


def verified_share(book):
    """Share of Route C units (family and state) that has moved to the verified tranche."""
    if 'Cv' not in book.R:
        return np.zeros(book.n)
    C, Cv = book.R['C'], book.R['Cv']
    tot = C['f'] + C['s'] + Cv['f'] + Cv['s']
    return _div(Cv['f'] + Cv['s'], tot)


def settle_D(book, in_kind_declared=False):
    """Settle accrued Route D liability in units, at the true price (or the declared price). Returns Flows."""
    fl = Flows(book.n)
    if 'D' not in book.R:
        return fl
    x = book.R['D']
    price = x['dd'] if in_kind_declared else x['V']
    due = _floored(book, book.A_D)
    units = np.where(book.A_D > 0.0, np.minimum(_div(due, price), x['f']), 0.0)
    cred = units * price
    book.E_cash = book.E_cash + _move(book, fl, 'D', units)
    over = np.where((book.cap_cb is not None) & (due - cred > 1e-9), due - cred, 0.0)     # 559c, WDT 3.10, 4.9: what the units cannot cover is a lien, as a route's excess is (_cap)
    if np.any(over): book.cap_cb(book, over)
    book.unpaid_D = book.unpaid_D + np.where(book.A_D > 0.0, due - cred - over, 0.0)
    book.A_D = np.zeros(book.n)
    _credit(book, fl, 'D', cred)
    return fl


def settle_B(book):
    """Lien mode: settle the deferred balance by selling Route B units at the true price (death, horizon)."""
    fl = Flows(book.n)
    if 'B' not in book.R or book.b_mode != 'lien':
        book.LBp = book.LB.copy()
        return fl
    x = book.R['B']
    has = book.LB > 0.0
    due = _floored(book, book.LB, book.LB)
    units = np.where(has, np.minimum(_div(due, x['V']), x['f']), 0.0)
    val = _move(book, fl, 'B', units)
    book.E_cash = book.E_cash + val
    book.unpaid_B = book.unpaid_B + np.where(has, due - val, 0.0)
    _credit(book, fl, 'B', val)
    book.LB = np.zeros(book.n)
    book.LBp = np.zeros(book.n)
    return fl


def _set_floor(book, thr):
    if book.floor and book.floor_w is not None:
        book.floor_now = book.floor_w * thr


# ─────────────────────────────────────────────────────────────
# A FULL YEAR AND A DEATH
# ─────────────────────────────────────────────────────────────

def redeem(book, g):
    """507c: per line, the value of the units the holders redeem for cash this year: a share of those past vesting (first in, first out), the crash share where the path's return g is below the crash return."""
    h = book.holders
    locked = sum(book.vint) if book.vint else 0.0
    share = np.where(_arr(g, book.n) < h['crash_return_pct'] / 100.0, h['crash_share'], h['redeem_share'])
    if 'cap' in h:                                             # 514c: a yearly cap, and no redemption in a year whose return is below the gate
        share = np.where(_arr(g, book.n) < h['cap']['closes_below_pct'] / 100.0, 0.0, np.minimum(share, h['cap']['share']))
    units = np.where(book.price > 0.0, share, 0.0) * np.maximum(book.U - locked, 0.0)
    val = units * book.price
    book.U, book.u_redeemed = book.U - units, book.u_redeemed + val
    return val


def pay_dividend(book, hook):
    """514c: cash on the units held, a share of their value: it joins the household's net financial balance and, unlike a redemption, is a gain, so the last record stays where it was and the next assessment sees it. A line with no family value gets none."""
    val = book.holders['dividend'] * unit_value(book)
    val = np.where(book.family_true() > 1e-9 * val, val, 0.0)
    kept = {r: x['Wp'] for r, x in book.R.items()}
    val = hook.redeem(book, val)
    for r, x in book.R.items():
        x['Wp'] = kept[r]
    book.u_dividend = book.u_dividend + val


def step_year(book, rate_fn, idx, g, consumption, alpha_C=1.0, alpha_D=1.0, lam_C=0.0, lam_D=0.0, reset_D=False, hook=None, t=0, thr=None):
    """
    One holding year. Returns a list of (kind, Flows): 'growth' (growth_family / growth_state / consumed),
    'verify', 'tax', 'reset_D'. idx is the index factor (1 + index_rate)^t for W_min and k; `thr` (298c), when given, is the factor the rate reads in place of idx (idx x the threshold's phase), idx keeping the income allowance.
    `hook` (None: the legacy kernel, growth g and consumption share `consumption`) is an object with pre(book, t, g) -> (g_N, x), the growth rate
    and the signed flow share the year uses, and post(book, fl), called with the year's assessment after settlement (kernel-wiring-design 3.2).
    """
    ops, share = [], None
    market, before = g, book.u_issued                          # 507c: the path's return (the crash test) and the units' value issued so far
    if book.lien_fund: book.r_def = _arr(market, book.n)       # 554c, WDT 4.10: this year's liens (the hook's pre reads r_def) carry the path's return
    book.asset_p = book.asset_p * (1.0 + _arr(g, book.n))
    if not book.price_given:
        book.price = book.price * (1.0 + _arr(g, book.n))      # 499c: the unit price moves with the path's return
    if hook is not None:
        g, share = hook.pre(book, t, g)
    deflate(book)                                              # 549c: after `pre`, which sets a new book's opening pension basis
    for a, b in (('LB', 'LBp'), ('LD', 'LDp')):                # deferred balance accrues (lien); its interest joins the last record too, so it is part of the bill and no fall (563c, A3)
        owed = getattr(book, a) * book.r_def
        setattr(book, a, getattr(book, a) + owed)
        setattr(book, b, getattr(book, b) + owed)
    book.t = t
    _set_floor(book, idx if thr is None else thr)
    book.inc_left = book.inc_allow * idx                       # this year's income available to the WDT (income)
    ops.append(('growth', grow_and_consume(book, g, consumption, share)))
    proceeds = sell(book)                                      # 536c: sales during the year, then the move at its end (both off by default)
    move_b_to_d(book)
    D_excl = declare(book, alpha_C, alpha_D, lam_D, reset_D)
    if 'Cv' in book.R:
        ops.append(('verify', verify_C(book, lam_C)))
    Wn = book.declared()
    Wp = {r: book.R[r]['Wp'].copy() for r in book.routes}
    if book.verify_down == 'reset' and 'D' in book.R and not book.auction_fall:
        m = (D_excl < 0.0) & (Wn['D'] < Wp['D'])
        Wp['D'] = np.where(m, Wp['D'] + np.maximum(D_excl, Wn['D'] - Wp['D']), Wp['D'])
    if np.any(book.owed_u) or np.any(book.owed_p):             # 563c, A3: the pension lien's interest is part of the bill: it leaves the last record, so it is no fall
        F, was = book.family_true(), sum(Wp.values())
        Wp = {r: v - book.owed_u * np.where(F > 0.0, _div(Wn[r], F), _div(v, was)) for r, v in Wp.items()}
        book.penp = book.penp - book.owed_p
    fl = assess(book, rate_fn, idx if thr is None else thr, Wn, Wp)
    ops.append(('tax', fl))
    if np.any(proceeds):
        _lien_at_sale(book, fl, proceeds)
        book.LBp = book.LB.copy()
    rebase(book)
    if hook is not None:
        hook.post(book, fl)
    if book.holders is not None and book.refund_units:             # 507c: vesting, then redemption
        if book.holders['vesting_years']:
            book.vint = (book.vint + [_div(book.u_issued - before, book.price)])[-book.holders['vesting_years']:]
        val = redeem(book, market)
        if hook is not None:
            val = hook.redeem(book, val)
        book.Up = unit_value(book)
        if 'dividend' in book.holders and hook is not None:
            pay_dividend(book, hook)
    if reset_D:
        ops.append(('reset_D', settle_D(book)))
        if 'D' in book.R:                                      # a reset sells units: re-base Route D
            x = book.R['D']
            x['Wp'] = x['f'] * x['dd']
    return ops


def _gift(book, rate_fn, thr):
    """561c, WDT 3.2, 4.6: the share `death_gift` of the estate is given just before the death. The giver is assessed once on the fall of what is declared, so a Route D gain on the part given is billed (true value, no waiver, no auction) and netted in
    the same year's refund: tau x (gain - value) = -tau x record. Liens first, cap, floor and refund form are the usual ones; the refund stays in the line and passes at death. Nothing leaves the line: the recipient and the heir are one, taxed by the
    heir's assessment. Returns (flows, the units given by route, pension given, fund units given)."""
    s = book.death_gift
    gave = {r: s * book.R[r]['f'] for r in book.routes}
    gpen, gU = s * book.pen, s * book.U
    Wn = {r: (1.0 - s) * v for r, v in book.declared().items()}
    book.pen, book.U = book.pen - gpen, book.U - gU
    book.forcing = book.d_timing == 'reset'                    # an agreed figure is a realised price: Route D may choose its refund form, as after a death auction
    fl = assess(book, rate_fn, thr, Wn)
    book.forcing = False
    book.pen, book.U = book.pen + gpen, book.U + gU
    rebase(book)
    return fl, gave, gpen, gU


def step_death(book, rate_fn, idx, death_verify=False, thr=None):
    """
    Death of the holder, after the year's assessment. Death verifies Route C with certainty (D6) and holds a
    corrective auction on Route D (declared price -> true price); accrued D and any deferred B balance are
    settled; the heir starts with clean envelopes (C1 item 10) and is taxed on the receipt as a delta from zero.
    The cumulative payer record is kept. Returns a list of (kind, Flows).
    """
    thr = idx if thr is None else thr
    ops = []
    n = book.n
    _set_floor(book, thr)
    if death_verify and 'Cv' in book.R:
        ops.append(('verify_death', verify_C(book, 1.0)))
        ops.append(('tax_death_C', assess(book, rate_fn, thr)))
        rebase(book)
    gave = None
    if book.death_gift:
        fl, gave, gpen, gU = _gift(book, rate_fn, thr)
        ops.append(('tax_death', fl))                          # counted with what a death triggers (O2d, not O2)
    if 'D' in book.R:
        x = book.R['D']
        dd_old = x['dd'].copy()
        x['dd'] = x['V'].copy()                                # the death auction reveals the true price
        if book.d_timing == 'reset':                           # 500c: a waived line keeps its last reset price and is not auctioned
            w = _waived(book)
            keep = x['V']
            if book.moved_q is not None:                       # 557c: of a line not waived, the part moved within grace keeps its record
                part = book.moved_q * (book.moved_b - x['V'][:, None])
                keep = keep + np.where(book.t - book.moved_t <= book.waiver_years, part, 0.0).sum(axis=1)
            x['dd'] = np.where(w, x['bp'], keep)
            x['bp'] = x['dd'].copy()
            if book.looks is not None: book.t_fig = np.where(w, book.t_fig, book.t)    # 543c: the death's figure is new
            book.forcing = True
        Wn2 = book.declared()
        Wp2 = {r: book.R[r]['Wp'].copy() for r in book.routes}
        if book.verify_down == 'reset':
            m = Wn2['D'] < Wp2['D']
            Wp2['D'] = np.where(m, Wp2['D'] + np.maximum(x['f'] * (x['dd'] - dd_old), Wn2['D'] - Wp2['D']), Wp2['D'])
        if gave is not None:                                   # 561c: the death assesses what the giver kept
            kept = {r: 1.0 - np.clip(_div(gave[r], book.R[r]['f']), 0.0, 1.0) for r in book.routes}
            Wn2, Wp2 = ({r: kept[r] * W[r] for r in book.routes} for W in (Wn2, Wp2))
            held = gU * book.price
            book.pen, book.penp, book.U, book.Up = book.pen - gpen, book.penp - gpen, book.U - gU, book.Up - held
        ops.append(('tax_death', assess(book, rate_fn, thr, Wn2, Wp2)))
        book.forcing = False
        if gave is not None:                                   # the part given is held at the agreed figure: the recipient's value and basis
            book.pen, book.U = book.pen + gpen, book.U + gU
            x['dd'] = kept['D'] * x['dd'] + (1.0 - kept['D']) * x['V']
            if book.d_timing == 'reset':
                x['bp'] = x['dd'].copy()
        rebase(book)
    if book.forced_lien:                                                          # 563c, WDT 4.10: the death's own bill is repaid at this death
        ops.append(('death_forced', settle_forced(book)))
    if 'D' in book.R:
        ops.append(('death_D', settle_D(book)))
    ops.append(('death_B', settle_B(book)))
    book.uo = {'C': np.zeros(n), 'Cv': np.zeros(n)}
    book.EC = np.zeros(n)
    book.E_cash = np.zeros(n)
    if book.tr_R is not None:                                  # 510c: the heir's cap starts clean, as the envelopes do
        book.tr_R, book.tr_p, book.sold = np.zeros_like(book.tr_R), np.ones_like(book.tr_p), np.zeros(n)
    book.cut = np.zeros(n)
    book.inc_paid = np.zeros(n)                                # the heir: clean income envelope, a full year's income
    book.inc_left = book.inc_allow * idx
    Wn = book.declared()
    owed = book.to_lien if book.estate_refund else 0.0          # 518c: a unit refund of the final assessment that paid the pension lien raises the inheritance too
    book.pen = book.pen + owed
    book.t_reset = np.full(n, -np.inf)                         # 500c: the heir has made no reset
    if book.moved_q is not None:                               # 557c: nor a move
        book.moved_t, book.moved_q, book.moved_b = np.full_like(book.moved_t, -np.inf), 0.0 * book.moved_q, 0.0 * book.moved_b
    book.Up, book.start = np.zeros(n), None                    # 499c: the heir inherits the units and is taxed on them; the floor starts from zero
    ops.append(('tax_heir', assess(book, rate_fn, thr, Wn, {r: np.zeros(n) for r in book.routes})))
    book.pen = book.pen - owed                                 # 518c: the household hook takes it off the lien (reconcile), which restores it
    rebase(book)                                               # post-heir-tax basis
    return ops


def settle_terminal(book):
    """End of the horizon: settle Route D at the true price and the deferred B balance. Returns (kind, Flows) list."""
    forced = [('terminal_forced', settle_forced(book))] if book.forced_lien else []
    return forced + [('terminal_D', settle_D(book)), ('terminal_B', settle_B(book))]


# ─────────────────────────────────────────────────────────────
# DRIVER
# ─────────────────────────────────────────────────────────────

def run_lines(rate_fn, g_mat, V0, G=None, consumption=0.0, index_rate=0.0, alpha_C=1.0, alpha_D=1.0,
              lam_C=0.0, lam_D=0.0, death_verify=False, reset_years=(), n=None, collect=False, hook=None, **book_kw):
    """
    Run n lines over T years with deaths at G, 2G, ... < T. g_mat is the (T, n) growth matrix: row t - 1 is
    year t for every line. A (T,) or (T, 1) series is shared by all lines. alpha_C / alpha_D are numbers (or
    length-n arrays), or callables f(t, gen, yrs_to_death) -> number / array (the strategy hook). reset_years:
    years in which Route D is voluntarily reset. hook: see step_year (None, the legacy kernel). Returns the Book (and the list of (t, kind, Flows) if collect).
    """
    g_mat = np.asarray(g_mat, dtype=float)
    if g_mat.ndim == 1:
        g_mat = g_mat[:, None]
    if g_mat.ndim != 2:
        raise ValueError(f'g_mat must have shape (T, n), got {g_mat.shape}')
    T = g_mat.shape[0]
    n = n or max([np.size(v) for v in V0.values()] + [g_mat.shape[1]])
    if g_mat.shape[1] not in (1, n):
        raise ValueError(f'g_mat has {g_mat.shape[1]} columns for {n} lines')
    has_cv = (lam_C > 0.0 or death_verify) and 'C' in V0 and np.any(np.asarray(V0['C']) > 0.0)
    a0 = {'C': alpha_C(0, 0, T) if callable(alpha_C) else alpha_C,
          'D': alpha_D(0, 0, T) if callable(alpha_D) else alpha_D}
    book = Book(n, V0, alpha0=a0, has_cv=has_cv, **book_kw)
    log, gen = [], 0
    for t in range(1, T + 1):
        idx = (1.0 + index_rate) ** t
        if G:
            nd = -(-t // G) * G
            to_death = (nd - t) if nd < T else (T - t)
        else:
            to_death = T - t
        aC = alpha_C(t, gen, to_death) if callable(alpha_C) else alpha_C
        aD = alpha_D(t, gen, to_death) if callable(alpha_D) else alpha_D
        ops = step_year(book, rate_fn, idx, g_mat[t - 1], consumption, aC, aD, lam_C, lam_D, t in reset_years, hook, t)
        if collect:
            log += [(t, k, f) for k, f in ops]
        if G and t % G == 0 and t < T:
            gen += 1
            ops = step_death(book, rate_fn, idx, death_verify)
            if collect:
                log += [(t, k, f) for k, f in ops]
    ops = settle_terminal(book)
    if collect:
        log += [(T, k, f) for k, f in ops]
        return book, log
    return book
