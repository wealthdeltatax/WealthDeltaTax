"""555c S1: what a holder gains by timing a declaration, area against end-point. One Route D holder at a time on the kernel of model/model_v3/core, with 543c's check (WDT.md 4.7). design.md has the strategies and choices.
A strategy is a plan: (T + 1, paths) declared over true value on each assessment day, NaN where nothing is declared.
Run from the repo root: python -I results/555c-timing/run.py --check (self check) or --out DIR [--workers N] [--smoke] (the grid: writes gains.csv; tables.py reads it)."""
import argparse
import csv
import importlib.util
import math
import sys
from multiprocessing import get_context
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / 'model'))
sys.path.insert(0, str(HERE.parent / '543c-declaration-envelope'))       # ext.py imports run.py of its own folder as S1; this file is also run.py, so it is only ever loaded by path or as __main__


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


_load('run', HERE.parent / '543c-declaration-envelope' / 'run.py')       # the name ext.py imports
E = _load('ext543c', HERE.parent / '543c-declaration-envelope' / 'ext.py')
from model_v3.core import kernel as K, returns as rt                     # noqa: E402

H = E.S1.H                                                               # 510c: the study schedule
W_MIN, RULES = H.ARGS[3], E.S1.RULES
T, DISCOUNTS = 60, (0.0474, 0.0175, 0.0)                                 # whole horizon (sale at T); the first FIRST years are reported beside it
FIRST = 30
RULED = dict(refund_units=True, cap_shares='lower', share_sale=3, d_timing='reset', death_waiver='any', unit_start='low', floor=True)      # as 508c's new design
SIZES = (0.5, 2.0, 10.0, 100.0, 1000.0)                                  # opening value, GBP m
FIXED = (0.0, 0.03, 0.0474, 0.10)                                        # fixed yearly gains
HAND = {'rise x2, fall back': (1, 1.25, 1.5, 1.75, 2, 1.75, 1.5, 1.25, 1), 'jump, held, fall': (1, 3, 3, 3, 1), 'fall, recover': (1, 0.6, 0.6, 1, 1.5), 'rise, then flat': (1, 1.5, 2, 2, 2)}
RATIOS = (0.5, 0.8, 1.25, 2.0)
CHECKS = dict(sigma=0.30, m_entry=1.0, m=2.0, rho=0.3, hazard=0.02, price=1.0, fee=0.02)      # 543c central; sigma per asset type is 543c's SIGMA
NO_CHECKS = dict(CHECKS, m_entry=1e9, hazard=0.0, fee=0.0)


def paths(pathset, T=T, n=1000):
    """(T + 1, paths) true values from 1. A hand path holds its last value to T."""
    if pathset == 'hand':
        return np.array([list(p[:T + 1]) + [p[-1]] * (T + 1 - len(p[:T + 1])) for p in HAND.values()], float).T
    if pathset == 'fixed':
        return (1 + np.array(FIXED)) ** np.arange(T + 1)[:, None]
    g = rt.ar1_paths(rt.streams()['level1_paths'], *E.SIM, T, n)
    return np.vstack([np.ones(n), np.cumprod(1 + g, axis=0)])


# ── strategies ───────────────────────────────────────────────
def plan(V, entry=1.0, later=1.0, every=1, years=None):
    """Declare `entry` at year 0, `later` every `every` years (or on `years`), and the true value at the sale (year T)."""
    T = len(V) - 1
    out = np.full(V.shape, np.nan)
    out[list(years) if years is not None else list(range(every, T, every))] = later
    out[0], out[T] = entry, 1.0
    return out


def when(V, rule):
    """Honest declarations on the days a rule that looks only at the past picks. 'falls': the value is under the last declared one; 'rises': over it;
    'turn': the first year the value is 10% under its highest since the last such turn."""
    out = plan(V, years=())
    last, top, armed = V[0].copy(), V[0].copy(), np.ones(V.shape[1], bool)
    for t in range(1, len(V) - 1):
        if rule == 'turn':
            armed |= V[t] > top
            top = np.maximum(top, V[t])
            m = armed & (V[t] <= 0.9 * top)
            armed &= ~m
            top = np.where(m, V[t], top)
        else:
            m = V[t] < last if rule == 'falls' else V[t] > last
        out[t] = np.where(m, 1.0, np.nan)
        last = np.where(m, V[t], last)
    return out


def peak(V, horizon=FIRST):
    """The year, 1 to horizon - 1 (or T - 1), of each path's highest value: known only with foresight."""
    top = min(horizon, len(V) - 1)
    return 1 + np.argmax(V[1:top], axis=0)


def at_peak(V, base, ratio, only=False):
    """`base` with a declaration of `ratio` on the peak year added; only: nothing else between entry and sale."""
    out = plan(V, years=()) if only else base.copy()
    out[peak(V), np.arange(V.shape[1])] = ratio
    return out


def strategies(V):
    """name -> (benchmark, plan, what the holder must know). Every strategy is compared with its benchmark on the same paths and draws."""
    out = {'honest yearly': ('honest yearly', plan(V), 'nothing'), 'honest every 5 years': ('honest every 5 years', plan(V, every=5), 'nothing')}
    bench = {'yearly': ('honest yearly', 1), 'every 5 years': ('honest every 5 years', 5)}
    for label, (b, every) in bench.items():
        out[f'hold, declare at sale only; against {label}'] = (b, plan(V, years=()), 'nothing')
        for n in (10, 20, 30):
            out[f'declare once in year {n}; against {label}'] = (b, plan(V, years=(n,)), 'nothing (date fixed in advance)')
        for rule in ('falls', 'rises', 'turn'):
            out[f'declare on {rule}; against {label}'] = (b, when(V, rule), 'the past only')
        out[f'declare at the peak only; against {label}'] = (b, at_peak(V, None, 1.0, only=True), 'the peak (foresight)')
        for a in (1.25, 1.5, 2.0):
            out[f'{a} x at the peak, {label}'] = (b, at_peak(V, out[b][1], a), 'the peak (foresight)')
        for a in RATIOS:
            out[f'entry {a}, then honest, {label}'] = (b, plan(V, entry=a, every=every), 'nothing')
            out[f'entry honest, then {a}, {label}'] = (b, plan(V, later=a, every=every), 'nothing')
            out[f'entry {a}, then {a}, {label}'] = (b, plan(V, entry=a, later=a, every=every), 'nothing')
    return out


# ── simulation ───────────────────────────────────────────────
def simulate(plans, V, reps, rule, size, p, kw=RULED):
    """plans (strategies, T + 1, paths). Every strategy x path x draw is one line; the draws are common to all strategies.
    Returns a dict: paid, refunded, fee_owner, fee_state (T + 1 years x strategies x paths x reps, GBP m), wealth and lost (lines, at the end), calls.
    After a call the holder declares the true value on the same days (543c)."""
    plans = np.asarray(plans, float)
    T, shape = len(V) - 1, (len(plans), V.shape[1], reps)
    tile = lambda a: np.broadcast_to(a, shape).reshape(-1).copy()
    ratio = np.stack([tile(plans[:, t, :, None]) for t in range(T + 1)])
    values = np.stack([tile(size * V[t][None, :, None]) for t in range(T + 1)])
    rng = np.random.default_rng(np.random.SeedSequence([rt.SEED, 543, V.shape[1]]))       # 543c's stream, so its cells reproduce
    look_u, call_u = (rng.random((T, V.shape[1], reps)) for _ in range(2))
    err = rng.standard_normal((V.shape[1], reps)) * math.sqrt(p['rho']) + rng.standard_normal((3, V.shape[1], reps)) * math.sqrt(1 - p['rho'])
    n = ratio.shape[1]
    book = K.Book(n, {'D': values[0]}, **kw)
    book.floor_w = W_MIN
    book.floor_now = W_MIN if book.floor else None
    x = book.R['D']
    x['bp'], x['dd'], x['Wp'], x['ppu'] = (ratio[0] * values[0] for _ in range(4))       # the grandfathered opening, untaxed (WDT.md 10.2)
    called = np.zeros(n, bool)
    declared_at = np.zeros(n)
    calls = np.zeros(n)
    fee_owner, fee_state = np.zeros((T + 1, n)), np.zeros((T + 1, n))
    cum = []
    wealth_first = None

    def assess():
        x['dd'] = x['bp'].copy()
        K.assess(book, rule, 1.0)
        K.rebase(book)

    def look(t, m, looked):
        sigma = p['sigma']
        hit = looked & (tile(call_u[t][None]) < E.chance(np.log(x['V'] / x['dd']) / sigma, m, p['rho']))
        if not hit.any():
            return
        found = p['price'] * x['V']
        within = np.abs(np.log(found / x['dd'])) <= m * sigma
        fee_state[t] += np.where(hit & within, p['fee'], 0.0)
        fee_owner[t] += np.where(hit & ~within, p['fee'], 0.0)
        x['Wp'] = x['Wp'] - x['f'] * np.where(hit & (x['dd'] > found), x['dd'] - found, 0.0)   # down: the basis moves, nothing is refunded
        x['bp'] = np.where(hit, found, x['bp'])
        assess()
        called[hit], declared_at[hit] = True, t
        calls[hit] += 1

    if p['m_entry'] < 1e8:
        look(0, p['m_entry'], np.ones(n, bool))
    cum.append((book.paid.copy(), book.refunded.copy()))
    for t in range(1, T + 1):
        K.step_year(book, rule, 1.0, values[t] / values[t - 1] - 1.0, 0.0, t=t, thr=1.0)
        m = ~np.isnan(ratio[t])
        if m.any():
            x['bp'] = np.where(m, np.where(called | (t == T), 1.0, ratio[t]) * x['V'], x['bp'])
            book.t_reset = np.where(m, float(t), book.t_reset)
            declared_at[m] = t
            assess()                                                       # an unchanged basis moves nothing
        if t < T and p['hazard'] > 0:
            look(t, p['m'], tile(look_u[t][None]) < np.minimum(1.0, p['hazard'] * (t - declared_at)))
        cum.append((book.paid.copy(), book.refunded.copy()))
        if t == min(FIRST, T):
            wealth_first = book.family_true() + K.unit_value(book)          # year 30: before the sale, so tax still to come is not taken off
    paid, refunded = (np.diff(np.array(s), axis=0, prepend=0.0) for s in zip(*cum))
    wide = lambda a: a.reshape(a.shape[:-1] + shape)
    wealth = book.family_true() + K.unit_value(book)
    return dict(paid=wide(paid), refunded=wide(refunded), fee_owner=wide(fee_owner), fee_state=wide(fee_state),
                wealth=wide(wealth), wealth_first=wide(wealth_first), lost=wide(book.lost_refund), calls=wide(calls))


def cost(res, rate, first=None, side='holder'):
    """PV (by year) of tax less refunds plus the owner's fees (holder) or less the state's fees (state), over years 0 to `first` (all)."""
    flows = res['paid'] - res['refunded'] + (res['fee_owner'] if side == 'holder' else -res['fee_state'])
    last = len(flows) if first is None else first + 1
    return np.tensordot((1 + rate) ** -np.arange(last), flows[:last], 1)


def self_check():
    """On 543c's settings (30 years, its kernel switches, no floor) the two 543c holders reproduce ext.simulate line for line, with and without the check."""
    V = paths('hand', 30)
    old_kw = dict(E.KW)
    for checks in (dict(CHECKS), dict(CHECKS, hazard=0.0, m_entry=1e9)):
        for name, every in (('declares once', None), ('every 5 years', 5)):
            ratios = np.array([0.8, 1.2])
            old = E.simulate(ratios, V, 3, name, checks['sigma'], {**E.CENTRAL, 'hazard': checks['hazard'], 'm_entry': checks['m_entry']})[0]
            plans = [plan(V, entry=r, later=r, every=every) if every else plan(V, entry=r, years=()) for r in ratios]
            res = simulate(plans, V, 3, RULES['area'], 10.0, dict(checks), old_kw)
            flows = res['paid'] - res['refunded']
            d = np.minimum(np.arange(len(flows)), 31)
            new = np.tensordot((1 + E.DISC) ** -d, flows, 1) + np.tensordot((1 + E.DISC) ** -d, res['fee_owner'] + res['fee_state'], 1)
            assert np.allclose(new, old, atol=1e-9), (name, checks['hazard'], np.abs(new - old).max())
    print('self check passed: equals 543c ext.simulate')



# ── the grid (S2) ────────────────────────────────────────────
MARKET_PATHS, MARKET_REPS, FIXED_REPS = 1000, 2, 500
# check -> the settings; sigma 0.10 property, 0.30 private company, 0.40 chattels and art (543c's central values; "other" is 0.35)
CHECK_SETS = {'none': NO_CHECKS, 'sigma 0.10': dict(CHECKS, sigma=0.10), 'sigma 0.30': CHECKS, 'sigma 0.40': dict(CHECKS, sigma=0.40)}
RATE_KEYS = ('r474', 'r175', 'r0')
NAMES = dict(hand=list(HAND), fixed=[f'{g:.2%} a year' for g in FIXED], market=['market'])


def measure(res, strategies_, size):
    """name -> (paths x draws) arrays, per strategy, against its benchmark line by line. Positive is better for the holder, except state_* (better for the state)."""
    names = list(strategies_)
    base = np.array([names.index(strategies_[n][0]) for n in names])
    out = {}
    for window, first in (('30', FIRST), ('all', None)):
        for key, rate in zip(RATE_KEYS, DISCOUNTS):
            hold, state = cost(res, rate, first), cost(res, rate, first, 'state')
            out[f'gain_{window}_{key}'] = -(hold - hold[base]) / size
            out[f'state_{window}_{key}'] = (state - state[base]) / size
        last = None if first is None else first + 1
        for side in ('paid', 'refunded'):
            for key, rate in (('r474', DISCOUNTS[0]), ('r0', 0.0)):
                flows = res[side][:last]
                v = np.tensordot((1 + rate) ** -np.arange(len(flows)), flows, 1)
                out[f'{side}_{window}_{key}'] = (v - v[base]) / size                # more tax paid, more refunded than the benchmark
        fees = res['fee_owner'][:last].sum(axis=0)
        w = (res['wealth_first'] if window == '30' else res['wealth']) - fees        # owner-paid fees taken off, without interest
        out[f'wealth_{window}'] = w / np.where(w[base] > 1e-9, w[base], np.nan) - 1.0
    out['calls'] = res['calls']
    return out


def cell(job):
    """One path set x size x rule x check: every strategy. Rows: one a hand or fixed path (mean over draws), one for the market paths (mean over paths and draws)."""
    pathset, size, rule, check, npaths, reps = job
    V = paths(pathset, n=npaths)
    S = strategies(V)
    p = CHECK_SETS[check]
    res = simulate([s[1] for s in S.values()], V, 1 if check == 'none' else reps, RULES[rule], size, p)
    m = measure(res, S, size)
    rows = []
    for j, label in enumerate(NAMES[pathset]):
        pick = slice(None) if pathset == 'market' else slice(j, j + 1)
        for i, (name, (bench, _, know)) in enumerate(S.items()):
            row = dict(pathset=pathset, path=label, size=size, rule=rule, check=check, strategy=name, benchmark=bench, knows=know)
            for key, v in m.items():
                row[key] = f'{np.nanmean(v[i, pick]):.5g}'
            g = m['gain_all_r474'][i, pick].mean(axis=1)                               # per path
            row['se'] = f'{(g.std() / math.sqrt(len(g)) if pathset == "market" else m["gain_all_r474"][i, pick].std() / math.sqrt(m["calls"].shape[2])):.3g}'
            row['share_gain'] = f'{(m["gain_all_r474"][i, pick] > 1e-9).mean():.3f}'
            row['bad'] = f'{np.quantile(m["gain_all_r474"][i, pick], 0.05):.5g}'
            row['wealth_all_median'] = f'{np.nanmedian(m["wealth_all"][i, pick]):.5g}'
            rows.append(row)
    return job, rows


def grid(out, workers, smoke):
    sizes, checks, npaths, mreps, freps = SIZES, list(CHECK_SETS), MARKET_PATHS, MARKET_REPS, FIXED_REPS
    if smoke:
        sizes, checks, npaths, mreps, freps = (10.0,), ['none', 'sigma 0.30'], 20, 1, 5
    jobs = [(ps, s, r, c, npaths, mreps if ps == 'market' else freps) for ps in NAMES for s in sizes for r in RULES for c in checks]
    rows = []
    with get_context('spawn').Pool(workers) as pool:
        for i, (job, got) in enumerate(pool.imap(cell, jobs), 1):
            rows += got
            print(f'{i}/{len(jobs)} {job[:4]}', flush=True)
    Path(out).mkdir(parents=True, exist_ok=True)
    with open(Path(out) / 'gains.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--out')
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--smoke', action='store_true')
    a = ap.parse_args()
    if not (a.check or a.out):
        ap.error('give --check, or --out DIR for the grid')                      # an empty call must not start the full grid
    self_check()
    if a.out:
        grid(a.out, a.workers, a.smoke)
    else:
        V = paths('hand')
        S = strategies(V)
        res = simulate([s[1] for s in S.values()], V, 2, RULES['end-point'], 10.0, CHECKS)
        assert np.isfinite(cost(res, DISCOUNTS[0])).all()
        print(f'{len(S)} strategies on {V.shape[1]} hand paths ran')
