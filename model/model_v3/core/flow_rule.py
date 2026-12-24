"""
flow_rule.py -- the flow-limited fund rule (brief 396c, `results/396c-flow-limited-fund/design.md`)
==============================================================================================
Layer L1 (numpy only). A ceiling F_t on what the fund pays out of L toward the replaced taxes in a year: the replacement draw and the planned cut's draw (waterfall steps 5 and 7), never refunds,
the short reserve's top-up, the running cost, or the stock cap's release (the author's ruling: the release is not charged to the flow room). Off by default: `flow_cap` 'off' gives None.
Forms (levers `flow_cap`, `flow_cap_level` in percent, `flow_cap_k` years for `smooth`), all read from what the year has seen, never the future:
  share   F_t = s x L, L at the start of step 5 (after the return, refunds, S top-up and cost)
  gdp     F_t = g x GDP_t
  smooth  F_t = s x mean of the closing L of the last k years (the opening L in year 1)
The part the ceiling refuses (what L could have paid) is carried to the next year's replacement target (not added to D, the council's record); what L cannot pay stays lost, as before.
"""

from __future__ import annotations

FORMS = ('share', 'gdp', 'smooth')


def setting(levers):
    """None when off; else dict(form, level (a fraction), k). ValueError outside the options."""
    f, lv, k = levers.get('flow_cap', 'off'), levers.get('flow_cap_level', 'off'), levers.get('flow_cap_k', 5)
    if f == 'off':
        return None
    num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    if f not in FORMS or not (num(lv) and lv > 0) or not (isinstance(k, int) and not isinstance(k, bool) and k >= 1):
        raise ValueError(f'flow_cap is off or one of {FORMS}; flow_cap_level a percent above 0; flow_cap_k a whole number from 1: {f!r}, {lv!r}, {k!r}')
    return dict(form=f, k=int(k), level=float(lv) / 100.0)


def ceiling(fl, t, L, gdp_t, hist):
    """F_t (P,) in year `t` (0-based): `L` the long reserve now, `gdp_t` the year's GDP (P,), `hist` the closing L of the years before (rows 0 .. t-1)."""
    if fl['form'] == 'share':
        return fl['level'] * L
    if fl['form'] == 'gdp':
        return fl['level'] * gdp_t
    rows = hist[max(0, t - fl['k']):t]
    if len(rows) == 0:
        return fl['level'] * L
    tot = rows[0].copy()
    for r in rows[1:]:
        tot = tot + r                                                                     # row by row: a path alone equals the same path in a batch (352c)
    return fl['level'] * tot / len(rows)
