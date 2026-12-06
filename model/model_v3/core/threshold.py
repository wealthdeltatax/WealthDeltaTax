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

PATHS = ('fixed', 'descending')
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
    if not (s['w_start'] >= 1.0 and s['years'] >= 1):
        raise ValueError('threshold_path needs w_start >= 1 and years >= 1')
    u = np.clip(np.arange(T) / s['years'], 0.0, 1.0)
    return np.exp(np.log(s['w_start']) * (1.0 - u) ** EXPONENT[s.get('shape', 'log_linear')])
