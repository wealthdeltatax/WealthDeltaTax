"""
levy.py -- the corporate levy as a credited collection device (model v3, brief 284c; model-specs/corporate-levy.md)
===================================================================================================================
Layer L1 (architecture.md 5.1). Imports numpy only. No file is read and nothing runs at import (R8). No country appears here (R11).

`setting(levers)` is None for the lever `corporate_levy: constant` (the default: M1b is I-D7a percent of GDP every year, as before) and {'tau': tau_0} for `credited`;
tau is the lever grid's one tau_0, so a grid of several is refused (the levy rate is not a sweep of this brief). `net(cfg, theta, g, gdp_g)` is what `revenue.revenue` takes as `levy`.

THE RULE (percent of GDP, real terms, per path and year; g the path's real return, gdp_g real GDP growth, m market cap over GDP)
   gross   G_t = 100 tau m_{t-1} max(g_t, 0) / (1 + gdp_g_t)        nothing in a loss year, and no refund
   credit  C_t = s_in G_t     the part held inside the UK household base, a credit against those households' own WDT: it adds no revenue
   net     N_t = (1 - s_in) G_t     the receipt, M1b
m_0 = I-D7e / 100. Default `anchored`: m stays m_0 (market cap re-anchored to GDP). `compound` (the size study only, cfg['mc']): m_t = m_{t-1} (1 + g_t) / (1 + gdp_g_t).
s_in = I-D7f / 100. The household WDT on the inside holders' gain is already in M1a, so the credit nets in aggregate and is not taken from M1a again; timing, buybacks and
issuance are not modelled. `g` is the pack's real capital return, not an equity price return (corporate-levy.md).
"""
import numpy as np

MC = ('anchored', 'compound')


def setting(levers):
    """None for `constant`; {'tau': tau_0} for `credited`; ValueError otherwise or when the tau_0 grid has more than one point."""
    v = levers.get('corporate_levy', 'constant')
    if v == 'constant':
        return None
    taus = levers['axes']['tau_0']
    if v != 'credited' or len(taus) != 1:
        raise ValueError(f"corporate_levy must be 'constant' or 'credited' with one tau_0 on the grid, not {v!r} with {taus}")
    return dict(tau=float(taus[0]))


def lines(cfg, theta, g, gdp_g):
    """{'net', 'gross', 'credit'}: three (T, P) arrays, percent of GDP."""
    g = np.asarray(g, float)
    gg = np.broadcast_to(np.asarray(gdp_g, float).reshape(g.shape[0], -1), g.shape)
    mode = cfg.get('mc', 'anchored')
    if mode not in MC:
        raise ValueError(f'mc must be one of {MC}, not {mode!r}')
    s, m0 = theta['I-D7f'] / 100.0, theta['I-D7e'] / 100.0
    m = np.full(g.shape, m0) if mode == 'anchored' else m0 * np.cumprod(np.vstack([np.ones((1, g.shape[1])), ((1.0 + g) / (1.0 + gg))[:-1]]), axis=0)     # m_{t-1} at row t
    gross = 100.0 * cfg['tau'] * m * np.maximum(g, 0.0) / (1.0 + gg)
    return dict(net=(1.0 - s) * gross, gross=gross, credit=s * gross)


def net(cfg, theta, g, gdp_g):
    """What `revenue.revenue` reads as `levy`: the register's constant I-D7a when cfg is None, else `lines`."""
    return theta['I-D7a'] if cfg is None else lines(cfg, theta, g, gdp_g)
