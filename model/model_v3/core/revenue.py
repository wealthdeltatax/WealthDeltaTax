"""
revenue.py -- revenue lines, the fund and the horizon windows (model v3, stage V3-7)
===================================================================================
Layer L3 (architecture.md 5.1). Imports numpy, core/pack.py and core/kernel.py. No file is read and nothing runs at import (R8). No country
or tax is named here (R11): the pack, the base, the rate function and the retirement lines arrive as arguments.

CONVENTIONS (R6, and the sign of revenue, stage-c-decisions.md item 2)
---------------------------------------------------------------------
Flows are billions of pounds in real prices, arrays (T, P): year 1 to T down, path across. Shares are percent of GDP of the same year.
Every line is positive when it is a receipt to the state; M1c can be negative; M1 = M1a + M1b + M1c - M1d is never floored or clipped.
A line is a representative adult of the base; each is run in `n_phase` death phases (first deaths at ceil(i G / n_phase), then every G
years), as v2's `run_cohorts`; phases and paths are folded into the kernel's line axis, so one call runs all paths.
GDP in year t is the pack's GDP times the cumulated real GDP-per-head growth (population fixed). Wealth is real money; the threshold is
indexed by `index`: 'gdp_pc' (W_min moves with GDP per head) or 'none'.

THE FUND (rewritten from rates_core.run_fund 1109-1193, not ported)
-------------------------------------------------------------------
S_pre = S (1 + r) + net. A = trailing mean of max(net, 0) over `a_window` years, short target ms A, total target (ms + ml) A. Relief is zero until
S_pre reaches the total target (the fill year f). After: upkeep = max(0, total - S (1 + r)); R* = max(0, mean of net - upkeep over the last
ml post-fill years); R = min(R*, max(0, S_pre - ms A)); S = S_pre - R. Relief R = M1a + M1b + M1c, so M1c = S(-1) r - (S - S(-1)): fund
income less the growth the reserves keep. A path with no fill by year `unfilled_after` is unfilled (P1 = T, left out of short-window statistics).

M1d, P3, P5: the retired taxes. Taxes are retired in ascending order of receipts; one is retired in the first year after the fill in which relief net of the receipts already retired covers its receipts (several may be, in one year). P3 sums, over years, the excess of retired receipts over
relief: staged retirement keeps it zero at each retirement, and a later fall in relief shows as a positive P3, reported, not hidden.
Retired taxes that follow household wealth (209c, swf-redesign.md 8; off by default): a tax with an `eta` has receipts b(t) = b(0) (w_t / w_0)^eta percent of GDP, w_t the wealth of all
the base's lines (death phases weighted) at the start of year t over the GDP of the year before (year 1: opening wealth over base-year GDP, so b(1) = b(0)). A tax without one stays at b(0).
The order of retirement stays that of b(0); the cover test, M1d, M1e and P3 read b(t). With `repl` (208c, which holds b(t) at a fixed share of GDP) an eta raises.
"""

from __future__ import annotations

import copy
import os

import numpy as np

from model_v3.core import effects as ef
from model_v3.core import units as un
from model_v3.core import fund_design as fd
from model_v3.core import kernel as K
from model_v3.core import replacement as rp
from model_v3.core import waterfall as wf
from model_v3.core import pack as pk
from model_v3.core import threshold as TH
from model_v3.core import window as WN
from model_v3.core import declare as dc



def gdp_growth(pack, years):
    """Real GDP-per-head growth of each calendar year in `years` (any shape), from the pack's returns table."""
    ys, v = pk.series(pack, 'gdp_pc')
    g = np.r_[np.nan, v[1:] / v[:-1] - 1]
    years = np.asarray(years)
    out = g[years - ys[0]]
    if (years < ys[1]).any() or (years > ys[-1]).any() or np.isnan(out).any():
        raise ValueError('gdp_pc: a year is outside the pack or has no previous year')
    return out


BATCH_PATHS = 150                                                                      # 200c: the batched walk is faster up to about 150 paths (call-bound), slower beyond (array-bound: 0.71x at 1,000)
_REC = ('bal', 'new', 'accr', 'settled', 'wo', 'xnew')                                          # the pension-secured lien, a receivable of the public ledger (132c): balance and the year's flows
_CLASSES = ('property', 'net_financial', 'physical')                                  # the ledger's household classes (the safe asset is added in revenue()); the pension is not one


_UNITS = ('unit_issued', 'unit_paid', 'unit_held', 'unit_redeemed', 'unit_dividend', 'unit_short')                       # 499c: units passed to holders and paid back in the year, and held at its end (value, billions)


def _units(out, tt, agg, book, prev, k=1.0, h=1.0):
    """499c: the year's unit record from the book's cumulative arrays; returns them for the next year."""
    out['unit_issued'][tt] += agg(k * (book.u_issued - prev[0]))
    out['unit_paid'][tt] += agg(h * (book.u_paid - prev[1]))
    out['unit_held'][tt] += agg(h * K.unit_value(book))
    out['unit_redeemed'][tt] += agg(h * (book.u_redeemed - (prev[2] if len(prev) > 2 else 0)))
    out['unit_dividend'][tt] += agg(h * (book.u_dividend - (prev[3] if len(prev) > 3 else 0)))     # 514c
    out['unit_short'][tt] += agg(k * (book.u_short - (prev[4] if len(prev) > 4 else 0)))
    return book.u_issued, book.u_paid, book.u_redeemed, book.u_dividend, book.u_short


def _value(fl, n):
    """True value moved family -> state by one operation, per line (units at the true price plus income cash)."""
    return sum(fl.value.values()) + fl.income if fl.value else fl.income + np.zeros(n)


def _cut(x, s, N):
    """A copy of x with every length-N array cut to the lines `s` (dicts recursed; lists, scalars and other arrays kept)."""
    if isinstance(x, np.ndarray) and x.shape[:1] == (N,):
        return x[s].copy()
    return {k: _cut(v, s, N) for k, v in x.items()} if isinstance(x, dict) else x


def _sub(o, s, N, skip=()):
    c = copy.copy(o)
    for k, v in vars(o).items():
        if k not in skip:
            setattr(c, k, _cut(v, s, N))
    return c


def _put(full, sub, s, N, skip=()):
    """Write what a step did to the block `sub` back into the lines `s` of `full`. Every array and dict written is a new one (an in-place write would reach the arrays the state holds twice, a stale copy of
    one clobbering the other). A scalar that differs would apply to every phase: an error."""
    for k, v in vars(sub).items():
        if k not in skip:
            setattr(full, k, _putv(getattr(full, k, None), v, s, N, k))


def _putv(f, v, s, N, k):
    if isinstance(v, dict):
        return {j: _putv(f.get(j), x, s, N, j) for j, x in v.items()}
    if isinstance(v, np.ndarray) and v.ndim == 2 and v.shape[0] == s.stop - s.start and np.shape(f) == (N,) + v.shape[1:]:
        f[s] = v                                                                      # 540c: the share tranches, lines by years
        return f
    if isinstance(v, np.ndarray) and v.shape != (s.stop - s.start,):
        return f                                                                      # not per line (never cut): unchanged
    if isinstance(v, np.ndarray):
        out = f.copy() if isinstance(f, np.ndarray) and f.shape == (N,) else (np.full(N, f, float) if np.ndim(f) == 0 and f is not None else np.zeros(N))
        out[s] = v
        return out
    if not (v is f or (np.ndim(v) == 0 and np.ndim(f) == 0 and v == f)):
        raise RuntimeError(f'phase batch: {k} changed to a value that is not per line')
    return f


def _scaled(rate_fn, mu):
    """399c: the schedule's rate times the council's rate multiplier `mu` (per line, or None: the rate as it is), kept at or under the 249c cap of 100% of the gain; zero below the threshold stays zero."""
    if mu is None:
        return rate_fn
    f = lambda W: np.minimum(np.asarray(rate_fn(W), float) * mu, 1.0)
    if getattr(rate_fn, 'peak', False):
        f.peak = True                                                             # 563c
    F = getattr(rate_fn, 'area', None)
    if F is not None:                                                             # 505c: mu x the area, only while the 100% cap does not bite (else it is not mu x the area)
        if np.max(mu) * rate_fn.top > 1.0 + 1e-9:
            raise ValueError('assessment_rule area: the rate multiplier takes the top rate above 100% of the gain')
        f.area, f.top = (lambda W: mu * F(W)), float(np.max(mu)) * rate_fn.top
    return f


def _window_rate(rf, th, fl, dsum):
    """505c: the rate the `delta` window base multiplies its net delta by. End-point: the rate read at the window's end. Area: the mean rate over the net delta, so that rate x delta is the area between W_new - dsum and W_new."""
    due = K.area_tax(rf, th, fl.W_new, fl.W_new - dsum)
    if getattr(rf, 'peak', False):                                                # 563c: the higher of the window's two ends
        return np.asarray(rf(K.rated_at(rf, fl.W_new, fl.W_new - dsum) / th), float)
    return fl.rate if due is None else np.where(dsum != 0.0, due / np.where(dsum != 0.0, dsum, 1.0), 0.0)


def _threshold(il, W0, w, V, P, L, a1, asset):
    """424c: the index factor of the year's payment threshold: `il` (the GDP index) as it is, or with `asset` the mean wealth per adult of each phase and path at the start of the year over its value in year 1 (`a1` keeps year 1), read before the year's tax."""
    if not asset:
        return il
    a = (w[None, None, :] * W0.reshape(V, P, L)).sum(axis=2)
    a1.setdefault('a', a)
    return np.repeat((a / a1['a']).reshape(V * P), L)


def _block(book, hook, s, N, fn):
    """Run fn(sub_book, sub_hook) on the lines `s` alone (a death or the horizon of one phase) and write the result back: the other phases are not touched."""
    sb, sh = _sub(book, s, N, ('cap_cb',)), None if hook is None else _sub(hook, s, N, ('gh', 'st'))
    sb.n = s.stop - s.start
    if hook is not None:
        sh.book = sb
        if book.cap_cb is not None:
            sb.cap_cb = sh.carry
    r = fn(sb, sh)
    _put(book, sb, s, N, ('cap_cb', 'n'))
    if hook is not None:
        _put(hook, sh, s, N, ('book', 'gh', 'st', 'cap_cb'))
    return r


def _win_memo(out, tt, agg, wm):
    """446c: the memo lines of the window (billions of pounds): the premium paid (a receipt, and the refund adjustment), and the unpaid balances after the year (receipts delayed, refunds owed)."""
    out['win_prem_in'][tt] += agg(np.maximum(wm['prem'], 0.0))
    out['win_prem_out'][tt] += agg(np.minimum(wm['prem'], 0.0))
    out['win_due'][tt] += agg(wm['due'])
    out['win_owed'][tt] += agg(wm['owed'])


def _walk_batched(base, rate_fn, g, idx, c, lam_C, lam_D, G, V, V0, hh, hook, tap, has_cv, death_verify, book_kw, out, A, w, ph, claim_phi=0.0, mm=None, asset=False, bl=None, snap=(), once=False, win=None):
    """200c: the V phases as one book of V * P * L lines. Per year the step runs once on every line; a death, and the horizon's settlement, run on the dying phase's block alone (`_block`), so no
    other phase sees them. The year's sums are taken per phase (the same row sums) and added in phase order, so every output is bit for bit that of the phase loop."""
    T, P = g.shape
    L = len(base.labels)
    n = P * L
    N = V * n
    wmin = base.w_min
    a0, al, sh_ = (1.0, 1.0, None) if bl is None else (np.repeat(bl[0], n), np.repeat(bl[1], n), bl[2])     # 428c: the declaration by block; None: true values
    np_ = V if bl is None else bl[3]                                                                         # the death phases; V is phases x declaration types
    W = w[None, :] if sh_ is None else w * sh_
    people = base.adults_k[None, :] if sh_ is None else base.adults_k * sh_
    agg = lambda x: np.add.accumulate((W[:, None, :] * x.reshape(V, P, L)).sum(axis=2) * A, axis=0)[-1]
    cnt = lambda m: np.add.accumulate((people[:, None, :] * m.reshape(V, P, L)).sum(axis=2) / np_, axis=0)[-1]
    V0 = {r: np.tile(v, V) for r, v in V0.items()}
    book = K.Book(N, V0, alpha0={'C': a0, 'D': a0}, has_cv=has_cv, **book_kw)
    book.ledger = {k: np.zeros(N) for k in _CLASSES} if hh else None
    book.floor_w = wmin if book.floor else None
    if tap: tap.batched()
    prev = np.ones(N, bool) & (np.tile(np.tile(base.wealth, P), V) >= wmin * TH.row(ph, 0, L, V))
    a1 = {}
    phs = [int(np.ceil((i % np_ + 1) * G / np_)) for i in range(V)]
    paid, win = np.zeros(N), WN.Window(win, L, N) if win else None
    units = (0.0, 0.0)
    wo = np.zeros(N)                                   # 500c: the floor's write-offs up to last year
    for t in range(1, T + 1):
        il = np.tile(np.repeat(idx[t - 1], L), V)
        W0, u0 = book.family_true() + book.pen, K.unit_value(book)
        Wi = W0 + u0 if book.units_in_base else W0          # 534c, WDT 7.6: units in the threshold's index and the refund claim
        th = _threshold(il, Wi, w, V, P, L, a1, asset) * TH.row(ph, t - 1, L, V)   # the threshold's factor: the index x the path's phase (298c; ones when fixed)
        mu = None if mm is None else TH.row(mm, t - 1, L, V)                # 399c: the rate multiplier of the year (None: off)
        rf = _scaled(rate_fn, mu)
        if win and book.inflation: win.dsum = win.dsum / (1.0 + book.inflation)    # 549c: the window's changes so far, in this year's money
        pay = W0 + u0 >= wmin * th                          # 519c: the payer and base records count the units held; the walk's own W0 does not
        gr = np.tile(np.repeat(g[t - 1], L), V)
        if claim_phi > 0: out['claim'][t - 1] += agg(K.refund_claim(book, rf, th, Wi, claim_phi))
        pt, xv, hv, lv, dv, ass = (np.zeros(N) for _ in range(6))
        for kind, fl in K.step_year(book, rf, il, gr, c, al, al, lam_C, lam_D, False, hook, t, th):
            if tap: tap.add(kind, fl)
            if kind == 'tax':
                pt += _value(fl, N)
                ass, dl, rl, ll = np.where(fl.L > 0, fl.L, 0.0), fl.delta, fl.rate, fl.L
                if win: rl = _window_rate(rf, th, fl, win.dsum + dl)
        for i, p0 in enumerate(phs):
            s = slice(i * n, (i + 1) * n)
            if t < T and t >= p0 and (t - p0) % G == 0:
                def die(sb, sh):
                    for kind, fl in K.step_death(sb, _scaled(rate_fn, None if mu is None else mu[s]), il[s], death_verify, th[s]):
                        if tap: tap.add(kind, fl, s)
                        v = _value(fl, n)
                        if kind in ('tax_death_C', 'tax_death'): xv[s] += v
                        elif kind == 'tax_heir': hv[s] += v
                        elif kind == 'death_B': lv[s] += v
                        elif kind in ('death_D', 'death_forced'): dv[s] += v
                    if sh is not None:
                        sh.reconcile(sb)
                    if hh:
                        sh.settle(sb)
                _block(book, hook, s, N, die)
        if bl:
            paid += pt + xv + hv + lv + dv
            for i, p0 in enumerate(phs):
                if t == p0 and t < T:
                    s = slice(i * n, (i + 1) * n)
                    k = (i // np_, i % np_)
                    out['death_wealth'][k], out['death_paid'][k] = (book.family_true() + book.pen + K.unit_value(book))[s].reshape(P, L), paid[s].reshape(P, L)
                    if once: al[s] = 1.0
        if t == T and hh:
            for i in range(V):
                s = slice(i * n, (i + 1) * n)
                def end(sb, sh):
                    for kind, fl in K.settle_terminal(sb):
                        if tap: tap.add(kind, fl, s)
                        if kind in ('terminal_D', 'terminal_forced'): dv[s] += _value(fl, n)
                        else: lv[s] += _value(fl, n)
                    sh.reconcile(sb)
                    sh.settle(sb)
                _block(book, hook, s, N, end)
        if t in snap: out['type_wealth'][t] = (book.family_true() + book.pen + K.unit_value(book)).reshape(V // np_, np_, P, L)
        W1 = W0 * (1.0 + gr) * (1.0 - c) if hook is None else hook.grown(W0, gr)
        pay1 = W1 >= wmin * th                              # without units: wgain, the identity's gain
        u1 = u0 if book.price_given else u0 * (1.0 + gr)     # 519c: the units after the year's growth; a struck price already carries it
        payu = W1 + u1 >= wmin * th
        rate1 = np.asarray(rf(W1 / th), float)
        if tap: tap.year(None, t, W0, pt)
        pt = np.where(np.abs(pt) < 1e-12, 0.0, pt)
        tt = t - 1
        if win:
            pt, wm = win.year(t, pt, dl, rl, ll, W0, np.repeat([t < T and t >= p0 and (t - p0) % G == 0 for p0 in phs], n))
            _win_memo(out, tt, agg, wm)
        if 'floor_wo' in out:
            out['floor_wo'][tt] += agg(book.written_off - wo)
            wo = book.written_off.copy()
        out['assessed'][tt] += agg(ass)
        out['tax'][tt] += agg(np.where(pt > 0, pt, 0.0))
        out['refund'][tt] += agg(np.where(pt < 0, pt, 0.0))
        out['death_tax'][tt] += agg(xv)
        out['heir'][tt] += agg(hv)
        out['death_B'][tt] += agg(lv)
        out['death_D'][tt] += agg(dv)
        if book.refund_units: units = _units(out, tt, agg, book, units)
        out['payers'][tt] += cnt(pay)
        out['entries'][tt] += cnt(pay & ~prev)
        if 'tax_entrants' in out: out['tax_entrants'][tt] += agg(np.where(pay & ~prev & (pt > 0), pt, 0.0))
        out['exits'][tt] += cnt(prev & ~pay)
        out['fall_through'][tt] += agg(np.where((pt < 0) & prev & ~pay, -pt, 0.0))
        out['wbase'][tt] += agg(np.where(payu, W0 + u0, 0.0))
        out['wtau'][tt] += agg(np.where(payu, (W0 + u0) * np.asarray(rf((W1 + u1) / th), float), 0.0))
        if hook is not None:
            out['wgain'][tt] += agg(np.where(pay1 & (W0 > 0), rate1 * np.maximum(W1 - W0, 0.0), 0.0))
        if hh:
            rc, rk = hook.receipts(), hook.class_returns()
            for k in _CLASSES:
                book.ledger[k] = book.ledger[k] * (1.0 + rk[k]) + rc[k]
                out['rc_' + k][tt] += agg(rc[k])
            for k, v in hook.lien().items():
                out['pl_' + k][tt] += agg(np.zeros(N) + v)
        prev = pay
    if hh:                                                      # what the hook holds after the walk is the last phase's, as the phase loop leaves it
        s = slice((V - 1) * n, N)
        last = _sub(hook, s, N, ('gh', 'st'))
        last.book = _sub(book, s, N, ('cap_cb',))
        last.book.n = n
        for k, v in vars(hook).items():                          # the lists a hook keeps a year at a time (the path deviations `gh`, the market's returns `mk`) hold one entry per line: the last phase's
            if isinstance(v, list):
                setattr(last, k, [_cut(x, s, N) for x in v])
        if book.cap_cb is not None:
            last.book.cap_cb = last.carry
        hook.__dict__.update(last.__dict__)


def run_lines(base, rate_fn, g, gdp_g, c, lam_C=0.0, lam_D=0.0, G=30, n_phase=6, index='gdp_pc', routes=None, death_verify=False, hook=None, tap=None, batch=None, threshold_path=None, claim_phi=0.0, declare=None, window=None, make=None, drive=None, erosion=None, **book_kw):
    """The kernel over every path and phase (`batch`, 200c: the phases walk as one book, a phase axis in the line axis, bit for bit the same; None: WDT_PHASE_BATCH=1 or 0, else on up to BATCH_PATHS paths); `tap` (152c, burden.Tap) is fed each flow and each year so the burden's line flows come from this walk. g and gdp_g are (T, P) real returns and GDP-per-head growth; c is the consumption share of
    wealth (read when `hook` is None; otherwise the hook of runner/arm.py carries the year, kernel.step_year); routes overrides the base's V0 by route (a dict of arrays). Returns billions-of-pounds flows (T, P): tax and refund (the year's
    assessments, split by sign per line; assessed is the tax assessed on gains before the routes settle it), death_tax (the assessments a death triggers: Route C verified, Route D auctioned), heir, death_B (a deferred balance
    settled), death_D, and the payer record: payers, entries, exits
    (thousands of adults), claim (313c, only with `claim_phi` > 0: the refund owed if every line fell by that share at the start of the year, kernel.refund_claim, billions), fall_through (refunds to those who left the base), wbase (start-of-year wealth of the lines taxed this year, those at or
    above W_min after growth) and wtau (the same weighted by the marginal rate at the new wealth). `gdp_index` is GDP over its base-year value and `adults_k` the thousands of adults.
    `drive` (491c, core/stepping.py): the phases walk in step, each with a hook of `make()`, and `drive(run, advance)` runs the fund, which calls `advance(t, threshold row, rate row)` for year t."""
    g, gdp_g = np.asarray(g, float), np.asarray(gdp_g, float)
    T, P = g.shape
    L = len(base.labels)
    n = P * L
    A = base.adults_k.sum()                       # thousands of adults x millions of pounds per adult = billions of pounds
    w = base.weights / n_phase
    yy = np.cumprod(1.0 + gdp_g, axis=0)
    ix = TH.index(threshold_path, None) if threshold_path and 'index' in threshold_path else index      # 424c: the lever's `index` wins over the argument
    asset = ix == 'asset'                                                               # the threshold follows the lines' wealth; the income allowance keeps GDP per head
    idx = yy if ix in ('gdp_pc', 'asset') else np.ones_like(yy)
    V0 = {r: np.tile(v, P) for r, v in (routes or base.V0).items()}
    hh = hook is not None and hook.household                                           # the household arm keeps the public ledger (120c)
    if declare and not hh:
        raise ValueError('declaration needs the household arm')
    bl = None if not declare else (*dc.blocks(declare, n_phase, L), n_phase)            # 428c: the blocks of the walk are declaration types x death phases
    V = n_phase if bl is None else len(bl[0])
    if bl and asset and V > n_phase:
        raise ValueError('declaration with several types cannot use the asset threshold index: each block would read its own index')
    snap = () if bl is None else tuple(y for y in declare['years'] if y <= T)
    once = bool(declare) and declare['persist'] == 'first'                            # 428c: honest from the year after a block's first death
    keys = ('assessed', 'tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D', 'payers', 'entries', 'exits', 'fall_through', 'wbase', 'wtau') + (('wgain',) if hook is not None else ()) + (tuple('rc_' + k for k in _CLASSES) + tuple('pl_' + k for k in _REC) if hh else ()) + (('win_prem_in', 'win_prem_out', 'win_due', 'win_owed') if window else ()) + (('floor_wo',) if book_kw.get('floor') else ()) + (_UNITS if book_kw.get('refund_units') else ())
    mm = TH.mult(threshold_path)                                                        # 399c: the rate multiplier (T, P) or None
    ph_t = TH.phase(T, threshold_path)                                                  # 298c: W_min(t) = w_end x idx x phase(t); None or 'fixed': ones
    out = {k: np.zeros((T, P)) for k in keys + (('tax_entrants',) if (threshold_path and threshold_path.get('path', 'fixed') != 'fixed') else ())}
    agg = lambda x, ww=w: (ww[None, :] * x.reshape(P, L)).sum(axis=1) * A
    cnt = lambda m: (base.adults_k[None, :] * m.reshape(P, L)).sum(axis=1) / n_phase
    if claim_phi > 0: out['claim'] = np.zeros((T, P))
    if bl: out['type_wealth'] = {y: np.zeros((V // n_phase, n_phase, P, L)) for y in snap}    # closing wealth by type, phase, path and line (millions of pounds per adult)
    if bl: out['death_wealth'], out['death_paid'] = (np.full((V // n_phase, n_phase, P, L), np.nan) for _ in range(2))   # at the first death, after its settlement; net tax paid up to then
    wmin = base.w_min
    has_cv = (lam_C > 0.0 or death_verify) and 'C' in V0 and np.any(V0['C'] > 0.0)
    if batch is None:
        batch = {'1': True, '0': False}.get(os.environ.get('WDT_PHASE_BATCH'), P <= BATCH_PATHS)
    batch = batch and drive is None and not erosion                                    # 496c: the factor is per block, so the blocks walk one at a time

    nominal = {'inflation': book_kw['inflation']} if book_kw.get('inflation') else {}    # 549c: the fund's cash-fixed claims erode too (revenue)
    strike, free = {}, {}                                                                # 507c: year (0-based) -> the fund's unit price (P,) and the value of the units the state holds (508c); empty without fund_units

    def phase(i, hook, agg=agg, cnt=cnt):                                                 # one death phase, a year a step (491c)
        ph = int(np.ceil((i % n_phase + 1) * G / n_phase))
        a0, al = (1.0, 1.0) if bl is None else (bl[0][i], bl[1][i])
        if bl:
            agg = lambda x, ww=w * bl[2][i]: (ww[None, :] * x.reshape(P, L)).sum(axis=1) * A
            cnt = lambda m, pp=base.adults_k * bl[2][i]: (pp[None, :] * m.reshape(P, L)).sum(axis=1) / n_phase
        book, paid, win = K.Book(n, V0, alpha0={'C': a0, 'D': a0}, has_cv=has_cv, **book_kw), np.zeros(n), WN.Window(window, L, n) if window else None
        book.ledger = {k: np.zeros(n) for k in _CLASSES} if hh else None                 # per line, the state's stake by class: state_true and the refund cap read it
        book.floor_w = wmin if book.floor else None
        prev = np.ones(n, bool) & (np.tile(base.wealth, P) >= wmin * TH.row(ph_t, 0, L))
        units = (0.0, 0.0)
        a1 = {}
        ero = ef.Erosion(erosion, n, np.tile([str(x).startswith('RL') for x in base.labels], P), np.tile(base.wealth >= base.w_min, P)) if erosion else None
        wo = np.zeros(n)
        for t in range(1, T + 1):
            f = ero.factor(t) if ero else None                                             # 496c
            gone = ero is not None and ero.household; left = (lambda x: f * x) if gone else (lambda x: x)   # 564c: the lost share leaves the households' records and units
            il = np.repeat(idx[t - 1], L)
            if strike:                                                                 # 507c: the fund's price of the year
                book.price, book.price_given = np.repeat(strike[t - 1], L), True
                book.unit_limit = un.limit(out, t - 1, (lambda x: agg(left(x))), units, free[t - 1], L)
            W0, u0 = book.family_true() + book.pen, K.unit_value(book)                 # the assessed base: units plus the pension balance (zero in the legacy arm)
            Wi = W0 + u0 if book.units_in_base else W0                                  # 534c
            th = _threshold(il, Wi, w, 1, P, L, a1, asset) * TH.row(ph_t, t - 1, L)
            rf = _scaled(rate_fn, None if mm is None else TH.row(mm, t - 1, L))
            pay = W0 + u0 >= wmin * th                                                  # 519c: the payer and base records count the units held; the walk's own W0 does not
            gr = np.repeat(g[t - 1], L)
            if win and book.inflation: win.dsum = win.dsum / (1.0 + book.inflation)     # 549c
            if claim_phi > 0: out['claim'][t - 1] += agg((1.0 if f is None else f) * K.refund_claim(book, rf, th, Wi, claim_phi))
            pt, xv, hv, lv, dv, ass = (np.zeros(n) for _ in range(6))
            for kind, fl in K.step_year(book, rf, il, gr, c, al, al, lam_C, lam_D, False, hook, t, th):
                if tap: tap.add(kind, fl)
                if kind == 'tax':
                    pt += _value(fl, n)
                    ass, dl, rl, ll = np.where(fl.L > 0, fl.L, 0.0), fl.delta, fl.rate, fl.L   # assessed, before routes: Route D accrues, C pays in kind
                    if win: rl = _window_rate(rf, th, fl, win.dsum + dl)
            if t < T and t >= ph and (t - ph) % G == 0:
                for kind, fl in K.step_death(book, rf, il, death_verify, th):
                    if tap: tap.add(kind, fl)
                    v = _value(fl, n)
                    if kind in ('tax_death_C', 'tax_death'):
                        xv += v
                    elif kind == 'tax_heir':
                        hv += v
                    elif kind == 'death_B':
                        lv += v
                    elif kind in ('death_D', 'death_forced'):
                        dv += v
                if hook is not None:
                    hook.reconcile(book)                                                    # a death's payments are made in the year they occur (120c), not at the next year's opening
                if hh:
                    hook.settle(book)                                                       # the pension-secured lien is settled at a death (132c)
            if bl:
                paid += pt + xv + hv + lv + dv
                if t == ph and t < T:
                    k = (i // n_phase, i % n_phase)
                    out['death_wealth'][k], out['death_paid'][k] = (book.family_true() + book.pen + K.unit_value(book)).reshape(P, L), paid.reshape(P, L)
                    if once: al = 1.0
            if t == T and hh:                               # the household arm settles Route D and B at the horizon, in its last year (120c); the legacy arm and its hook do not
                for kind, fl in K.settle_terminal(book):
                    if tap: tap.add(kind, fl)
                    if kind in ('terminal_D', 'terminal_forced'):
                        dv += _value(fl, n)
                    else:
                        lv += _value(fl, n)
                hook.reconcile(book)
                hook.settle(book)                                                           # and at the horizon (132c)
            if t in snap: out['type_wealth'][t][i // n_phase, i % n_phase] = (book.family_true() + book.pen + K.unit_value(book)).reshape(P, L)
            W1 = W0 * (1.0 + gr) * (1.0 - c) if hook is None else hook.grown(W0, gr)   # wealth after growth and flow, before tax (read after the year: the household hook sets it in the step)
            pay1 = W1 >= wmin * th                              # without units: wgain, the identity's gain
            u1 = u0 if book.price_given else u0 * (1.0 + gr)     # 519c: the units after the year's growth; a struck price already carries it
            payu = W1 + u1 >= wmin * th
            rate1 = np.asarray(rf(W1 / th), float)                                    # the kernel reads the rate at the new wealth
            if tap: tap.year(i, t, W0, pt)
            pt = np.where(np.abs(pt) < 1e-12, 0.0, pt)
            tt = t - 1
            if win:                                                                         # 446c: the cash of the year is the window's settlement, not the year's payment
                pt, wm = win.year(t, pt, dl, rl, ll, W0, t < T and t >= ph and (t - ph) % G == 0)
                _win_memo(out, tt, agg, wm)
            if ero:                                                                         # 496c: receipts only; wealth, the assessed tax and the household's book stay as legislated
                ero.record(t, pt, W0)
                pt, xv, hv, lv, dv = (f * v for v in (pt, xv, hv, lv, dv))
            if 'floor_wo' in out:
                out['floor_wo'][tt] += agg(left(book.written_off - wo))
                wo = book.written_off.copy()
            out['assessed'][tt] += agg(left(ass))
            out['tax'][tt] += agg(np.where(pt > 0, pt, 0.0))
            out['refund'][tt] += agg(np.where(pt < 0, pt, 0.0))
            out['death_tax'][tt] += agg(xv)
            out['heir'][tt] += agg(hv)
            out['death_B'][tt] += agg(lv)
            out['death_D'][tt] += agg(dv)
            if book.refund_units: units = _units(out, tt, agg, book, units, *((f, ero.units(f, u1, book.u_issued - units[0])) if gone else ()))
            out['payers'][tt] += cnt(left(pay))
            out['entries'][tt] += cnt(left(pay & ~prev))
            if 'tax_entrants' in out: out['tax_entrants'][tt] += agg(np.where(pay & ~prev & (pt > 0), pt, 0.0))
            out['exits'][tt] += cnt(left(prev & ~pay))
            out['fall_through'][tt] += agg(np.where((pt < 0) & prev & ~pay, -pt, 0.0))
            out['wbase'][tt] += agg(left(np.where(payu, W0 + u0, 0.0)))
            out['wtau'][tt] += agg(left(np.where(payu, (W0 + u0) * np.asarray(rf((W1 + u1) / th), float), 0.0)))
            if hook is not None:                                                           # the pre-tax gain the rate applies to, by line (the identity's I3 reads it under the household hook)
                out['wgain'][tt] += agg(left(np.where(pay1 & (W0 > 0), rate1 * np.maximum(W1 - W0, 0.0), 0.0)))
            if hh:
                rc, rk = hook.receipts(), hook.class_returns()
                for k in _CLASSES:
                    book.ledger[k] = book.ledger[k] * (1.0 + rk[k]) + rc[k]
                    out['rc_' + k][tt] += agg(rc[k] if ero is None else f * rc[k])
                for k, v in hook.lien().items():
                    out['pl_' + k][tt] += agg(np.zeros(n) + v if ero is None else f * v)
            prev = pay
            yield

    if drive is None:
        for i in range(0 if batch else V):
            for _ in phase(i, hook):
                pass
    else:
        hooks = [make() for _ in range(V)]
        gens, hook = [phase(i, h) for i, h in enumerate(hooks)], hooks[-1]               # the last phase's hook ends as the phase loop leaves the one hook

        def advance(t, thr_row, mu_row, price_row=None, room_row=None):
            if price_row is not None:
                strike[t], free[t] = price_row, room_row
            if thr_row is not None:
                ph_t[t] = thr_row
            if mu_row is not None:
                mm[t] = mu_row
            for q in gens:
                next(q)
        ledger = {'ledger': dict(rc={k: out['rc_' + k] for k in _CLASSES}, rec={k: out['pl_' + k] for k in _REC}, rk={})} if hh else {}      # the arrays the walk fills
        drive({**out, 'gdp_index': yy, 'adults_k': A, **ledger, **nominal}, advance)
    if batch:
        _walk_batched(base, rate_fn, g, idx, c, lam_C, lam_D, G, V, V0, hh, hook, tap, has_cv, death_verify, book_kw, out, A, w, ph_t, claim_phi, mm, asset, bl, snap, once, window)
    led = dict(rc={k: out.pop('rc_' + k) for k in _CLASSES}, rec={k: out.pop('pl_' + k) for k in _REC}, rk=hook.class_paths(T, P)) if hh else None
    return {**out, 'gdp_index': yy, 'adults_k': A, **({'ledger': led} if hh else {}), **nominal}


def fund(net, E, r, ms=3.0, ml=3.0, a_window=5, safe=None, safe_share=0.0, unfilled_after=90, led=None):
    """The reserves, paths across (T, P): net receipts into the fund, expenditure E, asset return r (fractions). Returns S, R, A, the target of the
    short reserve `srr`, the fill year (1-based, 0 = never, or later than `unfilled_after`: unfilled), the short fill year, and the first year of each
    failure event (0 = none): unmet (R* above what is available), ring (the short reserve breached), insolvent (S_pre below zero).
    `led` (120c, the public ledger of the household arm): {'rc': receipts by class, 'rk': returns by class}, each (T, P); the balance is the class balances, the return their weighted return (`r` is not read),
    the payout comes out of the classes pro rata, and S, rr and the class balances, returns and payouts are read from it."""
    net = np.asarray(net, float)
    T, P = net.shape
    if led is None:
        r = np.asarray(r, float)
    if led is None and safe_share > 0.0:
        if safe is None:
            raise ValueError('safe returns are needed when safe_share > 0')
        r = (1.0 - safe_share) * r + safe_share * np.asarray(safe, float)
    w = max(1, int(round(ml)))
    c = np.vstack([np.zeros((1, P)), np.cumsum(np.maximum(net, 0.0), axis=0)])
    i = np.arange(1, T + 1)[:, None]
    lo = np.maximum(0, i - max(1, int(a_window)))
    A = (c[i, np.arange(P)] - c[lo, np.arange(P)]) / (i - lo)
    S, Sp = np.zeros((T, P)), np.zeros(P)
    R, Z = np.zeros((T, P)), np.zeros((T, P))
    fill, srr_fill = np.zeros(P, int), np.zeros(P, int)
    ev = {k: np.zeros(P, int) for k in ('unmet', 'ring', 'insolvent')}
    if led is not None:
        Lk, cl, ret, pay, r = {k: np.zeros(P) for k in led['rc']}, {}, {}, {}, np.zeros((T, P))
        for d in (cl, ret, pay):
            d.update({k: np.zeros((T, P)) for k in Lk})
    for t in range(T):
        tsrr, ttot = ms * A[t], (ms + ml) * A[t]
        gro = Sp * (1.0 + r[t]) if led is None else sum(Lk[k] * (1.0 + led['rk'][k][t]) for k in Lk)
        pre = gro + net[t]
        srr_fill = np.where((srr_fill == 0) & (A[t] > 0) & (pre >= tsrr), t + 1, srr_fill)
        done = fill > 0
        newly = ~done & (A[t] > 0) & (pre >= ttot)
        Z[t] = np.where(done, net[t] - np.maximum(0.0, ttot - gro), 0.0)
        lo_t = np.maximum(fill, t - w + 1)                                       # post-fill years are fill .. t (0-based)
        cz = np.cumsum(np.vstack([np.zeros((1, P)), Z[:t + 1]]), axis=0)
        k = np.maximum(t + 1 - lo_t, 1)
        rstar = np.where(done, np.maximum(0.0, (cz[t + 1, np.arange(P)] - cz[lo_t, np.arange(P)]) / k), 0.0)
        avail = np.maximum(0.0, pre - tsrr)
        for name, m in (('unmet', rstar > avail + 1e-12), ('ring', pre < tsrr - 1e-12), ('insolvent', pre < -1e-12)):
            ev[name] = np.where(done & (ev[name] == 0) & m, t + 1, ev[name])
        R[t] = np.where(done, np.minimum(rstar, avail), 0.0)
        if led is None:
            Sp = pre - R[t]
        else:
            r[t] = np.where(Sp > 0, sum(Lk[k] * led['rk'][k][t] for k in Lk) / np.where(Sp > 0, Sp, 1.0), 0.0)
            for k in Lk:
                ret[k][t], lp = Lk[k] * led['rk'][k][t], Lk[k] * (1.0 + led['rk'][k][t]) + led['rc'][k][t]
                pay[k][t] = np.where(pre > 0, R[t] * lp / np.where(pre > 0, pre, 1.0), 0.0)
                Lk[k], cl[k][t] = lp - pay[k][t], lp - pay[k][t]
            Sp = sum(Lk.values())
        S[t] = Sp
        fill = np.where(newly, t + 1, fill)
    unfilled = (fill == 0) | (fill > unfilled_after)
    return {'S': S, 'R': R, 'A': A, 'rr': r, 'srr': ms * A, 'fill': fill, 'srr_fill': srr_fill, 'unfilled': unfilled, **{k + '_year': v for k, v in ev.items()}, **({} if led is None else {'L': cl, 'ret': ret, 'pay': pay, 'rc': led['rc'], **({'rec': led['rec']} if 'rec' in led else {})})}


def taxes(pack, lines, parts):
    """Retired taxes from the pack: {tax: receipts as percent of GDP}. A line that is a member of a part is merged into the part's tax; sorted ascending."""
    parent = {m: p for p, ms in parts.items() for m in ms}
    rec = {}
    for ln in lines:
        rows = pk.lookup(pack, 'receipts', line=ln)
        if len(rows) != 1:
            raise ValueError(f'receipts: line {ln!r} has {len(rows)} rows, one expected')
        rec[parent.get(ln, ln)] = rec.get(parent.get(ln, ln), 0.0) + rows[0]['pct_gdp']
    return dict(sorted(rec.items(), key=lambda kv: kv[1]))


def follow(rec, eta, fl, gdp0, gdp):
    """`rec` with the receipts of each tax `eta` names as a (T, P) path, b(0) (w_t / w_0)^eta; the others as they are. `fl` is the burden's line flows (`w0` (T, N, P), `wt` (N,), `adults_k`), gdp (T, P) billions."""
    W = np.einsum('tnp,n->tp', fl['w0'], fl['wt']) * fl['adults_k']
    if not (W > 0).all():
        raise ValueError('retired taxes follow wealth: household wealth is not positive in every year of every path')
    w = W / np.vstack([np.full((1, gdp.shape[1]), gdp0), gdp[:-1]])
    return {k: v * (w / w[0]) ** eta[k] if k in eta else v for k, v in rec.items()}


def retire(relief, fill, rec):
    """Staged retirement. relief (T, P) percent of GDP, fill the fund's fill years (1-based, 0 = never), rec the receipts in the order of retirement (ascending b(0)), each one value or (T, P).
    Returns M1d (T, P) and the retirement year of each tax (P, K), 0 = never."""
    T, P = relief.shape
    n = len(rec)
    b = np.stack([np.broadcast_to(np.asarray(v, float), (T, P)) for v in rec.values()], axis=-1)
    done, yr, m1d = np.zeros((P, n), bool), np.zeros((P, n), int), np.zeros((T, P))
    for t in range(T):
        live = (fill > 0) & (t + 1 > fill)
        for k in range(n):
            cover = relief[t] - (done * b[t]).sum(axis=1) >= b[t, :, k]
            go = live & ~done[:, k] & cover & (done[:, :k].all(axis=1) if k else True)
            done[:, k] |= go
            yr[go, k] = t + 1
        m1d[t] = (done * b[t]).sum(axis=1)
    return m1d, yr


def window_mean(x, gdp, lo, hi):
    """Ratio of sums of a share x over years lo..hi (1-based, per path arrays), weighted by GDP; nan where the window is empty or beyond T."""
    T, P = x.shape
    t = np.arange(1, T + 1)[:, None]
    m = (t >= lo[None, :]) & (t <= hi[None, :]) & (hi[None, :] <= T) & (lo[None, :] >= 1)
    den = (gdp * m).sum(axis=0)
    return np.where(den > 0, (x * gdp * m).sum(axis=0) / np.where(den > 0, den, 1.0), np.nan)


def revenue(run, gdp0, levy, rec, g, E_pct, c, a_window=5, ms=3.0, ml=3.0, horizon=10, safe=None, safe_share=0.0, unfilled_after=90, design=None, waterfall=None, repl=None, eta=None, fl=None, step=None):
    """All the lines of one run. `run` is run_lines' result, gdp0 the base-year GDP (billions), levy the corporate levy (percent of GDP, constant),
    rec the retired taxes' receipts (taxes()), g the (T, P) real returns, `design` the capped fund of fund_design.py (207c; None, the default, keeps `fund()`), `waterfall` the 213c waterfall fund (None keeps the above; a dict of settings, key `hook` 208c's interface), `repl` the replacement rule of replacement.py (208c; None keeps the M1e trigger; it needs `waterfall`; the keys of `replacement.check` and `bases`, the phase-two taxes' base receipts as {tax: percent of GDP}), E_pct reference expenditure over GDP (percent), c consumption. Percent of GDP unless
    named otherwise: M1a, M1b, M1c, M1d, M1 (= M1a + M1b + M1c - M1d), B1a to B1d, the fund (S, R, fill), P1, P3 to P7b, and the short and long windows."""
    T, P = g.shape
    gdp = run['gdp_index'] * gdp0
    led = run.get('ledger')

    def cash(i):                                                                        # the year(s) i of the walk's receipts net of refunds (491c: a stepped walk fills them a year at a time)
        x = run['tax'][i] + run['refund'][i] + run['death_tax'][i] + run['heir'][i] + run['death_B'][i] + run['death_D'][i]
        if led is None:
            return x
        return x - (led['rec']['new'][i] - led['rec']['xnew'][i]) + led['rec']['settled'][i]      # cash: the lien is not a receipt of the year, its settlement is (132c); the cap's excess (133c) was never in the value paid; all zero without a lien, so nothing moves
    wdt = cash(slice(None))
    lv = levy if isinstance(levy, dict) else dict(net=levy)                             # 284c: a number is the constant levy (I-D7a); a dict is core/levy.py's lines (credited), the fund gets the net
    lev = lv['net'] / 100.0 * gdp
    if led is not None:                                                                  # the public ledger (120c): the levy enters as cash, safe_share of it in the safe asset and the rest as net financial
        if safe_share > 0.0 and safe is None:
            raise ValueError('safe returns are needed when safe_share > 0')
        led = dict(rec=led['rec'], rc={**led['rc'], 'net_financial': led['rc']['net_financial'] + (1.0 - safe_share) * lev, 'safe': safe_share * lev}, rk={**led['rk'], 'safe': np.zeros((T, P)) if safe is None else np.asarray(safe, float)})
    if design is not None and waterfall is not None:
        raise ValueError('design (207c) and waterfall (213c) are two fund switches: set one')
    if repl is not None and waterfall is None:
        raise ValueError('the replacement rule needs the waterfall fund (waterfall=...): it is that fund\'s step 7')
    if eta and repl is not None:
        raise ValueError('retired_tax_wealth with repl: the replacement rule is not yet fed the wealth-following receipts (a later brief); set one')
    rpl = None if repl is None else rp.Replacement({**rec, **repl['bases']}, gdp, {'n': wf.check(waterfall)[1], **repl})     # E3 reads the waterfall's n
    if rpl is not None: rpl.liab = rp.ahead(run.get('claim'), rpl.spec['ahead'])                                     # 313c: the liability series the coverage gate reads (None unless promise_cover > 0)
    wcfg = dict(waterfall or {})                                                         # 213c: the waterfall fund on gross receipts and gross refunds, off by default; `hook` is 208c's interface
    cpl = None
    if 'couple' in lv or 'topup' in lv:                                                  # 411c, 412c: the waterfall sets the levy year by year (the retired share; the council's top-up)
        if waterfall is None or 'couple' in lv and (rpl is None or not set(lv['couple']) <= set(rpl.names)):
            raise ValueError(f"levy_top_up needs the waterfall fund; levy_phase with_retirement also the replacement rule with {lv.get('couple')} in its base (--fund waterfall --replacement ...)")
        cpl = wcfg['couple'] = dict(lines=lv.get('couple'), topup=lv.get('topup'), full=lev, levy=np.zeros((T, P)), scale=np.zeros((T, P)), extra=np.zeros((T, P)))
        lev = cpl['levy']
    if 'units' in wcfg:                                                                  # 507c: the fund's ledger of units
        if not step:
            raise ValueError('fund_units needs the stepped walk: the price of a year is struck before it is walked')
        units = wcfg['units'] = un.Units(wcfg['units'], gdp0, run['unit_issued'], run['unit_paid'], run['unit_redeemed'], run['unit_dividend'], run['unit_short'])
    if run.get('inflation'):
        wcfg['inflation'] = run['inflation']                                             # 549c
    if 'regime' in wcfg:
        wcfg['regime'] = dict(wcfg['regime'], levy=lev)                                  # 339c: the capped promise reads the year's levy receipts
    if rpl is not None:
        wcfg['hook'] = rpl
        wcfg.setdefault('cap', rpl.cap)                                                  # E0, E2, E3 hold the surplus in L: cap false
    if step:
        wcfg['feed'] = step.feed(rpl, wdt, cash, lev, run['refund'], wcfg.get('units'))                     # 491c: the fund pulls the walk year by year
    f = wf.waterfall_view(wf.waterfall_fund(wdt + lev - run['refund'], -run['refund'], g, gdp, wcfg, wcfg.pop('hook', None), safe, safe_share, unfilled_after, None)) if waterfall is not None else \
        fund(wdt + lev, E_pct / 100.0 * gdp, g, ms, ml, a_window, safe, safe_share, unfilled_after, led) if design is None else \
        fd.fund_view(fd.capped_fund(wdt + lev, g, design, -run['refund'], safe, safe_share, unfilled_after, led))      # 207c: the capped fund, off by default; the household ledger is refused there
    if cpl:                                                                              # 411c, 412c: the levy lines as collected
        lv = {**lv, **{k: lv[k] * cpl['scale'] + (cpl['extra'] if k != 'credit' else 0.0) for k in ('net', 'gross', 'credit') if k in lv}, 'scale': cpl['scale']}
    S, Sp = f['S'], np.vstack([np.zeros((1, P)), f['S'][:-1]])
    if 'units_value' in f:
        Sp[0] = units.capital                                                        # 507c: the opening fund is the loan
    inc = Sp * f['rr']                                                                  # the fund's income on its opening stock
    if 'S_rate' in f:                                                                    # 497c: S earned its own rate, L the fund's return
        inc = inc - np.vstack([np.zeros((1, P)), f['S_short'][:-1]]) * (f['rr'] - f['S_rate'])
    m1a, m1b, m1c = 100 * wdt / gdp, np.broadcast_to(np.asarray(lv['net'], float), (T, P)).copy(), 100 * (inc - (S - Sp) - f.get('rebate', 0.0)) / gdp      # 336c: a rebate goes back to the payers, so it is not relief
    if 'units_value' in f:                                                              # 507c: the price's addition to the outside claim and the government's loan payment are not relief
        m1c = m1c - 100 * (f['units_growth'] + f['loan_cost'][:, None] + f['units_redeem_paid']) / gdp        # a redemption lowers the fund without being relief
    relief = m1a + m1b + m1c
    if eta:                                                                              # 209c: some retired taxes follow household wealth, read from the walk's line flows `fl`
        rec = follow(rec, eta, fl, gdp0, gdp)
    m1d, years = retire(relief, f['fill'], rec) if rpl is None else (rpl.m1d(), rpl.years())
    m1 = m1a + m1b + m1c - m1d
    t = np.arange(1, T + 1)[:, None]
    fl, ok = f['fill'], ~f['unfilled']
    short = window_mean(m1, gdp, fl + 1, fl + horizon)
    short = np.where(ok, short, np.nan)
    ones = np.ones(P, int)
    long_ = window_mean(m1, gdp, 51 * ones, T * ones)
    after = (t > fl[None, :]) & (fl[None, :] > 0)
    below = after & K.neg(m1)
    lres = (S - f['srr']) / (ml * np.where(f['A'] > 0, f['A'], np.nan))
    out = {'M1a': m1a, 'M1b': m1b, 'M1c': m1c, 'M1d': m1d, 'M1': m1, 'relief': relief, 'wdt_bn': wdt, 'gdp': gdp,
           'B1a': 100 * run['payers'] / run['adults_k'], 'B1b': run['entries'], 'B1c': run['exits'], 'B1d': 100 * run['fall_through'] / gdp,
           'S_gdp': 100 * S / gdp, 'fill': fl, 'unfilled': f['unfilled'], 'srr_fill': f['srr_fill'],
           'P1': np.where(ok, fl, T), 'P3': np.maximum(0.0, m1d - relief).sum(axis=0), 'P5': years,
           'P4_ratio': long_ / short, 'P4_first_negative': np.where(below.any(axis=0), below.argmax(axis=0) + 1, 0),
           'P6': {y: 100 * S[y - 1] / gdp[y - 1] for y in (10, 25, 50, 100) if y <= T},
           'P7a': (after & (lres <= 1e-12)).any(axis=0), 'P7b': np.where(after, lres, np.inf).min(axis=0),
           'short': short, 'long': long_, 'long_year_T': m1[-1], 'wdt_short': np.where(ok, window_mean(m1a, gdp, fl + 1, fl + horizon), np.nan),
           'fund': f, 'rec': rec, 'negative_share': {'short': np.nanmean(K.neg(short)) if np.isfinite(short).any() else np.nan, 'long': float(np.mean(K.neg(long_)))}}
    out['M1e'] = {k: np.where(years[:, i][None, :] > 0, (t >= years[:, i][None, :]) * v, 0.0) for i, (k, v) in enumerate(rec.items())}
    if rpl is not None:                                                                  # 208c: the shares give M1d and M1e; P3 is the political failure, the revenue of a cut tax L could not replace (percent of GDP, summed over the years)
        out['M1e'], out['P3'], out['repl'] = rpl.m1e(), (100 * f['unmet'] / gdp).sum(axis=0), rpl.result(f)
    out.update({} if 'gross' not in lv else dict(levy_gross=lv['gross'], levy_credit=lv['credit']))    # 284c memo lines (percent of GDP): the companies' cost and the credit; M1b is the net
    out.update({} if 'couple' not in lv else dict(levy_scale=lv['scale']))           # 411c: the share of corporation tax and business rates retired
    out.update({} if 'win_due' not in run else {**{k: run[k] for k in ('win_prem_in', 'win_prem_out', 'win_due', 'win_owed')}, 'win_tax': run['tax'], 'win_refund': -run['refund']})   # 446c memo lines (billions a year): the cash the fund sees
    out.update({} if 'topup' not in lv else dict(levy_topup=cpl['extra'], levy_topup_level=lv['topup'].LEVEL))   # 412c: the top-up's receipt (percent of GDP, inside M1b) and level
    return out


def identity(run, g, c, hook=None):
    """I3, the epsilon check, per path. `assessed` (tax assessed on gains, summed over the years, billions) against sum of eps x g x omega, with g the accrued
    gain rate (1 + r)(1 - c) - 1 where positive, omega the start-of-year wealth of the lines taxed and eps its wealth-weighted marginal rate at the new
    wealth: the gap `assessed` is an accounting error (zero up to rounding). `total` is the gap of eps x g x omega + refunds against M1a, which carries what the
    routes defer (Route D) and the death flows no gain rate explains; both are relative to |M1a|. Returns those, eps, g and omega averaged over the years."""
    gacc = np.maximum((1.0 + g) * (1.0 - c) - 1.0, 0.0) if hook is None else hook.gain(g, run)
    eps = run['wtau'] / np.where(run['wbase'] > 0, run['wbase'], np.nan)
    pred = np.nansum(eps * gacc * run['wbase'], axis=0)
    m1a = sum(run[k].sum(axis=0) for k in ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D'))
    return {'assessed': np.abs(run['assessed'].sum(axis=0) - pred) / np.abs(pred), 'total': np.abs(m1a - pred - run['refund'].sum(axis=0)) / np.abs(m1a),
            'eps': np.nanmean(eps, axis=0), 'g': gacc.mean(axis=0), 'omega': run['wbase'].mean(axis=0)}
