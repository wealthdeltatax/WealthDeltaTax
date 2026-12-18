"""
line_anchor.py -- the household arm's aggregate wealth growth anchored to an external rate (model v3, brief 341c)
=================================================================================================================
Layer 3.55: numpy only (no project import); `arm.build` calls `scenario` and `hook`. A scenario axis of the household arm, off by default, never a central case. The levers `line_anchor` and `line_anchor_pct` (levers.json):

    arm       the default: the arm's aggregate wealth growth is whatever the lines' class returns, the 1% saving, the 5% pension accrual and 255c's reinvested yield make it. `hook` returns the class itself and `scenario` the
              state and label it was given: every output is byte for byte as before. 341c S1: before tax that aggregate is 1.74 (a) and 3.41 (b) points a year over the GDP index on the mean path, against the situations' 1.10
              and 2.10, because 255c calibrated them on the taxed payer wealth and the tax takes 0.5 and 1.2 points of it.
    raise     435c, a labelled counterfactual (the author, 2026-12-17): as `external`, and a year in which the arm is below the anchor is lifted to it: the class gains (255c's yield included) are scaled by
              mu = (G N0 - B) / A above 1, the saving and accrual kept. It invents wealth growth, to find the growth the WDT needs; never a central case, never evidence.
    external  the aggregate growth of the lines, before tax, equals the index plus `line_anchor_pct` points (the evidence rate: the growth of the wealth to GDP ratio with no wealth levy in place). It is set in two steps,
              inside the household year: the saving and the pension accrual are scaled by one factor (0 to 1) until the aggregate equals the anchor; if they at zero still leave it above, they are 0 and every class return
              (255c's reinvested yield included) is scaled by one factor below 1 instead. A year in which the arm is at or below the anchor is left as it is (the anchor is a ceiling, nothing is added).

CONVENTIONS (R6)
----------------
The aggregate is taken per path and phase over the lines, weighted by adults and wealth, as 338c's: sum(adults x W1) / sum(adults x W0) - 1, W the total wealth per adult, pension included. It is read at the SCENARIO rates (the
class gains without the path's market deviation, the debt rule applied), on the year's own opening balances, so the factors are the same for every path with the same balances and the market risk of a path stays: a path's returns
deviate from the scenario ones and the aggregate on a path deviates with them. The factors come from one extra evaluation of the same year at the scenario rates; the year is then run once with the factors, which the innermost year (`arm.py`, `self.scale`) applies to the saving, the accrual
and every class gain AFTER any wrapper of the year (255c's reinvested yield is added by a wrapper and is scaled with the gains), so the account closes as before. The anchor acts after 255c's reinvestment and every other switch (it is inside them) and BEFORE 338c's `cohort` cap, which then caps the lines at the anchored aggregate. A year in which an adverse
scenario fixes the class gains (the year's property gain differs from the scenario's) is left as it is. The ledger's class returns and the fund's safe return are not scaled. The anchor is additive: the index (`ctx.gdp_g`) plus
the points.
"""
import numpy as np

SETTINGS = ('arm', 'external', 'raise')
CLASSES = ('property', 'net_financial', 'physical', 'pension')
LOW, HIGH = -5.0, 10.0                                   # the admissible points over the index (percent a year)
RULE = ('the aggregate growth of the lines before tax equals the GDP index plus the anchor: the saving and the pension accrual are scaled together until it does; if they at zero leave it above, every class return is '
        'scaled together instead; a year in which the arm is at or below the anchor is unchanged; read at the scenario rates, so the path risk stays; a scenario, not a forecast')


def setting(levers):
    """The levers `line_anchor` ('arm' default, or 'external') and `line_anchor_pct` (points a year over the index, from -5 to 10, default 1.1): None for `arm`, else the anchor as a fraction."""
    v, p = levers.get('line_anchor', 'arm'), levers.get('line_anchor_pct', 1.1)
    if v not in SETTINGS or isinstance(p, bool) or not isinstance(p, (int, float)) or not LOW <= p <= HIGH:
        raise ValueError(f'line_anchor must be one of {SETTINGS} and line_anchor_pct a number from {LOW} to {HIGH}: {v!r}, {p!r}')
    return None if v == 'arm' else float(p) / 100.0


def up(levers):
    """435c: true under `raise` (the anchor also lifts a year in which the arm is below it, by the class returns); false otherwise."""
    return levers.get('line_anchor', 'arm') == 'raise'


def factors(N0, A, B, G, raise_=False):
    """(lam, mu, kind) of one group: N0 the opening wealth, A the year's holding gains, B the saving and the accrual, all adults-weighted sums; G the anchor's growth. kind: 'below' (A + B at or below G x N0: 1, 1), 'flows'
    (lam = (G N0 - A) / B from 0 to 1, mu 1) or 'returns' (lam 0, mu = G N0 / A below 1). 435c, `raise_`: a group below the anchor (A + B < G x N0, A > 0) is 'raise': lam 1, mu = (G N0 - B) / A above 1."""
    N0, A, B = (np.asarray(x, float) for x in (N0, A, B))
    tgt = G * N0
    below = (N0 <= 0) | (A + B <= tgt + 1e-12 * np.abs(N0))
    lam0 = np.where(B > 0, (tgt - A) / np.where(B > 0, B, 1.0), 1.0)
    flows = ~below & (lam0 >= 0.0)
    lam = np.where(below, 1.0, np.where(flows, lam0, 0.0))
    mu = np.where(below | flows | (A <= 0), 1.0, tgt / np.where(A > 0, A, 1.0))
    kind = np.where(below, 'below', np.where(flows, 'flows', 'returns'))
    if raise_:
        lift = (N0 > 0) & (A > 0) & (A + B < tgt - 1e-12 * np.abs(N0))
        mu = np.where(lift, (tgt - B) / np.where(A > 0, A, 1.0), mu)
        kind = np.where(lift, 'raise', kind)
    return lam, mu, kind


def scenario(ctx, st, label):
    """(state, label) with the setting stated in the run record when it is `external` or `raise` (a switch is stated only when on)."""
    a = getattr(ctx, 'anchor', None)
    if a is None:
        return st, label
    return st, {**label, 'scenario': {**label['scenario'], 'line_anchor': dict(setting='raise' if getattr(ctx, 'anchor_up', False) else 'external', pct=round(100.0 * a, 6), index_pct=round(100.0 * float(ctx.gdp_g), 6), rule=RULE)}}


def hook(ctx, base, cls, returns):
    """`cls` itself under `arm`; under `external` a subclass whose `_year` sets the factors and runs the year with them (see the module text), outside every other switch class and inside 338c's cap. `returns(q, g)` is the
    arm's holding gains with the debt rule, `base.adults_k` weights the lines."""
    a = getattr(ctx, 'anchor', None)
    if a is None:
        return cls
    adults = np.asarray(base.adults_k, float)
    L, G, upw = len(adults), float(ctx.gdp_g) + float(a), bool(getattr(ctx, 'anchor_up', False))

    class Anchored(cls):
        def _year(self, q, inc, sav, acc, gn):
            gm = returns(q, self.gn)                                                    # the scenario rates: no market deviation
            if not np.all(np.asarray(gn['property'], float) == np.asarray(gm['property'], float)):
                return super()._year(q, inc, sav, acc, gn)                              # an adverse scenario fixed the year's gains
            self.scale = None
            q1m, am = super()._year(q, inc, sav, acc, gm)                              # the year at the scenario rates, as it is: its account holds the gains (255c's yield in them) and the flows
            W0 = sum(np.asarray(q[k], float) for k in CLASSES)
            two = W0.ndim == 2
            grp = lambda x: (np.asarray(x, float).T if two else np.asarray(x, float).reshape(-1, L)) * adults
            N0, A, B = grp(W0).sum(axis=1), grp(am['CG']).sum(axis=1), grp(am['S']).sum(axis=1)
            lam, mu, kind = factors(N0, A, B, G, upw)
            self.anchor_kinds = {k: int((kind == k).sum()) for k in ('below', 'flows', 'returns') + (('raise',) if upw else ())}
            self.anchor_last = dict(lam=lam, mu=mu)
            if (kind == 'below').all():
                return super()._year(q, inc, sav, acc, gn)
            ex = (lambda v: v[None, :]) if two else (lambda v: np.repeat(v, L))
            self.scale = (ex(lam), ex(mu))                                           # read by the innermost year (arm.py): the flows by lam, every gain, a wrapper's yield included, by mu
            try:
                return super()._year(q, inc, sav, acc, gn)
            finally:
                self.scale = None

    return Anchored
