"""Brief 413c (model-specs/returns-method.md 12): the fund's share of an external asset base, and the fall in its mean return that the share implies. numpy only.

The base is B(t) = `fund_base_gdp` x GDP of year 1 x (1 + `fund_base_growth`)^t; the share is s = K / B(t) on the opening fund K = S + L. A buyer of the share s must bid it away from holders whose demand has the elasticity z
(`fund_base_elasticity`), which cuts the income yield y0 = r0 - g by the factor (1 - s)^(1/z). The year's return is the drawn return less y0 x (1 - (1 - min(s, 1))^(1/z)): the mean falls, the spread of the draw stays.
A share of 1 or more is outside the model (the fund would own more than exists); it is recorded, and the fall stays at y0."""
import numpy as np


def setting(levers):
    """dict(base, growth, z) from the three levers; ValueError when one is missing or outside its range."""
    b, g, z = (levers.get(k) for k in ('fund_base_gdp', 'fund_base_growth', 'fund_base_elasticity'))
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in (b, g, z)) or not (b > 0 and z > 0 and g > -1):
        raise ValueError(f'return_size_effect share needs fund_base_gdp and fund_base_elasticity above 0 and fund_base_growth above -1: {b!r}, {g!r}, {z!r}')
    return dict(base=float(b), growth=float(g), z=float(z))


def step(s, r, K, gdp1, t):
    """(the year's earned return, the share) per path: `s` from `setting` with `r0` (the mean return of a small fund, a fraction) added by the runner, `r` the drawn return, `K` the opening fund, `gdp1` year 1's GDP, `t` the year from 0."""
    share = np.maximum(K, 0.0) / (s['base'] * gdp1 * (1.0 + s['growth']) ** t)
    y0 = max(s['r0'] - s['growth'], 0.0)
    return r - y0 * (1.0 - (1.0 - np.minimum(share, 1.0)) ** (1.0 / s['z'])), share


def hook(rsz, r, gdp, T, P):
    """420c: the year-opening hook for `return_size` (401c's formula, or 413c's share when `rsz` has `z`): (t, y) -> dict(earned); None when off. `y` is the year's state (y.S, y.L, y.earned); `.out()` is the hook's records (`rr`, and `fund_share` for the share form)."""
    if not rsz:
        return None
    re, share = np.zeros((T, P)), (np.zeros((T, P)) if 'z' in rsz else None)

    def year(t, y):
        if share is not None:
            re[t], share[t] = step(rsz, r[t], y.S + y.L, np.asarray(gdp, float)[0], t)
        else:
            re[t] = rsz['floor'] + (r[t] - rsz['floor']) / (1.0 + (np.maximum(y.S + y.L, 0.0) / (rsz['base'] * np.asarray(gdp, float)[t])) ** rsz['q'])
        return dict(earned=re[t])
    year.name, year.at, year.out = 'return_size', 'open', lambda: dict(rr=re, **({} if share is None else dict(fund_share=share)))
    return year


def return_size_setting(levers):
    """401c: the lever `return_size_effect` ('off', 'on' or 'share'). on: `return_size_base` M (a multiple of GDP above 0), `return_size_floor` r_floor (a real return) and `return_size_q` (above 0): the year's return is r_floor + (r - r_floor) / (1 + (K / (M GDP))^q) on the opening fund K = S + L. 413c share: core/asset_base.py. None when off, so a run and its record are as before."""
    if (e := levers.get('return_size_effect', 'off')) not in ('off', 'on', 'share'):
        raise ValueError(f'return_size_effect is off, on or share: {e!r}')
    if e != 'on':
        return None if e == 'off' else setting(levers)
    m, f, q = (levers.get(k) for k in ('return_size_base', 'return_size_floor', 'return_size_q'))
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in (m, f, q)) or not (m > 0 and q > 0):
        raise ValueError(f'return_size_effect on needs return_size_base and return_size_q above 0 and a number return_size_floor: {m!r}, {f!r}, {q!r}')
    return dict(base=float(m), floor=float(f), q=float(q))
