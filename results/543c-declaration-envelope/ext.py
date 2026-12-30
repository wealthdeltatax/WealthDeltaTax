"""543c S1 extension (brief "For S2", author and guru 2026-12-29): two holders under today's check, on the kernel of model/model_v3/core. Call events are drawn, so one asset can be called more than once.
Run from the repo root: python -I results/543c-declaration-envelope/ext.py --out DIR [--workers N] [--smoke] (writes cells.npz; ext_tables.py reads it). design-ext.md has the choices."""
import argparse
import math
import sys
from multiprocessing import get_context
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / 'model'))
import run as S1                                                       # noqa: E402  S1's schedule, rules, paths and SEED-free kernel settings
from model_v3.core import kernel as K, returns as rt                   # noqa: E402

T, DISC, KW = S1.T, S1.DISC, S1.KW
RATIOS = np.array([0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.925, 0.95, 0.975, 1.0, 1.025, 1.05, 1.075, 1.1, 1.15, 1.2, 1.25, 1.35, 1.5, 1.75, 2.0, 2.5, 3.0, 5.0, 10.0])
# (low, central, high). S1c: 545r's values, judgement from proxies, not measurements (results/545r-valuer-error/report.md). SIGMA_S1B: kept as comparison cases.
SIGMA = {'property': (0.07, 0.10, 0.17), 'private company': (0.22, 0.30, 0.50), 'chattels and art': (0.20, 0.40, 0.50), 'other': (0.20, 0.35, 0.50)}
SIGMA_S1B = {'property': (0.07, 0.10, 0.15), 'private company': (0.25, 0.45, 0.60), 'chattels and art': (0.20, 0.30, 0.40), 'other': (0.20, 0.35, 0.50)}
STRATEGIES = ('declares once', 'every 5 years')
PATHSETS = ('hand', 'simulated')
SIM = (4.74, 8.22, 0.30)                                               # I-D1a, I-D1b, I-D1b2: real return mean, sd (percent), lag-1
CENTRAL = dict(sigma=1, m_entry=1.0, m=2.0, rho=0.3, hazard=0.02, price=1.0, fee=0.02, size=10.0, end='sale', rule='area', life=False, on_declaration=False, persist=False, s1b=False)
CASES = {'central': {}, 'sigma low': dict(sigma=0), 'sigma high': dict(sigma=2), 'S1b sigma, low': dict(sigma=0, s1b=True), 'S1b sigma, central': dict(s1b=True), 'S1b sigma, high': dict(sigma=2, s1b=True), 'entry margin 2 sigma': dict(m_entry=2.0), 'later margin 1 sigma': dict(m=1.0), 'later margin 3 sigma': dict(m=3.0),
         'correlation 0': dict(rho=0.0), 'correlation 0.6': dict(rho=0.6), 'correlation 0.8 (stress)': dict(rho=0.8), 'look rate 1% a year of age': dict(hazard=0.01), 'look rate 5% a year of age': dict(hazard=0.05),
         'one error draw for life': dict(life=True), 'each new declaration also looked at': dict(on_declaration=True), 'price 0.8 of true': dict(price=0.8), 'fee GBP 100k': dict(fee=0.1),
         'keeps misstating after an auction': dict(persist=True),
         'GBP 0.5m': dict(size=0.5), 'GBP 100m': dict(size=100.0), 'ended by death': dict(end='death'), 'end-point rule': dict(rule='end-point')}
Z, W = np.polynomial.hermite_e.hermegauss(120)
W = W / W.sum()
phi = np.vectorize(lambda v: 0.5 * (1 + math.erf(v / math.sqrt(2))))
GRID = np.linspace(-40, 40, 8001)
_tables, _flags = {}, {}


def chance(u, m, rho):
    """Chance that one look calls the auction; u = ln(true / declared) / sigma, m the margin in sigma, the same for all three bodies."""
    if (m, rho) not in _tables:
        out = 0.0
        for s in (GRID[:, None], -GRID[:, None]):
            out = out + phi((s - math.sqrt(rho) * Z - m) / math.sqrt(1 - rho)) ** 3 @ W
        _tables[m, rho] = out
    return np.interp(u, GRID, _tables[m, rho])


def flag_chance(u, m):
    """Chance that the first body's blind estimate differs from the declaration by more than the margin, either way (WDT.md 4.7). Errors shared between bodies do not move it."""
    return np.interp(u, GRID, _flags.setdefault(m, phi(GRID - m) + phi(-GRID - m)))


def paths_of(pathset, n):
    """(T + 1, paths) true values from 1. Simulated: the study's level 1 AR(1) on the central return rows, stream level1_paths."""
    if pathset == 'hand':
        return np.array([S1.path(p) for p in S1.PATHS.values()]).T
    g = rt.ar1_paths(rt.streams()['level1_paths'], *SIM, T, n)
    return np.vstack([np.ones(n), np.cumprod(1 + g, axis=0)])


def simulate(ratios, V, reps, strategy, sigma, p, detail=None):
    """Every ratio x path x draw as one line; the draws are common to all ratios. Returns cost (PV of net tax and fees, GBP m), called at entry,
    called later, each (ratios, paths, reps), and a dict of the first body's flags and the looks, same shape.
    detail: a dict to fill (S1d) with arrays (years 0 to T + 2, lines): paid and refunded (that year's flow), the fees of the calls by who bears them under WDT.md 4.7
    (fee_state: the price is within the triggering margin of the declared value; fee_owner: the rest), and the valuations made."""
    nr, np_ = len(ratios), V.shape[1]
    shape = (nr, np_, reps)
    tile = lambda a: np.broadcast_to(a, shape).reshape(-1).copy()
    r = tile(np.asarray(ratios)[:, None, None])
    values = np.stack([tile(p['size'] * V[t][None, :, None]) for t in range(T + 1)])
    rng = np.random.default_rng(np.random.SeedSequence([rt.SEED, 543, len(V.T)]))
    look_u, call_u = (rng.random((T, np_, reps)) for _ in range(2))
    err = rng.standard_normal((np_, reps)) * math.sqrt(p['rho']) + rng.standard_normal((3, np_, reps)) * math.sqrt(1 - p['rho'])
    low, high, first = (tile(e[None]) for e in (err.min(axis=0), err.max(axis=0), err[0]))
    rule = S1.RULES[p['rule']]
    book = K.Book(len(r), {'D': values[0]}, **KW)
    x = book.R['D']
    x['bp'], x['dd'], x['Wp'], x['ppu'] = (r * values[0] for _ in range(4))
    called, at_entry, later = (np.zeros(len(r), bool) for _ in range(3))
    declared_at = np.zeros(len(r))
    fees = np.zeros(len(r))
    entry_flag, looks, flags, calls = (np.zeros(len(r)) for _ in range(4))
    total, disc = [], (1 + DISC) ** -np.minimum(np.arange(T + 3), T + 1.0)
    fee_state, fee_owner, vals = (np.zeros((T + 3, len(r))) for _ in range(3))
    sides = []                                                         # cumulative (paid, refunded), one per record

    def record():
        total.append(book.paid - book.refunded)
        if detail is not None:
            sides.append((book.paid.copy(), book.refunded.copy()))

    def assess():
        x['dd'] = x['bp'].copy()
        K.assess(book, rule, 1.0)
        K.rebase(book)

    def look(t, m, looked):
        u = np.log(x['V'] / x['dd']) / sigma
        if p['life']:
            hit = looked & ((u + low > m) | (-u - high > m))           # under-declared: every body's figure above; over: every one below
        else:
            hit = looked & (tile(call_u[t][None]) < chance(u, m, p['rho']))
        flagged = ((u + first > m) | (-u - first > m)).astype(float) if p['life'] else flag_chance(u, m)
        if t == 0:
            entry_flag[:] = flagged * looked
        else:
            looks[:] += looked
            flags[:] += flagged * looked
            calls[:] += hit
        vals[t] += looked * (1.0 + 2.0 * flagged)
        if not hit.any():
            return hit
        found = p['price'] * x['V']
        within = np.abs(np.log(found / x['dd'])) <= m * sigma             # the declared value, before this auction moves it
        fee_state[t] += np.where(hit & within, p['fee'], 0.0)
        fee_owner[t] += np.where(hit & ~within, p['fee'], 0.0)
        x['Wp'] = x['Wp'] - x['f'] * np.where(hit & (x['dd'] > found), x['dd'] - found, 0.0)      # down: the basis moves, nothing is refunded
        x['bp'] = np.where(hit, found, x['bp'])
        assess()
        fees[hit] += p['fee'] * disc[t]
        called[hit], declared_at[hit] = True, t
        return hit

    at_entry = look(0, p['m_entry'], np.ones(len(r), bool))            # every opening figure is looked at
    record()
    for t in range(1, T + 1):
        K.step_year(book, rule, 1.0, values[t] / values[t - 1] - 1.0, 0.0, t=t)
        redeclare = t < T and t % 5 == 0 and strategy == 'every 5 years'
        if redeclare or (t == T and p['end'] == 'sale'):
            x['bp'] = np.where((called & (not p['persist'])) | (t == T), 1.0, r) * x['V']
            book.t_reset = np.full(len(r), float(t))
            declared_at[:] = t
            assess()
        if t < T:
            age = t - declared_at
            odds = np.minimum(1.0, p['hazard'] * age)
            if redeclare and p['on_declaration']:
                odds = np.where(age == 0, 1.0, odds)
            later |= look(t, p['m'], tile(look_u[t][None]) < odds)
        record()
    if p['end'] == 'death':
        K.step_death(book, rule, 1.0)
        record()
        K.step_year(book, rule, 1.0, np.zeros(len(r)), 0.0, t=T + 1)
        x['bp'] = x['V'] * np.ones(len(r))
        assess()
    record()
    total += [total[-1]] * (T + 3 - len(total))
    flows = np.diff(np.array(total), axis=0, prepend=0.0)
    cost = disc @ flows + fees
    assert np.isfinite(cost).all()
    if detail is not None:
        sides += [sides[-1]] * (T + 3 - len(sides))
        paid, refunded = (np.diff(np.array(s), axis=0, prepend=0.0) for s in zip(*sides))
        detail.update(paid=paid, refunded=refunded, fee_state=fee_state, fee_owner=fee_owner, valuations=vals)
    more = dict(entry_flag=entry_flag, looks=looks, flags=flags, calls=calls)
    return cost.reshape(shape), at_entry.reshape(shape), later.reshape(shape), {n: v.reshape(shape) for n, v in more.items()}


def cell(job):
    case, kind, strategy, pathset, ratios, npaths, reps = job
    p = {**CENTRAL, **CASES[case]}
    cost, entry, later, more = simulate(ratios, paths_of(pathset, npaths), reps, strategy, (SIGMA_S1B if p['s1b'] else SIGMA)[kind][p['sigma']], p)
    one = int(np.argmin(abs(ratios - 1)))
    gain = -(cost - cost[one]) / p['size']                             # share of the opening value, paired line by line with ratio 1
    per_path = gain.mean(axis=2)                                       # (ratios, paths)
    if pathset == 'hand':                                              # the hand paths are fixed: only the draws are noise
        se = np.sqrt(gain.var(axis=2).sum(axis=1) / reps) / per_path.shape[1]
    else:
        se = per_path.std(axis=1) / math.sqrt(per_path.shape[1])
    out = dict(gain=per_path.mean(axis=1), se=se, cost=cost.mean(axis=(1, 2)) / p['size'], beats=(per_path > 1e-9).mean(axis=1),
               bad=np.quantile(gain.reshape(len(ratios), -1), 0.05, axis=1), entry=entry.mean(axis=(1, 2)), later=later.mean(axis=(1, 2)),
               ever=(entry | later).mean(axis=(1, 2)), per_path=per_path if pathset == 'hand' else np.zeros(0),
               **{n: v.mean(axis=(1, 2)) for n, v in more.items()})
    return '|'.join((case, kind, strategy, pathset)), out


def self_check():
    """A line's result does not depend on the other lines being called; with no look and no entry check it equals S1's never-called run."""
    V = paths_of('hand', 0)
    p = {**CENTRAL, 'hazard': 0.0, 'm_entry': 1e9, 'fee': 0.0}
    for strategy, old in zip(STRATEGIES, ('entry only', 'every 5 years')):
        cost = simulate(np.array([0.8, 1.2]), V, 1, strategy, 0.1, p)[0][:, :, 0]
        flows = S1.run(np.array([0.8, 1.2]), (10.0,), list(S1.PATHS), S1.RULES['area'], 'sale', old)[0]
        ref = ((1 + DISC) ** -np.minimum(np.arange(T + 3), T + 1.0) @ flows).reshape(2, -1)
        assert np.allclose(cost, ref, atol=1e-9), (strategy, np.abs(cost - ref).max())
    p = {**CENTRAL, 'hazard': 0.05}
    both = simulate(np.array([1.0, 5.0]), V, 3, 'declares once', 0.1, p)
    alone = simulate(np.array([1.0]), V, 3, 'declares once', 0.1, p)
    assert np.allclose(both[0][0], alone[0][0], atol=1e-9) and (both[2][0] == alone[2][0]).all() and both[1][1].mean() > 0.9
    print('self check passed', flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--smoke', action='store_true')
    a = ap.parse_args()
    self_check()
    ratios, npaths, hand_reps, sim_reps = RATIOS, 1000, 500, 4
    cases, kinds = list(CASES), list(SIGMA)
    if a.smoke:
        ratios, npaths, hand_reps, sim_reps, cases, kinds = np.array([0.9, 1.0, 1.25]), 20, 10, 1, ['central', 'S1b sigma, central'], ['property']
    jobs = [(c, k, s, ps, ratios, npaths, hand_reps if ps == 'hand' else sim_reps) for c in cases for k in kinds for s in STRATEGIES for ps in PATHSETS]
    out = {}
    with get_context('spawn').Pool(a.workers) as pool:
        for i, (key, res) in enumerate(pool.imap(cell, jobs), 1):
            out.update({f'{key}|{n}': v for n, v in res.items()})
            print(f'{i}/{len(jobs)} {key}', flush=True)
    Path(a.out).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(Path(a.out) / 'cells.npz', ratios=ratios, hand_paths=np.array(list(S1.PATHS)), **out)


if __name__ == '__main__':
    main()
