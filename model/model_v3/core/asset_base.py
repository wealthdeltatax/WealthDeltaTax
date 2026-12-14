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
