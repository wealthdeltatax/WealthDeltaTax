"""
effects.py -- economic effect levers, stage one (model v3, brief 311c; `model-specs/effects.md`)
================================================================================================
Layer L1 (numpy only, no project import). Every lever is an ASSUMED effect, zero by default: the model measures the fiscal consequence of a stated size, it never estimates the effect. `setting(levers)` is None when every size
is 0, and `runner.core_run` then calls nothing here, so a run is byte for byte what it was. Four channels: GDP growth, the market return paths, the households' own return, and two fund lines (`fund_kw`, `levy`). A rise in output is not revenue one for one: only the share `effect_asset_pass` of an output gain shows in asset values (E3: times `effect_capital_share`). Level gains: E1 `effect_level_pct` once in year 1; E2 `effect_growth_pts` a
year, compounding; E3 `effect_productivity_pct` and E4 `effect_efficiency_pct` phased in linearly over `effect_ramp_years`. Households only: B1 `effect_base_pts` a year, M1 `effect_inflow_pct` for `effect_inflow_years` (either sign), T1 `effect_shock_absorb` (a share of a household's negative real return absorbed; below 0 the loss is amplified, 333c). Fund: S1 `effect_spend_share` (the replaced revenue the fund pays is smaller by this share; larger below 0) and `effect_debt_pct` (an inflow, percent of GDP, a borrowing cost below 0, phased in over `effect_ramp_years`, added to the levy line, so to M1b); 496c: `effect_growth_start` (default 1) the year E2 starts. 496c, rate-dependent (`erosion` below, applied inside the walk by core/revenue.py): `effect_erosion_pct` and `effect_migration_pct`. 321c: `effect_spend_elast` (default 1) the growth of the replaced revenue as e times GDP's, the exponent building in over the ramp (replacement.factor). Years are 1-based; `L(0) = 0`.
"""

from __future__ import annotations

import numpy as np

SIZES = {'effect_level_pct': (-10, 10), 'effect_growth_pts': (-1, 1), 'effect_productivity_pct': (-10, 10), 'effect_efficiency_pct': (-10, 10), 'effect_base_pts': (-2, 2), 'effect_inflow_pct': (-2, 2),
         'effect_shock_absorb': (-1, 1), 'effect_spend_share': (-0.5, 0.5), 'effect_debt_pct': (-1, 1), 'effect_spend_elast': (0.5, 1.5)}
DEFAULT = {'effect_spend_elast': 1}                 # 321c: the one lever whose "off" is 1, not 0
HOUSEHOLD = ('effect_base_pts', 'effect_inflow_pct', 'effect_shock_absorb')
NUM = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)


def setting(levers):
    """None when every size is 0 (the constants are then not read); else the sizes and the four constants as a dict. ValueError for a size outside its range or a constant outside [0, 1] or not a whole number of years."""
    e = {k: levers.get(k, DEFAULT.get(k, 0)) for k in SIZES}
    bad = [k for k, (lo, hi) in SIZES.items() if not NUM(e[k]) or not lo <= e[k] <= hi]
    if bad:
        raise ValueError(f'effect levers out of range: {[(k, e[k], SIZES[k]) for k in bad]}')
    if all(e[k] == DEFAULT.get(k, 0) for k in e):
        return None
    c = dict(asset_pass=levers.get('effect_asset_pass', 0.5), capital_share=levers.get('effect_capital_share', 0.4), ramp=levers.get('effect_ramp_years', 20), inflow=levers.get('effect_inflow_years', 10))
    if not all(NUM(c[k]) and 0 <= c[k] <= 1 for k in ('asset_pass', 'capital_share')) or not all(NUM(c[k]) and c[k] == int(c[k]) and c[k] >= 1 for k in ('ramp', 'inflow')):
        raise ValueError(f'effect constants: asset_pass and capital_share in [0, 1], ramp and inflow years whole numbers from 1: {c}')
    start = levers.get('effect_growth_start', 1)
    if not (NUM(start) and start == int(start) and start >= 1):
        raise ValueError(f'effect_growth_start is a whole year from 1: {start!r}')
    return {**e, **c, 'ramp': int(c['ramp']), 'inflow': int(c['inflow']), 'growth_start': int(start)}


def erosion(levers):
    """496c: None when both are 0 (the run is then today's), else the walk's settings. `effect_erosion_pct` v (-50 to 50): the change of the taxable base, percent of the launch base, at an effective rate of 1% a year, below 0 a loss (avoidance, exit), above 0 a recovery. `effect_migration_pct` (-5 to 5): percent of top-band (RL) lines' base a point of the effective rate, + arriving. Constants: the phase-in and the years the rate is a mean of. 564c: `effect_erosion_household` on takes the lost share out of the households and the fund units too (`Erosion.units`), and widens the loss side to -100, so a total loss can be run; `effect_exit_pct` (0 to 100, needs it) is the share of each launch payer line gone from year 1."""
    v, m, h, out = *(levers.get(k, 0) for k in ('effect_erosion_pct', 'effect_migration_pct')), levers.get('effect_erosion_household', 'off'), levers.get('effect_exit_pct', 0)
    if h not in ('off', 'on'):
        raise ValueError(f'effect_erosion_household is off or on: {h!r}')
    lo_v, lo_m, hi_out = (-100, -100, 100) if h == 'on' else (-50, -5, 0)
    if not (NUM(v) and lo_v <= v <= 50 and NUM(m) and lo_m <= m <= 5 and NUM(out) and 0 <= out <= hi_out):
        raise ValueError(f'effect_erosion_pct lies in [{lo_v}, 50], effect_migration_pct in [{lo_m}, 5], effect_exit_pct in [0, {hi_out}]: {v!r} {m!r} {out!r}')
    if v == 0 and m == 0 and out == 0:
        return None
    ramp, years = levers.get('effect_erosion_ramp_years', 5), levers.get('effect_erosion_mean_years', 5)
    if not all(NUM(c) and c == int(c) and c >= 1 for c in (ramp, years)):
        raise ValueError(f'effect_erosion_ramp_years and effect_erosion_mean_years are whole numbers from 1: {ramp!r} {years!r}')
    return dict(pct=float(v), migration=float(m), ramp=int(ramp), years=int(years), **({'household': True, 'exit': float(out)} if h == 'on' else {}))


class Erosion:
    """One block's factor on the tax, the refunds and the death receipts of each line and path (n,), never on the declared base. The rate tau of year t is the mean over the years before t (at most `years`) of the legislated net tax in life over start-of-year wealth, percent, floored at 0; year 1 has none. The change is sign(v) (1 - (1 - |v| / 100) ^ tau), plus the top band's migration, phased in linearly; `d` is the launch loss (I-D5a), so the factor 1 + change / (1 - d) moves the base relative to today's 1 - d. Floored at 0."""

    def __init__(self, s, n, top, payer=False):
        self.s, self.top, self.hist = s, top, np.zeros((s['years'], n))
        self.household, self.phi, self.stay = s.get('household', False), np.ones(n), 1.0 - s.get('exit', 0.0) / 100.0 * np.asarray(payer, float)

    def factor(self, t):
        """The factor (n,) of year t, 1-based."""
        s = self.s
        tau = np.maximum(self.hist.sum(axis=0) / max(min(t - 1, s['years']), 1), 0.0)
        x = np.sign(s['pct']) * (1.0 - (1.0 - abs(s['pct']) / 100.0) ** tau) + s['migration'] / 100.0 * tau * self.top
        return self.stay * np.maximum(1.0 + min(t / s['ramp'], 1.0) * x / (1.0 - s['d']), 0.0)

    def units(self, f, opening, issued):
        """564c: each line's share (n,) of its walked units still there, after this year's issue at `f`; redemptions, bills and dividends are taken at it, so the claim never drifts. `opening`, `issued`: walked values."""
        held = opening + issued
        self.phi = np.where(held > 0, (self.phi * opening + f * issued) / np.where(held > 0, held, 1.0), self.phi)
        return self.phi

    def record(self, t, net, W0):
        """Year t's legislated net tax in life (n,) over its start-of-year wealth (n,), percent."""
        self.hist[(t - 1) % self.s['years']] = 100.0 * np.divide(net, W0, out=np.zeros_like(W0, dtype=float), where=W0 > 0)


def _col(a, x):
    return np.asarray(a, float).reshape((-1,) + (1,) * (np.ndim(x) - 1))


def _levels(e, T):
    """[(L, s)]: the output level gain L (T + 1,) of each lever in use and the share s of it that shows in asset values."""
    t, ap = np.arange(T + 1.0), e['asset_pass']
    ramp = np.minimum(t / e['ramp'], 1.0)
    out = []
    if e['effect_level_pct']:
        out.append((np.where(t >= 1, e['effect_level_pct'] / 100.0, 0.0), ap))
    if e['effect_growth_pts']:
        out.append(((1.0 + e['effect_growth_pts'] / 100.0) ** np.maximum(t - e.get('growth_start', 1) + 1, 0) - 1.0, ap))
    if e['effect_productivity_pct']:
        out.append((e['effect_productivity_pct'] / 100.0 * ramp, ap * e['capital_share']))
    if e['effect_efficiency_pct']:
        out.append((e['effect_efficiency_pct'] / 100.0 * ramp, ap))
    return out


def _grow(r, rate):
    """Rate `rate` (T, ...) compounded by the ratio r (T,) of an index; where the ratio is exactly 1 the rate is returned as it is (bits unchanged)."""
    r = _col(r, rate)
    return np.where(r == 1.0, rate, (1.0 + rate) * r - 1.0)


def paths(e, g, gdp_g):
    """(g, gdp_g) after the output levers: GDP growth by the product of the levels, the market return by the product of their asset-value indices (E1 to E4)."""
    g, gdp_g = np.asarray(g, float), np.asarray(gdp_g, float)
    lv = _levels(e, g.shape[0])
    if not lv:
        return g, gdp_g
    G, A = np.prod([1.0 + L for L, _ in lv], axis=0), np.prod([1.0 + s * L for L, s in lv], axis=0)
    return _grow(A[1:] / A[:-1], g), _grow(G[1:] / G[:-1], gdp_g)


def _absorb(a, x):
    """T1: x with the share `a` of its negative part absorbed (amplified when a < 0, 333c). An amplified loss of 100% or more is refused, never clipped (returns.py's rule)."""
    y = x - a * np.minimum(x, 0.0)
    if a < 0 and (y <= -1.0).any():
        raise ValueError(f'effect_shock_absorb {a} amplifies a return to {100 * np.min(y):.1f}%, at or below -100%: not clipped')
    return y


def household(e, g):
    """The households' own real return paths (T, P): B1 and M1 compound their extra return, T1 then absorbs its share of a negative return; the fund's return is not this. The household arm reads these paths only with market paths on (every `--fund` run, the council's); under fixed class gains (the feasibility map, `--fixed-gains`) its gains are constants and these three levers change nothing there (spec, Zero equals today)."""
    if not any(e[k] for k in HOUSEHOLD):
        return g
    t = np.arange(1, g.shape[0] + 1)
    h = _grow((1.0 + e['effect_base_pts'] / 100.0) * (1.0 + e['effect_inflow_pct'] / 100.0 * (t <= e['inflow'])), g) if e['effect_base_pts'] or e['effect_inflow_pct'] else g
    return _absorb(e['effect_shock_absorb'], h) if e['effect_shock_absorb'] else h


def apply(e, g, gdp_g):
    """(g, gdp_g, g_households): the market and GDP paths after the output levers and the households' own return; with e None, the paths as given and g again."""
    if e is None:
        return g, gdp_g, g
    g, gdp_g = paths(e, g, gdp_g)
    return g, gdp_g, household(e, g)


def dampen(e, x):
    """T1 on a class gain (a number or an array) outside the household path, as a driver applies it to a scenario's shock: the negative part reduced by the absorbed share; x as it is when T1 is 0 or e is None."""
    return x if e is None or not e['effect_shock_absorb'] else _absorb(e['effect_shock_absorb'], np.asarray(x, float))


def levy(e, net, T):
    """The levy `revenue.revenue` reads (a number or core/levy.py's lines) with the debt-service inflow added to its net (and gross): percent of GDP, linear over `effect_ramp_years`."""
    if e is None or not e['effect_debt_pct']:
        return net
    x = (e['effect_debt_pct'] * np.minimum(np.arange(1.0, T + 1) / e['ramp'], 1.0))[:, None]
    lines = net if isinstance(net, dict) else dict(net=net)
    return {**lines, 'net': lines['net'] + x, **({'gross': lines['gross'] + x} if 'gross' in lines else {})}


def fund_kw(e, kw):
    """`fs.kw(ctx)` with S1 and the spending elasticity (321c) handed to the replacement rule (`spend`, `elast`, `elast_ramp`); both need the rule on."""
    if e is None or not (e['effect_spend_share'] or e['effect_spend_elast'] != 1):
        return kw
    if 'repl' not in kw:
        raise ValueError('effect_spend_share and effect_spend_elast need the replacement rule (--fund waterfall --replacement ...): they scale the replaced revenue')
    el = e['effect_spend_elast'] != 1
    return {**kw, 'repl': {**kw['repl'], **({'spend': e['effect_spend_share']} if e['effect_spend_share'] else {}), **({'elast': e['effect_spend_elast'], 'elast_ramp': e['ramp']} if el else {})}}


def label(e):
    """The run record's statement (None when off): every size is an assumption, never an estimate."""
    return None if e is None else {**e, 'status': 'assumed, not estimated: the model measures the fiscal consequence of each size'}


def paydown_hook(pdn, gdp, T, P):
    """420c, 410c: the year-opening hook for the debt paydown: (t, y) -> dict(earned, saved) on the opening fund y.S + y.L; None when off. `.out()` is the records `debt_retired`, `interest_saved`."""
    if not pdn:
        return None
    pd = {k: np.zeros((T, P)) for k in ('debt_retired', 'interest_saved')}

    def year(t, y):
        K = np.maximum(y.S + y.L, 0.0)
        Pd = np.minimum(pdn['q'] * K, pdn['stock'] / 100.0 * np.asarray(gdp, float)[t])
        saved, earned = pdn['rate'] / 100.0 * Pd, y.earned
        if pdn['how'] == 'moved':
            earned = earned * (1.0 - Pd / np.where(K > 1e-9, K, 1.0))
        pd['debt_retired'][t], pd['interest_saved'][t] = Pd, saved
        return dict(earned=earned, saved=saved)
    year.name, year.at, year.out = 'paydown', 'open', lambda: pd
    return year


def paydown_setting(levers):
    """410c: the levers `debt_paydown_share` q (0, off, to 0.5) and `debt_paydown_fund` (model-specs/effects.md). None when q is 0: the constants are then not read."""
    q = levers.get('debt_paydown_share', 0)
    if q == 0 and not isinstance(q, bool):
        return None
    how, i, b = levers.get('debt_paydown_fund', 'moved'), levers.get('debt_real_rate_pct'), levers.get('debt_stock_gdp_pct')
    num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    if not (num(q) and 0 < q <= 0.5 and how in ('moved', 'held') and num(i) and i >= 0 and num(b) and b > 0):
        raise ValueError(f'debt_paydown_share lies in [0, 0.5], debt_paydown_fund is moved or held, debt_real_rate_pct at least 0, debt_stock_gdp_pct above 0: {q!r} {how!r} {i!r} {b!r}')
    return dict(q=float(q), how=how, rate=float(i), stock=float(b))
