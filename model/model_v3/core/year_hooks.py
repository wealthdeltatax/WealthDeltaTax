"""
year_hooks.py -- the waterfall's lever hooks, in the order they run (531c, moved from waterfall.py; 420c made them)
Layer L1.4: the modules that make the hooks. A new lever adds its module, its name at its place in ORDER and its line in `year_hooks`.
"""

from __future__ import annotations

from model_v3.core import asset_base as ab, effects as eff, fund_design as fd, fund_gap as fg, fund_size as fz, levy as lv, replacement as rp

ORDER = ('couple', 'return_size', 'paydown', 'fund_size', 'fund_gap', 'fund_cap')   # 420c: the hooks' order, the model's: the first three open the year (levy, return, paydown), the last two release L above the cap (426c, 450c: the size rule or the gap rule sets the cap, then the cap releases); a new lever adds its line in `year_hooks` and here


def year_hooks(cpl, own_A, d, lb, rsz, pdn, fcap, r, ref, gdp, T, P):
    """420c: the lever hooks in ORDER, each `(t, y) -> dict` of what it changes in the year's state `y` (none for a lever that is off); `.at` is 'open' or 'release'."""
    return [h for h in (lv.couple_hook(cpl, own_A, d, lb, fd.reserve_unit, P), ab.hook(rsz, r, gdp, T, P), eff.paydown_hook(pdn, gdp, T, P), fz.hook(fcap, r, ref, gdp, T, P), fg.hook(fcap, r, gdp, T, P), rp.cap_hook(fcap, T, P)) if h]


def run_hooks(hooks, at, t, y):
    for h in hooks:
        if h.at == at:
            vars(y).update(h(t, y))
