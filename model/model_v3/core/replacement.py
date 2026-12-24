"""
replacement.py -- the replacement rule of the cut taxes (model v3, brief 208c, `model-specs/swf-redesign.md` sections 4, 6 steps 5 to 7, 7 and 9)
================================================================================================================================================
Layer L1 (numpy only, no project import). `revenue.revenue(waterfall=..., repl=...)` builds a `Replacement` and gives it to `waterfall.waterfall_fund` as its hook:
`demand(t)` -> (D_t, Delta_t) and `after(t, residual, S, L, surplus, St, Lt)` -> (planned, extra), the cut draws of 213c's step 7. Off by default: without `repl` the M1e trigger stays.

THE RULE (author, 2026-11-30). Each eligible tax k carries phi_k in [0, 1], the share of its original receipts already replaced; D_t = sum_k phi_k b_k(t) is the revenue of taxes already cut,
b_k(t) = b_k(0) GDP_t / GDP_0 (a fixed share of GDP; 209c adds the wealth-following switch). Taxes are cut in steps of a fixed share of the original, x a year, scaled by the council vector m_k.
- FILL: no cut is made until S and L are both at 100% of their targets, once (`started`); a later fall does not restart the fill.
- PAUSE: a year in which L, as passed (after 213c's step 6, before the planned draw), is below p L* is a paused year: no planned and no extra cut. The state is that year's test, not remembered.
- PLANNED CUT: phi_k += min(1 - phi_k, m_k x) for each eligible tax; its first-year cost is drawn from the cash, then L (213c's record `dL_plan`), not bounded by the year's cash; the revenue of the cut tax is
  replaced from the next year (D_t), and what L cannot meet there is a political failure, not fund debt.
- EXTRA CUT from surplus, pro rata: Delta_phi = X / sum_k b_k(t) over the eligible taxes, a tax at 1 dropping out (water-filling). E0 none (`cap` false), E1 all surplus after the planned draw (`cap` true), E2 the
  mean of the last five years' surplus (`cap` false), E3 all of it, or none, by whether L after the planned draw still meets its *new* target max(L*, n (D + Delta + X)) (`cap` false; `n` is the waterfall's, spec section 6); unspent surplus stays in L. The extra cut needs the fill and no pause too.
COUNCIL. m_k (default 1) and the phase rule: 'sequential' (the six first; phase two opens when Phi_six >= theta, tested again inside the extra cut) or 'simultaneous' (all nine).
ORDER (276c, levers.json `retirement_order` and `retirement_pace`). 'parallel' (default): every eligible tax steps at once, as above. 'ascending': the phase-one taxes are cut one at a time, smallest base receipts
first; phase two stays parallel. Pace 'pounds': a year's planned and extra cuts are the pounds the parallel rule gives the phase-one taxes, handed over in the order (a tax is finished before the next is touched),
so D is the parallel rule's. Pace 'share': only the current tax is eligible and steps by m_k x of its own original receipts, so the six take about six times as long at the same x; extra cuts follow.
CARRY (312c, levers.json `pace_carry`, default off). With one tax stepping at a time, a tax that finishes in a year with less than its step to go leaves the unused pounds of that year's step (m_k x of its receipts, less
what it took); on, they open the next taxes of the six in the queue the same year (share of the next tax = pounds / its receipts, at most its own step), so the total step never exceeds the funded step and the six take
100 n / x years, not n ceil(100 / x). The funding checks read the total step. Phase two is never reached by the carry: its planned step opens the year after Phi_six reaches theta, as the rule tests it (the extra cut tests it again).
COUNCIL CONTROL (364c, levers.json `council_control`, default off; `results/364c-proactive-council/design.md`). One signed pace f x (x the cap): the council reads only the year's observation (cash c, L, its own D), a runway R = L / (D - mean of the last k years' cash), lagged and smoothed, maps it to
one of an odd menu of levels (a dead band, a step limit and a minimum dwell against oscillation); f > 0 scales the planned step, f < 0 reinstates retired taxes pro rata at once (same year, before D is paid). Off: `observe` returns at once and every number is as before.
This order is the replacement rule's alone: the M1e trigger (`revenue.retire`) is smallest first whatever the lever says. Years are 1-based as elsewhere, 0 means never. Flows are billions of pounds, real, arrays (T, P).
"""

from __future__ import annotations

import numpy as np

from model_v3.core import council as cn
from model_v3.core import council_policy as cpo

DEFAULT = dict(m=None, x=0.05, p=0.75, theta=1.0, extra='E1', phase='sequential', n_one=6, n=0.0, order='parallel', pace='pounds', carry=False, spend=0.0, elast=1.0, elast_ramp=20, cover=0.0, ahead=1, council=None, retired_share=None, policy=None)
CASES = ('E0', 'E1', 'E2', 'E3')
ORDERS, PACES = ('parallel', 'ascending'), ('pounds', 'share')
TOL = 1e-9


def rsum(a, axis=0):
    """Sum over `axis` row by row, numpy's order for a (K, P) batch, so a path alone equals the same path in a batch to the last bit (352c; a batch is unchanged)."""
    a = np.moveaxis(np.asarray(a), axis, 0)
    out = a[0] + 0.0
    for r in a[1:]:
        out = out + r
    return out


def check(spec, names):
    """The spec with the defaults filled in; ValueError on a value outside the specification's options. `m` becomes a vector over `names`."""
    s = {**DEFAULT, **{k: v for k, v in (spec or {}).items() if k in DEFAULT}}
    if not 0.0 < s['x'] <= 1.0 or not 0.0 < s['p'] <= 1.0 or not 0.0 < s['theta'] <= 1.0:
        raise ValueError(f'replacement spec out of range: x {s["x"]}, p {s["p"]}, theta {s["theta"]} (each in (0, 1])')
    if s['phase'] not in ('sequential', 'simultaneous') or s['extra'] not in CASES:
        raise ValueError(f"phase rule {s['phase']!r} (sequential or simultaneous), extra-cut case {s['extra']!r} (one of {CASES})")
    if s['order'] not in ORDERS or s['pace'] not in PACES:
        raise ValueError(f"retirement order {s['order']!r} (one of {ORDERS}), pace {s['pace']!r} (one of {PACES})")
    m = s['m'] or {}
    if set(m) - set(names):
        raise ValueError(f'council vector names a tax not in the base: {sorted(set(m) - set(names))}')
    s['m'] = np.array([float(m.get(k, 1.0)) for k in names])
    if (s['m'] < 0).any():
        raise ValueError('council multipliers are not negative')
    if int(s['n_one']) != s['n_one'] or not 1 <= s['n_one'] <= (len(names) if 'n_one' in (spec or {}) else s['n_one']):                  # 427c: the default 6 stands on a smaller base (as it always did); a value given is checked against it
        raise ValueError(f"n_one (the taxes of phase one, the first of the base) is a whole number from 1 to {len(names)}, not {s['n_one']!r}")
    s['n_one'] = int(s['n_one'])
    if s['order'] == 'ascending' and (s['m'][:s['n_one']] == 0).any():
        raise ValueError('ascending order: a phase-one tax with multiplier 0 would never be finished and would hold back the order')
    if s['carry'] not in (True, False, 'on', 'off'):
        raise ValueError(f"carry {s['carry']!r} (on or off)")
    s['carry'] = s['carry'] in (True, 'on')
    if s['n'] < 0:
        raise ValueError('n (years of replacement demand L must hold) is not negative')
    if s['cover'] < 0:
        raise ValueError('cover (313c promise_cover, the refund reserve as a multiple of the liability a step must leave) is not negative; 0 is off')
    if isinstance(s['ahead'], bool) or s['ahead'] != int(s['ahead']) or s['ahead'] < 1 or (s['ahead'] > 1 and s['cover'] <= 0):
        raise ValueError(f"ahead (339c, promise_k: the years of reference falls the reserve covers) is a whole number from 1 and needs cover above 0 when over 1, not {s['ahead']!r}")
    if not -0.5 <= s['spend'] < 1.0:
        raise ValueError(f"spend (311c, the share of the replaced revenue government spending falls by; below 0 it rises, 333c) lies in [-0.5, 1), not {s['spend']!r}")
    if not 0.0 < s['elast'] <= 2.0 or int(s['elast_ramp']) != s['elast_ramp'] or s['elast_ramp'] < 1:
        raise ValueError(f"elast (321c, the elasticity of the replaced revenue to GDP) lies in (0, 2] and elast_ramp is a whole number of years from 1, not {s['elast']!r}, {s['elast_ramp']!r}")
    s['retired_share'] = retired(s['retired_share'], names, s['n_one'])
    s['council'] = cn.check(s['council'])
    if s['council'] is not None and not s['council']['watch']:
        s['extra'] = 'E0'                                                                    # 364c: the control is the pace: no extra cut adds speed over x (the fund cap is refused in `cap_cut`)
    if s['policy'] is not None:                                                             # 481c: the priority rule over the pace council
        if s['council'] is None or s['council']['watch']:
            raise ValueError('council_policy needs the proactive council (council_control)')
        s['x'] = s['policy']['x_max'] or s['x']
    return s


def retired(r, names, n1):
    """443c: the cap on phi, (K, Tc) with Tc 1 now (a time series (K, T) may replace it: the council's choice of rho): 1 for the n1 phase-one taxes (they stay fully retired) and rho in [0, 1] for the rest. `r` None is ones, bit for bit; a number is rho for all of them; a dict {tax: rho} names some (the others 1)."""
    if r is None:
        return np.ones((len(names), 1))
    r = {k: r for k in names[n1:]} if isinstance(r, (int, float)) and not isinstance(r, bool) else dict(r) if isinstance(r, dict) else {None: r}
    if set(r) - set(names[n1:]) or any(isinstance(v, bool) or not 0.0 <= v <= 1.0 for v in r.values()):
        raise ValueError(f'retired_share (443c): a number in [0, 1], or {{tax: number}} for the taxes after the first {n1} only, not {r!r}')
    return np.array([[float(r.get(k, 1.0))] for k in names])


def factor(gdp, e, ramp):
    """321c: (T, P) the factor F(t) on the GDP-following base, `prod_{s<=t} (G_s / G_{s-1})^((e - 1) min(s / ramp, 1))`, F(0) = 1; None at e = 1 (today: the base is not touched, bits unchanged)."""
    if e == 1.0:
        return None
    ex = ((e - 1.0) * np.minimum(np.arange(1, gdp.shape[0]) / float(ramp), 1.0))[:, None]
    return np.vstack([np.ones((1, gdp.shape[1])), np.cumprod((gdp[1:] / gdp[:-1]) ** ex, axis=0)])


def ahead(liab, k):
    """339c: the liability the reserve must cover over the next k years: per year t the sum of `liab` over years t to t + k - 1 (cut at the horizon). The walk's series does not depend on the fund, so it is known ahead (foresight, labelled). `liab` itself at k = 1 (today: bits unchanged) or None."""
    if liab is None or k == 1:
        return liab
    c, i = np.vstack([np.zeros((1, liab.shape[1])), np.cumsum(liab, axis=0)]), np.arange(liab.shape[0])
    return c[np.minimum(i + int(k), len(i))] - c[i]


class Replacement:
    """The rule as a waterfall hook. `b`: {tax: base receipts, percent of GDP}, the phase-one taxes first (`n_one` of them); `gdp`: (T, P) billions."""

    def __init__(self, b, gdp, spec=None):
        self.names = list(b)
        self.spec = check(spec, self.names)
        self.liab = None          # 313c: (T, P) liability series, set by revenue.revenue when cover > 0
        self.pct = np.array([float(v) for v in b.values()]) * (1.0 - self.spec['spend'])                          # 311c S1: lower spending scales the receipts to be replaced (1 - spend); spend 0 multiplies by exactly 1
        self.gdp = np.asarray(gdp, float)
        self.F = factor(self.gdp, self.spec['elast'], self.spec['elast_ramp'])                         # 321c: b_k grows e times GDP (None at e 1: today)
        self.retired_cap = self.spec['retired_share']                                              # 443c: (K, Tc), the share of each tax's original receipts that may be retired; `top` is the column of the year (`demand` sets it)
        self.top = self.retired_cap[:, :1]
        self.queue = np.argsort(self.pct[:self.spec['n_one']], kind='stable')                       # ascending: the phase-one taxes, smallest base receipts first
        T, P = self.gdp.shape
        K = len(self.names)
        self.phi, self.started, self.start_year = np.zeros((K, P)), np.zeros(P, bool), np.zeros(P, int)
        self.PHI, self.PAUSED, self.STARTED = np.zeros((T, K, P)), np.zeros((T, P), bool), np.zeros((T, P), bool)
        self.PLANNED, self.EXTRA, self.SURPLUS = np.zeros((T, P)), np.zeros((T, P)), np.zeros((T, P))
        self.seen = None
        self.ctl = None if self.spec['council'] is None else cn.Control(self.spec['council'], T, P)                           # 364c: the proactive council's control (None: off)
        self.REINST = np.zeros((T, P))
        self.policy = None if self.spec['policy'] is None else cpo.Policy(self.spec['policy'], T, P, self.spec['council']['lag'])   # 481c: None: off
        self.nine_done = np.zeros(P, bool)                                                    # 456c: sticky, set in the year the whole schedule is at its cap (the event `time(1.0)` finds after the fact)
        self.gate, self.shut, self.over = None, np.zeros(P, bool), np.zeros(P, int)          # 431c: the waterfall sets `gate` (envelope, setting) each year

    @property
    def cap(self):
        """The `cap` flag the case needs in the waterfall settings (213c): true for E1, false for E0, E2, E3."""
        return self.spec['extra'] == 'E1'

    def _open(self, phi):
        """(K, P): the taxes a cut may reach now: below 1, and phase two only once Phi_six has reached theta (always under 'simultaneous'); ascending at the 'share' pace: of the phase-one taxes only the first unfinished."""
        n1, P = self.spec['n_one'], phi.shape[1]
        phi6 = rsum(phi[:n1] * self.pct[:n1, None]) / self.pct[:n1].sum()
        op = np.ones(P, bool) if self.spec['phase'] == 'simultaneous' else phi6 >= self.spec['theta'] - TOL
        el = (phi < self.top - TOL) & np.vstack([np.ones((n1, P), bool), np.tile(op, (len(self.names) - n1, 1))])
        if self._ordered('share'):
            taken = np.zeros(P, bool)
            for i in self.queue:
                el[i], taken = el[i] & ~taken, taken | el[i]
        return el

    def full_demand(self, t):
        """426c: (P,) the revenue replaced once the whole planned schedule is done: every tax at its original size."""
        return rsum(self.top * self._base(t))

    def _ordered(self, pace):
        return self.spec['order'] == 'ascending' and self.spec['pace'] == pace

    def _hand_over(self, pounds, base, el):
        """(n_one, P): the shares of the original that `pounds` (P,) buy of the eligible phase-one taxes, taken in the ascending order."""
        step = np.zeros((self.spec['n_one'], base.shape[1]))
        for i in self.queue:
            take = np.minimum((1.0 - self.phi[i]) * base[i] * el[i], pounds)
            step[i] = np.where(base[i] > TOL, take / np.where(base[i] > TOL, base[i], 1.0), 0.0)
            pounds = pounds - take
        return step

    def _carried(self, step, base, el, x=None):
        """(K, P): `step` with the unused part of a finishing phase-one tax's step opened on the taxes still waiting in the queue (spec `carry`, 312c); `step` itself when off. A tax waits if it is unfinished and not open."""
        if not self.spec['carry']:
            return step
        out, left, mx = step.copy(), np.zeros(step.shape[1]), self.spec['m'][:, None] * (self.spec['x'] if x is None else x)
        for i in self.queue:
            wait = (self.phi[i] < 1.0 - TOL) & ~el[i] & (base[i] > TOL) & (left > 0)
            take = np.where(wait, np.minimum(np.minimum(1.0 - self.phi[i], mx[i]), left / np.where(base[i] > TOL, base[i], 1.0)), 0.0)
            out[i], left = out[i] + take, left - take * base[i]
            unused = mx[i] - step[i]
            left = left + np.where(el[i] & (unused > TOL), unused * base[i], 0.0)
        return out

    def _base(self, t):
        base = self.pct[:, None] / 100.0 * self.gdp[t][None, :]
        return base if self.F is None else base * self.F[t][None, :]

    def observe(self, t, c, S, L, flow=None):
        """364c, called by the waterfall in year t (0-based) after the short reserve is restored and before the replaced revenue is paid: the council's whole information is the cash `c` (P,) the year's receipts leave, the long reserve `L` (P,) and its
        own record D. It sets the level of the year (core/council.py). `S` is not read."""
        if self.ctl is not None:
            prev = self.ctl.lvl
            self.ctl.observe(t, c, L, rsum(self.phi * self._base(t)), flow)
            if self.policy:                                                                  # 481c: the priority rule may move the level the runway gave
                k = self.ctl.c
                j = self.policy.decide(t, self.ctl.lvl, self.ctl.sm, k['r_low'], k['r_high'], self.ctl.h, prev, self.started, (self.phi >= self.top - TOL).all(axis=0))
                self.ctl.lvl, self.ctl.LEVEL[t], self.ctl.f = j, j, j / float(self.ctl.h)

    def look(self, t, S, L, A, St, net, r, gdp, o, failed):
        """481c: the policy's part of the year's observation, before `observe` (the funding level and its target)."""
        base = self._base(t)
        self.policy.see(t, S, L, rsum(self.phi * base), getattr(self, 'delta', 0.0), self.full_demand(t), A, St, net, r, gdp, o, failed)

    def _reinstate(self, t, base, size=None):
        """364c: at a negative level the retired taxes come back, pro rata to their retired receipts, by |f| (431c: at least 1 where the gate's shortfall has persisted) x pounds of the forward step's size (capped at D); same year, before D_t is paid."""
        if size is None:
            size = 0.0 if self.ctl is None else np.maximum(-self.ctl.f, 0.0)
        if self.gate:                                                                        # 431c: a persistent shortfall brings one step a year back
            size = np.maximum(size, 1.0 * (self.over >= self.gate[1]['years']))
        m, n1 = self.spec['m'][:, None], self.spec['n_one']
        scope = np.vstack([np.ones((n1, base.shape[1]), bool), self.phi[n1:] > TOL])
        D = rsum(self.phi * base)
        Q = np.minimum(size * self.spec['x'] * rsum(m * base * scope), D)
        self.phi = self.phi * (1.0 - np.where(D > TOL, Q / np.where(D > TOL, D, 1.0), 0.0))[None, :]
        self.REINST[t] = Q

    def demand(self, t):
        """(D_t, Delta_t): the revenue already replaced, and the cost of the next planned step if it were made (213c's L* target reads it)."""
        base = self._base(t)
        self.top = self.retired_cap[:, min(t, self.retired_cap.shape[1] - 1):][:, :1]                  # 443c: the year's column (one column now)
        if self.ctl is not None or self.gate:
            self._reinstate(t, base)
        m, x, n1, el = self.spec['m'][:, None], self.spec['x'], self.spec['n_one'], self._open(self.phi)
        if self.ctl is not None:                                                         # 364c: the planned step at the level's share of the cap (a reversing or holding year plans no cut)
            x = x * np.maximum(self.ctl.f, 0.0)
        step = np.minimum(self.top - self.phi, m * x) * el
        if self._ordered('pounds'):
            step[:n1] = self._hand_over(x * rsum(m[:n1] * base[:n1]) * el[:n1].any(axis=0), base, el)
        step = self._carried(step, base, el, x)
        self.seen = (base, step)
        self.d, self.delta = rsum(self.phi * base), rsum(step * base)
        return self.d, self.delta

    def judge(self, t):
        """431c, called by the waterfall after `demand` (a study hook may replace `demand`): `shut`, no step may open; `over`, years in a row D has been above the envelope."""
        E, s = self.gate
        self.shut = (rsum(self.top * self.seen[0]) if s['completion'] else self.d + self.delta) > s['tol'] * E + TOL
        self.over = np.where(self.d > E + TOL, self.over + 1, 0)

    def _fill(self, rem, base):
        """The pounds `rem` (P,) turned into cuts, the extra cut's way; changes `phi` and returns the pounds spent."""
        spent, n1 = np.zeros_like(rem), self.spec['n_one']
        for _ in range(len(self.names)):                                                      # water-filling: the same share of the original to every eligible tax, a tax at 1 drops out
            el = self._open(self.phi)
            w = rsum(base * el)
            if self._ordered('pounds'):                                                       # the phase-one taxes weigh as one block while any is unfinished, as in the parallel rule
                w1 = rsum(base[:n1]) * el[:n1].any(axis=0)
                w = w1 + rsum(base[n1:] * el[n1:])
            dphi = np.where(w > TOL, rem / np.where(w > TOL, w, 1.0), 0.0)
            inc = np.minimum(self.top - self.phi, dphi[None, :]) * el
            if self._ordered('pounds'):
                inc[:n1] = self._hand_over(dphi * w1, base, el)
            used = rsum(inc * base)
            self.phi, rem, spent = self.phi + inc, rem - used, spent + used
        return spent

    def floor(self, t):
        """336c: what S + L may not fall below by a cap release: 313c's c x Lambda_t, 0 with the floor off."""
        return self.spec['cover'] * self.liab[t] if self.spec['cover'] > 0 else 0.0

    def safe_room(self, t, L):
        """361c, `replace_safe`: the largest release X (P,) with L - X >= n (D' + Delta + X), where D' is the replaced revenue after this year's planned and extra cuts (the D the cut X will join next year) and Delta the planned step as `demand` read it: X <= (L - n (D' + Delta)) / (1 + n). 0 when L is already below n (D' + Delta); no limit when n = 0."""
        n = self.spec['n']
        if n <= 0:
            return np.full(L.shape, np.inf)
        d_after = (self.phi * self.seen[0]).sum(axis=0)
        return np.maximum((L - n * (d_after + self.delta)) / (1.0 + n), 0.0)

    def reversal(self, t):
        """391c: (P,) True where the council's level of year t is a reversal (f < 0): the cap release of that year is skipped (the reversal wins)."""
        return self.ctl.f < -TOL if self.ctl is not None else np.zeros(self.STARTED.shape[1], bool)

    def cap_cut(self, t, X, council_ok=False):
        """336c, after `after` in the same year: the cap's release X (P,) buys cuts as the extra draw does. Returns (spent, back): `back` is what is left where no tax is open to cut (it goes to the payers); a paused or unstarted path keeps its X.
        391c: with the council on, the GDP-denominated cap (`council_ok`) adds its cuts on top of the council's pace (an extra source of replacement; the council's rules still apply); the L*-form stays refused."""
        if self.ctl is not None and not council_ok and not self.ctl.c['watch']:
            raise ValueError('council_control caps the pace at x: it needs fund_cap off (a cap release adds cuts the control cannot cap)')
        spent = self._fill(X * (self.STARTED[t] & ~self.PAUSED[t]), self.seen[0])
        self.PHI[t], self.EXTRA[t] = self.phi, self.EXTRA[t] + spent
        return spent, np.where(self._open(self.phi).any(axis=0), 0.0, np.maximum(X - spent, 0.0))

    def after(self, t, residual, S, L, surplus, St, Lt):
        """Step 7 of the year: the planned and the extra cut draws (P,), pounds. `residual` cash after step 6, `S` and `L` after step 6 and before the planned draw, `surplus` what 213c
        would release (cap) or hold (no cap), `St` and `Lt` the year's targets."""
        s, base, step = self.spec, *self.seen
        live = (St > 0) & (Lt > 0)
        new = ~self.started & live & (S >= St - TOL) & (L >= Lt - TOL)
        self.started, self.start_year = self.started | new, np.where(new, t + 1, self.start_year)
        paused = L < s['p'] * Lt - TOL
        go = self.started & ~paused
        if self.gate:                                                                        # 431c: no step over the sustainable envelope
            go, paused = go & ~self.shut, paused | (go & self.shut)
        if s['cover'] > 0:                                                                    # 313c promise_floor: a step opens only if S + L stays at c x Lambda_t after it is paid; else it waits (a pause)
            if self.liab is None:
                raise ValueError('cover > 0 (313c) needs the liability series run_lines records with claim_phi > 0')
            full = rsum(step * base)
            res = S + L + residual - full - (np.maximum(surplus - full, 0.0) if self.cap else 0.0)
            blocked = go & (full > TOL) & (res < s['cover'] * self.liab[t] - TOL)
            go, paused = go & ~blocked, paused | blocked
        self.phi = np.minimum(self.phi + step * go[None, :], self.top)
        planned = rsum(step * base) * go
        L_after = L - np.maximum(planned - residual, 0.0)
        room = np.maximum(surplus - planned, 0.0)
        extra = {'E0': np.zeros_like(room), 'E1': room, 'E3': np.where(L_after >= np.maximum(Lt, s['n'] * (self.d + self.delta + room)) - TOL, room, 0.0)}.get(s['extra'])
        self.SURPLUS[t] = surplus
        if extra is None:                                                                     # E2: the five-year mean of the surplus, never more than there is
            extra = np.minimum(self.SURPLUS[max(0, t - 4):t + 1].mean(axis=0), room)
        spent = self._fill(extra * go, base)
        self.PHI[t], self.PAUSED[t], self.STARTED[t], self.PLANNED[t], self.EXTRA[t] = self.phi, paused, self.started, planned, spent
        self.nine_done = self.nine_done | (rsum(self.phi * self.pct[:, None]) / self.pct.sum() >= rsum(self.retired_cap[:, -1] * self.pct) / self.pct.sum() - TOL)   # 456c
        return planned, spent

    def m1d(self):
        """The forgone receipts D_t / GDP_t (T, P), percent of GDP."""
        m = rsum(self.PHI * self.pct[None, :, None], axis=1)
        return m if self.F is None else m * self.F

    def m1e(self):
        """{tax: phi_k b_k(t) as percent of GDP (T, P)} for every tax of the base."""
        return {k: self.PHI[:, i, :] * self.pct[i] * (1.0 if self.F is None else self.F) for i, k in enumerate(self.names)}

    def years(self):
        """(P, K): first year phi_k = 1, 0 never (P5, the retirement year)."""
        full = self.PHI >= self.retired_cap[None, :, -1:] - TOL                                   # 443c: retired up to its cap (1 for all but the capped taxes)
        return np.where(full.any(axis=0), full.argmax(axis=0) + 1, 0).T

    def phi_group(self, group=None):
        """Phi_G(t) (T, P): the base-receipts-weighted share replaced; `group` names taxes, None for all."""
        idx = [i for i, k in enumerate(self.names) if group is None or k in group]
        w = self.pct[idx]
        return rsum(self.PHI[:, idx, :] * w[None, :, None], axis=1) / w.sum()

    def retired(self, names):
        """411c: (P,) the share of the original receipts of `names` retired as `phi` stands (base-receipts weights)."""
        idx = [self.names.index(k) for k in names]
        return rsum(self.phi[idx] * self.pct[idx, None]) / self.pct[idx].sum()

    def time(self, q, group=None):
        """T_G(q) (P,): first year Phi_G >= q, 0 never within the horizon (the stated marker)."""
        idx = [i for i, k in enumerate(self.names) if group is None or k in group]
        hit = self.phi_group(group) >= q * (rsum(self.retired_cap[idx, -1] * self.pct[idx]) / self.pct[idx].sum()) - TOL      # 443c: q of what the caps allow (1.0 is exactly 1 with no cap)
        return np.where(hit.any(axis=0), hit.argmax(axis=0) + 1, 0)

    def pauses(self):
        """(paused years (P,), longest pause (P,), paused years after the fill (P,)): the horizon's pause counts."""
        run, longest = np.zeros(self.PAUSED.shape[1], int), np.zeros(self.PAUSED.shape[1], int)
        for t in range(self.PAUSED.shape[0]):
            run = np.where(self.PAUSED[t] & self.STARTED[t], run + 1, 0)
            longest = np.maximum(longest, run)
        return (self.PAUSED & self.STARTED).sum(axis=0), longest

    def council_result(self, w=10):
        """364c: what the control kept (core/council.py `Control.result`), with the hook's started years and pounds reinstated."""
        return self.ctl.result(self.STARTED, self.REINST, w)

    def result(self, f=None):
        """What `revenue()` keeps under r['repl']: the shares, pause state, planned and extra cuts, the headline outcomes of section 9 (T_G(q), the fill year, pauses after the fill, the political
        failure from the waterfall result `f`: size, years, first year)."""
        six = self.names[:self.spec['n_one']]
        paused_years, longest = self.pauses()
        out = {'names': self.names, 'phi': self.PHI, 'paused': self.PAUSED, 'started': self.STARTED, 'start_year': self.start_year, 'planned': self.PLANNED, 'extra': self.EXTRA,
               'paused_years': paused_years, 'longest_pause': longest, 'phi_six': self.phi_group(six), 'phi_all': self.phi_group(),
               'T': {(g, q): self.time(q, grp) for g, grp in (('six', six), ('all', None)) for q in (0.5, 0.9, 1.0)} | {(k, q): self.time(q, [k]) for k in self.names for q in (0.5, 0.9, 1.0)}}
        if self.ctl is not None:                                                             # 386c: the runway the control observed (unlagged, unsmoothed), for the threshold control's next pass
            out['runway'] = self.ctl.raw
            out['pace'], out['reinstated'] = self.ctl.LEVEL / self.ctl.h, self.REINST      # 480c: the pace share by year and the pounds brought back (core/record.py)
        if self.policy:                                                                      # 481c
            out['policy'] = self.policy.result()
        if f is not None:
            out.update(political_size=f['unmet'], political_years=f['political_n'], political_year=f['political_year'], fill_both=f['fill'])
        return out



def cap_hook(fcap, T, P):
    """420c, 336c/361c/391c: the release hook for the fund cap: (t, y) -> dict(L), L above the cap released; None when off. `y` holds S, L, Snt, Lt, U, Uo, Dq, A, gdp and `council`. `.out()` is the records cap_cut, rebate, cap_bound_year (and cap_skipped with the GDP form)."""
    if not fcap:
        return None
    cuts, back = np.zeros((T, P)), np.zeros((T, P))
    skipped = np.zeros((T, P)) if (gd := fcap.get('gdp') or fcap.get('size') or fcap.get('gap')) else None     # 391c: the release a council reversal withheld; the size rule and (450c) the gap rule act as the GDP form does with a council

    def year(t, y):
        hook = y.council
        ceil = y.ceil if fcap.get('size') or fcap.get('gap') else fcap['multiple'] * (np.asarray(y.gdp, float)[t] if fcap.get('gdp') else y.Lt)   # 336c: c x L*; 391c: g x GDP of the year; 426c: T less S (fund_size)
        X_c = np.where((y.A[t] > 0) & (y.Lt > 0) & (y.S >= y.Snt - TOL), np.maximum(y.L - ceil, 0.0), 0.0)
        X_c = np.minimum(X_c, np.maximum(y.S + y.L - hook.floor(t) - y.U - y.Uo - y.Dq, 0.0))         # 339c: and the refund claims the capped promise has deferred (Dq)
        if fcap['use'] == 'replace_safe':                                              # 361c: and L keeps n times the D the release will add (the hook's `safe_room`)
            X_c = np.minimum(X_c, hook.safe_room(t, y.L))
        if skipped is not None:                                                       # 391c: in a council reversal year the reversal wins: the release is skipped (L keeps it)
            rv = hook.reversal(t) & (X_c > TOL)
            skipped[t], X_c = np.where(rv, X_c, 0.0), np.where(rv, 0.0, X_c)
        cuts[t], back[t] = (hook.cap_cut(t, X_c, council_ok=True) if gd else hook.cap_cut(t, X_c)) if fcap['use'] != 'rebate' else (0.0, X_c)
        return dict(L=y.L - cuts[t] - back[t])

    def out():
        moved = cuts + back > TOL
        return dict(cap_cut=cuts, rebate=back, cap_bound_year=np.where(moved.any(axis=0), moved.argmax(axis=0) + 1, 0), **({} if skipped is None else dict(cap_skipped=skipped)))
    year.name, year.at, year.out = 'fund_cap', 'release', out
    return year
