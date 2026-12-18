"""
support.py -- supporting metrics (model v3, stage V3-9)
=======================================================
Layer L3 (architecture.md 5.1). Imports numpy and core/kernel.py only; it does not import burden (same layer). No file is read and nothing
runs at import (R8). No country or tax line is named (R11): every rate, share and series arrives as an argument, as a fraction (0.06, not 6).

Ids: O7 and OD1 (M7, M7c to M7e), OM1 (M9), OW1 (M13), OW2 (M14), OW3 (M15a, M15b), OS1 (S1).

CONVENTIONS (R6)
----------------
Arithmetic basis: g is the arithmetic real return of one year, V -> V (1 + g). Money is millions of pounds per adult unless a name ends in _bn
(billions of pounds a year) or _k (thousands of adults). Percentage points and basis points are returned as such, never as fractions.
Refund = tau x loss and the envelope resets at death are the kernel's (kernel.py docstring); this module reads its cumulative record.
Welfare is a certainty equivalent over a set of paths, so a function returns one value per call (per line), not one per path: the runner calls
it once per block of paths (a level 2 draw) and summarises across blocks.

M7 is read on a Route C line over N holding years (with the run's consumption, verification hazard and Route A share when the caller passes them, 274c), then a sale year in which alpha drops out (the declared value falls to the true value). The
kernel's post-surrender basis leaves nothing to settle after the sale (the declared value equals the new basis), so there is no settlement loop.
Net is credited tax paid minus credited refunds over the whole run, in pounds; TW(1) is the terminal wealth of the honest line (alpha = 1).
M13 compares four systems on the same paths and payers: each comparator's rate is solved so that its mean lifetime revenue per adult equals the
kernel's net tax; a comparator taxes the payers (lines at or above the threshold at the start) only, and revenue and weights count those lines only. The behavioural response is applied to the
base before this module, equally to every system, so it is not repeated here.
"""

from __future__ import annotations

import numpy as np

from model_v3.core import kernel as K

SYSTEMS = ('income_tax_gains', 'stock_wealth_tax', 'consumption_tax')   # the comparators of M13; the manifest's tax_system labels


# ─────────────────────────────────────────────────────────────
# M7, M7c to M7e: the declaration curve
# ─────────────────────────────────────────────────────────────

def declaration_runs(rate_fn, g, V0, alphas, consumption=0.0, lam_C=0.0, v0_share_C=1.0, **book_kw):
    """One line per (alpha, path). g is (N + 1, P): N holding years then the sale year. Returns arrays (A, P): net, refunds, tw.
    consumption (share of net worth a year) and lam_C (the Route C verification hazard) are the run's settings of I-D14c and I-D14a; v0_share_C is the
    Route C share of V0, the rest Route A (declared at the true price, no alpha). The defaults (0, 0, 1) are the bare Route C line of M7; book_kw reaches run_lines."""
    g, alphas = np.asarray(g, float), np.asarray(alphas, float)
    N, P, A = g.shape[0] - 1, g.shape[1], len(alphas)
    gm = np.tile(g, (1, A))                                       # line a * P + p
    v0 = {'C': v0_share_C * V0} | ({'A': (1.0 - v0_share_C) * V0} if v0_share_C < 1.0 else {})
    book = K.run_lines(rate_fn, gm[:N], v0, consumption=consumption, alpha_C=np.repeat(alphas, P), lam_C=lam_C, n=A * P, **book_kw)
    K.step_year(book, rate_fn, 1.0, gm[N], 0.0, alpha_C=1.0)      # the sale: alpha drops out
    shape = lambda x: x.reshape(A, P)
    return {'net': shape(book.paid - book.refunded), 'refunds': shape(book.refunded), 'tw': shape(book.family_true())}


def declaration_curve(runs, alphas):
    """C.1(alpha) = 100 (Net(alpha) - Net(1)) / TW(1) and the lost refund protection 100 (Refunds(1) - Refunds(alpha)) / TW(1): (A, P) each."""
    i = np.flatnonzero(np.isclose(alphas, 1.0))
    if len(i) != 1:
        raise ValueError('the alpha grid must hold 1.0 exactly once: TW(1) is the denominator of C.1')
    tw1 = runs['tw'][i[0]]
    return 100.0 * (runs['net'] - runs['net'][i[0]]) / tw1, 100.0 * (runs['refunds'][i[0]] - runs['refunds']) / tw1


def _edge(al, c, tol):
    """First stretch along axis 0 where |c| reaches tol, the edge interpolated linearly; al[-1] when |c| stays under tol."""
    bad = np.abs(c) >= tol
    j = np.where(bad.any(0), bad.argmax(0), len(al) - 1)
    jp = np.maximum(j - 1, 0)
    cj, cp = np.take_along_axis(c, j[None], 0)[0], np.take_along_axis(c, jp[None], 0)[0]
    w = np.where(cj != cp, (np.sign(cj) * tol - cp) / np.where(cj != cp, cj - cp, 1.0), 0.0)
    return np.where(bad.any(0), al[jp] + w * (al[j] - al[jp]), al[-1])


def tolerant_zone(alphas, c1, tol=2.0):
    """Lower and upper alpha of the stretch around alpha = 1 where |C.1| < tol points (O7). alphas ascending, c1 (A, P). An edge on the
    grid's end means the zone reaches past the grid."""
    alphas, c1 = np.asarray(alphas, float), np.asarray(c1, float)
    i = int(np.flatnonzero(np.isclose(alphas, 1.0))[0])
    return _edge(alphas[:i + 1][::-1], c1[:i + 1][::-1], tol), _edge(alphas[i:], c1[i:], tol)


def modal_alpha(alphas, weights):
    """M7e: the alpha held by the largest share of payers. weights (A,) or (A, P) are payer shares at each alpha; the lowest alpha wins a tie.
    The distribution of declared alpha is an input the register does not hold (supporting.md M-3): the caller supplies it."""
    return np.asarray(alphas)[np.argmax(np.asarray(weights, float), axis=0)]


# ─────────────────────────────────────────────────────────────
# M9: net fiscal effect after migration
# ─────────────────────────────────────────────────────────────

def migration_effect(m1_pct, payers_k, gdp_bn, gdp_index, leave, income, rate_income, spend=0.0, rate_spend=0.0):
    """M9 = M1 - X. X is what the state loses each year from the payers who leave: leave (fraction) x payers (thousands of adults, (T, P)) x
    (income x rate_income + spend x rate_spend), per leaver and year in base-year pounds, grown with gdp_index (GDP over its base-year value).
    m1_pct, payers_k, gdp_bn, gdp_index are (T, P); X and M9 are percent of GDP. Returns {'M1', 'X', 'M9'}."""
    x_bn = leave * payers_k * 1e3 * gdp_index * (income * rate_income + spend * rate_spend) / 1e9
    x = 100.0 * x_bn / gdp_bn
    return {'M1': np.asarray(m1_pct, float), 'X': x, 'M9': np.asarray(m1_pct, float) - x}


# ─────────────────────────────────────────────────────────────
# M13: certainty-equivalent welfare of the tax systems at equal revenue
# ─────────────────────────────────────────────────────────────

def crra_ce(w, gamma, axis=-1):
    """Certainty equivalent U^-1(E[U(w)]) of CRRA utility over `axis`; gamma = 1 is log utility."""
    w = np.asarray(w, float)
    if np.any(w <= 0.0):
        raise ValueError('CRRA utility needs positive terminal wealth')
    if abs(gamma - 1.0) < 1e-9:
        return np.exp(np.log(w).mean(axis))
    return np.mean(w ** (1.0 - gamma), axis) ** (1.0 / (1.0 - gamma))


def cew_bp(w, w_none, gamma):
    """CEW = CE(w) / CE(w_none) - 1 in basis points, per line: paths on the last axis. Negative is a welfare cost."""
    return 1e4 * (crra_ce(w, gamma) / crra_ce(w_none, gamma) - 1.0)


def wmean(x, w):
    """Weighted mean over axis 0 (lines); a band is the same call on the band's lines."""
    w = np.asarray(w, float)
    return (w * x).sum(0) / w.sum()


def system_run(kind, rate, g, w0, w_min, c=0.0, hook=None):
    """Terminal wealth and lifetime tax, both (L, P), of payer lines with start wealth w0 (L,) under one system. g is (N, P). Each year wealth
    grows, a share c is consumed, then the tax is paid: 'none'; 'stock_wealth_tax' on start-of-year wealth; 'income_tax_gains' on the gain of
    the year when positive (losses unrelieved); 'consumption_tax' on the value consumed. Lines under w_min pay nothing. `hook` (the household arm, 126c): the same systems on the household's account
    (`hook.system`: S, CG and C of each year, the tax paid from the non-pension classes); `c` is then not read and every path is the same."""
    if kind not in ('none',) + SYSTEMS:
        raise ValueError(f'unknown system {kind!r}')
    if hook is not None:
        w, paid = hook.system(kind, rate, len(g), np.asarray(w0) >= w_min)
        return np.repeat(w[:, None], g.shape[1], axis=1), np.repeat(paid[:, None], g.shape[1], axis=1)
    w = np.repeat(np.asarray(w0, float)[:, None], g.shape[1], axis=1)
    payer, paid = (np.asarray(w0) >= w_min)[:, None], np.zeros_like(w)
    for gt in g:
        grown = w * (1.0 + gt)
        tax = {'none': 0.0 * w, 'stock_wealth_tax': rate * w, 'income_tax_gains': rate * np.maximum(grown - w, 0.0),
               'consumption_tax': rate * c * grown}[kind] * payer
        w = grown * (1.0 - c) - tax
        paid += tax
    return w, paid


_CAP = None


class capping:
    """Within `with capping(store):` `solve_rate` returns the cap when even that does not raise the target and records {kind: (reached, target)} in `store`."""
    def __init__(self, store): self.store = store
    def __enter__(self):
        global _CAP
        _CAP, self.old = self.store, _CAP
        return self.store
    def __exit__(self, *exc):
        global _CAP
        _CAP = self.old


def solve_rate(kind, target, g, w0, weights, w_min, c=0.0, hi=1.0, iters=80, hook=None):
    """The rate at which the mean lifetime tax per adult (weighted over lines, averaged over paths) equals target; bisection, since tax rises
    with the rate. Raises when even a rate of `hi` does not raise the target."""
    rev = lambda r: float((np.asarray(weights)[:, None] * system_run(kind, r, g, w0, w_min, c, hook)[1]).sum(0).mean())
    if rev(hi) < target:
        if _CAP is not None:   # inside `capping`: the comparator stays at the capped rate and the shortfall is recorded (author, 2026-11-24), never repaired
            _CAP.setdefault(kind, (rev(hi), target)); return hi   # the first record stands (level 1 runs first)
        raise ValueError(f'{kind}: a rate of {hi} raises {rev(hi):.6g}, less than the target {target:.6g}')
    lo = 0.0
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if rev(mid) < target else (lo, mid)
    return 0.5 * (lo + hi)


def wdt_run(rate_fn, g, V0, c=0.0, hook=None, **book_kw):
    """Terminal wealth and net tax paid, (L, P), of each line under the kernel over g (N, P). V0 maps routes to (L,) arrays; book_kw reaches
    run_lines (index_rate, lam_C, b_mode, ...). Lines and paths are folded into the line axis, line l and path p at l * P + p."""
    L, P = len(next(iter(V0.values()))), g.shape[1]
    Pk = 1 if getattr(hook, 'household', False) else P                                              # the household arm ignores g: one path, repeated (the hook folds lines first)
    book = K.run_lines(rate_fn, np.tile(g[:, :Pk], (1, L)), {r: np.repeat(np.asarray(v, float), Pk) for r, v in V0.items()}, consumption=c, n=L * Pk, hook=hook, **book_kw)
    w, tax = (x.reshape(L, Pk) for x in (book.family_true() + book.pen, book.paid - book.refunded))   # the pension is a balance beside the units: terminal wealth is both
    return np.repeat(w, P // Pk, axis=1), np.repeat(tax, P // Pk, axis=1)


def welfare(rate_fn, g, V0, weights, gamma, w_min, c=0.0, hook=None, **book_kw):
    """M13 per line, basis points: {'wdt', 'income_tax_gains', 'stock_wealth_tax', 'consumption_tax'} -> (L,), and the solved comparator rates.
    weights (L,) are shares of adults; lines under w_min get none. The comparators raise the same mean lifetime tax per adult as the kernel."""
    w0 = np.sum([np.asarray(v, float) for v in V0.values()], axis=0)
    pw = np.asarray(weights, float) * (w0 >= w_min)
    w_wdt, tax_wdt = wdt_run(rate_fn, g, V0, c, hook, **book_kw)
    target = float((pw[:, None] * tax_wdt).sum(0).mean())
    w_none, _ = system_run('none', 0.0, g, w0, w_min, c, hook)
    out, rates = {'wdt': cew_bp(w_wdt, w_none, gamma)}, {}
    for kind in SYSTEMS:
        rates[kind] = solve_rate(kind, target, g, w0, pw, w_min, c, hook=hook)
        out[kind] = cew_bp(system_run(kind, rates[kind], g, w0, w_min, c, hook)[0], w_none, gamma)
    return out, rates


# ─────────────────────────────────────────────────────────────
# M14: lock-in cost of a gains tax realised on switching
# ─────────────────────────────────────────────────────────────

def lockin(gA, gB, rate, emb, T, gamma):
    """A payer holds asset A (per unit of value, embedded gain share emb) for T more years and may switch to B. gA, gB are (>= T, P) real
    returns of the two assets. The gains tax at `rate` falls on the gain at the end; switching realises the embedded gain first. The payer
    chooses the better terminal wealth on each path (hindsight), with the switch taxed and with it tax-neutral (the gain rolled over).
    Returns (cost_bp, p_locked): the certainty-equivalent cost of the taxed switch against the neutral one, as a share of the no-tax
    certainty equivalent (<= 0), and the share of paths where the tax alone blocks a switch the neutral payer makes."""
    GA, GB = np.prod(1.0 + np.asarray(gA, float)[:T], axis=0), np.prod(1.0 + np.asarray(gB, float)[:T], axis=0)
    end = lambda value, basis: value - rate * (value - basis)
    stay = end(GA, 1.0 - emb)
    x = 1.0 - rate * emb                                           # what is left to invest after the tax on the realised gain
    switch_tax, switch_neutral = end(x * GB, x), end(GB, 1.0 - emb)
    w_tax, w_neutral = np.maximum(stay, switch_tax), np.maximum(stay, switch_neutral)
    locked = (switch_neutral > stay) & (switch_tax <= stay)
    return 1e4 * (crra_ce(w_tax, gamma) - crra_ce(w_neutral, gamma)) / crra_ce(np.maximum(GA, GB), gamma), float(locked.mean())


# ─────────────────────────────────────────────────────────────
# M15a, M15b: the contribution envelope
# ─────────────────────────────────────────────────────────────

def envelope(L, lost_cum, weights=None, tol=1e-12):
    """M15a from the kernel's record. L (T, n) is the tax (+) or refund (-) assessed per line and year (Flows.L); lost_cum (T, n) the cumulative
    book.lost_refund after each year. The envelope binds in a year when the cap holds back a refund. Returns per line: binds, first (year, 1-based,
    nan if never), due and forgone (totals), forgone_t (T, n); and with the weights (n,): share_binding and forgone_share (of refunds due)."""
    L, lost_cum = np.asarray(L, float), np.asarray(lost_cum, float)
    w = np.ones(L.shape[1]) if weights is None else np.asarray(weights, float)
    due, forgone_t = np.maximum(-L, 0.0), np.diff(lost_cum, axis=0, prepend=0.0)
    hit = forgone_t > tol
    return {'binds': hit.any(0), 'first': np.where(hit.any(0), hit.argmax(0) + 1.0, np.nan), 'due': due.sum(0), 'forgone': forgone_t.sum(0),
            'forgone_t': forgone_t, 'share_binding': float((w * hit.any(0)).sum() / w.sum()),
            'forgone_share': float((w * forgone_t.sum(0)).sum() / max((w * due.sum(0)).sum(), 1e-300))}


def liquidity_timing(forgone_bn, gdp_bn, years):
    """M15b: refunds the short reserve would owe in the first `years` years without the cap, less with it, as the mean annual percent of GDP.
    forgone_bn and gdp_bn are (T, P), billions of pounds."""
    return 100.0 * (np.asarray(forgone_bn)[:years] / np.asarray(gdp_bn)[:years]).mean(0)


# ─────────────────────────────────────────────────────────────
# S1: capitalisation of retired property taxes (a switch, off in every headline cell)
# ─────────────────────────────────────────────────────────────

def capitalise(wealth, property_share, uplift, on=False):
    """Wealth with property worth (1 + uplift) more when the switch is on; off returns the wealth unchanged. The threshold is not touched."""
    wealth = np.asarray(wealth, float)
    return wealth * (1.0 + np.asarray(property_share, float) * uplift) if on else wealth.copy()


def payer_count(wealth, adults_k, w_min):
    """Thousands of adults in lines at or above w_min; wealth is (L,) or (L, P)."""
    a = np.asarray(adults_k, float).reshape((-1,) + (1,) * (np.ndim(wealth) - 1))
    return (a * (np.asarray(wealth) >= w_min)).sum(0)


def s1_effect(on, off):
    """OS1: the switch on minus off, for each quantity the two dicts share (m1, m2, payer_count)."""
    return {k: np.asarray(on[k], float) - np.asarray(off[k], float) for k in off}


# ─────────────────────────────────────────────────────────────
# M16 (296c): the beneficiary bloc
# ─────────────────────────────────────────────────────────────

def _flag(payer, wdt):
    """303c: the payer flag of each year, line and path (T, N, P) bool. `payer` is (N,) the lines at or above the threshold at the start (the launch flag, repeated: today's reading), (T, N) or (T, N, P) the flag
    of each year (a line that is at or above the threshold in the year, W >= w_min x idx x phase); a line is also a payer in a year in which it pays WDT. A line below the threshold pays and is refunded nothing."""
    p = np.asarray(payer, bool)
    return (p[None, :, None] if p.ndim == 1 else p[:, :, None] if p.ndim == 2 else p) | (np.asarray(wdt, float) > 0)


def bloc(phi, inc, bill, income, wdt, hw, payer0, tol=1e-3, half=0.5):
    """M16 per year and path. phi (T, K, P) is the share of each tax's receipts already replaced, inc (K, 10) the pounds a household in each income decile pays of each tax (M4a's incidence), bill and
    income (10,) the decile's total tax bill and gross income, wdt (T, N, P) the in-life WDT net of refunds in pounds a household a year of the lines, hw (N,) the lines' share of households, payer0 (N,) the lines
    at or above the threshold at the start. A household's position is the saving of its income decile less its WDT. A line that starts above the threshold or pays WDT in the year is a payer line; the pack has no
    joint income-by-wealth table, so wealth and income are taken as independent: every income decile holds the same share of payers, who pay their line's WDT, and the rest, who pay none. Above zero is in the
    bloc; exactly zero is not. Returns (T, P): share (the bloc), half (households whose position is at least `half` of their old tax bill), near0 (positions within `tol` of income from zero), net_gbp (the
    mean position); 315c: maj50 (M16b, the net position at least `half` of the old bill: the same arrays as half, which has always netted the payers' WDT) and half_gross (the saving alone at least `half` of the bill); and dec (T, P, 10), the bloc share of each income decile; payer (T, P), the share of households in payer lines in the year (303c; the same in every income decile)."""
    s = np.einsum('tkp,kd->tpd', np.asarray(phi, float), np.asarray(inc, float))
    bill, income, hw, wdt = (np.asarray(x, float) for x in (bill, income, hw, wdt))
    pw = hw[None, :, None] * _flag(payer0, wdt)                                  # 303c: payer0 is (N,), (T, N) or (T, N, P): a line enters the payer group in the year the flag turns on and leaves it when the flag turns off
    non = 1.0 - pw.sum(1)                                                       # the households that pay no WDT, in every decile
    side = lambda ok_non, ok_pay: np.stack([non * ok_non(d) + (pw * ok_pay(d)).sum(1) for d in range(10)], -1)
    pos = lambda d: s[:, None, :, d] - wdt
    dec = side(lambda d: s[..., d] > 0, lambda d: pos(d) > 0)
    hf = side(lambda d: s[..., d] >= half * bill[d], lambda d: pos(d) >= half * bill[d])
    nr = side(lambda d: np.abs(s[..., d]) <= tol * income[d], lambda d: np.abs(pos(d)) <= tol * income[d])
    gr = side(lambda d: s[..., d] >= half * bill[d], lambda d: s[:, None, :, d] >= half * bill[d] + 0.0 * wdt)           # 315c: the saving alone (gross of the WDT) at least `half` of the old bill
    return dict(share=dec.mean(-1), half=hf.mean(-1), maj50=hf.mean(-1), half_gross=gr.mean(-1), near0=nr.mean(-1), dec=dec, net_gbp=s.mean(-1) - (pw * wdt).sum(1), payer=pw.sum(1))


def at_years(x, years):
    """303c: x (T, P) read at the 1-based year of each path in years (P,): nan where the year is 0 (never)."""
    y = np.asarray(years, int)
    return np.where(y > 0, np.take_along_axis(np.asarray(x, float), np.maximum(y - 1, 0)[None], 0)[0], np.nan)


def first_pass(x, thr=0.5):
    """First 1-based year x (T, P) is above thr (0 = never), whether it then holds to the last year, and whether it falls back after passing: (P,) each."""
    ok = np.asarray(x) > thr
    first = np.where(ok.any(0), ok.argmax(0) + 1, 0)
    tail = np.flip(np.logical_and.accumulate(np.flip(ok, 0), 0), 0)             # tail[t]: above thr from t to the last year
    held = ok.any(0) & np.take_along_axis(tail, np.maximum(first - 1, 0)[None], 0)[0]
    return first, held, ok.any(0) & ~held


# ─────────────────────────────────────────────────────────────
# 443c: the beneficiary envelope's yearly block, its time measures, benefit size and materiality cut
# ─────────────────────────────────────────────────────────────

def phase_window(n_phase, G=30):
    """443c (guru ruling G2): the smoothing window of the yearly cash bill in years, the DEATH-PHASE SPACING: phase i dies in year ceil((i + 1) G / n_phase) (`burden.line_flows`), so the spacing is G / n_phase, at least 1 (10 phases: 3; 6: 5; 15: 2; 30: 1).
    It is derived from the phase count, never a constant: a run that varies the phase count (441c) gets the window that matches."""
    return max(1, int(round(G / n_phase)))


def smooth(x, w):
    """443c: the centred moving mean of x (T, ...) over w years (axis 0), the window clipped at both ends (the end years average what exists); w = 1 returns x exactly (x / 1.0)."""
    x = np.asarray(x, float)
    lo, hi, T = (w - 1) // 2, w // 2, x.shape[0]
    tot, n = np.zeros_like(x), np.zeros((T,) + (1,) * (x.ndim - 1))
    for d in range(-lo, hi + 1):
        a, b = max(0, -d), min(T, T - d)
        tot[a:b], n[a:b] = tot[a:b] + x[a + d:b + d], n[a:b] + 1.0
    return tot / n


def bill_series(cash, n_phase=10, G=30):
    """443c (G2): the yearly bill of a line, `cash` (T + 1, L, P) the state's cash from the line phase-averaged, in any unit: the LAST year is dropped (the horizon settles every lien in it) and the rest is smoothed over the death-phase spacing (`phase_window`). (T, L, P)."""
    return smooth(np.asarray(cash, float)[:-1], phase_window(n_phase, G))


def _wq(g, w, qs):
    """Weighted quantiles of g (T, C, P) with weights w (T, C, P) along axis 1 (nan where the weights are all 0): (len(qs), T, P)."""
    o = np.argsort(g, axis=1)
    gs, cw = np.take_along_axis(g, o, 1), np.cumsum(np.take_along_axis(w, o, 1), axis=1)
    tot = cw[:, -1:]
    out = [np.take_along_axis(gs, np.minimum((cw < q * tot).sum(axis=1, keepdims=True), g.shape[1] - 1), 1)[:, 0] for q in qs]
    return np.where(tot[:, 0] > 0, np.stack(out), np.nan)


def relief(phi, inc, curves=None):
    """443c: the relief of each income decile in each year and path, (T, 10, P) pounds a household a year: sum over taxes of phi x inc (the scalar way: every household of a decile keeps the same share of its tax retired). `curves` {tax index: table} (`burden.threshold_curve`)
    replaces the scalar for those taxes by the threshold raise that retires the same total: decile d gets s_d(phi) x inc[k, d], s_d read off the table at the year's phi. A phi above the table's end is refused (the raise that retires more than the tax, or than a fixed edge allows, does not exist)."""
    phi, inc = np.asarray(phi, float), np.asarray(inc, float)
    sav = np.einsum('tkp,kd->tdp', phi, inc)
    for k, c in (curves or {}).items():
        if not np.array_equal(c['inc'], inc[k]):
            raise ValueError(f'relief: the curve of tax {k} was built on other pounds than inc[{k}]')
        if (phi[:, k] > c['phi'][-1] + 1e-12).any():
            raise ValueError(f"relief: tax {k} is retired to {phi[:, k].max():.4f} but a threshold raise reaches {c['phi'][-1]:.4f} at most")
        s = np.stack([np.interp(phi[:, k], c['phi'], c['s'][:, d]) for d in range(inc.shape[1])], axis=1)     # (T, 10, P)
        sav = sav + (s - phi[:, k][:, None, :]) * inc[k][None, :, None]
    return sav


def year_block(sav, bill, aph, J, m=(0.0,), chunk=50):
    """443c: the yearly block of the individual, per year and path. sav (T, 10, P) the relief of each income decile (`relief`: phi, the share of each tax's original receipts retired, the six along the council's path and the last three capped at rho, times `burden.incidence`
    rescaled as 434c), bill (T, L, P) the line's WDT in pounds an adult a year (`bill_series`, or the in-life bill), aph (L,) adults a household, J (10, L) the joint household weights of income decile and wealth line, m the materiality cuts in pounds an adult a year.
    A household's position is its decile's relief less aph x the line's bill; it is split equally over its adults, so an adult is in the block exactly when the household is (position above zero; exactly zero is not) and the individual's weight is the adults of the cell.
    Returns (T, P): share (adults, the primary), share_hh, gain_mean (mean position an adult in the block, nan if none), gain_q (3: p10, p50, p90 of it); and mat (len(m), T, P): the share of adults with a gain above each m (m 0 is the block)."""
    sav, bill, aph, J = (np.asarray(x, float) for x in (sav, bill, aph, J))
    w = J / J.sum()
    a = J * aph[None, :]
    a = a / a.sum()
    out = {k: [] for k in ('share', 'share_hh', 'gain_mean', 'gain_q', 'mat')}
    for c in range(0, sav.shape[2], chunk):
        pos = sav[:, :, c:c + chunk][:, :, None, :] - (bill[:, :, c:c + chunk] * aph[None, :, None])[:, None]                 # (T, 10, L, p)
        g, inb = pos / aph[None, None, :, None], pos > 0
        out['share'].append(np.einsum('dl,tdlp->tp', a, inb))
        out['share_hh'].append(np.einsum('dl,tdlp->tp', w, inb))
        wb = a[None, :, :, None] * inb
        den = wb.sum(axis=(1, 2))
        out['gain_mean'].append(np.where(den > 0, (wb * g).sum(axis=(1, 2)) / np.where(den > 0, den, 1.0), np.nan))
        T, p = g.shape[0], g.shape[3]
        out['gain_q'].append(_wq(g.reshape(T, -1, p), wb.reshape(T, -1, p), (0.1, 0.5, 0.9)))
        out['mat'].append(np.stack([np.einsum('dl,tdlp->tp', a, g > x) for x in m]))
    return {k: np.concatenate(v, axis=-1) for k, v in out.items()}


def time_measures(b, lines=(0.5,), tol=1e-12):
    """443c: the four time measures of a block series b (T, P) (the individual block share, years 1 to T), for each line (a year is HIGH if b >= line, the lines 0.3, 0.4 and 0.5 are swept, none is a pass mark). Per line, arrays over the paths:
    first (the first high year; 0 never, the model's marker), stay (the first year from which every year to T is high; 0 if the last year is not), f_below (the share of the T years below the line), f_after (the share of the years after `first` below
    it; nan if never reached or none are left), s_max (the longest run of years below the line after `first`; 0 if none; nan, not 0, if never reached) and reached (bool). A run is censored at T."""
    b = np.asarray(b, float)
    T, P = b.shape
    out = {}
    for line in lines:
        ok = b >= line - tol
        reached = ok.any(axis=0)
        first = np.where(reached, ok.argmax(axis=0) + 1, 0)
        tail = np.flip(np.logical_and.accumulate(np.flip(ok, 0), 0), 0)
        after = np.arange(1, T + 1)[:, None] > first[None, :]
        run, longest = np.zeros(P, int), np.zeros(P, int)
        for t in range(T):
            run = np.where(~ok[t] & after[t] & reached, run + 1, 0)
            longest = np.maximum(longest, run)
        left = (after & reached).sum(axis=0)
        out[line] = dict(first=first, stay=np.where(tail.any(axis=0), tail.argmax(axis=0) + 1, 0), f_below=(~ok).mean(axis=0),
                         f_after=np.where(left > 0, (~ok & after).sum(axis=0) / np.where(left > 0, left, 1), np.nan), s_max=np.where(reached, longest, np.nan), reached=reached)
    return out


# ─────────────────────────────────────────────────────────────
# M17 (300c): the transition burden
# ─────────────────────────────────────────────────────────────

def burden(phi, inc, income, wdt, hw, payer0):
    """M17 by income decile d. Arguments as `bloc` (phi (T, K, P), inc (K, 10), income (10,), wdt (T, N, P), hw (N,), payer0 (N,)). A household's burden in a year is max(WDT paid net of refunds less its decile's saving, 0),
    pounds a year in base-year pounds; in burden is strictly positive, so a year at exactly zero is in neither the bloc nor the burden. A line is a payer line (the payer half) when it starts above the threshold or pays
    WDT in any year of the path; its households are in the group `payers`. Per year (T, P, 10): share (of the decile's households in burden), agg (pounds a household of the decile, zeros included), mean (pounds a household
    in burden, nan where none). Per path (P, 10), over the payer households that are in burden at some point: peak (largest yearly burden, pounds), year (of the peak), cum (the sum over the horizon, in years of the decile's
    income), before (years in burden before the first year the position is above zero; every year if it never is), never_pos (share never above zero), and peaks (the mean peak times the share, pounds a household of
    the decile: the brief's peak burden times payers); and never (share of payer households never in burden) and payers (their share of the decile's households); and payer (T, P), the share of all households in payer lines in the year (303c)."""
    phi, inc, income, wdt, hw = (np.asarray(x, float) for x in (phi, inc, income, wdt, hw))
    s, T = np.einsum('tkp,kd->tpd', phi, inc), wdt.shape[0]
    w, flag = hw[None, :, None], _flag(payer0, wdt)
    ever = flag.any(0)                                                           # 303c: the payer group is the lines flagged in any year (for a launch flag, as before)
    yr = np.arange(T)[:, None, None]
    out = {k: [] for k in ('share', 'agg', 'mean', 'peak', 'year', 'cum', 'before', 'never_pos', 'peaks', 'never', 'payers')}
    for d in range(10):
        B = np.maximum(wdt - s[:, None, :, d], 0.0)
        inb, pos = B > 0, (s[:, None, :, d] - wdt) > 0
        share, agg = (w * inb).sum(1), (w * B).sum(1)
        wp, ib = hw[:, None] * ever, inb.any(0)
        wb = hw[:, None] * (ib & ever)
        n = np.where(wb.sum(0) > 0, wb.sum(0), np.nan)
        fp = np.where(pos.any(0), pos.argmax(0), T)
        avg = lambda v: (wb * v).sum(0) / n
        pk = B.max(0)
        for k, v in dict(share=share, agg=agg, mean=agg / np.where(share > 0, share, np.nan), peak=avg(pk), year=avg(np.where(ib, B.argmax(0) + 1, 0)), cum=avg(B.sum(0) / income[d]),
                         before=avg((inb & (yr < fp[None])).sum(0)), never_pos=avg(~pos.any(0)), peaks=(wb * pk).sum(0), never=1.0 - wb.sum(0) / np.where(wp.sum(0) > 0, wp.sum(0), np.nan), payers=wp.sum(0)).items():
            out[k].append(v)
    return {k: np.stack(v, -1) for k, v in out.items()} | {'payer': (w * flag).sum(1)}      # payer (T, P): the share of households in payer lines in each year (303c)
