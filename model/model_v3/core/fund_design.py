"""
fund_design.py -- the capped fund with the excess released (model v3, brief 207c, `model-specs/swf-redesign.md` sections 2 to 5)
=================================================================================================================================
Layer L1 (architecture.md 5.1): numpy only, no project import; `revenue.revenue(design=...)` calls it. Off by default: `design=None` leaves `fund()` and every output untouched.
Flows are billions of pounds, real, arrays (T, P): year 1 to T down, path across. A receipt is positive.

A, the reserve unit: A1 the positive part of this year's net receipts; A2 its mean over the last `w` years (the `fund()` code today: `a_window` = 5);
A3 the mean annual refund over the last `w` years (`refund` is then needed, positive amounts). Targets: short S* = s A, or s_b times the largest refund of
the last 10 years (then the cap is S* + l A); long L* = l A; cap C = (s + l) A, with the optional ratchet C_t = max(C_{t-1} (1 - delta), C(A_t)).

The year (section 5): fund income on S and L; the net receipt joins S (a refund is paid from S; S below zero is a breach, recorded, never repaired);
what S holds above S* moves to L; the excess X = max(0, S + L - C) leaves the fund (the release, available for replacement the same year).
The fill year is the first year the cap is reached before release. `Lbar` is the mean of L at year end over the last `q` years (208c reads `release` and `Lbar`).
"""

from __future__ import annotations

import numpy as np

DEFAULT = dict(a='A2', w=5, s=3.0, l=3.0, s_b=None, q=3, delta=1.0)
STRESS = 10          # years over which the stress-year refund is the largest
TOL = 1e-9


def check(d):
    """The design with the defaults filled in; ValueError on a value outside the specification's options."""
    d = {**DEFAULT, **(d or {})}
    if d['a'] not in ('A1', 'A2', 'A3'):
        raise ValueError(f"A option {d['a']!r}: A1, A2 or A3")
    if d['w'] < 1 or d['q'] < 1 or d['s'] < 0 or d['l'] < 0 or not 0.0 < d['delta'] <= 1.0 or (d['s_b'] is not None and d['s_b'] < 0):
        raise ValueError(f'fund design out of range: {d}')
    return d


def rolling(x, n, fn='mean'):
    """Trailing mean (or max) of x (T, P) over the last n years, the window shorter at the start, the current year included."""
    T = x.shape[0]
    if fn == 'max':
        return np.array([x[max(0, t - n + 1):t + 1].max(axis=0) for t in range(T)])
    c = np.vstack([np.zeros((1, x.shape[1])), np.cumsum(x, axis=0)])
    i = np.arange(1, T + 1)[:, None]
    lo = np.maximum(0, i - n)
    return (c[i, np.arange(x.shape[1])] - c[lo, np.arange(x.shape[1])]) / (i - lo)


def reserve_unit(net, d, refund=None):
    """A_t (T, P) by the option of the design `d`."""
    d = check(d)
    if d['a'] == 'A3':
        if refund is None or not np.any(np.asarray(refund) > 0.0):
            raise ValueError('A3 needs a refund series with refunds in it (the household run under fixed class gains has no refund at any point: A = 0 would release the whole fund; use per-path market returns, paths on)')
        return rolling(np.maximum(np.asarray(refund, float), 0.0), int(d['w']))
    return rolling(np.maximum(net, 0.0), 1 if d['a'] == 'A1' else int(d['w']))


def stress_target(refund, s_b):
    """S* as `s_b` times the largest refund of the last STRESS years (T, P). No refund series, or one with no refund in it, is a ValueError: 207c set the target to zero silently."""
    if refund is None or not np.any(np.asarray(refund, float) > 0.0):
        raise ValueError('s_b needs a refund series with refunds in it (the household run under fixed class gains has no refund at any point; use per-path market returns, paths on)')
    return s_b * rolling(np.maximum(np.asarray(refund, float), 0.0), STRESS, 'max')


def mix_return(r, safe=None, safe_share=0.0):
    """The fund's return: `r` mixed with `safe` by `safe_share`, as `fund()` does."""
    r = np.asarray(r, float)
    if safe_share <= 0.0:
        return r
    if safe is None:
        raise ValueError('safe returns are needed when safe_share > 0')
    return (1.0 - safe_share) * r + safe_share * np.asarray(safe, float)


def capped_fund(net, r, design=None, refund=None, safe=None, safe_share=0.0, unfilled_after=90, led=None):
    """The capped fund, paths across (T, P). `net` the net receipts into the fund, `r` the asset return (a fraction; mixed with `safe` by `safe_share` as `fund()` does).
    Returns S (the short reserve), L, stock (S + L after release), A, S_target, L_target, cap, release, Lbar, fill (1-based, 0 never), srr_fill, unfilled, and per path
    the first year of two events (0 = none): breach (S cannot pay: S below zero) and below (S under its target after the fill), with the counts `breaches` and `cap_violations`."""
    if led is not None:
        raise ValueError('the fund design is not wired to the household ledger (207c): run it with led=None')
    d = check(design)
    net = np.asarray(net, float)
    T, P = net.shape
    r = mix_return(r, safe, safe_share)
    A = reserve_unit(net, d, refund)
    big = None if d['s_b'] is None else stress_target(refund, d['s_b'])
    z = lambda: np.zeros((T, P))
    S, L, stock, st, lt, cap, rel = z(), z(), z(), z(), z(), z(), z()
    Sp, Lp, cp = np.zeros(P), np.zeros(P), np.zeros(P)
    fill, srr_fill = np.zeros(P, int), np.zeros(P, int)
    ev = {k: np.zeros(P, int) for k in ('breach', 'below')}
    nb, nv = np.zeros(P, int), np.zeros(P, int)
    for t in range(T):
        st[t] = (d['s'] * A[t]) if big is None else big[t]
        lt[t] = d['l'] * A[t]
        c = st[t] + lt[t]
        live = A[t] > 0 if big is None else c > 0                                          # 351c B1: with s_b the S target does not depend on A
        cap[t] = c if d['delta'] >= 1.0 else np.maximum(cp * (1.0 - d['delta']), c)
        s2 = Sp * (1.0 + r[t]) + net[t]
        spill = np.maximum(s2 - st[t], 0.0)
        s3, l2 = s2 - spill, Lp * (1.0 + r[t]) + spill
        tot = s3 + l2
        done = fill > 0
        fill = np.where(~done & live & (cap[t] > 0) & (tot >= cap[t] - TOL), t + 1, fill)
        srr_fill = np.where((srr_fill == 0) & live & (s2 >= st[t] - TOL), t + 1, srr_fill)
        rel[t] = np.maximum(0.0, tot - cap[t])                                        # A = 0 (A1, a year of losses) means a cap of 0: the whole stock is released (the procyclicality of section 2)
        S[t], L[t] = s3, l2 - rel[t]
        stock[t] = S[t] + L[t]
        for name, m in (('breach', s2 < -TOL), ('below', done & (s3 < st[t] - TOL))):
            ev[name] = np.where((ev[name] == 0) & m, t + 1, ev[name])
        nb += s2 < -TOL
        nv += stock[t] > cap[t] + TOL
        Sp, Lp, cp = S[t], L[t], cap[t]
    return {'S': S, 'L': L, 'stock': stock, 'A': A, 'S_target': st, 'L_target': lt, 'cap': cap, 'release': rel, 'Lbar': rolling(L, int(d['q'])), 'rr': r,
            'fill': fill, 'srr_fill': srr_fill, 'unfilled': (fill == 0) | (fill > unfilled_after), 'breach_year': ev['breach'], 'below_year': ev['below'],
            'breaches': nb, 'cap_violations': nv, 'design': d}


def fund_view(f):
    """`capped_fund`'s result under `fund()`'s keys, so `revenue()` reads it unchanged: S the whole stock (income and growth), R the release, srr the short target,
    the failure events as `fund()` names them (ring: S below its target, insolvent: a refund S cannot pay). The reserves stay in `S_short` and `L`."""
    z = np.zeros_like(f['fill'])
    return {**f, 'S': f['stock'], 'S_short': f['S'], 'R': f['release'], 'srr': f['S_target'], 'ring_year': f['below_year'], 'insolvent_year': f['breach_year'], 'unmet_year': z}
