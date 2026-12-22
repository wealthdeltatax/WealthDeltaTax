"""
council_policy.py -- the council's funding level, target forms, priority rule and release (brief 481c, `results/479c-council-design/design.md` sections 2.1 to 2.3)
================================================================================================================================================================
Layer L0.5 (numpy only, no project import). Off by default (levers `council_policy`, `council_target`, `fund_release`): `replacement.Replacement` builds a `Policy` only when `council_policy` is on, and every number is as before without it.

SIGNAL   z = F / F_target, F = S + L, the mean of the last `mean` years (3) up to the year, read `lag` years late (the pace council's lag); 1 (neutral) before there is one.
TARGET   T0 (lever off): none, the runway only.  T1: m years of (D + the next steps), never below s x A (s None: the run's S*).  T2: k x F* on the completed plan, F* = max(D_full - T, 0) / p (T the mean gross net flow and p the mean median r - g
         less the running cost, floor RG_MIN, both over the last `mean` years), never below T1 at m = 10.  Causal: no year after the one observed is read.
STATE    strain: z < 1 - band, or the runway under r_low.  surplus: not strain and z > 1 + band (T0: the runway at or over r_high).  Neither: the pace follows the runway band, nothing else moves.
RULE     one instrument acts in a year, once the cuts have started. Strain: pause; then the threshold down, the rate up, the levy up, one step each; with none left, reinstate. Surplus: the levy back first; fast: the pace one level up, at the top release
         above the target, once all is retired lower the rate and then slow the threshold's fall; light: lower the rate, slow the threshold's fall, then the pace. A year after a tier-1 event (L paid a refund) the pace pauses at once.
         After a reversal of direction nothing moves for `dwell` years. With no target and no other instrument the rule changes nothing: it is the pace council bit for bit.
Instrument levels (rate, threshold, levy) set in year t are in force from year t + 1. The rate and the threshold act on the walk: the runner feeds `RATE` and `THR` to its next pass (runner.py `_controlled`). Arrays (T, P).
"""

from __future__ import annotations

import numpy as np

POLICIES = ('fast', 'light')
DEFAULT = dict(policy='fast', rate_floor=0.75, band=0.2, dwell=3, x_max=None)
TARGET = dict(m=10, s=None, form='T1', k=1.0, mean=3)
RG_MIN = 0.01                                                                                # as fund_gap.RG_MIN (core modules of one layer do not import each other; a test checks they agree)
TOL = 1e-9

_num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
_whole = lambda x, lo: isinstance(x, int) and not isinstance(x, bool) and x >= lo


def setting(levers):
    """None for `council_policy` off; else dict(policy, rate_floor, band, dwell, x_max, target, release) from the three levers. ValueError outside the options."""
    v, tg, rel = levers.get('council_policy', 'off'), levers.get('council_target', 'off'), levers.get('fund_release', 0)
    if v == 'off':
        if tg != 'off' or rel != 0:
            raise ValueError('council_target and fund_release need council_policy')
        return None
    if not isinstance(v, dict) or set(v) - set(DEFAULT):
        raise ValueError(f'council_policy is off or a dict with keys among {sorted(DEFAULT)}, got {v!r}')
    c = {**DEFAULT, **v}
    if not (c['policy'] in POLICIES and _num(c['rate_floor']) and 0 < c['rate_floor'] <= 1 and _num(c['band']) and 0 <= c['band'] < 1 and _whole(c['dwell'], 0) and (c['x_max'] is None or (_num(c['x_max']) and 0 < c['x_max'] <= 1))):
        raise ValueError(f'council_policy: policy one of {POLICIES}, rate_floor in (0, 1], band in [0, 1), dwell a whole number from 0, x_max in (0, 1]: {c!r}')
    if tg != 'off':
        if not isinstance(tg, dict) or set(tg) - set(TARGET):
            raise ValueError(f'council_target is off (T0) or a dict with keys among {sorted(TARGET)}, got {tg!r}')
        tg = {**TARGET, **tg}
        if not (tg['form'] in ('T1', 'T2') and _whole(tg['m'], 1) and _num(tg['k']) and tg['k'] > 0 and (tg['s'] is None or (_num(tg['s']) and tg['s'] > 0)) and _whole(tg['mean'], 1)):
            raise ValueError(f'council_target: form T1 or T2; m and mean whole numbers from 1; k and s above 0: {tg!r}')
    if not (_num(rel) and 0 <= rel <= 1):
        raise ValueError(f'fund_release is a share of the excess above the target, 0 (off) to 1: {rel!r}')
    if rel and tg == 'off':
        raise ValueError('fund_release releases the excess above the target: it needs council_target')
    return {**c, 'target': None if tg == 'off' else tg, 'release': float(rel)}


class Policy:
    """The rule's state and records. `spec` is `setting`'s dict plus the instruments the run has: `rate` as (steps, start level) or None, `thr` as (top, start level, may fall back) or, on 482c's calendar, (years, 0, may slow, (slow, fast)) with the level a calendar position, `levy` true or false."""

    def __init__(self, spec, T, P, lag):
        self.s, self.lag = spec, lag
        self.rate, self.thr, self.levy, self.target, self.share = spec.get('rate'), spec.get('thr'), bool(spec.get('levy')), spec['target'], spec['release']
        self.active = bool(self.target or self.rate or self.thr or self.levy or self.share)
        z = lambda v=0, d=float: np.full((T, P), v, d)
        self.Z, self.F, self.GOAL, self.SEEN = z(1.0), z(), z(), z(1.0)
        self.RATE, self.THR, self.LEVY = z(self.rate[1] if self.rate else 0, int), z(self.thr[1] if self.thr else 0, int), z(0, int)
        self.MODE, self.REL = z(0, int), z(False, bool)
        self.rate_k, self.thr_k = self.RATE[0].copy(), self.THR[0].copy()
        self.levy_k, self.levy_max = np.zeros(P, int), 0                                      # the waterfall's levy hook sets `levy_max` (the top-up's highest level)
        self.last_dir, self.turned, self.failed, self.fail_year = np.zeros(P, int), np.full(P, -10 ** 6), np.zeros(P, bool), np.full(P, -10 ** 6)
        self.flow, self.gap = [], []

    def see(self, t, S, L, D, delta, full, A, St, net, r, gdp, o, failed):
        """The year's observation, before the council acts: S, L, the replaced revenue D, the next steps `delta`, the completed plan `full`, the reserve unit A, S*, the gross net flow `net` (P,), the returns and GDP up to year t (t + 1, P),
        the running cost `o` (basis points) and `failed` (P,): L paid a refund, or one was left unpaid, last year."""
        self.failed = failed
        self.fail_year = np.where(failed, t - 1, self.fail_year)
        self.F[t] = S + L
        if not self.target:
            return
        c, k = self.target, self.target['mean']
        floor = St if c['s'] is None else c['s'] * A
        cover = lambda m: np.maximum(m * (D + delta), floor)
        if c['form'] == 'T1':
            goal = cover(c['m'])
        else:
            self.flow = (self.flow + [net])[-k:]
            g = np.median(gdp[t] / gdp[t - 1] - 1.0) if t > 0 else np.nan
            self.gap = (self.gap + [np.median(r[t]) - g])[-k:]
            p = RG_MIN if np.isnan(self.gap).all() else max(float(np.nanmean(self.gap)) - o / 1e4, RG_MIN)
            goal = np.maximum(c['k'] * np.maximum(full - sum(self.flow) / len(self.flow), 0.0) / p, cover(10))
        self.GOAL[t] = goal
        lo = max(0, t - k + 1)
        mean = self.F[lo].copy()
        for row in self.F[lo + 1:t + 1]:
            mean = mean + row                                                                 # row by row: a path alone equals the same path in a batch
        self.Z[t] = np.where(goal > TOL, mean / (t + 1 - lo) / np.where(goal > TOL, goal, 1.0), 1.0)

    def decide(self, t, j, run, lo, hi, h, prev, started, done):
        """(P,) the pace level of year t: `j` the runway band's level, `run` the runway the council read, `lo`, `hi` its band, `h` the top level, `prev` last year's level, `started` and `done` (all retired). Moves at most one other instrument."""
        self.RATE[t], self.THR[t], self.LEVY[t] = self.rate_k, self.thr_k, self.levy_k
        z = self.Z[t - self.lag] if t >= self.lag else np.ones(j.shape)
        self.SEEN[t] = z
        if not self.active:
            return j
        c, band = self.s, self.s['band']
        strain = started & ((run < lo) | (z < 1.0 - band if self.target else False))
        surplus = started & ~strain & ((z > 1.0 + band) if self.target else (run >= hi))
        t1 = started & self.failed
        locked = (t - self.turned <= c['dwell']) & ~t1
        tight, loose = (strain | t1) & ~locked, surplus & ~t1 & ~locked
        out = j.copy()
        out = np.where(locked & started & (self.last_dir > 0), np.minimum(j, 0), out)
        out = np.where(t1, np.minimum(j, 0), out)
        # strain: one of pause, threshold, rate, levy, reinstatement
        act = tight & ~t1
        pause = act & (prev > 0)
        act = act & ~pause
        cal = self.thr[3] if self.thr and len(self.thr) > 3 else None                  # 482c: the calendar's (slow, fast) years a council year moves
        go_thr = act & (self.thr_k < self.thr[0]) if self.thr else np.zeros(j.shape, bool)
        act = act & ~go_thr
        go_rate = act & (self.rate_k < self.rate[0]) if self.rate else np.zeros(j.shape, bool)
        act = act & ~go_rate
        go_levy = act & (self.levy_k < self.levy_max) if self.levy else np.zeros(j.shape, bool)
        back = act & ~go_levy
        out = np.where(pause | go_thr | go_rate | go_levy, 0, out)
        out = np.where(back, np.minimum(j, -1), out)
        self.rate_k, self.levy_k = self.rate_k + go_rate, self.levy_k + go_levy
        if not cal:
            self.thr_k = self.thr_k + go_thr
        # surplus
        up = np.maximum(j, np.minimum(prev + 1, h))
        act = loose.copy()
        off_levy = act & (self.levy_k > 0)
        act = act & ~off_levy
        rate_ok = self.rate_k > 0 if self.rate else np.zeros(j.shape, bool)
        thr_ok = ((self.thr_k < self.thr[0]) if cal else (self.thr_k > 0)) if self.thr and self.thr[2] else np.zeros(j.shape, bool)
        none = np.zeros(j.shape, bool)
        if c['policy'] == 'fast':
            release = act & ~done & (prev >= h) & (self.share > 0)
            down_rate = act & done & rate_ok
            slow = act & done & ~rate_ok & thr_ok
            out = np.where(off_levy, j, np.where(act, up, out))
        else:
            release = none
            down_rate = act & rate_ok
            slow = act & ~rate_ok & thr_ok
            out = np.where(off_levy | down_rate | slow, np.minimum(j, 0), np.where(act, up, out))
        self.levy_k, self.rate_k = self.levy_k - off_levy, self.rate_k - down_rate
        if not cal:
            self.thr_k = self.thr_k - slow
        self.REL[t] = release
        if cal:                                                                            # 482c: the calendar runs every year; the council only slows or hurries it, never back
            self.thr_k = np.minimum(self.thr_k + np.where(go_thr, cal[1], np.where(slow, cal[0], 1)), self.thr[0])
        d = np.where(tight, 1, np.where(loose, -1, 0))
        flip = (d != 0) & (self.last_dir != 0) & (d != self.last_dir)
        self.turned, self.last_dir = np.where(flip, t, self.turned), np.where(d != 0, d, self.last_dir)
        self.MODE[t] = d
        return out

    def release_hook(self):
        """The year-end hook (waterfall): the share of the excess of S + L above the target buys cuts, L never under L*; only in a year the rule chose it, and not within `dwell` years of a tier-1 event."""
        cut = np.zeros(self.Z.shape)

        def year(t, y):
            ok = self.REL[t] & (y.S >= y.Snt - TOL) & (t - self.fail_year > self.s['dwell'])
            X = np.minimum(self.share * np.maximum(y.S + y.L - self.GOAL[t], 0.0), np.maximum(y.L - y.Lt, 0.0))
            X = np.minimum(X, np.maximum(y.S + y.L - y.council.floor(t) - y.U - y.Uo - y.Dq, 0.0))
            cut[t] = y.council.cap_cut(t, np.where(ok, X, 0.0), council_ok=True)[0]
            return dict(L=y.L - cut[t])
        year.name, year.at, year.out = 'council_release', 'release', lambda: dict(release_cut=cut)
        return year

    def result(self):
        """The records: z (as seen), the target, the direction of the year's action, the instrument levels in force and the release years."""
        out = dict(z=self.SEEN, target=self.GOAL, mode=self.MODE, levy_level=self.LEVY, released=self.REL)
        return {**out, **({'rate_level': self.RATE} if self.rate else {}), **({'thr_level': self.THR} if self.thr else {})}
