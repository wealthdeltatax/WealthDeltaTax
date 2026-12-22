"""
levy.py -- the corporate levy as a credited collection device (model v3, brief 284c; model-specs/corporate-levy.md)
===================================================================================================================
Layer L1 (architecture.md 5.1). Imports numpy only. No file is read and nothing runs at import (R8). No country appears here (R11).

`setting(levers)` is None for the lever `corporate_levy: constant` (the default: M1b is I-D7a percent of GDP every year, as before), {'tau': tau_0} for `credited` and
{'tau': tau_0, 'kind': 'tranche', 'tau_m': ceiling} for `tranche` (brief 293c); tau is the lever grid's one tau_0, so a grid of several is refused. `net(cfg, theta, g, gdp_g)` is what `revenue.revenue` takes as `levy`.

THE RULE (percent of GDP, real terms, per path and year; g the path's real return, gdp_g real GDP growth, m market cap over GDP)
   gross   G_t = 100 tau m_{t-1} max(g_t, 0) / (1 + gdp_g_t)        nothing in a loss year, and no refund
   credit  C_t = s_in G_t     the part held inside the household base, a credit against those households' own WDT: it adds no revenue
   net     N_t = (1 - s_in) G_t     the receipt, M1b
m_0 = I-D7e / 100. Default `anchored`: m stays m_0 (market cap re-anchored to GDP). `compound` (the size study only, cfg['mc']): m_t = m_{t-1} (1 + g_t) / (1 + gdp_g_t).
s_in = I-D7f / 100. The household WDT on the inside holders' gain is already in M1a, so the credit nets in aggregate and is not taken from M1a again; timing, buybacks and
issuance are not modelled. `g` is the pack's real capital return, not an equity price return (corporate-levy.md).

TRANCHE (293c): native share n (I-D7j) is attributed and credited at tau_0; the foreign rest f = 1 - n pays tau_f (I-D7g) on the attributed share a (I-D7i) and tau_h = ratio (I-D7h) x tau_f on the
unattributed, tau_h <= tau_m. net = f (a tau_f + (1 - a) tau_h) U, credit = n tau_0 U, gross = credit + net (tau_prov = gross / U is an output), U = 100*m*max(g, 0) / (1 + gdp_g).

PHASE (301c, spec Phase-in): `levy_phase` fixed (default) or ramp with `levy_phase_years` P: net, gross and credit times min(t / P, 1), t = 1 in year 1; fixed and P 0 change nothing.
with_retirement (411c): the lines are unscaled here and `net` marks them; the scale (the share retired of the lever `levy_phase_lines`' taxes) is read year by year inside the waterfall (spec, Coupled to retirement).
"""
import numpy as np

MC = ('anchored', 'compound')
TOP_UP = dict(trigger=0.0, step=0.1, ceiling=0.9, dwell=0, tau_f=False)          # 412c: the defaults of a `levy_top_up` dict
PHASES = ('fixed', 'ramp', 'with_retirement')


def setting(levers):
    """None for `constant`; {'tau': tau_0} for `credited`; ValueError otherwise or when the tau_0 grid has more than one point."""
    v = levers.get('corporate_levy', 'constant')
    ph, yrs = levers.get('levy_phase', 'fixed'), levers.get('levy_phase_years', 0)
    if ph not in PHASES or isinstance(yrs, bool) or not isinstance(yrs, int) or yrs < 0:
        raise ValueError(f"levy_phase must be one of {PHASES} and levy_phase_years a whole number of 0 or more, not {ph!r} and {yrs!r}")
    if ph == 'with_retirement' and levers.get('effect_debt_pct', 0):
        raise ValueError("levy_phase 'with_retirement' with effect_debt_pct: that inflow is carried in the levy line and would be scaled with it")
    top = top_up(levers, v)
    if v == 'constant':
        if ph == 'with_retirement' or ph == 'ramp' and yrs > 0:
            raise ValueError(f"levy_phase {ph!r} needs corporate_levy 'credited' or 'tranche', not 'constant'")
        return None
    if v not in ('credited', 'tranche'):                                              # 351c B3: the name is checked before the grid is read
        raise ValueError(f"corporate_levy must be 'constant', 'credited' or 'tranche', not {v!r}")
    taus = levers['axes']['tau_0']
    if len(taus) != 1:
        raise ValueError(f"corporate_levy must be 'constant', 'credited' or 'tranche' with one tau_0 on the grid, not {v!r} with {taus}")
    cfg = dict(tau=float(taus[0])) if v == 'credited' else dict(tau=float(taus[0]), kind='tranche', tau_m=float(max(levers['axes']['tau_m'])))
    cfg = cfg if top is None else {**cfg, 'topup': top}
    if ph == 'with_retirement':
        return {**cfg, 'couple': tuple(levers['levy_phase_lines'])}          # 411c: the taxes whose retired share scales the levy
    return {**cfg, 'phase_years': yrs} if ph == 'ramp' and yrs > 0 else cfg


def top_up(levers, levy):
    """412c: None for `levy_top_up: off` (default), else its dict with the defaults; ValueError outside the options."""
    s = levers.get('levy_top_up', 'off')
    if s == 'off':
        return None
    if not isinstance(s, dict) or set(s) - set(TOP_UP) - {'signal'} or s.get('signal', 'shortfall') not in ('shortfall', 'runway') or levy != 'tranche':
        raise ValueError(f"levy_top_up is off or a dict with keys among {sorted(TOP_UP)} and needs corporate_levy 'tranche', not {s!r} with {levy!r}")
    c = {**TOP_UP, **s}
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    ceil_max = float(max(levers['axes']['tau_m']))
    if not (num(c['trigger']) and c['trigger'] >= 0 and num(c['step']) and c['step'] > 0 and num(c['ceiling']) and 0 < c['ceiling'] <= ceil_max
            and isinstance(c['dwell'], int) and not isinstance(c['dwell'], bool) and c['dwell'] >= 0 and isinstance(c['tau_f'], bool)):
        raise ValueError(f"levy_top_up: trigger 0 or more (% of GDP), step above 0, ceiling above 0 and at most tau_m {ceil_max}, dwell a whole number of 0 or more, tau_f true or false: {c!r}")
    return c


class TopUp:
    """412c: the council's temporary top-up of tau_h (and, with `tau_f`, of tau_f) after a shortfall; the waterfall calls `year` once a year, in order. `unit` (T, P) is the percent of GDP collected per unit of rate."""

    def __init__(self, c, unit, theta):
        self.c, self.unit = c, unit
        self.f, self.a, self.tf = 1.0 - theta['I-D7j'] / 100.0, theta['I-D7i'] / 100.0, theta['I-D7g'] / 100.0
        self.th = self.tf * theta['I-D7h']
        low = min(self.th, self.tf) if c['tau_f'] else self.th
        self.k_max = max(int(np.ceil((c['ceiling'] - low) / c['step'] - 1e-9)), 0)
        self.k, self.quiet = np.zeros(unit.shape[1], int), np.zeros(unit.shape[1], int)
        self.LEVEL = np.zeros(unit.shape, int)

    def move(self, t, k):
        """481c: (P,) the extra net receipt of year t at the levels `k` (0 the base, the floor), set by the council's priority rule or by the runway."""
        self.k = np.clip(k, 0, self.k_max)
        self.LEVEL[t] = self.k
        return self._extra(t)

    def year(self, t, short):
        """(P,) the extra net receipt of year t (percent of GDP); `short` (P,) the shortfall of year t - 1 (percent of GDP). One step up in a year after a shortfall above the trigger; back to the base after more than `dwell` quiet years."""
        c = self.c
        trig = short > c['trigger']
        self.quiet = np.where(trig, 0, self.quiet + 1)
        self.k = np.where(self.quiet > c['dwell'], 0, np.where(trig, np.minimum(self.k + 1, self.k_max), self.k))
        self.LEVEL[t] = self.k
        return self._extra(t)

    def _extra(self, t):
        c = self.c
        up = lambda rate: np.maximum(np.minimum(rate + self.k * c['step'], c['ceiling']), rate) - rate
        return self.unit[t] * self.f * (self.a * (up(self.tf) if c['tau_f'] else 0.0) + (1.0 - self.a) * up(self.th))


def tranche(cfg, theta, amt):
    """The tranche rule (293c): {'net', 'gross', 'credit'}; `amt(rate)` is the percent of GDP collected at `rate` (same expression as `credited`, so equal rates give equal bits)."""
    n, a, tf = theta['I-D7j'] / 100.0, theta['I-D7i'] / 100.0, theta['I-D7g'] / 100.0
    th = tf * theta['I-D7h']
    if not (0.0 <= n <= 1.0 and 0.0 <= a <= 1.0 and tf >= 0.0 and theta['I-D7h'] >= 1.0):
        raise ValueError(f'tranche rows out of range: n {n}, a {a}, tau_f {tf}, ratio {theta["I-D7h"]} (ratio is tau_h / tau_f, at least 1)')
    if th > cfg['tau_m']:
        raise ValueError(f"tau_h = {th} is above tau_m = {cfg['tau_m']} (paper 6a B.2.3: the ceiling)")
    net, credit = amt((1.0 - n) * (a * tf + (1.0 - a) * th)), amt(n * cfg['tau'])
    return dict(net=net, gross=net + credit, credit=credit)


def lines(cfg, theta, g, gdp_g, unit=False):
    """{'net', 'gross', 'credit'}: three (T, P) arrays, percent of GDP; `unit` adds 'unit', the percent of GDP per unit of rate (412c)."""
    g = np.asarray(g, float)
    gg = np.broadcast_to(np.asarray(gdp_g, float).reshape(g.shape[0], -1), g.shape)
    mode = cfg.get('mc', 'anchored')
    if mode not in MC:
        raise ValueError(f'mc must be one of {MC}, not {mode!r}')
    m0 = theta['I-D7e'] / 100.0
    m = np.full(g.shape, m0) if mode == 'anchored' else m0 * np.cumprod(np.vstack([np.ones((1, g.shape[1])), ((1.0 + g) / (1.0 + gg))[:-1]]), axis=0)     # m_{t-1} at row t
    amt = lambda rate: 100.0 * rate * m * np.maximum(g, 0.0) / (1.0 + gg)
    if cfg.get('kind') == 'tranche':
        out = tranche(cfg, theta, amt)
    else:
        s, gross = theta['I-D7f'] / 100.0, amt(cfg['tau'])
        out = dict(net=(1.0 - s) * gross, gross=gross, credit=s * gross)
    if unit:
        out['unit'] = amt(1.0)
    P = cfg.get('phase_years', 0)
    return out if not P else {k: v * np.minimum(np.arange(1, g.shape[0] + 1) / P, 1.0)[:, None] for k, v in out.items()}


def net(cfg, theta, g, gdp_g):
    """What `revenue.revenue` reads as `levy`: the register's constant I-D7a when cfg is None, else `lines`."""
    if cfg is None:
        return theta['I-D7a']
    out = lines(cfg, theta, g, gdp_g, unit='topup' in cfg)
    if 'topup' in cfg:
        out['topup'] = TopUp(cfg['topup'], out.pop('unit'), theta)
    return {**out, **({'couple': cfg['couple']} if cfg.get('couple') else {})}          # 411c, 412c: both are applied inside the fund's year loop


def couple_hook(cpl, own_A, d, lb, unit, P):
    """420c, 411c/412c: the year-opening hook for the coupled levy: the year's levy joins y.rec, and with `own_A` the reserve unit A, S* and l A follow the receipts (`unit` is fund_design.reserve_unit). Changes arrays in place; None when off.
    `y` holds rec, ref, A, st, lA (arrays by year), rc, rs (the records so far), gdp and `council` (the waterfall's hook)."""
    if cpl is None:
        return None

    def year(t, y):
        gdp = None if y.gdp is None else np.asarray(y.gdp, float)
        cpl['scale'][t] = y.council.retired(cpl['lines']) if cpl['lines'] else 1.0
        cpl['levy'][t] = cpl['scale'][t] * cpl['full'][t]
        if cpl.get('topup') is not None:                                              # 412c: on last year's shortfall (not raised, unpaid, or borrowed), percent of GDP
            short = np.zeros(P) if t == 0 else 100.0 * (y.rc['unmet'][t - 1] + y.rc['unpaid'][t - 1] + (y.rs['gov_draw'][t - 1] if y.rs else 0.0)) / gdp[t - 1]
            top, pol, ctl = cpl['topup'], getattr(y.council, 'policy', None), getattr(y.council, 'ctl', None)
            if pol:                                                                   # 481c: the priority rule holds the level (set last year)
                pol.levy_max = top.k_max
                extra = top.move(t, pol.levy_k)
            elif top.c.get('signal') == 'runway':                                     # 481c: both ways on the runway the council read last year, floor at the base
                if ctl is None:
                    raise ValueError("levy_top_up signal runway reads the council's runway: it needs council_control")
                seen = ctl.RUN[t - 1] if t else np.full(P, ctl.c['r_high'] - 1.0)
                extra = top.move(t, top.k + np.where(seen < ctl.c['r_low'], 1, np.where(seen >= ctl.c['r_high'], -1, 0)) * y.council.started)
            else:
                extra = top.year(t, short)
            cpl['extra'][t] = cpl['scale'][t] * extra
            cpl['levy'][t] += cpl['extra'][t] / 100.0 * gdp[t]
        y.rec[t] = y.rec[t] + cpl['levy'][t]
        if own_A and d['a'] != 'A3':
            y.A[t] = unit((y.rec - y.ref)[:t + 1], d, y.ref[:t + 1])[-1]
            y.st[t] = d['s'] * y.A[t] if d['s_b'] is None else y.st[t]
            if lb != 'a3':
                y.lA[t] = d['l'] * y.A[t] if not isinstance(lb, float) else np.minimum(d['l'] * y.A[t], lb * gdp[t])
        return {}
    year.name, year.at, year.out = 'couple', 'open', lambda: {}
    return year
