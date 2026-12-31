"""
fund_levers.py -- the waterfall's lever settings, read from the lever file (531c, moved from waterfall.py)
Layer L1.3: the two form settings of the fund cap. A new fund lever adds its reader here (or imports it) and its `cfg` key to HANDLED; waterfall.py re-exports these names.
"""

from __future__ import annotations

from model_v3.core import fund_gap as fg, fund_size as fz

USES = ('replace', 'rebate', 'replace_safe')   # 336c: the lever `cap_release`; 361c: replace_safe
HANDLED = (   # the `cfg` keys waterfall_fund reads itself, sorted, one a line
    'arch',          # 431c: architecture.setting's dict, read by waterfall_fund
    'couple',        # 411c: the coupled levy's arrays, read by waterfall_fund
    'feed',          # 491c: a stepped walk's year, read by waterfall_fund
    'flow_cap',      # 396c: flow_rule.setting's dict, read by waterfall_fund
    'fund_cap',      # 336c: cap_setting's dict (391c: and its GDP form), read by waterfall_fund
    'gov',           # 304c: the government's part of the running cost is read by waterfall_fund
    'inflation',     # 549c: the lever inflation_tax's rate (revenue.py passes it), read by waterfall_fund
    'l_bound',       # 349c: bound_setting's value, read by waterfall_fund
    'l_less',        # 498c: less_setting's k, read by waterfall_fund
    'paydown',       # 410c: paydown_setting's dict, read by waterfall_fund
    'regime',        # 339c: the promise regime (`regime`) is read by waterfall_fund
    'reserve_gdp',   # 320c: unit_setting's share, read by waterfall_fund
    'return_shift',  # 480c: scenarios.shift_setting's fraction, read by waterfall_fund
    'return_size',   # 401c: return_size_setting's dict, read by waterfall_fund
    's_return',      # 495c: fund_switches.short_return's dict, read by waterfall_fund
    'units',         # 507c: the units ledger (core/units.py), read by waterfall_fund
)


def cap_setting(levers):
    """336c: the levers `fund_cap` ('off' or a multiple of L*, from 1) and `cap_release`; None when off, so a run and its record are as before.
    391c: the lever `fund_cap_gdp` ('off' or a multiple g > 0 of GDP): L above g x GDP at the end of the year is released the same way (`gdp` True in the dict). Only one of the two forms may be on."""
    c, u, g = levers.get('fund_cap', 'off'), levers.get('cap_release', 'replace'), levers.get('fund_cap_gdp', 'off')
    if u not in USES or (c != 'off' and (isinstance(c, bool) or not isinstance(c, (int, float)) or not c >= 1)):
        raise ValueError(f'fund_cap is off or a number from 1, cap_release one of {USES}: {c!r}, {u!r}')
    if g != 'off' and (isinstance(g, bool) or not isinstance(g, (int, float)) or not g > 0):
        raise ValueError(f'fund_cap_gdp is off or a multiple of GDP above 0: {g!r}')
    if g != 'off' and c != 'off':
        raise ValueError('fund_cap and fund_cap_gdp are two forms of one cap: set one of them')
    z = fz.setting(levers)                                                            # 426c: fund_size_rule, a third form of the cap: the ceiling is the target T less S (core/fund_size.py)
    q = fg.setting(levers)                                                            # 450c: fund_cap_gap, a fourth form: the ceiling is (1 + margin) F* less S (core/fund_gap.py)
    if (z or q) and (g != 'off' or c != 'off' or (z and q)):
        raise ValueError('fund_cap_gap, fund_size_rule, fund_cap and fund_cap_gdp are forms of one cap: set one of them')
    return dict(multiple=1.0, use=u, gap=q) if q else dict(multiple=1.0, use=u, size=z) if z else dict(multiple=float(g), use=u, gdp=True) if g != 'off' else None if c == 'off' else dict(multiple=float(c), use=u)


def unit_setting(levers):
    """320c: the lever `reserve_unit_gdp` ('off' or a share g > 0 of GDP, percent): A = g / 100 x GDP, not the receipts' A. None when off, so a run and its record are as before."""
    g = levers.get('reserve_unit_gdp', 'off')
    if g != 'off' and (isinstance(g, bool) or not isinstance(g, (int, float)) or not g > 0):
        raise ValueError(f'reserve_unit_gdp is off or a percent of GDP above 0: {g!r}')
    return None if g == 'off' else float(g)


def bound_setting(levers):
    """349c: the lever `l_bound` ('off', 'a3' or a multiple g > 0 of GDP): the l A part of L* taken from A3 (the mean refund), or capped at g x GDP. None when off, so a run and its record are as before."""
    b = levers.get('l_bound', 'off')
    if b == 'a3':
        return b
    if b != 'off' and (isinstance(b, bool) or not isinstance(b, (int, float)) or not b > 0):
        raise ValueError(f"l_bound is off, a3 or a multiple of GDP above 0: {b!r}")
    return None if b == 'off' else float(b)


def less_setting(levers):
    """498c: the lever `l_target_less` ('off' or k > 0, in reserve units A): L* = max(L* - k A, 0). None when off, so a run and its record are as before."""
    k = levers.get('l_target_less', 'off')
    if k != 'off' and (isinstance(k, bool) or not isinstance(k, (int, float)) or not k > 0):
        raise ValueError(f'l_target_less is off or a number of reserve units above 0: {k!r}')
    return None if k == 'off' else float(k)


def regime(levers):
    """339c: the lever `promise_regime`. None for `rule` (default: today's rule, nothing changes). `backstop`: the government pays a refund the fund cannot (after S, then L) up to `promise_ceiling` (b, % of GDP a year, a number above 0 or "unlimited"), a claim on the fund repaid from the
    surplus above S* + L*. `capped`: the year's refund claim is paid up to q (`promise_q`) times the year's levy receipts (`promise_cap_form` levy) or the share q of it (share, q at most 1); the rest is deferred (`promise_defer` true) or lost (false)."""
    m = levers.get('promise_regime', 'rule')
    b, q, form, defer = levers.get('promise_ceiling', 'unlimited'), levers.get('promise_q', 1.0), levers.get('promise_cap_form', 'levy'), levers.get('promise_defer', True)
    num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    if m not in ('rule', 'backstop', 'capped') or (m == 'backstop' and not (b == 'unlimited' or (num(b) and b > 0))) or (m == 'capped' and not (num(q) and q > 0 and form in ('levy', 'share') and isinstance(defer, bool) and not (form == 'share' and q > 1))):
        raise ValueError(f'promise_regime is rule, backstop or capped; promise_ceiling a number above 0 or "unlimited"; promise_q above 0 (at most 1 for the share form); promise_cap_form levy or share; promise_defer true or false: {m!r} {b!r} {q!r} {form!r} {defer!r}')
    return None if m == 'rule' else dict(mode=m, ceil=None if b == 'unlimited' else float(b)) if m == 'backstop' else dict(mode=m, q=float(q), form=form, defer=defer)


def attach(kw, rg):
    """339c: the `fund_switches.kw` arguments with the regime handed to the waterfall; `kw` itself when the regime is off."""
    if rg is None:
        return kw
    if 'waterfall' not in kw:
        raise ValueError('promise_regime backstop or capped needs the waterfall fund (--fund waterfall)')
    return {**kw, 'waterfall': {**kw['waterfall'], 'regime': rg}}
