"""311c: the break-even of an assumed effect. (Targets changed after the first study run, author 2026-12-08: the base six already take 40 years in (a) and 21 in (b), so "50 and 25 years" were met at base. The targets are now the size that
saves 5 and 10 years on the six's median against the base (from the start year and by calendar year), the size at which the nine's never-finish share falls to 10% and 5%, and the size at which the six are within 25 years in 90% of paths; `compute` below.)
The original text follows. Loaded by path from run.py (which sizes the combinations with it) and tables.py (which reports it): one definition.
The break-even of a lever is the size at which the median years the six take to replace (pooled paths, never = infinity) reaches a target (50 and 25 years). It is found on the grid of sizes by linear
interpolation between the two neighbouring sizes; it is NEVER extrapolated: where no size in the range reaches the target the answer is 'not reached in range'.
status: 'at base' (the median at size 0 is already at or under the target), 'interpolated' (both neighbours finite), 'bracketed' (the median is infinite, no finish in half the paths, at the lower size: the target
is crossed inside the bracket, which is given; no interpolation is possible), 'not reached in range'."""
import math


def median_years(vals):
    """Median of per-path years with None (never) as infinity: inf when half the paths or more never finish. The 'higher' median of 306c's tables (an integer number of years)."""
    v = sorted(math.inf if z is None else z for z in vals)
    return v[len(v) // 2]


def breakeven(points, target):
    """points: [(size, median)] with size 0 first; sizes ascending in the helping direction. Returns dict(status, size, bracket)."""
    pts = sorted(points)
    if pts[0][1] <= target:
        return dict(status='at base', size=pts[0][0], bracket=None)
    for (s0, m0), (s1, m1) in zip(pts, pts[1:]):
        if m1 <= target:
            if math.isinf(m0):
                return dict(status='bracketed', size=None, bracket=(s0, s1))
            return dict(status='interpolated', size=s0 + (s1 - s0) * (m0 - target) / (m0 - m1), bracket=(s0, s1))
    return dict(status='not reached in range', size=None, bracket=None)


def fmt(b, unit=''):
    if b['status'] == 'interpolated':
        return f"{b['size']:.3g}{unit}"
    if b['status'] == 'at base':
        return 'at base (0)'
    if b['status'] == 'bracketed':
        return f"between {b['bracket'][0]:g} and {b['bracket'][1]:g}{unit} (median never at the lower size, not interpolated)"
    return 'not reached in range'


def pct_years(vals, p):
    """The p-th percentile (0 to 1) of per-path years, never (None) as infinity, 'higher' as tables.py's P90: inf when more than 1 - p of the paths never finish."""
    v = sorted(math.inf if z is None else z for z in vals)
    return v[min(len(v) - 1, math.ceil((len(v) - 1) * p))]


def share_never(vals):
    return sum(z is None for z in vals) / len(vals)


NAMES = ('save5', 'save10', 'never10', 'never5', 'p90_25')
LABEL = {'save5': 'six median 5 years sooner than base', 'save10': 'six median 10 years sooner than base', 'never10': 'nine never-finish share down to 10%', 'never5': 'nine never-finish share down to 5%', 'p90_25': 'six within 25 years in 90% of paths'}


def compute(base, by_size):
    """base: the pooled records of the base cell; by_size: {size: pooled records} of one lever (sizes above 0). Returns {name: {basis: breakeven dict}}: years and calendar for the two savings, years for the rest.
    Every target is a value the metric must reach or pass from above, found by be.breakeven on the grid (size 0 is the base); never an extrapolation."""
    col = lambda recs, key: [v for r in recs for v in r[key]]
    out = {}
    for basis, key in (('years', 'y6'), ('calendar', 'c6')):
        m0 = median_years(col(base, key))
        pts = [(0.0, m0)] + [(float(s), median_years(col(r, key))) for s, r in sorted(by_size.items())]
        for nm, k in (('save5', 5), ('save10', 10)):
            out.setdefault(nm, {})[basis] = breakeven(pts, m0 - k) if math.isfinite(m0) and len(pts) > 1 else dict(status='not defined (base median never)' if not math.isfinite(m0) else 'not run', size=None, bracket=None)
    pts = [(0.0, share_never(col(base, 'y9')))] + [(float(s), share_never(col(r, 'y9'))) for s, r in sorted(by_size.items())]
    for nm, t in (('never10', 0.10), ('never5', 0.05)):
        out[nm] = dict(years=breakeven(pts, t))
    pts = [(0.0, pct_years(col(base, 'y6'), 0.9))] + [(float(s), pct_years(col(r, 'y6'), 0.9)) for s, r in sorted(by_size.items())]
    out['p90_25'] = dict(years=breakeven(pts, 25))
    return out
