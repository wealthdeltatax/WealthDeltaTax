"""
schedule.py -- the marginal rate function tau(W)
================================================
Layer L1 (architecture.md 5.1). Imports numpy only; no project module. No file is read and nothing runs at
import (R8). No country appears here (R11): every number arrives as an argument.

The marginal rate on declared wealth W (pounds m, already deflated by the index factor, so W_min and k are
in base-year terms):

    logistic     tau(W) = tau_m / (1 + ((tau_m - tau_0) / tau_0) * exp(-k * (W - W_min)))
    logistic_ln  tau(W) = tau_m / (1 + ((tau_m - tau_0) / tau_0) * exp(-k * ln(W / W_min)))     k dimensionless

and tau(W) = 0 below W_min in both forms. tau(W_min) = tau_0 and tau rises to tau_m. The form is the one in
model v2 (`(tau_m - tau_0) / tau_0`); the ladder branch of v2 is not ported. RATES section 4 prints a different
form: a writing item, not a code question.

KNOTS (397c): a curve given by its rate at multiples of the threshold, joined by straight lines in ln(W / W_min): continuous, no steps. `knots_function(((1, r_0), (m_1, r_1), ...), W_min)`
(first multiple 1, then strictly increasing; rates in (0, 1], never falling: R10 and the 249c cap) is the rate on W >= W_min, 0 below, and the last rate beyond the last multiple. Equal rates are a flat
curve, which equals the logistic with tau_m = tau_0 to the last digit.

AREA (505c, lever `assessment_rule: area`): F(W) is the area under tau from W_min to W, 0 below W_min, so that the tax on a change of declared wealth is i x (F(W_new / i) - F(W_old / i)). `with_area(rate_fn, F, top)` hangs F and the
top rate on the rate callable, and the kernel reads them there; a rate_fn without them is taxed end-point (delta x rate at the new wealth), as before. F is exact for the linear logistic and for knots. `logistic_ln` has no closed form:
it is tabulated in u = ln(W / W_min) (five-point Gauss on each step, cubic Hermite between nodes, linear in W at the last rate beyond the table); the test holds it to 1e-9 relative.

CONVENTIONS (R6)
----------------
Arithmetic basis: tau is a rate on pounds, applied to a change in declared wealth by the kernel. Refund =
tau x loss lives in kernel.py. R10: a schedule is progressive when its marginal rate never falls as W rises;
`rate_function` checks this on a grid before it returns and raises on a draw that is not progressive.
"""

from __future__ import annotations

import numpy as np

FORMS = ('logistic', 'logistic_ln')
_GRID_POINTS = 801
_GRID_SPAN = 60.0          # the grid reaches W_min + 60/k (or W_min * exp(60/k)): far into the saturated tail
_MONO_TOL = 1e-12


def tau(W, k, tau_0, tau_m, W_min, form='logistic'):
    """Marginal rate on declared wealth W (scalar or array, pounds m). Returns an array shaped like W; 0 below W_min."""
    if form not in FORMS:
        raise ValueError(f'form must be one of {FORMS}, got {form!r}')
    W = np.asarray(W, dtype=float)
    above = W >= W_min
    if form == 'logistic':
        z = k * (np.where(above, W, W_min) - W_min)
    else:
        if W_min <= 0.0:
            raise ValueError("form 'logistic_ln' needs W_min > 0")
        z = k * np.log(np.where(above, W, W_min) / W_min)
    out = tau_m / (1.0 + ((tau_m - tau_0) / tau_0) * np.exp(-z))
    return np.where(above, out, 0.0)


def _grid(k, W_min, form):
    """Wealth grid from W_min into the saturated tail, in the units the form is logistic in."""
    span = _GRID_SPAN / max(abs(k), 1e-9)
    s = np.linspace(0.0, span, _GRID_POINTS)
    return W_min + s if form == 'logistic' else W_min * np.exp(s)


def rate_function(k, tau_0, tau_m, W_min, form='logistic'):
    """
    Validate one schedule draw and return the callable rate_fn(W) -> tau that the kernel takes.

    Raises ValueError on a draw that is not progressive (R10): the marginal rate, evaluated on a grid from W_min
    to the saturated tail, falls anywhere. Also raises on tau_0 <= 0 or a ceiling tau_m above 1, which the
    formula cannot represent as a rate.
    """
    if form not in FORMS:
        raise ValueError(f'form must be one of {FORMS}, got {form!r}')
    if not tau_0 > 0.0:
        raise ValueError(f'tau_0 must be > 0, got {tau_0!r}')
    if not tau_m <= 1.0:
        raise ValueError(f'tau_m must be <= 1, got {tau_m!r}')
    if form == 'logistic_ln' and not W_min > 0.0:
        raise ValueError("form 'logistic_ln' needs W_min > 0")
    t = tau(_grid(k, W_min, form), k, tau_0, tau_m, W_min, form)
    if np.any(np.diff(t) < -_MONO_TOL):
        raise ValueError(
            f'schedule is not progressive: the marginal rate falls (k={k}, tau_0={tau_0}, tau_m={tau_m}, form={form})')
    return lambda W: tau(W, k, tau_0, tau_m, W_min, form)


def knots_function(knots, W_min):
    """The callable rate_fn(W) -> tau of a curve given by knots ((multiple of W_min, rate), ...): linear in ln(W / W_min) between knots, flat beyond the last, 0 below W_min.
    Raises ValueError on a first multiple other than 1, multiples not strictly increasing, a rate not in (0, 1] (the 249c cap), a falling rate (R10) or W_min <= 0."""
    m, r = (np.array([k[i] for k in knots], dtype=float) for i in (0, 1))
    if not W_min > 0.0 or len(m) < 1 or m[0] != 1.0 or np.any(np.diff(m) <= 0.0):
        raise ValueError(f'knots need W_min > 0, a first multiple of 1 and strictly increasing multiples, got W_min {W_min!r}, multiples {m.tolist()}')
    if np.any(r <= 0.0) or np.any(r > 1.0) or np.any(np.diff(r) < -_MONO_TOL):
        raise ValueError(f'knot rates must lie in (0, 1] and never fall (R10, the 249c cap), got {r.tolist()}')
    lm = np.log(m)
    return lambda W: np.where(np.asarray(W, dtype=float) >= W_min, np.interp(np.log(np.maximum(np.asarray(W, dtype=float), W_min) / W_min), lm, r), 0.0)


_TABLE_STEPS = 16000       # logistic_ln area table: nodes in u = ln(W / W_min)
_TABLE_U = 40.0            # its furthest reach: W_min * e^40, far beyond any line's wealth


def with_area(rate_fn, area, top):
    """rate_fn carrying its area function F(W) and its top rate (505c): the kernel then taxes the area between the old and the new wealth."""
    f = lambda W: rate_fn(W)
    f.area, f.top = area, float(top)
    return f


def with_peak(rate_fn):
    """rate_fn marked for the peak rule (563c): the kernel charges a change at the rate of the higher of the old and new wealth."""
    f = lambda W: rate_fn(W)
    f.peak = True
    return f


def area_function(k, tau_0, tau_m, W_min, form='logistic'):
    """F(W), the integral of `tau` from W_min to W (0 below W_min), for a schedule `rate_function` accepts."""
    a = (tau_m - tau_0) / tau_0
    if form == 'logistic':
        def F(W):
            x = np.maximum(np.asarray(W, dtype=float) - W_min, 0.0)
            if k == 0.0:
                return tau_0 * x
            return tau_m * (x + (np.log1p(a * np.exp(-k * x)) - np.log1p(a)) / k)
        return F
    if form != 'logistic_ln':
        raise ValueError(f'form must be one of {FORMS}, got {form!r}')
    top_u = min(_GRID_SPAN / max(abs(k), 1e-9), _TABLE_U)
    h = top_u / _TABLE_STEPS
    dF = lambda u: W_min * np.exp(u) * tau_m / (1.0 + a * np.exp(-k * u))          # dF/du
    u = h * np.arange(_TABLE_STEPS + 1)
    x, wt = np.polynomial.legendre.leggauss(5)
    step = (dF(u[:-1, None] + 0.5 * h * (x + 1.0)) * wt).sum(axis=1) * 0.5 * h
    Fu, D = np.concatenate(([0.0], np.cumsum(step))), dF(u)
    W_top, r_top = W_min * np.exp(top_u), tau_m / (1.0 + a * np.exp(-k * top_u))

    def F(W):
        W = np.asarray(W, dtype=float)
        v = np.log(np.clip(W, W_min, W_top) / W_min)
        i = np.minimum((v / h).astype(int), _TABLE_STEPS - 1)
        s = v / h - i
        s2, s3 = s * s, s * s * s
        inside = ((2 * s3 - 3 * s2 + 1) * Fu[i] + (s3 - 2 * s2 + s) * h * D[i] + (3 * s2 - 2 * s3) * Fu[i + 1] + (s3 - s2) * h * D[i + 1])
        return inside + r_top * np.maximum(W - W_top, 0.0)
    return F


def knots_area(knots, W_min):
    """F(W) for a curve of `knots_function`, exact: on a segment tau = r + s (u - u_i) in u = ln(W / W_min), and the integral of tau e^u du is e^u (tau - s)."""
    m, r = (np.array([k[i] for k in knots], dtype=float) for i in (0, 1))
    u = np.log(m)
    s = np.append(np.diff(r) / np.diff(u), 0.0)                                    # flat beyond the last knot
    nodes = np.concatenate(([0.0], np.cumsum(m[1:] * (r[1:] - s[:-1]) - m[:-1] * (r[:-1] - s[:-1]))))

    def F(W):
        x = np.maximum(np.asarray(W, dtype=float) / W_min, 1.0)
        v = np.log(x)
        i = np.clip(np.searchsorted(u, v, side='right') - 1, 0, len(u) - 1)
        return W_min * (nodes[i] + x * (r[i] + s[i] * (v - u[i]) - s[i]) - m[i] * (r[i] - s[i]))
    return F
