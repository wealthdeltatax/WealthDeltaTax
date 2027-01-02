"""
switches.py -- the household arm's labelled scenario switches (model v3, brief 138c)
==============================================================================Layer 3.6: numpy only; `arm.build` calls it. A switch is a scenario axis, never a central case, and its default leaves every output as it was. The arm dict names the setting.

`fund_return`: what the public fund earns. `safe` (default) is the household arm's stand-in, the net financial class return (a low case, no register row); `market` credits every class of the fund, and the
levy's safe share, at the year's market return of the path (the legacy arm's fund return), so P6, M1c and the long M1 net read as a range across both settings.

Brief 139c adds the register-read scenario values (all (J) rows, `inputs.md`): `lien_rate` (I-D1m, the one real deferral rate of the pension lien and the Route B lien; `low` 0, `central` 2 (default), `high` 3 % real), `pension_basis`
(I-D1n, the multiplier on the opening pension stock; `ons` 1.00 = the pack (default), `ifs` the row's central, `ifs_high` its high), and the household arm's 10 death phases (a numerical approximation, not a row; the legacy arm keeps 6).
The housing gain is read from I-D1o (central) in `arm.household_inputs`. `scenario` states each in the run record.
"""
import numpy as np

from model_v3.core import check as ck, units as un

FUND = ('safe', 'market')
MARKET_LABEL = "the path's market return, like the legacy arm (a labelled scenario value: the fund_return axis, the high case)"


def pension_gain_lien(levers):
    """425c, the lever `pension_gain_lien`; on by default since 433c (author, 2026-12-16): True for `on` (the default): the gain tax of a line with no units on any route (421c: charged to nothing) is carried as a lien on the pension, settled at death up to the pension (N18, 138c); None for `off`, the labelled arm that reproduces 421c's world (charged to nothing). Household arm only: the legacy arm keeps no ledger and ignores it, bit for bit."""
    v = levers.get('pension_gain_lien', 'on')
    if v not in ('off', 'on'):
        raise ValueError(f"pension_gain_lien must be 'off' or 'on', not {v!r}")
    return True if v == 'on' else None


def lien_netting(levers):
    """433c, the lever `lien_netting` (a council decision; default `net`, as 425c built it): None for `net`, 'gross' for `gross`: the pension-gain lien is collected, accrued and settled exactly as under net, but the assessment reads the gross pension, so the line's base and its rate do not see the lien. Read only with `pension_gain_lien` on."""
    v = levers.get('lien_netting', 'net')
    if v not in ('net', 'gross'):
        raise ValueError(f"lien_netting must be 'net' or 'gross', not {v!r}")
    return 'gross' if v == 'gross' else None


def pgl(ctx, cls):
    """`cls` itself when the lever is off; else a subclass whose book hands the tax no route can carry to the lien callback (kernel.assess); under `lien_netting` gross the hook also keeps that lien out of the kernel's pension."""
    if getattr(ctx, 'pglien', None) is None:
        return cls
    gross = getattr(ctx, 'lnet', None) == 'gross'

    class PensionGainLien(cls):
        pg_lien = True
        ln_gross = gross
    return PensionGainLien


def fund_return(a):
    """The fund_return of an arm dict, checked."""
    v = a.get('fund_return', 'safe')
    if v not in FUND:
        raise ValueError(f"fund_return must be one of {FUND}, not {v!r}")
    return v


def fund(a, safe, label, g=None):
    """(safe, label) of the arm under its fund_return: `safe` is the household stand-in series function and `label` the run record; `market` replaces the safe series by the market return `g` (T, P) and says so in the label."""
    if fund_return(a) == 'safe' or g is None:
        return safe, label
    return (lambda T, P: np.asarray(g, float)[:T]), {**label, 'safe_return': MARKET_LABEL, 'scenario': {**label['scenario'], 'fund_return': 'market'}}


HORIZON = 100                                                                                     # years the floor holds a line's wealth at or above zero


def floor_saving(cls, state, gain, growth):
    """(state, report): the shaped saving ratio limited line by line so that wealth never goes below zero (no borrowing; the author's ruling of 2026-11-24 on 147c). A line's offset is the shape's; its factor `lam` in [0, 1] is the largest (bisection) for which the line's untaxed path
    through the arm's own yearly step (`free`, the scenario rates) keeps total wealth at or above zero for `HORIZON` years; lines whose offset is not negative, or that hold wealth already, keep lam = 1. Aggregate saving then equals `flat`'s only where no line is floored. The report: lines floored and
    the dissaving the floor removes, which raises aggregate saving above `flat`'s (points of the income-weighted mean ratio)."""
    s0, sh = np.asarray(state['sav0'], float), np.asarray(state['sav'], float)
    d, probe, g = sh - s0, cls(state, gain, growth), np.zeros((HORIZON, 1))

    def holds(lam):                                                                               # per line: wealth stays at or above zero on the untaxed path (or the offset is not negative)
        probe.st = {**state, 'sav': s0 + lam * d}
        f = probe.free(g)[:, :, 0]
        return (np.cumprod(np.where(np.isfinite(f), f, 1.0), 0).min(0) >= 0) | (d >= 0)

    lo, hi, bad = np.zeros(len(d)), np.ones(len(d)), ~holds(np.ones(len(d)))
    for _ in range(40):
        mid = np.where(bad, 0.5 * (lo + hi), 1.0)
        good = holds(mid)
        lo, hi = np.where(bad & good, mid, lo), np.where(bad & ~good, mid, hi)
    lam = np.where(bad, lo, 1.0)
    w = state['income'] * state['adults']
    return {**state, 'sav': s0 + lam * d}, dict(lines_floored=int(bad.sum()), saving_added_pts=float(100 * (w * ((s0 + lam * d) - sh)).sum() / w.sum()), lam=lam)


def floored(a, cls):
    """`cls` itself under `flat`; under a saving shape a subclass whose state carries the floored saving ratio (`floor_saving`, computed once per arm) and keeps its report in `floor_report`."""
    if a.get('saving_shape', 'flat') == 'flat':
        return cls

    class Floored(cls):
        def __init__(self, state, gain, growth=0.0, c=None, mu=None):
            memo = a.setdefault('_floor', {})
            if 'st' not in memo:
                memo['st'], memo['report'] = floor_saving(cls, state, gain, growth)
            super().__init__(memo['st'], gain, growth, c, mu)
            self.floor_report = memo['report']

    return Floored


def hook(a, cls):
    cls = floored(a, cls)
    """The hook class of the arm: `cls` itself under `safe`; under `market` a subclass that keeps each year's market return `g` (per line) of its book and gives it as the ledger's class returns (the household's own balances keep the scenario class returns)."""
    if fund_return(a) == 'safe':
        return cls

    class MarketFund(cls):
        def pre(self, book, t, g):
            self.mk = [] if book is not self.book else self.mk
            self.mk.append(np.asarray(g, float))
            return super().pre(book, t, g)

        def class_returns(self):
            return {k: self.mk[-1] for k in ('property', 'net_financial', 'physical')}

        def class_paths(self, T, P):
            m = np.array(self.mk)[:, ::len(self.st['income'])]
            return {k: m for k in ('property', 'net_financial', 'physical')}

    return MarketFund


TAIL = {'off': None, 'ast_low': (14.4, False), 'ast_high': (16.5, False), 'ast_low_e0': (14.4, True), 'ast_high_e0': (16.5, True)}   # top_tail (147c): the published top-1% share in percent (Advani, Summers and Tarrant 2025, pp. 1, 12) and whether I-D4e is taken as 0
SHAPES = ('flat', 'mild', 'steep')
PCT = np.array([5, 15, 25, 35, 45, 55, 65, 75, 85, 94.5, 99.5, 100, 100, 100.0])                 # the lines' adult-percentile midpoints (145r): D1 to D9, D10a, D10b, the three named-list tiers
STEP = 0.07                                                                                       # the shapes' size, a scenario value (145r): the 7 point step and the 7 point rise
POINTS = ('low', 'central', 'high')
BASIS = {'ons': 'low', 'ifs': 'central', 'ifs_high': 'high'}
N_PHASE = 10                                                  # the household arm's death phases (149c): a numerical approximation, the legacy arm keeps 6


def _arm(arm):
    return {'arm': arm} if isinstance(arm, str) else dict(arm)


def _row(a, key, ctx, row, pts, default):
    p = a.get(key, default)
    if p not in pts:
        raise ValueError(f"{key} must be one of {tuple(pts)}, not {p!r}")
    return getattr(ctx.reg[row], pts[p] if isinstance(pts, dict) else p)


def lien_rate(a, ctx):
    """The real deferral rate (a fraction) of the arm dict `a`: the I-D1m point named by `lien_rate` (default `central`)."""
    return _row(a, 'lien_rate', ctx, 'I-D1m', POINTS, 'central') / 100


def pension_multiplier(a, ctx):
    """The multiplier on the opening pension stock: the I-D1n point named by `pension_basis` (default `ons`, 1.00)."""
    return _row(a, 'pension_basis', ctx, 'I-D1n', BASIS, 'ons')


def housing_gain(ctx):
    """The real housing holding gain (a fraction): the I-D1o central."""
    return ctx.reg['I-D1o'].central / 100


def inflation(levers):
    """549c, the lever `inflation_tax`: None at 0 (the default: the tax applies to the change after inflation), else the constant rate p a year, in [0, 1): the stored sums a nominal law would leave unindexed lose 1 / (1 + p) each year."""
    v = levers.get('inflation_tax', 0)
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 <= v < 1:
        raise ValueError(f'inflation_tax is a rate a year in [0, 1), not {v!r}')
    return float(v) or None


def lien_kw(ctx):
    """The book keywords the household arm adds to the run's `lam`: the lien deferral rate; none for the legacy arm."""
    a = _arm(ctx.arm)
    return dict(r_def=lien_rate(a, ctx), **(ctx.settle or {})) if a['arm'] == 'household' else {}


SETTLE = (('route_d_timing', 'd_timing', ('annual', 'reset')), ('route_d_resets', 'd_resets', ('death', 'soft5', 'hard5', 'fall')), ('death_waiver', 'death_waiver', ('none', 'hard', 'any')),
          ('forced_reset_lien', 'forced_lien', ('off', 'on')), ('settlement_floor', 'floor', ('off', 'on')), ('lien_refunds', 'lien_refunds', ('off', 'on')), ('estate_refund', 'estate_refund', ('off', 'on')), ('route_d_auctions', 'auctions', ('off', 'on')),
          ('route_b_payment', 'b_mode', ('sale', 'lien')),
          ('lien_refunds_routes', 'lien_refunds_routes', ('off', 'on')), ('auction_fall', 'auction_fall', ('off', 'on')), ('units_in_base', 'units_in_base', ('off', 'on')),
          ('lien_falls_pension', 'pg_falls', ('off', 'on')), ('lien_rate_fund', 'lien_fund', ('off', 'on')))


def settlement(levers):
    """500c: the book keywords of the Route D, lien and floor levers (the first value of each is the default), None when every one is at its default. `waiver_years` is the grace period of `death_waiver`. Household arm only."""
    out = {}
    for key, kw, values in SETTLE:
        v = levers.get(key, values[0])
        if v not in values:
            raise ValueError(f'{key} must be one of {values}, not {v!r}')
        if v != values[0]:
            out[kw] = True if values == ('off', 'on') else v
    if out.get('auction_fall') and not out.get('auctions'):
        raise ValueError('auction_fall needs route_d_auctions on: without it no corrective auction acts')
    if check := ck.setting(levers.get('declaration_check', 'off')):                                   # 543c
        out['check'] = check if out.get('d_timing') == 'reset' and out.get('auctions') and out.get('auction_fall') else ck.refuse()
    for key, kw in (('route_b_to_d_share', 'b_to_d'), ('route_d_sale_share', 'd_sale')):          # 536c
        v = levers.get(key, 0)
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 <= v <= 1:
            raise ValueError(f'{key} is a share in [0, 1], not {v!r}')
        if v:
            if out.get('d_timing') != 'reset':
                raise ValueError(f'{key} needs route_d_timing reset')
            out[kw] = float(v)
    gift = levers.get('death_gift_share', 0)                                                          # 561c
    if isinstance(gift, bool) or not isinstance(gift, (int, float)) or not 0 <= gift <= 1:
        raise ValueError(f'death_gift_share is a share in [0, 1], not {gift!r}')
    if gift:
        out['death_gift'] = float(gift)
    form, share, start = levers.get('refund_form', 'today'), levers.get('refund_unit_share', 0.5), levers.get('refund_start', 'entry')
    if form not in ('today', 'units') or start not in ('entry', 'low') or isinstance(share, bool) or not isinstance(share, (int, float)) or not 0 <= share <= 1:
        raise ValueError(f'refund_form is today or units, refund_start entry or low, refund_unit_share in [0, 1]: {form!r}, {start!r}, {share!r}')
    if form == 'units':
        out.update(refund_units=True, unit_share=float(share), unit_start=start)
    if un.holders(levers):
        out['holders'] = un.holders(levers)
    cap, sale = levers.get('refund_cap_shares', 'received'), levers.get('refund_share_sale', 'never')
    if cap not in ('received', 'lower') or not (sale == 'never' or (isinstance(sale, int) and not isinstance(sale, bool) and sale >= 0)):
        raise ValueError(f'refund_cap_shares is received or lower, refund_share_sale never or a whole number of years: {cap!r}, {sale!r}')
    if form == 'units' and cap == 'lower':
        out.update(cap_shares=cap, share_sale=None if sale == 'never' else sale)
    y = levers.get('waiver_years', 5)
    if isinstance(y, bool) or not isinstance(y, (int, float)) or y < 0:
        raise ValueError(f'waiver_years must be 0 or more, not {y!r}')
    if y != 5:
        out['waiver_years'] = y
    return out or None


def phase_kw(arm):
    """The death phases of the arm's burden and revenue runs: 10 for the household arm, none (the core default, 6) for the legacy arm."""
    return dict(n_phase=N_PHASE) if _arm(arm)['arm'] == 'household' else {}


def scenario(a, ctx, st, label, base):
    """(state, label) with the opening pension stock times the basis multiplier (1.00: unchanged), the `top_tail` stock (147c; off: unchanged) and the scenario values stated in the run record (a switch is stated only when on)."""
    m = pension_multiplier(a, ctx)
    st = st if m == 1.0 else {**st, 'pos': {**st['pos'], 'pension': st['pos']['pension'] * m}}
    st, tt = top_tail(a, ctx, st, base)
    st = st if a.get('saving_shape', 'flat') == 'flat' else saving_shape(a, {**st, 'adults': base.adults_k})
    new = dict(**(tt or {}), **({} if a.get('saving_shape', 'flat') == 'flat' else dict(saving_shape=a['saving_shape'], saving_step=STEP, saving_floor='wealth stays at or above zero on the untaxed path (no borrowing): a line offset is limited to what the line holds; aggregate saving equals flat only where no line is floored')), lien_rate=lien_rate(a, ctx), lien_rate_point=a.get('lien_rate', 'central'), pension_basis=a.get('pension_basis', 'ons'), pension_multiplier=m, housing_gain=housing_gain(ctx), death_phases=N_PHASE)
    return st, {**label, 'scenario': {**label['scenario'], **new}}


def top_tail(a, ctx, st, base):
    """(state, report) with the opening stock of D10b scaled to a published top-1% share (147c, 146r section 4): the setting of `top_tail` (default `off`: state unchanged, report None). The named-list tiers keep their stock (I-D4f); D10b loses non-pension wealth pro rata to its balances (its pension stays, capped);
    D10a gains the same non-pension wealth, so total wealth and the top-decile share are unchanged. The shares are of the arm's own opening stock (the base after the launch loss I-D5a on the payer lines, which the arm sees), not of the unshaped pack, so the moved amounts differ a little from 146r's. A `_e0` setting first takes the missing wealth (I-D4e) off D10b, so the total falls by it and the target share is of the survey total. The pack's top 1% is above the published range: the settings lower it. A labelled scenario, not fitted."""
    v = a.get('top_tail', 'off')
    if v not in TAIL:
        raise ValueError(f"top_tail must be one of {tuple(TAIL)}, not {v!r}")
    if TAIL[v] is None:
        return st, None
    share, e0 = TAIL[v][0] / 100, TAIL[v][1]
    L, n = list(base.labels), base.adults_k
    ib, ia, il = L.index('D10b'), L.index('D10a'), [L.index(x) for x in ('RL3', 'RL2', 'RL1')]
    np_, pos = ('property', 'net_financial', 'physical'), st['pos']
    W = sum(pos.values()) * n                                                                       # billions of pounds a line holds (millions per adult times thousand adults)
    T, rl = float(W.sum()), float(W[il].sum())
    s1, e = ctx.reg['I-D4d'].central / 100, ctx.reg['I-D4e'].central / 100
    drop = float((W[ib] + rl) * e / (s1 + e)) if e0 else 0.0                                         # the missing wealth in the arm's top 1% (the top 1% is I-D4d plus I-D4e of the survey total, both times the launch loss)
    T1 = T - drop
    new_b = share * T1 - rl
    to_a = float(W[ib]) - drop - new_b
    if new_b <= 0 or to_a < 0:
        raise ValueError(f"top_tail {v}: D10b would hold {new_b:.1f}bn and D10a gain {to_a:.1f}bn; the setting must lower the top-1% stock")
    mix = {k: pos[k][ib] / sum(pos[j][ib] for j in np_) for k in np_}                              # D10b's non-pension mix is D10's (the cap's displacement is pro rata to it)
    cut, add = (float(W[ib]) - new_b) / n[ib], to_a / n[ia]
    new = {k: pos[k].copy() for k in pos}
    for k in np_:
        new[k][ib] -= cut * mix[k]
        new[k][ia] += add * mix[k]
    if min(new[k][ib] for k in np_) < 0:
        raise ValueError(f"top_tail {v}: a class of D10b would go negative")
    return {**st, 'pos': new}, dict(top_tail=v, top1_share_target=share, wealth_moved_bn=to_a, wealth_removed_bn=drop, total_bn=T1)


def saving_shape(a, st):
    """The state with the saving ratio by line under the `saving_shape` setting (147c; 145r): `flat` (default) unchanged; `mild` a step of 7 points (D1 and D2 save less than every other line); `steep` that step plus a rise of 7 points from the 25th adult percentile to the top. Offsets are additive and
    income-weighted to a mean of zero, so aggregate saving equals `flat`'s exactly at any flat value. Labelled scenarios (no source gives saving by wealth), not fitted."""
    v = a.get('saving_shape', 'flat')
    if v not in SHAPES:
        raise ValueError(f"saving_shape must be one of {SHAPES}, not {v!r}")
    if v == 'flat':
        return st
    h = (PCT > 20).astype(float) + (np.clip((PCT - 25) / 75, 0, 1) if v == 'steep' else 0.0)
    w = st['income'] * st['adults']
    return {**st, 'sav0': st['sav'], 'sav': st['sav'] + STEP * (h - float((w * h).sum() / w.sum()))}
