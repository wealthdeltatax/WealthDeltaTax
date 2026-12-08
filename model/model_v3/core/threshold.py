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

PATHS = ('fixed', 'descending', 'triggered')
TOL = 1e-9
EXPONENT = {'log_linear': 1.0, 'slow_early': 0.5, 'slow_late': 2.0}


def setting(levers):
    """The lever file's threshold path: None for 'fixed' (a run and its record are as before), else the dict."""
    s = levers.get('threshold_path') or {}
    return None if s.get('path', 'fixed') == 'fixed' else dict(s)


def phase(T, s=None):
    """(T,) the factor on the end threshold in years 1 to T: ones for None or 'fixed'."""
    if not s or s.get('path', 'fixed') == 'fixed':
        return np.ones(T)
    if s['path'] not in PATHS or s.get('shape', 'log_linear') not in EXPONENT:
        raise ValueError(f"threshold_path needs path in {PATHS} and shape in {tuple(EXPONENT)}, got {s!r}")
    if not (s['w_start'] >= 1.0 and (s['path'] == 'triggered' or s['years'] >= 1)):
        raise ValueError('threshold_path needs w_start >= 1 and years >= 1')
    if s['path'] == 'triggered':
        return ladder_phase(T, s)
    u = np.clip(np.arange(T) / s['years'], 0.0, 1.0)
    return np.exp(np.log(s['w_start']) * (1.0 - u) ** EXPONENT[s.get('shape', 'log_linear')])


def ladder(s):
    """(steps + 1,) the triggered rule's phase at each level: ln w_i = ln(w_start) x (1 - i / steps)^e (317c); level `steps` is 1, the end threshold."""
    n = int(s.get('steps', 14))
    if n < 1 or int(s.get('dwell', 1)) < 1:
        raise ValueError('triggered threshold needs steps >= 1 and dwell >= 1')
    return np.exp(np.log(s['w_start']) * (1.0 - np.arange(n + 1) / n) ** EXPONENT[s.get('shape', 'log_linear')])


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


def row(ph, i, L, V=1):
    """The walk's factor in year i + 1: the scalar of a (T,) phase, or a path's value on each of its L lines (tiled over V phases) for a (T, P) one."""
    return ph[i] if ph.ndim == 1 else np.tile(np.repeat(ph[i], L), V)


def phase_levels(T, s):
    """(T,) the staircase calendar's levels: the pass-0 reference the first pass is compared with."""
    return np.minimum(np.arange(T) // int(s.get('dwell', 1)), int(s.get('steps', 14)))[:, None]
