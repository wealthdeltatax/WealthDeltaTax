"""255c shared module: the 254c corrected reinvestment (the overlap with saving taken out) as a wrapper of `HouseholdHook._year`, and the calibration of s to a target growth. ANALYSIS ONLY: nothing under `model/` changes.
Import AFTER `model_v3.numerics` and with `model` on sys.path. State: `MODE` (s as a fraction, the non-pension share of saving that is yield, y).
Per line and year the extra credited to net financial and pension is `max(s y W - R, 0)` with R = acc x income (pension: D.8 is retained fund income) and R = SHARE x sav x income (net financial); SHARE 0.1333 is the 'low' reading of 254c
(interest D.41 and dividends D.42 over B.6g, 2024); the 'high' reading (SHARE 1) gives s 72 and 99.7 for the same two growths (254c). The wrapper steps aside in the years where an adverse scenario sets every class gain to a fixed value
(A1: all zero; A2: all -30%): the reinvested yield is a part of the wealth growth that scenario sets. Class returns of the ledger and the fund's safe return stay at their 217c values (as 254c)."""
import numpy as np
from model_v3.runner import arm as AB

SHARE_LOW = (98189 + 142008) / 1801414                       # ons.csv of results/254c-double-count
MODE = dict(s=0.0, share=SHARE_LOW, y=0.0426115)
_orig = AB.HouseholdHook._year


def _year(self, q, inc, sav, acc, gn):
    s = MODE['s']
    if s == 0.0:
        return _orig(self, q, inc, sav, acc, gn)
    pr = np.asarray(gn['property'], float)
    if np.all(pr == 0.0) or np.all(pr == -0.30):             # an adverse scenario fixes the year's gain of every class
        return _orig(self, q, inc, sav, acc, gn)
    sh, y = MODE['share'], MODE['y']
    nf, pe = np.asarray(q['net_financial'], float), np.asarray(q['pension'], float)
    ex_nf = np.maximum(s * y * np.maximum(nf, 0.0) - sh * sav * inc, 0.0)
    ex_pe = np.maximum(s * y * pe - acc * inc, 0.0)
    g2 = dict(gn)
    g2['net_financial'] = gn['net_financial'] + np.where(nf > 0, ex_nf / np.where(nf > 0, nf, 1.0), 0.0)
    g2['pension'] = gn['pension'] + np.where(pe != 0, ex_pe / np.where(pe != 0, pe, 1.0), 0.0)
    return _orig(self, q, inc, sav, acc, g2)


AB.HouseholdHook._year = _year


def set_s(spct, ctx=None):
    MODE['s'] = spct / 100.0
    if ctx is not None:
        MODE['y'] = float(ctx.arm['inputs']['yreg']['mid'])


def growth(raw):
    """The 237c measure: median over paths of ln(R10 / R1) / 90, R the path's mean payer wealth over GDP in years 91 to 100 and 1 to 10 (x does not touch wealth)."""
    f = np.asarray(raw.run['wbase']) / np.asarray(raw.r['gdp'])
    r1, r10 = f[:10].mean(axis=0), f[-10:].mean(axis=0)
    ok = (r1 > 0) & (r10 > 0)
    return float(np.median(np.log(r10[ok] / r1[ok]) / 90.0))


def solve(target, run5, setter, a, b, tol=2e-5, it=10):
    """Secant on the setter's parameter (starting from the two values a and b): the parameter at which growth(run5()) equals `target`. Returns (parameter, growth there, trail of (parameter, growth))."""
    pts = []
    for v in (a, b):
        setter(v)
        pts.append((v, growth(run5())))
    for _ in range(it):
        (u, fu), (v, fv) = pts[-2], pts[-1]
        if abs(fv - target) < tol or fv == fu:
            break
        c = v + (target - fv) * (v - u) / (fv - fu)
        setter(c)
        pts.append((c, growth(run5())))
    return pts[-1][0], pts[-1][1], pts
