"""
council.py -- the proactive council's control: one signed pace, read from the year's observation only (brief 364c, `results/364c-proactive-council/design.md`)
================================================================================================================================================
Layer L0.5 (architecture.md 5.1; numpy only, no project import, R8, R11). `replacement.Replacement` builds a `Control` when the lever `council_control` is on and gives it the year's observation (cash c, the long reserve L, its own D);
it returns the level of the year. The control reads nothing else: not the growth, not the return, not the situation, not the path ahead.

RUNWAY  R_t = L_t / (D_t - mean of the last k years' cash), clipped to `r_cap`; `r_cap` when the gap is not above 1e-9. Read `lag` years late; EWMA of length `ewma` (1: off).
LEVEL   the signal 2 (R - r_low) / (r_high - r_low) - 1 clipped to [-1, 1], a dead band of half-width `dead` (0: off), rounded half away from zero to j* in -h .. h (h = (levels - 1) / 2); then the step limit `step` (levels a year, None: off)
        and the minimum dwell `dwell` (years held after a direction change, a sign change against the last non-zero level; 0: off). f = j / h scales the cap x: f > 0 the planned step, f < 0 a reinstatement (replacement.py).
STABLE  `ok` in a year: the cuts have started and the level is its band's level. Stable from T: `w` consecutive years from T, one level, `ok`. Settled from T: `ok` and one level in every year from T to the horizon, at least `w` years of it (else right-censored). 0: right-censored.
TWO PHASES (409c; `phase2_f` None: off, every number as before) from the year `phase2_year` (1-based) or from the first year the long reserve covers at least `phase2_cover` years of the revenue replaced (L >= cover x D, D above zero; the control reads no GDP, the 364c pin; one only), for good on that path, a positive f is capped at `phase2_f` (a share of 1, the cap x): a fast phase to the fund's size, then a slower one to hold it. A reversal (f < 0) is not capped.
Years are 1-based in outputs, 0-based in `t`. Arrays (T, P).
"""

from __future__ import annotations

import numpy as np

COUNCIL = dict(k=3, levels=5, r_low=10.0, r_high=30.0, lag=0, ewma=1, dead=0.0, step=None, dwell=0, r_cap=200.0, watch=False, flow_aware=False, phase2_f=None, phase2_year=None, phase2_cover=None)
TOL = 1e-9


def check(c):
    """The control's settings with the defaults filled in (None: off); ValueError outside the options."""
    if c is None:
        return None
    if not isinstance(c, dict) or set(c) - set(COUNCIL):
        raise ValueError(f'council_control is a dict with keys among {sorted(COUNCIL)}, got {c!r}')
    c = {**COUNCIL, **c}
    whole = lambda v, lo: isinstance(v, int) and not isinstance(v, bool) and v >= lo
    if not (whole(c['levels'], 3) and c['levels'] % 2 == 1 and whole(c['k'], 1) and whole(c['lag'], 0) and whole(c['ewma'], 1) and whole(c['dwell'], 0) and (c['step'] is None or whole(c['step'], 1))):
        raise ValueError(f'council_control: levels odd and at least three, k and ewma at least one, lag and dwell not negative, step None or at least one (all whole numbers): {c!r}')
    if not isinstance(c['watch'], bool) or not isinstance(c['flow_aware'], bool):
        raise ValueError(f'council_control: watch and flow_aware are true or false: {c!r}')
    if c['phase2_f'] is None:
        if c['phase2_year'] is not None or c['phase2_cover'] is not None:
            raise ValueError(f'council_control: phase2_year and phase2_cover need phase2_f: {c!r}')
    elif not (isinstance(c['phase2_f'], (int, float)) and not isinstance(c['phase2_f'], bool) and 0.0 <= c['phase2_f'] <= 1.0 and (c['phase2_year'] is None) != (c['phase2_cover'] is None)
              and (c['phase2_year'] is None or whole(c['phase2_year'], 1)) and (c['phase2_cover'] is None or (isinstance(c['phase2_cover'], (int, float)) and not isinstance(c['phase2_cover'], bool) and c['phase2_cover'] > 0))):
        raise ValueError(f'council_control: phase2_f in [0, 1] with exactly one of phase2_year (a whole year, at least 1) and phase2_cover (years of D above 0): {c!r}')
    if not (0 < c['r_low'] < c['r_high'] < c['r_cap'] and 0.0 <= c['dead'] < 1.0):
        raise ValueError(f'council_control: 0 < r_low < r_high < r_cap and dead in [0, 1): {c!r}')
    return c


def band(R, c):
    """The raw band level j* (int array, -h .. h) of the runway `R` under the settings `c` (`check`'s dict)."""
    h = (c['levels'] - 1) // 2
    sg = np.clip(2.0 * (np.asarray(R, float) - c['r_low']) / (c['r_high'] - c['r_low']) - 1.0, -1.0, 1.0)
    sg = np.where(np.abs(sg) <= c['dead'], 0.0, np.sign(sg) * (np.abs(sg) - c['dead']) / (1.0 - c['dead']))
    return (np.sign(sg) * np.floor(np.abs(sg) * h + 0.5)).astype(int)


class Control:
    """The control's state and records for T years and P paths; `observe` once a year."""

    def __init__(self, c, T, P):
        self.c, self.h = c, (c['levels'] - 1) // 2
        self.f, self.lvl, self.sm = np.zeros(P), np.zeros(P, int), None
        self.cash, self.raw = np.zeros((T, P)), np.zeros((T, P))
        self.LEVEL, self.BAND, self.RUN = np.zeros((T, P), int), np.zeros((T, P), int), np.zeros((T, P))
        self.last_dir, self.last_change = np.zeros(P, int), np.full(P, -10 ** 6)
        self.p2 = np.zeros(P, bool)                                                          # 409c: the paths in the second phase (stays set)

    def observe(self, t, cash, L, D, flow=None):
        """The level of year t from the year's cash (P,), the long reserve L (P,) and the council's own D (P,); sets `f` (P,), the share of the cap."""
        c = self.c
        self.cash[t] = cash
        lo = max(0, t - c['k'] + 1)
        tot = self.cash[lo].copy()
        for r in self.cash[lo + 1:t + 1]:
            tot = tot + r                                                                 # row by row: a path alone equals the same path in a batch (352c)
        gap = D - tot / (t + 1 - lo)
        self.raw[t] = np.where(gap > TOL, np.minimum(L / np.where(gap > TOL, gap, 1.0), c['r_cap']), c['r_cap'])
        if flow is not None and c['flow_aware']:                                               # 396c R1: the runway scaled by the share of the gap the year's flow ceiling can fund
            self.raw[t] = np.where(gap > TOL, self.raw[t] * np.minimum(1.0, flow / np.where(gap > TOL, gap, 1.0)), self.raw[t])
        seen = self.raw[t - c['lag']] if t >= c['lag'] else np.full_like(D, c['r_cap'])
        self.sm = seen if self.sm is None or c['ewma'] == 1 else self.sm + 2.0 / (c['ewma'] + 1.0) * (seen - self.sm)
        js, prev = band(self.sm, c), self.lvl
        if c['watch']:                                                                         # 386c: the runway is read, the pace is not changed (the level stays at the top: f = 1, the planned step as it is)
            js = np.full(D.shape, self.h)
        j = js if t == 0 or c['step'] is None or c['watch'] else np.clip(js, prev - c['step'], prev + c['step'])
        if t > 0 and c['dwell'] > 0 and not c['watch']:
            j = np.where(t - self.last_change <= c['dwell'], prev, j)
        sg = np.sign(j)
        flip = (sg != 0) & (self.last_dir != 0) & (sg != self.last_dir)
        self.last_change, self.last_dir = np.where(flip, t, self.last_change), np.where(sg != 0, sg, self.last_dir)
        self.lvl, self.f = j, j / float(self.h)
        if c['phase2_f'] is not None:                                                          # 409c: the second phase caps a positive f (a reversal is not capped)
            self.p2 = self.p2 | ((t + 1 >= c['phase2_year']) if c['phase2_year'] is not None else ((D > TOL) & (L >= c['phase2_cover'] * D)))
            self.f = np.where(self.p2, np.minimum(self.f, c['phase2_f']), self.f)
        self.LEVEL[t], self.BAND[t], self.RUN[t] = j, js, self.sm

    def stable_year(self, started, w=10):
        """(stable, settled) (P,) 1-based years, 0 right-censored; `started` (T, P) bool: the cuts have begun."""
        T, P = self.LEVEL.shape
        ok = started & (self.LEVEL == self.BAND)
        run, stable = np.zeros(P, int), np.zeros(P, int)
        for t in range(T):
            same = ok[t] & ok[t - 1] & (self.LEVEL[t] == self.LEVEL[t - 1]) if t > 0 else np.zeros(P, bool)
            run = np.where(same, run + 1, np.where(ok[t], 1, 0))
            stable = np.where((stable == 0) & (run >= w), t + 2 - w, stable)
        bad = ~ok
        bad[:-1] |= self.LEVEL[1:] != self.LEVEL[:-1]
        last = np.where(bad.any(axis=0), T - 1 - bad[::-1].argmax(axis=0), -1)
        return stable, np.where(last + 2 <= T - w + 1, last + 2, 0)                          # settled needs w years to the horizon: a level last changed in the final w years is censored, not settled

    def result(self, started, reinstated, w=10):
        """What the control kept: the records, the started years at each level (2 h + 1, P) from the lowest, the years reversing, pounds reinstated (`reinstated` (T, P), the hook's), level changes, direction changes, the stable and settled years."""
        lv, sg = np.arange(-self.h, self.h + 1), np.sign(self.LEVEL)
        last, dirs = np.zeros(sg.shape[1], int), np.zeros(sg.shape[1], int)
        for t in range(sg.shape[0]):
            dirs += started[t] & (sg[t] != 0) & (last != 0) & (sg[t] != last)
            last = np.where(sg[t] != 0, sg[t], last)
        stable, settled = self.stable_year(started, w)
        return dict(level=self.LEVEL, band=self.BAND, runway=self.RUN, raw_runway=self.raw, reinstated=reinstated, levels=lv, years_at=np.array([(started & (self.LEVEL == v)).sum(axis=0) for v in lv]),
                    years_reversing=(started & (self.LEVEL < 0)).sum(axis=0), reinstated_total=reinstated.sum(axis=0), changes=(started[1:] & (self.LEVEL[1:] != self.LEVEL[:-1])).sum(axis=0), direction_changes=dirs,
                    stable_year=stable, settled_year=settled, w=w)


ORDERS = {'rate_first': ('rate', 'pace', 'threshold'), 'threshold_first': ('threshold', 'pace', 'rate'), 'pace_first': ('pace', 'threshold', 'rate'), 'together': None}   # 399c: which instrument acts at the earliest warning; the rest follow in the order shown


def staggered(order, pace, threshold, rate, s=10.0):
    """399c: the three instruments' settings (copies) with their bands (`r_low`, `r_high`) moved up by `s (2 - k)` years of runway for the instrument k-th in `order` (0 first): the first acts at the earliest warning, the last at the lowest runway; 'together' moves none.
    The instruments' own defaults are the bands before the move; a setting that is None (off) stays None. The same bands serve the way down (first in, first out)."""
    if order not in ORDERS:
        raise ValueError(f'order is one of {sorted(ORDERS)}, got {order!r}')
    rank = {} if ORDERS[order] is None else {n: s * (2 - k) for k, n in enumerate(ORDERS[order])}
    out = {}
    for n, c, d in (('pace', pace, COUNCIL), ('threshold', threshold, None), ('rate', rate, None)):
        if c is None:
            out[n] = None
            continue
        c = dict(c)
        lo, hi = c.get('r_low', d['r_low'] if d else 20.0), c.get('r_high', d['r_high'] if d else 40.0)
        out[n] = {**c, 'r_low': lo + rank.get(n, 0.0), 'r_high': hi + rank.get(n, 0.0)}
    return out
