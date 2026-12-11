"""
out_revenue.py -- output group: revenue lines and the fund (model v3, brief 085c)
================================================================================
Interface: see groups.py. Fills O1d, OP1, OP3, OP4, OP5, OP6, OR1, OB1 from revenue.py's result `raw.r` (revenue.revenue); no value is computed here that the core
does not give, except B1b and B1c as a percent: over each window, the entries or exits over the payers of the year before (a ratio of sums; the core keeps the counts, and metrics.md B1b
gives the percent form the manifest asks for).
Metric to core: O1d M1e (r['M1e'] by retired tax, window mean over each horizon as M1), OP1 P1, OP3 P3, OP4 P4_ratio (the first year below zero is text, not a cell),
OP5 P5 (column of the tax, 0 = never retired), OP6 P6 by year, OR1 P7a and P7b (one value over all years after the fill; P7a is 0 or 1 per path, P7b is nan where no year
follows a fill), OB1 B1a to B1d read from `again({'ratio': r}, full=True)`, the only run that keeps the payer record, each at its own fill year's windows.
The retired taxes' names are the keys of `env.ctx.rec` (pack and lever file), never written here (R11).
"""

import numpy as np

from model_v3.core import revenue as rv

NAME = 'revenue'
IDS = ('O1d', 'OP1', 'OP3', 'OP4', 'OP5', 'OP6', 'OR1', 'OB1', 'OP8', 'OP9', 'OP10', 'OP11', 'OP12', 'OP13')   # OP8 to OP13 need a switch: filled by `switched` when `ctx.fund` is on (216c), else empty
RATIOS = {'r025': 0.25, 'r050': 0.5, 'r100': 1.0}       # OB1's `by.w_min` labels and the threshold ratios of the base they name


def _win(x, raw, w, k):
    """Ratio of sums of the (T, P) share x over the horizon k's window, weighted by w; the short window is nan where the reserve never fills, as headlines."""
    v = rv.window_mean(x, w, raw.lo[k], raw.hi[k])
    return np.where(raw.ok, v, np.nan) if k == 'short' else v


def _prev(x):
    """The year before, year 1 repeating its own start (the launch payers)."""
    return np.vstack([x[:1], x[:-1]])


def per_path(raw, env, again):
    """Per-path arrays: leaves are (P,) arrays, the structure is in the keys (see the module note)."""
    r, taxes = raw.r, list(env.ctx.rec)
    out = {'M1e': {t: {k: _win(r['M1e'][t], raw, r['gdp'], k) for k in raw.lo} for t in taxes},
           'P1': r['P1'], 'P3': r['P3'], 'P4': r['P4_ratio'], 'P5': {t: r['P5'][:, i] for i, t in enumerate(taxes)}, 'P6': dict(r['P6']),
           'P7a': r['P7a'].astype(float), 'P7b': np.where(np.isfinite(r['P7b']), r['P7b'], np.nan), 'B1': {}}
    for lab, ratio in RATIOS.items():
        a = again({'ratio': ratio}, full=True)
        run, gdp, flat = a.run, a.r['gdp'], np.ones_like(a.r['gdp'])
        rate = lambda x, k: 100 * _win(x, a, flat, k) / np.where(_win(_prev(run['payers']), a, flat, k) > 0, _win(_prev(run['payers']), a, flat, k), np.nan)
        out['B1'][lab] = {'B1a': {k: _win(a.r['B1a'], a, flat, k) for k in a.lo}, 'B1d': {k: _win(a.r['B1d'], a, gdp, k) for k in a.lo},
                          'B1b': {k: rate(run['entries'], k) for k in a.lo}, 'B1c': {k: rate(run['exits'], k) for k in a.lo}}
    return {**out, **switched(raw, env)}


QS = (('q50', 0.5), ('q90', 0.9), ('q100', 1.0))
GROUPS = dict(six='six', all_nine='all')


def _yearly(x, gdp):
    """One number a path (216c, as P3): the sum over the years of the yearly amount as a percent of that year's GDP."""
    return (100 * x / gdp).sum(axis=0)


def _run(flag):
    """Longest run of consecutive True years a path (310c): flag is (T, P)."""
    cur, best = np.zeros(flag.shape[1]), np.zeros(flag.shape[1])
    for row in flag:
        cur = np.where(row, cur + 1, 0.0)
        best = np.maximum(best, cur)
    return best


def _severity(f, gdp, new):
    """310c: size and duration of the refund and cost failures: total (sum of new unpaid, % of GDP), peak (largest unpaid stock, % of GDP), the peak share of the amount due, and the longest run of years unpaid."""
    tol = 1e-9
    share = np.where(f['due'] > tol, f['unpaid'] / np.maximum(f['due'], tol), 0.0)
    cnew = np.maximum(f['cost_unpaid'] - np.vstack([np.zeros((1, gdp.shape[1])), f['cost_unpaid'][:-1]]), 0.0)
    return dict(refund_total=_yearly(np.maximum(new - cnew, 0.0), gdp), refund_peak=(100 * f['unpaid'] / gdp).max(axis=0), refund_share=100 * share.max(axis=0), refund_run=_run(f['unpaid'] > tol),
                cost_total=_yearly(cnew, gdp), cost_peak=(100 * f['cost_unpaid'] / gdp).max(axis=0), cost_run=_run(f['cost_unpaid'] > tol))


def switched(raw, env):
    """OP8 to OP13 per-path arrays, only for the switches that are on (waterfall: OP9, OP10, OP13; replacement: OP8, OP11, OP12). A year is 1-based, nan where it is never reached (0 in the core); a share line is a 0 or 1 a path."""
    f, out = raw.r['fund'], {}
    if env.ctx.fund is None or env.ctx.fund['mode'] != 'waterfall':
        return out
    gdp, nan = raw.r['gdp'], lambda y: np.where(y > 0, y, np.nan).astype(float)
    close = np.vstack([np.zeros((1, gdp.shape[1])), (f['unpaid'] - f['carried_paid'])[:-1]])
    cprev = np.vstack([np.zeros((1, gdp.shape[1])), f['cost_unpaid'][:-1]])
    new = np.maximum(f['unpaid'] - close, 0.0) + np.maximum(f['cost_unpaid'] - cprev, 0.0)      # the year's new unpaid refunds and costs (a carried amount is not counted again)
    out['P9'] = {k: dict(T=nan(f[y]), never=(f[y] == 0).astype(float)) for k, y in (('S', 's_fill'), ('L', 'l_fill'), ('both', 'fill'))}
    out['P10'] = dict(closed=((f['refund_unpaid_year'] == 0) & (f['cost_unpaid_year'] == 0)).astype(float), s_zero_after_refunds=(f['s_zero_after_refunds_year'] > 0).astype(float), unpaid=_yearly(new, gdp),
                      unpaid_year=np.where(f['insolvent_year'] > 0, f['insolvent_year'], 0).astype(float), **_severity(f, gdp, new))
    out['P13'] = dict(draw=_yearly(f['dL_refund'], gdp), below_target=f['l_below_n'].astype(float))
    if env.ctx.fund['replacement']:
        rp = raw.r['repl']
        out['P8'] = {(g, q): dict(T=nan(rp['T'][(k, v)]), never=(rp['T'][(k, v)] == 0).astype(float)) for g, k in {**GROUPS, **{n: n for n in rp['names']}}.items() for q, v in QS}
        out['P11'] = dict(met=(f['political_n'] == 0).astype(float), shortfall=raw.r['P3'], years=f['political_n'].astype(float),
                          peak=(100 * f['unmet'] / raw.r['gdp']).max(axis=0), run=_run(f['unmet'] > 1e-9))
        out['P12'] = dict(paused=rp['paused_years'].astype(float), longest=rp['longest_pause'].astype(float))
    return out


def cells(e):
    """{output id: {(horizon, by, line): array}} from this group's per-path results of one schedule."""
    one = lambda x: {('single', (), None): x}
    return {'O1d': {(k, (('per', t),), None): v for t, hs in e['M1e'].items() for k, v in hs.items()},
            'OP1': one(e['P1']), 'OP3': one(e['P3']), 'OP4': one(e['P4']),
            'OP5': {('single', (('per', t),), None): v for t, v in e['P5'].items()},
            'OP6': {('single', (('year', y),), None): v for y, v in e['P6'].items()},
            'OR1': {('single', (), ln): e[ln] for ln in ('P7a', 'P7b')},
            'OB1': {(k, (('w_min', lab),), ln): v for lab, lns in e['B1'].items() for ln, hs in lns.items() for k, v in hs.items()},
            **{oid: {('single', by, ln): v for by, lns in rows.items() for ln, v in lns.items()} for oid, rows in _rows(e).items()}}


def _rows(e):
    """{OP id: {by: {line: per-path array}}} of the switched ids present in `e` (the keys are the manifest's `by` pairs)."""
    one = lambda d: {(): d}
    return {**({'OP9': {(('reserve', k),): v for k, v in e['P9'].items()}, 'OP10': one(e['P10']), 'OP13': one(e['P13'])} if 'P9' in e else {}),
            **({'OP8': {(('group', g), ('share', q)): v for (g, q), v in e['P8'].items()}, 'OP11': one(e['P11']), 'OP12': one(e['P12'])} if 'P8' in e else {})}
