"""311c: the break-even of an assumed effect. Loaded by path from run.py (which sizes the combinations with it) and tables.py (which reports it): one definition.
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
