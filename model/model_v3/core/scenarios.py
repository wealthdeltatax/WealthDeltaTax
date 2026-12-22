"""
scenarios.py -- resampled history, the named stresses and the fund-return shift (brief 480c, `results/479c-council-design/design.md` sections 3.2 and 3.3)
=========================================================================================================================================
Layer L1 (architecture.md 5.1). numpy only; the historical series arrive as arguments (R11). Every lever is off by default and then nothing here is called.

`path_resampling` (off, or the mean block length in years, at least 1): each path's market return and GDP growth are replaced, together, by a stationary block bootstrap of the historical pairs (the same year for both).
The pairs are the years of `returns.real_series` (117 of them): 1940 to 1946 have no return, are never drawn, and no block runs across the gap (a block that reaches the end of its segment wraps to that segment's first year).
A path's draw is keyed by the path it replaces (its first `KEY_YEARS` returns) and the block length, so it does not depend on the chunk, the horizon or the pass, and another seed of the run gives another draw.

`stress_scenario` (off, or a name): `X1-1929-yN`, `X1-2007-yN` (1929 to 1933, or 2007 to 2009, replayed from year N), `X2-yN` (the 20 consecutive historical years with the lowest mean return plus growth, from year N), `X3`
(308c's A3: every class gain and the fund's return 0.5% in years 20 to 59), `X4-1929-yN` (X1 under window n2 sync), `X5-yN` (X2 with window long sync, a fund return of 3.5% and council lag 3). The council sees none of them coming.
`fund_return_shift` (off, or percentage points): added to the fund's return path only (run 10's `r + shift`); households keep the drawn path, a stated limit.
"""

from __future__ import annotations

import hashlib
import re

import numpy as np

KEY_YEARS = 10
REPLAY = {'1929': (1929, 1933), '2007': (2007, 2009)}
LOW_YEARS = 20
STALL = (20, 59, 0.005)                     # 308c's A3: first year, last year (1-based), the gain
X5_RETURN_PCT, X5_LAG = 3.5, 3
NAME = re.compile(r'(?:X1-(1929|2007)-y(\d+))|(?:X2-y(\d+))|(X3)|(?:X4-(1929|2007)-y(\d+))|(?:X5-y(\d+))')
WINDOWS = {'X4': 'n2', 'X5': 'long'}        # design.md 3.1: W5 is n2 sync, W4 is long sync


def parse(name):
    """(kind, replay key or None, start year or None) of a stress name; ValueError outside the names."""
    m = NAME.fullmatch(name) if isinstance(name, str) else None
    if m is None:
        raise ValueError(f'stress_scenario is off, X1-1929-yN, X1-2007-yN, X2-yN, X3, X4-1929-yN, X4-2007-yN or X5-yN: {name!r}')
    k1, y1, y2, x3, k4, y4, y5 = m.groups()
    kind, key, year = ('X1', k1, y1) if k1 else ('X2', None, y2) if y2 else ('X3', None, None) if x3 else ('X4', k4, y4) if k4 else ('X5', None, y5)
    if year is not None and int(year) < 1:
        raise ValueError(f'stress_scenario: the start year is at least 1: {name!r}')
    return kind, key, None if year is None else int(year)


def expand(levers, mean_pct):
    """The levers with what X4 and X5 compose set (the window, and for X5 the fund's return and the council's lag); `levers` itself for any other value. A lever already set to something else is refused. `mean_pct`: the register's mean return."""
    name = levers.get('stress_scenario', 'off')
    if name == 'off' or parse(name)[0] not in WINDOWS:
        return levers
    kind = parse(name)[0]
    want = dict(assessment_window=WINDOWS[kind], window_base='overlay', window_stagger='sync', window_deferral=0, window_levy=0)
    if kind == 'X5':
        want['fund_return_shift'] = X5_RETURN_PCT - mean_pct
    clash = [k for k, v in want.items() if levers.get(k, 'off') not in ('off', v)]
    if clash:
        raise ValueError(f'stress_scenario {name} sets {sorted(want)}; already set otherwise: {clash}')
    out = {**levers, **want}
    if kind == 'X5':
        c = levers.get('council_control', 'off')
        if c == 'off' or c.get('lag', X5_LAG) != X5_LAG:
            raise ValueError(f'stress_scenario {name} is read at council lag {X5_LAG}: it needs council_control on, with lag {X5_LAG} or unset')
        out['council_control'] = {**c, 'lag': X5_LAG}
    return out


def shift_setting(levers):
    """None for `fund_return_shift` off, else the shift as a fraction."""
    v = levers.get('fund_return_shift', 'off')
    if v == 'off':
        return None
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not -20.0 <= v <= 20.0:
        raise ValueError(f'fund_return_shift is off or percentage points from -20 to 20: {v!r}')
    return v / 100.0


def low_window(years, r, gdp):
    """The index of the first of the `LOW_YEARS` consecutive calendar years with the lowest mean return plus growth."""
    s = r + gdp
    starts = [i for i in range(len(years) - LOW_YEARS + 1) if years[i + LOW_YEARS - 1] - years[i] == LOW_YEARS - 1]
    return min(starts, key=lambda i: s[i:i + LOW_YEARS].mean())


def setting(levers):
    """None with both path levers off, else dict(block, stress)."""
    block, name = levers.get('path_resampling', 'off'), levers.get('stress_scenario', 'off')
    if block == 'off' and name == 'off':
        return None
    if block != 'off' and (isinstance(block, bool) or not isinstance(block, (int, float)) or not block >= 1):
        raise ValueError(f'path_resampling is off or the mean block length in years, at least 1: {block!r}')
    if name != 'off':
        parse(name)
    return dict(block=None if block == 'off' else float(block), stress=None if name == 'off' else name)


def block_index(years, g, mean_block):
    """(T, P) indices into the historical pairs: a stationary block bootstrap, one draw per path of `g` (T, P), keyed by that path (the module's docstring)."""
    T, P = g.shape
    n = len(years)
    brk = np.flatnonzero(np.diff(years) != 1)
    first = np.repeat(np.r_[0, brk + 1], np.diff(np.r_[0, brk + 1, n]))
    last = np.repeat(np.r_[brk, n - 1], np.diff(np.r_[0, brk + 1, n]))
    u = np.empty((T, 2, P))
    for p in range(P):
        key = hashlib.sha256(np.ascontiguousarray(g[:KEY_YEARS, p], dtype=float).tobytes() + repr(float(mean_block)).encode()).digest()
        u[:, :, p] = np.random.default_rng(np.random.SeedSequence(int.from_bytes(key[:16], 'big'))).random((T, 2))
    out = np.empty((T, P), int)
    pos = (u[0, 1] * n).astype(int)
    for t in range(T):
        if t > 0:
            pos = np.where(u[t, 0] < 1.0 / mean_block, (u[t, 1] * n).astype(int), np.where(pos == last[pos], first[pos], pos + 1))
        out[t] = pos
    return out


def _replay(s):
    """(start year 0-based, indices into the pairs) of the stress's replayed years; None for none and for X3."""
    kind, key, year = parse(s['stress'])
    if kind == 'X3':
        return None
    if kind in ('X2', 'X5'):
        i = low_window(s['years'], s['r'], s['gdp'])
        return year - 1, np.arange(i, i + LOW_YEARS)
    lo, hi = REPLAY[key]
    idx = np.flatnonzero((s['years'] >= lo) & (s['years'] <= hi))
    if len(idx) != hi - lo + 1:
        raise ValueError(f'stress_scenario {s["stress"]}: the pack does not hold every year from {lo} to {hi}')
    return year - 1, idx


def paths(s, history, g, gdp_g):
    """(g, gdp_g) (T, P) under the setting `s`; the arrays as given for None. Years past the horizon are cut. `history()`: (years, real returns, GDP-per-head growth) of the usable years, fractions; called only when a lever is on."""
    if s is None:
        return g, gdp_g
    years, r, gdp = (np.asarray(v) for v in history())
    s = {**s, 'years': years, 'r': r, 'gdp': gdp}
    g, gdp_g = np.array(g, float), np.array(np.broadcast_to(gdp_g, np.shape(g)), float)
    if s['block'] is not None:
        i = block_index(s['years'], g, s['block'])
        g, gdp_g = s['r'][i], s['gdp'][i]
    if s['stress'] is not None:
        rep, T = _replay(s), g.shape[0]
        if rep is None:
            g[STALL[0] - 1:STALL[1]] = STALL[2]
        else:
            start, idx = rep
            idx = idx[:max(T - start, 0)]
            g[start:start + len(idx)], gdp_g[start:start + len(idx)] = s['r'][idx][:, None], s['gdp'][idx][:, None]
    return g, gdp_g


def hook(s, make):
    """`make` itself unless the stress holds the households' class gains (X3); else a maker whose hook gives every class that gain in the stall's years, as 308c's driver did. The untaxed path (`free`) is not stressed (a limit)."""
    if s is None or s['stress'] != 'X3':
        return make

    def stalled():
        h = make()
        if not getattr(h, 'household', False):
            raise ValueError('stress_scenario X3 needs the household arm')
        pre, gn, year = h.pre, h._gn, [0]

        def _pre(book, t, g):
            year[0] = t
            return pre(book, t, g)

        def _gn(g):
            out = gn(g)
            return {k: np.full_like(np.asarray(v, float), STALL[2]) for k, v in out.items()} if STALL[0] <= year[0] <= STALL[1] else out
        h.pre, h._gn = _pre, _gn
        return h
    return stalled
