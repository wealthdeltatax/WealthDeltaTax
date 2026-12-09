"""
line_growth.py -- lines that keep their place in the wealth distribution (model v3, brief 338c)
=============================================================================================
Layer 3.55: numpy only (no project import); `arm.build` calls `scenario` and `hook`. A scenario axis of the household arm, off by default, never a central case. The lever `line_growth` (levers.json):

    persons  the default: a line is one representative adult who earns, saves and pays into a pension every year and never leaves the line. `hook` returns the class itself, `scenario` the state and label it was
             given: every output is byte for byte as before. 335c found that the lowest lines then grow 2.2 to 6.3% a year against an index of 1.57%: the saving and the accrual, a flow of one size on a small stock.
    cohort   a line keeps its place in the distribution: in every year and on every path a line whose growth before tax exceeds the wealth-weighted growth of all the lines (the aggregate rate, which carries the
             situation's returns and any reinvestment) grows at the aggregate rate instead; what it would have added above it (saving and accrual included) is not added. A line at or below the aggregate keeps its growth.

CONVENTIONS (R6)
----------------
The aggregate is taken over the lines of one path and phase before the cap, weighted by adults and wealth: sum(adults x W1) / sum(adults x W0) - 1, W the total wealth per adult, pension included. A capped line's four
class balances are scaled by one factor (the mix is kept) and the year's account is kept closed (dNW and CG fall by the amount removed). The cap acts inside the household's year, before any tax, so the tax and the
kernel see the capped balances; the untaxed path `free` and the comparators `system` call the same year and are capped the same way. The capped lines are the small ones, so the aggregate after the cap is a little below the one
before it (about 0.05 to 0.15 points a year on the 335c lines): the tolerance the tests state. Whatever sets the situation's growth (the class returns, 255c's reinvested yield) acts before the cap and is part of the aggregate.
"""
import numpy as np

SETTINGS = ('persons', 'cohort')
CLASSES = ('property', 'net_financial', 'physical', 'pension')
RULE = ('a line whose growth before tax exceeds the wealth-weighted growth of all the lines grows at that rate: the saving and accrual above it are not added; lines at or below it are unchanged; '
        'a scenario, not a forecast')


def setting(levers):
    """The lever `line_growth`, checked: 'persons' (default) or 'cohort'."""
    v = levers.get('line_growth', 'persons')
    if v not in SETTINGS:
        raise ValueError(f"line_growth must be one of {SETTINGS}, not {v!r}")
    return v


def cap(q, q1, acct, adults):
    """(q1, acct) of a household year with the growth of every line above the aggregate lowered to it. q, q1 the opening and raw closing balances by class (a line axis of length L = len(adults): flat with the line
    index fastest, or (L, P)); acct the year's account, dNW and CG lowered by the amount removed. A line with no positive wealth, or whose capped wealth would not be positive, is unchanged."""
    L = len(adults)
    W0, W1 = (sum(x[k] for k in CLASSES) for x in (q, q1))
    two = W0.ndim == 2
    a0, a1 = (W0.T, W1.T) if two else (W0.reshape(-1, L), W1.reshape(-1, L))
    den = (a0 * adults).sum(axis=1)
    G = np.where(den > 0, (a1 * adults).sum(axis=1) / np.where(den > 0, den, 1.0) - 1.0, 0.0)[:, None]
    gam = np.where(a0 > 0, a1 / np.where(a0 > 0, a0, 1.0) - 1.0, 0.0)
    dd = np.where((a0 > 0) & (a1 > 0) & (gam > G) & (G > -1.0), (gam - G) * a0, 0.0)
    dd = dd.T if two else dd.reshape(W0.shape)
    if not dd.any():
        return q1, acct
    f = np.where(dd > 0, (W1 - dd) / np.where(W1 != 0, W1, 1.0), 1.0)
    return {k: (v * f if k in CLASSES else v) for k, v in q1.items()}, {**acct, 'dNW': acct['dNW'] - dd, 'CG': acct['CG'] - dd}


def scenario(ctx, st, label):
    """(state, label) with the setting stated in the run record when it is `cohort` (a switch is stated only when on)."""
    if getattr(ctx, 'lines', 'persons') == 'persons':
        return st, label
    return st, {**label, 'scenario': {**label['scenario'], 'line_growth': dict(setting='cohort', rule=RULE)}}


def hook(ctx, base, cls):
    """`cls` itself under `persons`; under `cohort` a subclass whose `_year` caps the lines (see `cap`), outermost of the arm's hook classes so that every other switch acts first. `base.adults_k` weights the lines."""
    if getattr(ctx, 'lines', 'persons') == 'persons':
        return cls
    adults = np.asarray(base.adults_k, float)

    class Cohort(cls):
        def _year(self, q, inc, sav, acc, gn):
            return cap(q, *super()._year(q, inc, sav, acc, gn), adults)

    return Cohort
