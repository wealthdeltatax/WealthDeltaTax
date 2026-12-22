"""
threshold.py -- W_min(t): a threshold that descends over time (brief 298c)
===========================================================================
Layer L1 (architecture.md 5.1). Imports numpy only. No file is read and nothing runs at import (R8). No country appears here (R11).

The threshold in year t is W_min(t) = w_end x idx(t) x phase(t): the base's W_min (the end threshold, `threshold_ratio` times the median house price per adult), the index factor, and `phase`, the factor
that falls from `w_start` in year 1 to 1 after `years` years, and stays 1. Setting `threshold_path` (levers.json):

    path     'fixed' (default: phase = 1 in every year, today's model bit for bit) or 'descending'
    w_start  the start threshold as a multiple of the end threshold (10 million over 150 thousand is about 67)
    years    N, the years the threshold takes to reach the end value (year N + 1 is the end threshold)
    shape    'log_linear': ln phase falls in a straight line over the N years; 'slow_early': ln phase = ln(w_start) x (1 - u)^0.5, which stays high early and falls late; 'slow_late': the exponent is 2, a
             fast fall first and a slow end; u = (year - 1) / N, clipped to 0 to 1

CONVENTIONS (R6)
----------------
`phase` multiplies the index factor in the kernel's rate argument and the walk's payer test only. The income allowance keeps its own index factor. A line is a payer from the first year its wealth is at or above the
threshold; the kernel taxes the change in declared wealth since the last assessment (basis rebased every year), so a line that enters pays nothing on gains made while it was below the threshold and pays the
schedule's rate on the year's own change, in the year it enters. The schedule's anchor (tau_0) is W_min(t): a new payer starts at tau_0 whatever the start threshold.
"""

from __future__ import annotations

import numpy as np

PATHS = ('fixed', 'descending', 'triggered', 'controlled')
CONTROL = dict(w_start=4.0, w_low=0.5, steps=6, start=1.0, r_low=20.0, r_high=40.0, lag=0, ewma=1, dwell=0, up=True, max_passes=60)   # 386c: the council's threshold control (below)
CALENDAR = dict(years=None, slow=0, fast=2)                                       # 482c: 'controlled' on a calendar (`years` None: off, the 386c ladder): the calendar years a council year moves when it slows or hurries
INDEXES = ('gdp_pc', 'asset', 'none')                                             # 424c: what W_min(t) moves with; the income allowance keeps GDP per head under 'asset'
TOL = 1e-9
EXPONENT = {'log_linear': 1.0, 'slow_early': 0.5, 'slow_late': 2.0}


def setting(levers):
    """The lever file's threshold path: None for 'fixed' with the default index (a run and its record are as before), else the dict (424c: 'fixed' with another `index` is a carrier of the index alone)."""
    s = levers.get('threshold_path') or {}
    index(s, 'gdp_pc')
    return None if s.get('path', 'fixed') == 'fixed' and s.get('index', 'gdp_pc') == 'gdp_pc' else dict(s)


def index(s, default='gdp_pc'):
    """424c: the threshold's index in a `threshold_path` dict: 'gdp_pc' (W_min moves with GDP per head, the default), 'asset' (with the lines' mean wealth per adult at the start of the year, read from the walk; the household arm) or 'none' (held in pounds, the allowance too)."""
    v = (s or {}).get('index', default)
    if v not in INDEXES:
        raise ValueError(f"threshold_path index must be one of {INDEXES}, not {v!r}")
    return v


def phase(T, s=None):
    """(T,) the factor on the end threshold in years 1 to T: ones for None or 'fixed'."""
    if not s or s.get('path', 'fixed') == 'fixed':                             # (a rate-multiplier carrier, 399c, has the path 'fixed' and the key `mu`)
        return np.ones(T)
    if s['path'] not in PATHS or s.get('shape', 'log_linear') not in EXPONENT:
        raise ValueError(f"threshold_path needs path in {PATHS} and shape in {tuple(EXPONENT)}, got {s!r}")
    if s['path'] == 'controlled':
        c = control(s)
        return ladder_phase_c(T, c, s.get('k')) if c['years'] is None else calendar_phase(T, c, s.get('k'))
    if not (s['w_start'] >= 1.0 and (s['path'] == 'triggered' or s['years'] >= 1)):
        raise ValueError('threshold_path needs w_start >= 1 and years >= 1')
    if s['path'] == 'triggered':
        return ladder_phase(T, s)
    u = np.clip(np.arange(T) / s['years'], 0.0, 1.0)
    return np.exp(np.log(s['w_start']) * (1.0 - u) ** EXPONENT[s.get('shape', 'log_linear')])


def ladder(s):
    """(steps + 1,) the triggered rule's phase at each level: ln w_i = ln(w_start) x (1 - i / steps)^e (317c); level `steps` is 1, the end threshold."""
    if s.get('path') == 'controlled':
        c = control(s)                                                         # 386c: the output code reads the multiple of a level through `ladder`, whatever the path
        return ladder_c(c) if c['years'] is None else calendar(np.arange(c['years'] + 1), c)   # 482c: a level is a calendar position
    n = int(s.get('steps', 14))
    if n < 1 or int(s.get('dwell', 1)) < 1:
        raise ValueError('triggered threshold needs steps >= 1 and dwell >= 1')
    return np.exp(np.log(s['w_start']) * (1.0 - np.arange(n + 1) / n) ** EXPONENT[s.get('shape', 'log_linear')])


def control(s):
    """386c: the 'controlled' path's settings with the defaults filled in; ValueError outside the options. `w_start` the highest multiple of the end threshold (level 0), `w_low` the lowest (level `steps`), `start` the multiple at launch (snapped to the nearest level),
    `r_low` and `r_high` the runway (years) at or under which the level rises one step (a lower threshold) and at or over which it falls one (up False: never), `lag` and `ewma` the lateness and smoothing of the runway read, `dwell` the years held after a direction change."""
    if set(s) - set(CONTROL) - set(CALENDAR) - {'path', 'shape', 'k', 'raw_runway', 'mu', 'index'}:
        raise ValueError(f"threshold_path 'controlled' keys are {sorted(CONTROL)} and {sorted(CALENDAR)}, got {sorted(s)}")
    c = {**CONTROL, **CALENDAR, **s}
    whole = lambda v, lo: isinstance(v, int) and not isinstance(v, bool) and v >= lo
    if not (whole(c['steps'], 1) and whole(c['lag'], 0) and whole(c['ewma'], 1) and whole(c['dwell'], 0) and whole(c['max_passes'], 1) and isinstance(c['up'], bool)):
        raise ValueError(f"threshold_path 'controlled': steps, ewma and max_passes at least one, lag and dwell not negative (whole numbers), up true or false: {c!r}")
    if c['years'] is None:
        if any(c[x] != CALENDAR[x] for x in ('slow', 'fast')):                     # (the filled dict passes again)
            raise ValueError(f"threshold_path 'controlled': slow and fast need years: {c!r}")
    elif not (whole(c['years'], 1) and whole(c['slow'], 0) and c['slow'] <= 1 and whole(c['fast'], 1) and c.get('shape', 'log_linear') in EXPONENT and c['w_start'] >= 1
              and all(c[x] == CONTROL[x] for x in ('w_low', 'steps', 'start'))):
        raise ValueError(f"threshold_path 'controlled' with years: years and fast whole numbers of at least one, slow 0 or 1, a known shape, w_start at least 1, and no w_low, steps or start (the ladder's): {c!r}")
    if not (c['w_low'] > 0 and c['w_low'] <= c['start'] <= c['w_start'] and 0 < c['r_low'] < c['r_high']):
        raise ValueError(f"threshold_path 'controlled': 0 < w_low <= start <= w_start and 0 < r_low < r_high: {c!r}")
    return c


def ladder_c(c):
    """(steps + 1,) the multiples of the end threshold at each level of the controlled ladder: ln w_i = ln w_low + (ln w_start - ln w_low) (1 - i / steps); level 0 the highest threshold."""
    n = c['steps']
    return np.exp(np.log(c['w_low']) + (np.log(c['w_start']) - np.log(c['w_low'])) * (1.0 - np.arange(n + 1) / n))


def start_level(c):
    """The ladder's level nearest `start` (in logs)."""
    return int(np.abs(np.log(ladder_c(c)) - np.log(c['start'])).argmin())


def control_levels(raw, started, c, k0=None):
    """386c: the levels k (T, P) the control gives on the observed runway `raw` (T, P: the pace control's unlagged runway) and `started` (T, P: the cuts have begun). The level of year t reads only the series through year t - 1 (the walk comes before the year's waterfall),
    `lag` years late, smoothed (EWMA of length `ewma`), and only once the cuts have started; before it the level is the start level. A smoothed runway at or under `r_low` lowers the threshold one step (level + 1), at or over `r_high` raises it one (level - 1, if `up`),
    between them it holds (`k0`: the level at launch, the start level when None); a move in the direction against the last move is a direction change and the level is then held `dwell` years. Returns (k, pending): `pending` (T, P) the move the rule wanted after the ladder's ends (-1, 0, 1), a year with one is not at rest.
    482c, `years` set: k is the calendar position (0: w_start; `years`: the end threshold, where it stays). Each year adds 1 (the calendar), `slow` when the runway is at or over `r_high` (`up` false: never) or `fast` when at or under `r_low`; before the cuts start and in a dwell the calendar runs. It never goes back. `pending` is -1 (slow), 0 or 1 (hurry)."""
    T, P = raw.shape
    cal = c.get('years') is not None
    n, a = c['years'] if cal else c['steps'], 2.0 / (c['ewma'] + 1.0)
    cur, sm, have = np.full(P, 0 if cal else start_level(c) if k0 is None else k0), np.zeros(P), np.zeros(P, bool)
    last_dir, last_change = np.zeros(P, int), np.full(P, -10 ** 6)
    k, pending = np.zeros((T, P), int), np.zeros((T, P), int)
    k[0] = cur
    for t in range(1, T):
        i = t - 1 - c['lag']
        live = started[t - 1] & (i >= 0)
        seen = raw[max(i, 0)]
        sm = np.where(live & ~have, seen, np.where(live, sm + a * (seen - sm), sm))
        have = have | live
        want = np.where(live, np.where(sm <= c['r_low'], 1, np.where(sm >= c['r_high'], -1 if c['up'] else 0, 0)), 0)
        want = np.where(cur >= n if cal else (cur + want < 0) | (cur + want > n), 0, want)
        pending[t] = want
        go = np.where((want != 0) & (t - last_change <= c['dwell']), 0, want)
        flip = (go != 0) & (last_dir != 0) & (go != last_dir)
        last_change, last_dir = np.where(flip, t, last_change), np.where(go != 0, go, last_dir)
        cur = np.minimum(cur + np.where(go > 0, c['fast'], np.where(go < 0, c['slow'], 1)), n) if cal else cur + go
        k[t] = cur
    return k, pending


def stable_years(ok, lvl, w=10):
    """(stable, settled) (P,) 1-based years, 0 right-censored (the rule of council.Control.stable_year): `ok` (T, P) a year at rest, `lvl` (T, P) the joint level (pace and threshold). Stable from T: w consecutive years from T, one level, ok. Settled from T: ok and one level in every year to the horizon, at least w years of it."""
    T, P = ok.shape
    run, stable = np.zeros(P, int), np.zeros(P, int)
    for t in range(T):
        same = ok[t] & ok[t - 1] & (lvl[t] == lvl[t - 1]) if t > 0 else np.zeros(P, bool)
        run = np.where(same, run + 1, np.where(ok[t], 1, 0))
        stable = np.where((stable == 0) & (run >= w), t + 2 - w, stable)
    bad = ~ok
    bad[:-1] |= lvl[1:] != lvl[:-1]
    last = np.where(bad.any(axis=0), T - 1 - bad[::-1].argmax(axis=0), -1)
    return stable, np.where(last + 2 <= T - w + 1, last + 2, 0)


RATE = dict(m_lo=1.0, m_hi='cap', steps=6, r_low=20.0, r_high=40.0, lag=0, ewma=1, dwell=0, up=True, max_passes=60)   # 399c: the council's rate multiplier (below); m_lo 1.0 since the guru's ruling of 2026-12-14: the rate only rises (m_lo 0.75 is the old range)


def rate_setting(levers):
    """The lever file's rate control: None for 'off' (a run is as before), else the dict."""
    s = levers.get('rate_control', 'off')
    return None if s == 'off' else dict(s)


def rate_control(s, top=1.0):
    """399c: the rate control's settings with the defaults filled in. The multiplier m scales the schedule's rate (kept at or under 1, the 249c cap): `m_lo` the lowest (level 0), `m_hi` the highest (level `steps`; 'cap': 1 / the top rate `top`, so that the top rate reaches 1.0), launch at exactly 1 (steps // 2 levels below it, the rest above);
    the other keys are the threshold control's (`r_low` and `r_high` the runway at or under which the level rises, a higher rate, and at or over which it falls; `up` false: never falls). ValueError outside the options."""
    if set(s) - set(RATE):
        raise ValueError(f"rate_control keys are {sorted(RATE)}, got {sorted(s)}")
    c = {**RATE, **s}
    c['m_hi'] = 1.0 / top if c['m_hi'] == 'cap' else c['m_hi']
    whole = lambda v, lo: isinstance(v, int) and not isinstance(v, bool) and v >= lo
    if not (whole(c['steps'], 2) and whole(c['lag'], 0) and whole(c['ewma'], 1) and whole(c['dwell'], 0) and whole(c['max_passes'], 1) and isinstance(c['up'], bool)):
        raise ValueError(f"rate_control: steps at least two, ewma and max_passes at least one, lag and dwell not negative (whole numbers), up true or false: {c!r}")
    if not (0 < c['m_lo'] <= 1.0 <= c['m_hi'] and 0 < c['r_low'] < c['r_high']):
        raise ValueError(f"rate_control: 0 < m_lo <= 1 <= m_hi and 0 < r_low < r_high: {c!r}")
    return c


def rate_ladder(c):
    """(steps + 1,) the multiples at each level: geometric from m_lo up to exactly 1 at level `rate_start`, then up to m_hi."""
    n_dn = c['steps'] // 2
    return np.concatenate([np.geomspace(c['m_lo'], 1.0, n_dn + 1)[:-1], np.geomspace(1.0, c['m_hi'], c['steps'] - n_dn + 1)])


def rate_start(c):
    """The level at launch: the one whose multiple is 1."""
    return c['steps'] // 2


def mult(s):
    """(T, P) the rate multiplier a pass carries (399c), or None."""
    return None if not s or s.get('mu') is None else np.asarray(s['mu'], float)


def ladder_phase_c(T, c, k=None):
    """(T,) the start level's multiple in every year when the setting holds no levels, else (T, P) the ladder at the path's level."""
    lad = ladder_c(c)
    return np.full(T, lad[start_level(c)]) if k is None else lad[np.asarray(k)]


def ladder_phase(T, s):
    """(T,) the staircase calendar (every condition met, one step each `dwell` years; the limit of the rule) when the setting holds no levels `k`, else (T, P): the ladder at the path's level in each year."""
    lad = ladder(s)
    k = s.get('k')
    if k is None:
        return lad[np.minimum(np.arange(T) // int(s.get('dwell', 1)), len(lad) - 1)]
    return lad[np.asarray(k)]


def levels(s, phi, ratio):
    """317c: the levels k (T, P) the rule gives on the state of a run, and `wait` (T, P) the bits of the conditions that failed in a year a step was due to be taken (1: milestone a, 2: fund floor b, 4: dwell c; 0 a step or the end).
    The step in year t reads the end of year t - 1: `phi` (T, P) the share of the six replaced, `ratio` (T, P) the fund over its liabilities (inf: no liability). Level k steps to k + 1 when phi >= milestone x k / steps, ratio >= floor and `dwell` years have
    passed since the last step (the first step waits dwell years from year 1)."""
    n, d, m, f = int(s.get('steps', 14)), int(s.get('dwell', 1)), float(s.get('milestone', 1.0)), float(s.get('floor', 0.0))
    T, P = phi.shape
    k, wait, cur, last = np.zeros((T, P), int), np.zeros((T, P), int), np.zeros(P, int), np.ones(P, int)
    for t in range(1, T + 1):
        a = np.ones(P, bool) if t == 1 else phi[t - 2] >= m * cur / n - TOL
        b = np.ones(P, bool) if t == 1 else ratio[t - 2] >= f - TOL
        c = (t - last) >= d
        go = a & b & c & (cur < n)
        wait[t - 1] = np.where((cur < n) & ~go, (~a) * 1 + (~b) * 2 + (~c) * 4, 0)
        cur, last = cur + go, np.where(go, t, last)
        k[t - 1] = cur
    return k, wait


def calendar(pos, c):
    """482c: the multiple of the end threshold at the calendar positions `pos` (0: w_start; `years` and past it: 1), by `shape`."""
    u = np.clip(np.asarray(pos) / c['years'], 0.0, 1.0)
    return np.exp(np.log(c['w_start']) * (1.0 - u) ** EXPONENT[c.get('shape', 'log_linear')])


def calendar_phase(T, c, k=None):
    """482c: (T,) the plain calendar (the 'descending' path: a council that never acts) when the setting holds no positions, else (T, P) the calendar at each path's position."""
    return calendar(np.arange(T) if k is None else k, c)


def pass0_levels(T, c):
    """The levels pass 0 walks, to compare the first pass with: the ladder's start level, or (482c) the calendar's positions (T, 1)."""
    return start_level(c) if c['years'] is None else np.minimum(np.arange(T), c['years'])[:, None]


def row(ph, i, L, V=1):
    """The walk's factor in year i + 1: the scalar of a (T,) phase, or a path's value on each of its L lines (tiled over V phases) for a (T, P) one."""
    return ph[i] if ph.ndim == 1 else np.tile(np.repeat(ph[i], L), V)


def phase_levels(T, s):
    """(T,) the staircase calendar's levels: the pass-0 reference the first pass is compared with."""
    return np.minimum(np.arange(T) // int(s.get('dwell', 1)), int(s.get('steps', 14)))[:, None]
