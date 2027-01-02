"""543c S2: the lever `declaration_check`: the chance that a look calls the auction rises with how far a Route D figure stands from the true value (WDT.md 4.7). Household arm; layer L1; numpy only.
off (default): the flat hazard I-D14b, as before. A dict turns it on: sigma (sd of one body's log estimate over the true value; required), and, in sigmas, m (margin, 2) and m_entry (margin of the look at the opening figure, 1);
rho (correlation of the three errors, 0.3); hazard (yearly chance of a look, per year of the figure's age, 0.02). The share of each holding returned is re-priced at the true value by `kernel.declare` (up: taxed; down: nothing refunded).
It is an expected share, not a drawn event: the line has no memory of a call, so a holder who declares a ratio goes on doing so at the next reset (S1's `persist`). The fee of a call is not charged (S1d: under 0.02 points of the holder's gain)."""
import math

import numpy as np

DEFAULTS = dict(m=2.0, m_entry=1.0, rho=0.3, hazard=0.02)
_Z, _W = np.polynomial.hermite_e.hermegauss(120)
_W = _W / _W.sum()
_GRID = np.linspace(-40.0, 40.0, 8001)                  # ln(true / declared) in sigmas
_TABLES = {}


def table(m, rho):
    """The chance of a call on the grid: all three bodies beyond the margin the same way."""
    if (m, rho) not in _TABLES:
        phi = np.vectorize(lambda v: 0.5 * (1.0 + math.erf(v / math.sqrt(2.0))))
        _TABLES[m, rho] = sum(phi((s - math.sqrt(rho) * _Z - m) / math.sqrt(1.0 - rho)) ** 3 @ _W for s in (_GRID[:, None], -_GRID[:, None]))
    return _TABLES[m, rho]


class Check:
    """The setting, called by `kernel.declare` under `route_d_timing reset`."""

    def __init__(self, sigma, m=2.0, m_entry=1.0, rho=0.3, hazard=0.02):
        self.sigma, self.m, self.m_entry, self.rho, self.hazard = sigma, m, m_entry, rho, hazard

    def chance(self, true, declared, m):
        ok = (true > 0) & (declared > 0)
        u = np.log(np.where(ok, true, 1.0) / np.where(ok, declared, 1.0)) / self.sigma
        return np.interp(u, _GRID, table(m, self.rho))

    def __call__(self, book, x, reset):
        """The share of each line's holding re-priced this year. `reset`: the lines that declare afresh this year (no look in that year)."""
        book.t_fig = np.where(reset, book.t, book.t_fig)
        q = np.minimum(1.0, self.hazard * (book.t - book.t_fig)) * self.chance(x['V'], x['bp'], self.m)
        if book.t == 1:                                  # every opening figure is looked at, against the opening value
            entry = self.chance(x['v0'], x['bp'], self.m_entry)
            q = entry + (1.0 - entry) * q
        return q


def refuse():
    raise ValueError('declaration_check needs route_d_timing reset, route_d_auctions on and auction_fall on')


def setting(v):
    """None (off) or the Check."""
    if v == 'off':
        return None
    if not isinstance(v, dict) or 'sigma' not in v or set(v) - {'sigma', *DEFAULTS}:
        raise ValueError(f"declaration_check must be 'off' or a dict with sigma and optionally {tuple(DEFAULTS)}, not {v!r}")
    p = {**DEFAULTS, **v}
    if not all(isinstance(a, (int, float)) and not isinstance(a, bool) and math.isfinite(a) for a in p.values()) or not (p['sigma'] > 0 and p['m'] >= 0 and p['m_entry'] >= 0 and 0 <= p['rho'] < 1 and 0 <= p['hazard'] <= 1):
        raise ValueError(f'declaration_check: sigma must be above zero, the margins (m, m_entry) not negative, rho in [0, 1), hazard in [0, 1]: {p!r}')
    return Check(**p)
