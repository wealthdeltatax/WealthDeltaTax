"""434c: the majority block on the household arm (definition.md). ANALYSIS ONLY: nothing under model/ changes.

One walk of the household arm per schedule, on the headline point cell of results/292c-headline/run.py (all adults, unreactive council), with the driver's own rate, `pension_gain_lien` on and the heir
assessed at min(rate, 1.0). A household is in the block if its WDT bill (cash the state received over years 1 to 30: in life net of refunds, at deaths, the lien settled) is below its income
decile's share of the nine retired taxes. Each receipts target is solved by a grid of scales.

  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/434c-ldw-household/run.py --workers N --out DIR     (all cells)
  ... --smoke     20 paths, one seed, a few cells
  ... --checks    the early checks only (200 paths, seed 1)
  ... --time      the time of one walk
Run from the repo root.
"""
import argparse
import importlib.util
import json
import math
import multiprocessing as mp
import os
import sys
import time
from contextlib import contextmanager
from pathlib import Path
from statistics import NormalDist
from types import SimpleNamespace

import numpy as np

YEARS, PHASES, PATHS = 30, 10, 200                  # the bill's window: one death generation; the arm's death phases
ALL_END = 1500.0                                    # threshold ratio 0.005: every adult (430c)
SITS = ('a', 'b')
CAPS = (0.9, 1.0, 2.0, 5.0)
TARGETS = (1.5, 3.0, 5.0, 8.0, 12.0, 15.4, 20.0, 25.0, 31.13)          # WDT receipts, % of GDP
TABLE_TARGETS = (8.0, 15.4, 25.0, 31.13)
TAU0, KS = (0.02, 0.04, 0.1, 0.3), (0.5, 1.0, 3.0)
SHAPES = ('proportional', 'low_logistic', 'council_logistic')
CAP430, TARGET430 = 0.9, 7.68
RHOS = (0.3, 0.5, 0.6, 0.9)                         # rank correlations of wealth and income (0 is the reference)
XS, PATH_YEARS, WINDOWS = (10.0, 34.0), 101, ((1, 30), (31, 60), (71, 100))
CUT = (10, 50, 90)
# ONS ad hoc 15140, Table 1a (data/uk-wealth-tables/434c/): households, thousands; rows the total wealth quintile, columns the equivalised income quintile, both low to high.
ONS_15140 = ((2092, 1532, 982, 507, 172), (1205, 1319, 1211, 1004, 547), (1095, 1199, 1102, 1014, 876), (627, 900, 1264, 1391, 1103), (270, 334, 726, 1370, 2585))
# 428c, results/428c-declaration-thorough/measure.csv on code/428c-declaration-thorough (6881e586): final wealth at first death over the current system's, register mix, alpha 1.0.
MEASURE_428C = dict(a=dict(deciles=0.957861, rich=0.237868, all=0.957851), b=dict(deciles=0.954137, rich=0.205379, all=0.954127))
H = None                                            # results/292c-headline/run.py, loaded by `load`


# ───────────── weights and the block ─────────────

_erfc = np.vectorize(math.erfc, otypes=[float])     # the standard normal from the standard library: the runners' pins have no scipy


def normal_cdf(x):
    return 0.5 * _erfc(-np.asarray(x, float) / math.sqrt(2.0))


def normal_pdf(x):
    return np.exp(-0.5 * np.asarray(x, float) ** 2) / math.sqrt(2.0 * math.pi)


def normal_ppf(p):
    """The standard normal quantile of each p; -inf at 0 and below, inf at 1 and above."""
    inv = NormalDist().inv_cdf
    return np.array([-np.inf if q <= 0.0 else np.inf if q >= 1.0 else inv(float(q)) for q in np.ravel(p)])

def rake(table, margin=None, it=200):
    """`table` scaled (iterative proportional fitting) so that every row and column sums to 1 / n: the published quintile table with exact quintile margins."""
    t = np.array(table, float)
    t /= t.sum()
    n = t.shape[0]
    for _ in range(it):
        t *= (1.0 / n) / t.sum(axis=1, keepdims=True)
        t *= (1.0 / n) / t.sum(axis=0, keepdims=True)
    return t


def joint_independent(pw):
    """(10, L) joint household weights with income decile and wealth line independent; pw the lines' shares of households."""
    return 0.1 * np.tile(np.asarray(pw, float), (10, 1))


def joint_copula(pw, rho, nodes=80):
    """(10, L) joint weights under a Gaussian copula with rank correlation `rho` between wealth (lines in rising order, each an interval of its household share) and income (ten equal deciles)."""
    pw = np.asarray(pw, float)
    r = 2.0 * np.sin(np.pi * rho / 6.0)
    s = np.sqrt(1.0 - r * r)
    upper = np.append(np.cumsum(pw[::-1])[::-1], 0.0)                                   # share at or above each line's lower edge, summed from the top: exact for the tiny Rich List tiers
    edge = np.clip(-normal_ppf(upper / upper[0]), -8.5, 8.5)
    dec = np.clip(normal_ppf(np.linspace(0.0, 1.0, 11)), -40.0, 40.0)
    x, w = np.polynomial.legendre.leggauss(nodes)
    J = np.zeros((10, len(pw)))
    for i in range(len(pw)):
        lo, hi = edge[i], edge[i + 1]
        z = 0.5 * (hi - lo) * x + 0.5 * (hi + lo)
        dens = 0.5 * (hi - lo) * w * normal_pdf(z)
        cdf = normal_cdf((dec[:, None] - r * z[None, :]) / s)
        J[:, i] = np.maximum(np.diff(cdf, axis=0) @ dens, 0.0)
    return J * (pw / np.maximum(J.sum(axis=0), 1e-300))[None, :]                       # each line keeps its household share exactly


def joint_table(pw, table=ONS_15140):
    """(10, L) joint weights from the published 5 x 5 table (raked to exact quintile margins). Inside a cell, lines and deciles are independent; a line is cut at the quintile edges by household weight."""
    pw = np.asarray(pw, float)
    t = rake(table)
    hi = np.cumsum(pw) / pw.sum()
    lo = hi - pw / pw.sum()
    edges = np.linspace(0.0, 1.0, 6)
    over = np.maximum(np.minimum(hi[:, None], edges[None, 1:]) - np.maximum(lo[:, None], edges[None, :-1]), 0.0)      # (L, 5)
    over[-1, -1] += pw[-1] / pw.sum() - over[-1].sum()                                 # the top tiers: rounding of the cumulative sum
    J = (over / 0.2) @ t * 0.5                                                          # (L, 5 income quintiles); each decile is half of its quintile
    return np.repeat(J, 2, axis=1).T


def block(J, aph, sav, bill_gbp, inc_d, tax_d, full=True):
    """Per-path block statistics. J (10, L) joint household weights, aph (L,) adults a household, sav (10,) pounds a household a year of the nine by income decile, bill_gbp (L, P) the line's WDT in pounds
    an adult a year, inc_d and tax_d (10,) the decile's gross income and total tax bill. In the block: the position (saving less the household's WDT) is above zero."""
    J = np.asarray(J, float) / np.sum(J)
    pos = np.asarray(sav, float)[:, None, None] - (bill_gbp * np.asarray(aph, float)[:, None])[None]       # (10, L, P)
    w = J[:, :, None]
    a = J * aph[None, :]
    a = (a / a.sum())[:, :, None]
    inb = pos > 0
    share = (w * inb).sum(axis=(0, 1))

    def mean_where(m, v):
        den = (w * m).sum(axis=(0, 1))
        return np.where(den > 0, (w * m * v).sum(axis=(0, 1)) / np.where(den > 0, den, 1.0), np.nan)
    res = dict(share_hh=share, share_adults=(a * inb).sum(axis=(0, 1)), gain_gbp=mean_where(inb, pos), pay_more_gbp=mean_where(~inb, -pos))
    if full:
        d = lambda v: np.asarray(v, float)[:, None, None]
        res['gain_pct_income'] = 100 * mean_where(inb, pos) / mean_where(inb, np.broadcast_to(d(inc_d), pos.shape))
        res['gain_pct_tax'] = 100 * mean_where(inb, pos) / mean_where(inb, np.broadcast_to(d(tax_d), pos.shape))
        res['pay_more_pct_income'] = 100 * mean_where(~inb, -pos) / mean_where(~inb, np.broadcast_to(d(inc_d), pos.shape))
        res['net_gbp_all'] = (w * pos).sum(axis=(0, 1))
        res['by_decile'] = (w * inb).sum(axis=1) / np.maximum(w.sum(axis=1), 1e-300)           # (10, P)
        res['by_line_out'] = (w * ~inb).sum(axis=0) / np.maximum(w.sum(axis=0), 1e-300)        # (L, P)
    return res


def quant(x):
    """p10, median and p90 over the paths (the last axis) of a per-path array; nan paths are left out."""
    x = np.asarray(x, float)
    if np.all(np.isnan(x)):
        return dict(p10=None, median=None, p90=None)
    q = np.nanpercentile(x, CUT, axis=-1)
    return {k: np.round(v, 6).tolist() for k, v in zip(('p10', 'median', 'p90'), q)}


# ───────────── the solver ─────────────

def solve(receipts, targets, grid, tol=0.05):
    """For each target (% of GDP) the smallest scale whose receipts reach it, over a grid of scales (no bisection: receipts need not rise with the scale). `receipts(s)` is evaluated on the grid and
    around its largest value; between the two points that bracket a target the scale is interpolated in log s and confirmed with one evaluation, with one correction if it misses by more than `tol`.
    A target above the largest receipts found is unreachable: the peak is returned. Returns (by target, the points evaluated)."""
    seen = {float(s): receipts(float(s)) for s in grid}
    for _ in range(4):                                                                  # a target already met at the lowest scale: extend the grid downwards
        low = min(seen)
        if seen[low] <= min(targets) + tol:
            break
        seen[low / 4] = receipts(low / 4)
    pts = sorted(seen)
    i = pts.index(max(seen, key=seen.get))
    for j in (i - 1, i):
        if 0 <= j < len(pts) - 1:
            s = float(np.sqrt(pts[j] * pts[j + 1]))
            seen[s] = receipts(s)
    out = {}
    for tg in targets:
        pts = sorted(seen)
        first = next((j for j, s in enumerate(pts) if seen[s] >= tg), None)
        if first is None:
            peak = max(seen, key=seen.get)
            out[tg] = dict(scale=peak, got=seen[peak], reached=False)
            continue
        if first == 0:
            out[tg] = dict(scale=pts[0], got=seen[pts[0]], reached=True)
            continue
        lo, hi = pts[first - 1], pts[first]
        for _ in range(2):
            f = (tg - seen[lo]) / (seen[hi] - seen[lo])
            s = float(np.exp(np.log(lo) + f * (np.log(hi) - np.log(lo))))
            seen[s] = receipts(s)
            if abs(seen[s] - tg) <= tol:
                break
            lo, hi = (s, hi) if seen[s] < tg else (lo, s)
        near = min((s for s in seen if abs(seen[s] - tg) <= tol), default=None)
        best = near if near is not None else min((s for s in seen if seen[s] >= tg))
        out[tg] = dict(scale=best, got=seen[best], reached=True)
    return out, seen


# ───────────── the arm ─────────────

def load():
    """The headline driver (it reads its arguments at import; its stages sit under __main__ and do not run)."""
    global H
    if H is None:
        argv = sys.argv
        sys.argv = ['x', '--workers', '1', '--mode', 'full', '--confirm-full', '392c', '--suite', 'run9']
        spec = importlib.util.spec_from_file_location('headline', 'results/292c-headline/run.py')
        m = importlib.util.module_from_spec(spec)
        sys.modules['headline'] = m
        spec.loader.exec_module(m)
        sys.argv = argv
        H = m
    return H


def year_mode():
    """The one global the walk reads per situation: the reinvestment wrapper's yield share `s` and non-pension share `y` (255c-headline-corrected/corr.py, set by the council's set_sit)."""
    return load().cs.C.MODE


@contextmanager
def situation(mode):
    """`mode` (year_mode() as it stood when the cell was captured) in force for one walk: another situation's capture leaves its own behind."""
    live = year_mode()
    old = dict(live)
    live.update(mode)
    try:
        yield
    finally:
        live.clear()
        live.update(old)


@contextmanager
def lien_off(seed, off):
    """`off`: the headline run's context with `pension_gain_lien` off (as the stored headline and 428c's measure were made; `main` has it on since 433c)."""
    cs = load().cs
    ctx0 = cs.context(seed, cs.N_ALL)[0]
    old = ctx0.pglien
    if off:
        object.__setattr__(ctx0, 'pglien', None)
    try:
        yield
    finally:
        object.__setattr__(ctx0, 'pglien', old)


@contextmanager
def heir_cap(level):
    """The heir's assessment (the whole estate as a gain from zero, kernel.step_death) at min(rate, level); every other assessment unchanged. `level` None: no clamp."""
    from model_v3.core import kernel as K
    death, assess = K.step_death, K.assess

    def clamped(book, rate_fn, idx, Wn=None, Wp=None):
        if Wp is not None and all(not np.any(v) for v in Wp.values()):               # the heir: every last-assessed value is zero
            return assess(book, lambda W: np.minimum(rate_fn(W), level), idx, Wn, Wp)
        return assess(book, rate_fn, idx, Wn, Wp)

    def step_death(*a, **k):
        K.assess = clamped
        try:
            return death(*a, **k)
        finally:
            K.assess = assess
    if level is not None:
        K.step_death = step_death
    try:
        yield
    finally:
        K.step_death, K.assess = death, assess


def recorder(cls, log):
    """The household hook class `cls` with per-line records of the year's cash to the state (all, and in life), the lien, and (log['first'] a list) wealth after each line's first death."""
    class Recorder(cls):
        def post(self, book, fl):
            super().post(book, fl)
            log['life'].append(sum(self.rcv.values()).copy())                        # what the yearly assessment collected; deaths come after

        def receipts(self):
            d = super().receipts()
            log['cash'].append(sum(d.values()).copy())
            return d

        def lien(self):
            d = super().lien()
            z = np.zeros(len(log['cash'][-1]))
            log['lien'].append({q: z + d[q] for q in ('bal', 'wo')})
            return d

        def settle(self, book):
            super().settle(book)
            if log['first'] is not None and len(log['first']) < PHASES:
                log['first'].append(book.family_true() + book.pen)
    return Recorder


def capture(sit, seed, paths, end=ALL_END, incidence='etb', off=False):
    """One headline cell run once (31 years), keeping what its walk was called with, so the driver can walk the same lines again under its own rate. `off`: run it with the pension-gain lien off (the early checks)."""
    H = load()
    from model_v3.runner import runner as R
    seen = dict(walks=0)
    build, walk_ = R.ab.build, R.rv.run_lines

    def keep_build(arm, ctx, theta, base, *a):
        ar = build(arm, ctx, theta, base, *a)
        seen.update(ar=ar, ctx=ctx, theta=theta)
        return ar

    def keep_walk(*a, **k):
        seen.update(args=a, kw={q: v for q, v in k.items() if q not in ('hook', 'tap')}, walks=seen['walks'] + 1, mode=dict(year_mode()))
        return walk_(*a, **k)
    R.ab.build, R.rv.run_lines = keep_build, keep_walk
    old, H.H = H.H, YEARS + 1
    try:
        with lien_off(seed, off):
            raw = H.run_cell(H.cell(sit, end=end, incidence=incidence), seed, 0, paths)[0]
    finally:
        R.ab.build, R.rv.run_lines, H.H = build, walk_, old
    if seen['walks'] != 1 or raw.thr is not None:
        raise RuntimeError(f"the cell walked {seen['walks']} times: the capture assumes one walk")
    base, rate, gh, gdp_g, c = seen['args']
    L, P = len(base.labels), gh.shape[1]
    if not np.all(np.diff(base.wealth) > 0):
        raise RuntimeError('the lines are not in rising wealth order')
    return SimpleNamespace(sit=sit, seed=seed, base=base, rate=rate, gh=gh, gdp_g=gdp_g, c=c, kw=seen['kw'], ar=seen['ar'], ctx=seen['ctx'], theta=seen['theta'], mode=seen['mode'], raw=raw, L=L, P=P,
                           gdp=np.asarray(raw.r['gdp'], float))


def walk(S, rate, lien=True, heir=1.0, death_wealth=False):
    """The captured lines walked under `rate` (W millions of pounds an adult over the index -> average rate on the year's change). Returns per year, line x phase and path (30, 10 L, P): cash (all the
    state received), life (the yearly assessments' part), wo (lien written off), bal (lien outstanding), net, death, delta, w0 (burden.Tap's flows) and idx (30, P); first: wealth after first death (P, L) by phase."""
    from model_v3.core import burden as bd, revenue as rv
    old = S.ctx.pglien
    object.__setattr__(S.ctx, 'pglien', True if lien else None)
    try:
        hook = S.ar.make()
    finally:
        object.__setattr__(S.ctx, 'pglien', old)
    if bool(hook.pg_lien) != lien:
        raise RuntimeError('pension_gain_lien did not reach the hook')
    log = dict(cash=[], life=[], lien=[], first=[] if death_wealth else None)
    hook.__class__ = recorder(type(hook), log)
    L, P = S.L, S.P
    tap = bd.Tap(S.base, S.gdp_g, L, P, **{k: S.kw[k] for k in ('n_phase', 'index') if k in S.kw})
    with heir_cap(heir), situation(S.mode):
        rv.run_lines(S.base, rate, S.gh, S.gdp_g, S.c, hook=hook, tap=tap, batch=True, **S.kw)
    fl = tap.flows()

    def lines(x):                                                                       # (10 P L,) in the book's order -> (10 L, P), phase by phase, as burden.Tap files them
        return x.reshape(PHASES, P, L).transpose(0, 2, 1).reshape(PHASES * L, P)
    out = {q: np.stack([lines(x) for x in log[q][:YEARS]]) for q in ('cash', 'life')}
    out.update({q: np.stack([lines(d[q]) for d in log['lien'][:YEARS]]) for q in ('bal', 'wo')})
    out.update({q: fl[q][:YEARS] for q in ('net', 'death', 'delta', 'w0', 'idx')})
    out.update(wt=fl['wt'], adults_k=fl['adults_k'])
    if death_wealth:
        out['first'] = [x.reshape(P, L) for x in log['first']]
    return out


def receipts(S, w):
    """WDT collected, % of GDP, mean over years 1 to 30 and the paths."""
    tot = np.einsum('tnp,n->tp', w['cash'], w['wt']) * w['adults_k']
    return float(100 * np.mean(tot / S.gdp[:YEARS]))


def by_line(S, w):
    """Per line and path (L, P), means over the 30 years and the ten phases, millions of pounds an adult in base-year terms (share_w: cash over start-of-year wealth)."""
    L, P = S.L, S.P
    idx = w['idx'][:, None, :]

    def mean(x):
        return x.reshape(YEARS, PHASES, L, P).mean(axis=(0, 1))
    r = {q: mean(w[q] / idx) for q in ('cash', 'life', 'net', 'delta', 'wo')}
    r['death'] = r['cash'] - r['life']
    r['bal'] = w['bal'][-1].reshape(PHASES, L, P).mean(axis=0) / w['idx'][-1]
    r['share_w'] = mean(np.where(w['w0'] > 0, w['cash'] / np.where(w['w0'] > 0, w['w0'], 1.0), 0.0))
    return r


def saving(S, method):
    """The nine's pounds a household a year by income decile (M4a's incidence, rescaled to the household tax bill, as 430c and 354c)."""
    from model_v3.core import burden as bd
    from model_v3.runner import runner as R
    ctx = S.ctx
    pack = R.patched(ctx, S.theta)
    inc = bd.incidence(pack, list(S.raw.order), ctx.mp['parts'], ctx.mp['payer_taxes'], method)
    bill = bd.pack_deciles(pack)[0]
    return inc.sum(0) * float(bill.sum() / inc.sum())


def household(S):
    """The constants the block needs: households share by line, adults a household, the decile saving under both incidences, income and tax bill, the joint weights of every arm."""
    hh, ad = np.asarray(S.base.households_k, float), np.asarray(S.base.adults_k, float)
    pw = hh / hh.sum()
    J = dict(independent=joint_independent(pw), **{f'rho{r}': joint_copula(pw, r) for r in RHOS}, ons=joint_table(pw))
    return SimpleNamespace(pw=pw, aph=ad / hh, sav=saving(S, 'etb'), sav_prop=saving(S, 'proportional'), inc_d=np.asarray(S.base.income_deciles['gross_income'], float),
                           tax_d=np.asarray(S.base.income_deciles['total_tax'], float), J=J, labels=list(S.base.labels), wealth=np.asarray(S.base.wealth, float))


# ───────────── cells ─────────────

def shape_f(shape, w_low, tau_0=0.04, k=1.0):
    """The shape f(W), W millions of pounds an adult: the rate is min(scale x f(W), cap)."""
    from model_v3.core import schedule as sc
    if shape == 'proportional':
        return lambda W: np.ones_like(np.asarray(W, float))
    tau_m, anchor = dict(low_logistic=(0.7, w_low), council_logistic=(0.9, 0.15), council_logistic_07=(0.7, 0.15))[shape]          # council at its own tau_m (guru G5); 430c's 0.7 for the two 430c shapes
    base = sc.rate_function(k, tau_0, tau_m, anchor, 'logistic_ln')
    return lambda W: np.asarray(base(np.maximum(np.asarray(W, float), 1e-12)), float)


def rate_of(f, scale, cap):
    return lambda W: np.minimum(scale * f(W), cap)


def grid_of(shape, cap, n=17):
    return np.geomspace(0.01, cap, n - 2) if shape == 'proportional' else np.geomspace(0.02, 200.0, n)


def evaluate(S, HH, rate, heir):
    """One schedule on every seed: the receipts, the block under every arm and both bills, the line table. Returns (record, bills (2, L, seeds x P))."""
    lines, rec = [], []
    for s in S:
        w = walk(s, rate, heir=heir)
        rec.append(receipts(s, w))
        lines.append(by_line(s, w))
    cat = {q: np.concatenate([x[q] for x in lines], axis=1) for q in lines[0]}
    bills = dict(total=1e6 * cat['cash'], in_life=1e6 * cat['life'])
    out = dict(receipts=float(np.mean(rec)), receipts_by_seed=rec, arms={})
    for name, b in bills.items():
        main = block(HH.J['independent'], HH.aph, HH.sav, b, HH.inc_d, HH.tax_d)
        out[name] = {k: quant(v) for k, v in main.items()}
        for arm, J in HH.J.items():
            r = block(J, HH.aph, HH.sav, b, HH.inc_d, HH.tax_d, full=False)
            out['arms'].setdefault(arm, {})[name] = {k: quant(v) for k, v in r.items()}
    r = block(HH.J['independent'], HH.aph, HH.sav_prop, bills['total'], HH.inc_d, HH.tax_d, full=False)
    out['proportional_incidence'] = {k: quant(v) for k, v in r.items()}
    m = {q: v.mean(axis=1) for q, v in cat.items()}
    with np.errstate(divide='ignore', invalid='ignore'):
        implied = np.where(m['delta'] > 0, m['cash'] / m['delta'], np.nan)
    gbp = lambda v: np.round(1e6 * v, 2).tolist()
    out['lines'] = dict(cash_gbp=gbp(m['cash']), in_life_gbp=gbp(m['life']), death_gbp=gbp(m['death']), assessed_gbp=gbp(m['net']), gain_gbp=gbp(m['delta']), written_off_gbp=gbp(m['wo']),
                        lien_outstanding_gbp=gbp(m['bal']), share_of_wealth_pct=np.round(100 * m['share_w'], 4).tolist(),
                        implied_rate_pct=[None if np.isnan(x) else round(float(100 * x), 2) for x in implied], above_100=[bool(x > 1.0) for x in implied],
                        statutory_rate_pct=np.round(100 * np.asarray(rate(HH.wealth), float), 3).tolist())
    return out, np.stack([bills['total'], bills['in_life']]).astype(np.float32)


def run_schedule(job, S, HH):
    """One schedule shape and cap: the scale grid on seed 1, each target solved, then every seed at the solved scales."""
    w_low = float(HH.wealth.min())
    f = shape_f(job['shape'], w_low, job['tau_0'], job['k'])
    cap = job['cap']
    sol, seen = solve(lambda s: receipts(S[0], walk(S[0], rate_of(f, s, cap))), job['targets'], grid_of(job['shape'], cap))
    peak = max(seen, key=seen.get)
    cells, bills, done = [], [], {}
    head = dict(sit=job['sit'], set=job['set'], shape=job['shape'], cap=cap, tau_0=job['tau_0'], k=job['k'], peak_receipts_seed1=seen[peak], peak_scale=peak)
    for tg, v in sol.items():
        if v['scale'] not in done:
            done[v['scale']] = evaluate(S, HH, rate_of(f, v['scale'], cap), min(cap, 1.0))
        rec, b = done[v['scale']]
        cells.append(dict(head, target=tg, scale=v['scale'], reached=v['reached'], seed1_receipts=v['got'], heir_cap=1.0, **rec))
        bills.append(b)
    if job.get('lift') and any(v['reached'] for v in sol.values()):                  # G3: one cell with the heir's cap lifted too, at the largest target reached, labelled
        tg = max(t for t, v in sol.items() if v['reached'])
        rec, b = evaluate(S, HH, rate_of(f, sol[tg]['scale'], cap), None)
        cells.append(dict(head, set='both_lifted', target=tg, scale=sol[tg]['scale'], reached=True, seed1_receipts=None, heir_cap=cap, **rec))
        bills.append(b)
    grid = [[s, seen[s]] for s in sorted(seen)]
    return cells, bills, dict(head, grid=grid)


def path_reading(S, HH, cell, seed, paths):
    """The council's walk at x (10 and 34) with the cell's schedule: the block by year with the walk's share replaced of each tax (319c's way, support.bloc), by window."""
    H = load()
    from model_v3.core import schedule as sc, support as su
    from model_v3.runner import runner as R
    rate = rate_of(shape_f(cell['shape'], float(HH.wealth.min()), cell['tau_0'], cell['k']), cell['scale'], cell['cap'])
    out = {}
    for x in XS:
        log = dict(cash=[], life=[], lien=[], first=None)
        rf, build, env = sc.rate_function, R.ab.build, os.environ.get('WDT_PHASE_BATCH')

        def recording(arm, ctx, theta, base, *a):
            object.__setattr__(ctx, 'pglien', True)
            ar = build(arm, ctx, theta, base, *a)

            def make(m=ar.make):
                hook = m()
                hook.__class__ = recorder(type(hook), log)
                return hook
            object.__setattr__(ar, 'make', make)
            return ar
        sc.rate_function, R.ab.build = (lambda *a, **k: rate), recording
        os.environ['WDT_PHASE_BATCH'] = '1'
        old, H.H = H.H, PATH_YEARS
        try:
            with heir_cap(1.0):
                raw, hk = H.run_cell(H.cell(cell['sit'], end=ALL_END, incidence='etb', x=x), seed, 0, paths)[:2]
        finally:
            sc.rate_function, R.ab.build, H.H = rf, build, old
            if env is None:
                os.environ.pop('WDT_PHASE_BATCH', None)
            else:
                os.environ['WDT_PHASE_BATCH'] = env
        L, P = S.L, paths
        cash = np.stack([v.reshape(PHASES, P, L).transpose(0, 2, 1).reshape(PHASES * L, P) for v in log['cash']])
        idx = np.asarray(raw.fl['idx'], float)[:, None, :]
        wdt = 1e6 * cash * np.tile(HH.aph, PHASES)[None, :, None] / idx
        inc = np.asarray(raw.inc, float)
        hw = np.tile(S.base.households_k, PHASES)
        flag = np.ones(wdt.shape, bool)
        parts = [su.bloc(hk.PHI[:, :len(inc), a:a + 50], inc, HH.tax_d, HH.inc_d, wdt[:, :, a:a + 50], hw / hw.sum(), flag[:, :, a:a + 50]) for a in range(0, P, 50)]
        series = {q: np.concatenate([p[q] for p in parts], axis=1) for q in ('share', 'maj50')}
        out[x] = dict(walk_life=cash, series=series)
    return out


def path_windows(runs):
    """Per-seed path readings pooled: the mean over each window's years per path, then p10, median, p90."""
    out = {}
    for x in XS:
        out[str(x)] = {q: {f'{lo}-{hi}': quant(np.concatenate([r[x]['series'][q][lo - 1:hi].mean(axis=0) for r in runs])) for lo, hi in WINDOWS} for q in ('share', 'maj50')}
    return out


# ───────────── jobs ─────────────

def jobs(smoke=False):
    out = []
    for sit in SITS[:1] if smoke else SITS:
        main = [('council_logistic', 0.9), ('proportional', 2.0), ('council_logistic', 2.0)] if smoke else [(s, c) for s in SHAPES for c in CAPS]
        for shape, cap in main:
            out.append(dict(set='main', sit=sit, shape=shape, cap=cap, tau_0=0.04, k=1.0, targets=(8.0, 31.13) if smoke else TARGETS, lift=(shape, cap) == ('council_logistic', 2.0)))
        for shape in ('low_logistic', 'council_logistic'):
            for tau_0 in TAU0:
                for k in KS:
                    if (tau_0, k) != (0.04, 1.0) and (not smoke or (tau_0, k, shape) == (0.3, 3.0, 'council_logistic')):          # (0.04, 1) is the main grid's
                        out.append(dict(set='tau0_k', sit=sit, shape=shape, cap=1.0, tau_0=tau_0, k=k, targets=(8.0,) if smoke else TABLE_TARGETS))
        for shape in ('proportional', 'low_logistic', 'council_logistic', 'council_logistic_07'):
            out.append(dict(set='430c_7.68', sit=sit, shape=shape, cap=CAP430, tau_0=0.04, k=1.0, targets=(TARGET430,)))
    return out


SETUPS = {}                                          # (sit): (captures by seed, household constants); filled before the pool forks


def setups(sits, seeds, paths):
    for sit in sits:
        S = [capture(sit, sd, paths) for sd in seeds]
        SETUPS[sit] = (S, household(S[0]))


def schedule_job(job):
    t = time.time()
    try:
        r = run_schedule(job, *SETUPS[job['sit']])
    except Exception as e:                                                              # one schedule must not lose the run: recorded, and the driver exits non-zero
        print(f"FAILED {job}: {e!r}", flush=True)
        return [], [], dict(error=repr(e), **{k: job[k] for k in ('set', 'sit', 'shape', 'cap', 'tau_0', 'k')})
    print(f"{job['set']} {job['sit']} {job['shape']} cap {job['cap']} tau_0 {job['tau_0']} k {job['k']}: {len(r[0])} cells, {time.time() - t:.0f}s", flush=True)
    return r


def path_job(cell):
    t = time.time()
    S, HH = SETUPS[cell['sit']]
    try:
        runs = [path_reading(s, HH, cell, s.seed, s.P) for s in S]
    except Exception as e:
        print(f"FAILED path {cell}: {e!r}", flush=True)
        return dict(error=repr(e))
    print(f"path {cell['sit']} {cell['shape']} cap {cell['cap']} target {cell['target']}: {time.time() - t:.0f}s", flush=True)
    return path_windows(runs)


# ───────────── early checks ─────────────

def flows_equal(a, b):
    return all(np.array_equal(a[q], b[q]) for q in ('net', 'w0', 'delta', 'death'))


def checks(paths, seed):
    H = load()
    from model_v3.core import burden as bd
    res = {}

    def say(name, ok, **info):
        res[name] = dict(ok=bool(ok), **info)
        print(('PASS ' if ok else 'FAIL ') + name, json.dumps(info), flush=True)

    def headline(x=10.0):
        old, H.H = H.H, YEARS + 1
        try:
            with lien_off(seed, True):                                                  # G6: the headline check runs with the lien off
                return H.run_cell(H.cell('a', x=x), seed, 0, paths)[0]
        finally:
            H.H = old
    before = headline()
    S = {sit: capture(sit, seed, paths, off=True) for sit in SITS}
    s = S['a']
    HH = household(s)
    w_low = float(HH.wealth.min())
    f = shape_f('council_logistic', w_low)

    same = walk(s, s.rate, lien=False, heir=None)
    tapped = np.asarray(s.raw.fl['net'][:YEARS])
    say('replay_of_the_captured_walk_is_bit_identical', np.array_equal(same['net'], tapped), max_abs=float(np.abs(same['net'] - tapped).max()))
    m1a = float(np.mean(np.asarray(s.raw.r['M1a'])[:YEARS]))                             # M1a is cash: tax and refunds less the new lien plus the lien settled
    say('receipts_match_the_ledger_M1a', abs(receipts(s, same) - m1a) < 1e-9, mine=receipts(s, same), M1a=m1a)
    a, b = walk(s, rate_of(f, 1.0, 0.9), heir=None), walk(s, rate_of(f, 1.0, 0.9), heir=1.0)
    say('heir_wrapper_neutral_at_cap_0.9', all(np.array_equal(a[q], b[q]) for q in ('cash', 'life', 'net', 'w0')), receipts=receipts(s, b))
    hi_free, hi_held = walk(s, rate_of(f, 20.0, 5.0), heir=None), walk(s, rate_of(f, 20.0, 5.0), heir=1.0)
    say('heir_wrapper_acts_above_cap_1', not np.array_equal(hi_free['cash'], hi_held['cash']), both_lifted=receipts(s, hi_free), heir_held=receipts(s, hi_held))
    on, off = walk(s, rate_of(f, 20.0, 5.0)), walk(s, rate_of(f, 20.0, 5.0), lien=False)
    say('lien_reaches_the_walk_and_cash_is_finite', np.isfinite(on['cash']).all() and not np.array_equal(on['cash'], off['cash']), on=receipts(s, on), off=receipts(s, off))
    for tg_scale, cap in ((200.0, 5.0),):
        w = walk(s, rate_of(shape_f('proportional', w_low), cap, cap))
        say('the_extreme_cell_runs', np.isfinite(w['cash']).all(), proportional_at_500pct=receipts(s, w))

    x10, x34 = headline(10.0), headline(34.0)
    say('line_flows_do_not_depend_on_x', flows_equal(x10.fl, x34.fl))
    cell = dict(sit='a', shape='council_logistic', tau_0=0.04, k=1.0, scale=1.0, cap=0.9)
    t = time.time()
    p = path_reading(s, HH, cell, seed, paths)
    mine = walk(s, rate_of(f, 1.0, 0.9))
    lines = mine['cash']
    say('path_reading_walks_the_same_lines', np.array_equal(p[XS[0]]['walk_life'][:YEARS], lines) and np.array_equal(p[XS[1]]['walk_life'][:YEARS], lines), seconds_for_two_x=round(time.time() - t, 1))

    sav = saving(s, 'etb')
    say('saving_is_the_runs_own_incidence', np.allclose(sav, np.asarray(s.raw.inc).sum(0), rtol=1e-12), mine=[round(float(v)) for v in sav])

    for sit in SITS:
        c = capture(sit, seed, paths, end=H.PD.END_GBP, incidence='proportional', off=True)
        w1 = walk(c, c.rate, lien=False, death_wealth=True)
        w0 = walk(c, lambda W: 0.0 * np.asarray(W, float), lien=False, death_wealth=True)
        phi = np.asarray(c.raw.r['repl']['phi'])[:, list(c.raw.r['repl']['names']).index('iht'), :]
        iht = lambda e: 0.4 * np.maximum(e - 0.5, 0.0)
        net = np.stack([e - (1.0 - phi[3 * (i + 1) - 1])[:, None] * iht(e) for i, e in enumerate(w1['first'])])
        cur = np.stack([e - iht(e) for e in w0['first']])
        pay = c.base.wealth >= c.base.w_min
        x = (net / cur).mean(axis=(0, 1))
        wt = np.asarray(c.base.adults_k, float)
        rich = np.array([str(n).startswith('RL') for n in c.base.labels])
        got = {k: float((x[m] * wt[m]).sum() / wt[m].sum()) for k, m in (('deciles', pay & ~rich), ('rich', pay & rich), ('all', pay))}
        say(f'death_wealth_matches_428c_measure_{sit}', all(abs(got[k] - MEASURE_428C[sit][k]) < 1e-5 for k in got), mine={k: round(v, 6) for k, v in got.items()}, measure=MEASURE_428C[sit])

    after = headline()
    say('headline_cell_unchanged', flows_equal(before.fl, after.fl) and np.array_equal(np.asarray(before.r['M1a']), np.asarray(after.r['M1a'])), M1a_1_30=float(np.mean(np.asarray(after.r['M1a'])[:YEARS])))

    r = independent_matches_430c(HH, mine, s)
    say('block_arithmetic_matches_430c', r[0], max_abs=r[1])
    return res


def independent_matches_430c(HH, w, S):
    """The independence arm of `block` against results/430c-ldw-majority/run.py's `blocks` on the same line bills."""
    spec = importlib.util.spec_from_file_location('ldw_majority', 'results/430c-ldw-majority/run.py')
    M = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(M)
    b = 1e6 * by_line(S, w)['cash']
    mine = block(HH.J['independent'], HH.aph, HH.sav, b, HH.inc_d, HH.tax_d)
    pos = HH.sav[:, None, None, None] - (b * HH.aph[:, None])[None, :, None, :]
    theirs = M.blocks(HH.pw, pos, HH.inc_d, HH.tax_d, None, HH.aph)
    d = max(float(np.nanmax(np.abs(mine[q] - np.squeeze(theirs[q], axis=-2)))) for q in ('share_hh', 'share_adults', 'gain_gbp', 'pay_more_gbp'))
    return d < 1e-6, d


# ───────────── output ─────────────

def tables(res):
    """A short markdown view of results.json."""
    pc = lambda q: '-' if q['median'] is None else f"{100 * q['median']:.1f}"
    gbp = lambda q: '-' if q['median'] is None else f"{q['median']:,.0f}"
    out = ['# 434c: the majority block on the household arm', '', f"{res['meta']['paths']} paths, seeds {res['meta']['seeds']}. Block: median % of households. Money: pounds a household a year.", '']
    head = '| set | shape | cap | tau_0 | k | target | scale | receipts | reached | block | adults | rho 0.5 | ONS table | in life | proportional | members save | others pay |'
    for sit in SITS:
        rows = [c for c in res['cells'] if c['sit'] == sit]
        if not rows:
            continue
        out += [f'## Situation {sit}', '', head, '|' + '---|' * 17]
        for c in rows:
            out.append(f"| {c['set']} | {c['shape']} | {c['cap']} | {c['tau_0']} | {c['k']} | {c['target']} | {c['scale']:.3g} | {c['receipts']:.2f} | {'yes' if c['reached'] else 'no (peak)'} | {pc(c['total']['share_hh'])} | "
                       f"{pc(c['total']['share_adults'])} | {pc(c['arms']['rho0.5']['total']['share_hh'])} | {pc(c['arms']['ons']['total']['share_hh'])} | {pc(c['in_life']['share_hh'])} | {pc(c['proportional_incidence']['share_hh'])} | "
                       f"{gbp(c['total']['gain_gbp'])} | {gbp(c['total']['pay_more_gbp'])} |")
        out.append('')
    return '\n'.join(out) + '\n'


def main(args):
    t0 = time.time()
    H = load()
    seeds = H.SEEDS[:1] if args.smoke or args.checks or args.time else H.SEEDS
    paths = 20 if args.smoke else PATHS
    out = Path(args.out)
    if args.time:
        s = capture('a', seeds[0], paths)
        f = shape_f('council_logistic', float(s.base.wealth.min()))
        for n in range(3):
            t = time.time()
            walk(s, rate_of(f, 1.0, 0.9))
            print(f'one walk, {paths} paths, {YEARS + 1} years: {time.time() - t:.2f}s', flush=True)
        return
    out.mkdir(parents=True, exist_ok=True)
    if args.checks:
        res = checks(paths, seeds[0])
        json.dump(res, open(out / 'checks.json', 'w'), indent=1)
        print(f'done in {time.time() - t0:.0f}s')
        sys.exit(0 if all(v['ok'] for v in res.values()) else 1)
    todo = jobs(args.smoke)
    setups(sorted({j['sit'] for j in todo}), seeds, paths)
    with mp.get_context('fork').Pool(max(1, args.workers)) as pool:
        done = pool.map(schedule_job, todo, chunksize=1)
        cells = [c for r in done for c in r[0]]
        bills = [b for r in done for b in r[1]]
        on_path = {}                                                                    # one path reading a schedule: targets that share a solved scale share it
        for i, c in enumerate(cells):
            if c['set'] == 'main' and c['reached']:
                on_path.setdefault(tuple(c[k] for k in ('sit', 'shape', 'cap', 'tau_0', 'k', 'scale')), []).append(i)
        keys = list(on_path)[:1] if args.smoke else list(on_path)
        for key, p in zip(keys, pool.map(path_job, [{k: cells[on_path[key][0]][k] for k in ('sit', 'shape', 'cap', 'tau_0', 'k', 'target', 'scale')} for key in keys], chunksize=1)):
            for i in on_path[key]:
                cells[i]['path'] = p
    S, HH = SETUPS[todo[0]['sit']]
    meta = dict(paths=paths, seeds=list(seeds), years=YEARS, end_gbp_per_adult=ALL_END, labels=HH.labels, wealth_gbp_per_adult=(1e6 * HH.wealth).tolist(), households_share=HH.pw.tolist(),
                adults_per_household=HH.aph.tolist(), saving_etb_gbp={s: SETUPS[s][1].sav.tolist() for s in SETUPS}, saving_proportional_gbp={s: SETUPS[s][1].sav_prop.tolist() for s in SETUPS},
                income_gbp=HH.inc_d.tolist(), tax_gbp=HH.tax_d.tolist(), arms=list(HH.J), x=list(XS), windows=[list(w) for w in WINDOWS], smoke=args.smoke)
    res = dict(meta=meta, cells=cells, grids=[r[2] for r in done])
    json.dump(res, open(out / 'results.json', 'w'), separators=(',', ':'))
    np.savez_compressed(out / 'bills.npz', bills=np.stack(bills), cells=np.array([f"{c['set']}|{c['sit']}|{c['shape']}|{c['cap']}|{c['tau_0']}|{c['k']}|{c['target']}" for c in cells]))
    (out / 'tables.md').write_text(tables(res))
    errors = [r[2] for r in done if 'error' in r[2]] + [c['path'] for c in cells if 'error' in c.get('path', {})]
    print(f'{len(cells)} cells, {len(errors)} errors, done in {time.time() - t0:.0f}s', flush=True)
    if errors:
        sys.exit(1)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='out')
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--smoke', action='store_true')
    ap.add_argument('--checks', action='store_true')
    ap.add_argument('--time', action='store_true')
    main(ap.parse_args())
