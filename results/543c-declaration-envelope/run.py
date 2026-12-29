"""543c S1: what a misdeclared Route D figure is worth against the three bodies' unanimous call (WDT.md 4.7). One holder at a time, computed on the kernel of model/model_v3/core; design.md has the choices.
Run from the repo root: python -I results/543c-declaration-envelope/run.py --out DIR [--smoke] (writes runs.npz; tables.py reads it). --workers is accepted and unused.
Superseded as the central case by ext.py (author, 2026-12-29); kept as the record of run 52392506935, and ext.py imports its rules and paths."""
import argparse
import importlib.util
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / "model"))                  # the runner uses python -I, which ignores PYTHONPATH
from model_v3.core import kernel as K                              # noqa: E402

spec = importlib.util.spec_from_file_location('hand510c', HERE.parent / '510c-rate-rules' / 'hand.py')
H = importlib.util.module_from_spec(spec)
sys.modules['hand510c'] = H
spec.loader.exec_module(H)

T, DISC = 30, 0.0474
KW = dict(refund_units=True, cap_shares='lower', share_sale=3, d_timing='reset', death_waiver='any')      # as ruled (512c)
RATIOS = np.unique(np.round(np.concatenate([np.arange(0.5, 1.6001, 0.025), [0.1, 0.25, 0.4, 1.75, 2.0, 3.0, 5.0, 7.5, 10.0]]), 4))
SIZES = (0.5, 10.0, 100.0)                                             # opening value, GBP m
PATHS = {'flat': ((0, 1), (30, 1)), 'rise x2': ((0, 1), (30, 2)), 'large rise x10': ((0, 1), (30, 10)), 'large fall x0.3': ((0, 1), (30, 0.3)),
         'rise x3, back': ((0, 1), (15, 3), (30, 1)), 'volatile': tuple(enumerate([1.0] + [1.4, 0.9, 1.6, 0.8, 1.7] * 6))[:31]}
LOOKS = (0, 5, 10, 15, 20, 25)                                         # the years a declaration (or the standing figure) can be judged
PRICES = (1.0, 0.9, 0.8)                                               # auction price over true value: central, thin market, deterred bidders
RULES, ENDS, STRATEGIES = {'area': H.AREA, 'end-point': H.END}, ('sale', 'death'), ('every 5 years', 'entry only')


def path(points):
    return np.interp(np.arange(T + 1), *zip(*points))


def run(ratios, sizes, paths, rule, end, strategy, caught=None, price=1.0):
    """Every ratio x size x path as one line each. caught: the year the bodies' call auctions the asset (None: never); truthful from then.
    Returns (net tax by year (T + 2, lines), end wealth (lines,))."""
    V = np.array([path(PATHS[p]) for p in paths])                      # (P, T + 1)
    r, s, p = (a.ravel() for a in np.meshgrid(ratios, sizes, np.arange(len(paths)), indexing='ij'))
    values = (s[:, None] * V[p]).T                                     # (T + 1, lines)
    book = K.Book(len(r), {'D': values[0]}, **KW)
    x = book.R['D']
    x['bp'], x['dd'], x['Wp'], x['ppu'] = (r * values[0] for _ in range(4))      # the grandfathered opening, untaxed (WDT.md 10.2)
    total = []
    record = lambda: total.append(book.paid - book.refunded)

    def declare(figure):
        x['bp'] = figure * np.ones(len(r))
        x['dd'] = x['bp'].copy()
        book.t_reset = np.full(len(r), float(book.t))
        K.assess(book, rule, 1.0)
        K.rebase(book)

    def auction():
        found = price * x['V']
        down = x['dd'] > found                                         # a lower price moves the basis down and refunds nothing
        x['Wp'] = x['Wp'] - x['f'] * np.where(down, x['dd'] - found, 0.0)
        x['bp'] = np.where(down, found, x['bp'])
        x['dd'] = x['bp'].copy()
        declare(found)

    if caught == 0:
        auction()
    record()
    for t in range(1, T + 1):
        K.step_year(book, rule, 1.0, values[t] / values[t - 1] - 1.0, 0.0, t=t)
        truthful = caught is not None and t > caught
        if t == T and end == 'sale':
            declare(x['V'])
        elif t < T and t % 5 == 0 and strategy == 'every 5 years':
            declare((1.0 if truthful else r) * x['V'])
        if t == caught:
            auction()
        record()
    if end == 'death':
        K.step_death(book, rule, 1.0)
        record()
        K.step_year(book, rule, 1.0, np.zeros(len(r)), 0.0, t=T + 1)   # the heir sells a year later at the true price
        declare(x['V'])
    record()
    total += [total[-1]] * (T + 3 - len(total))
    flows = np.diff(np.array(total), axis=0, prepend=0.0)
    return flows, book.family_true() + book.pen + K.unit_value(book)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--smoke', action='store_true')
    ap.add_argument('--workers', default='1')
    a = ap.parse_args()
    ratios, sizes, paths = (np.array([0.8, 1.0, 1.2]), SIZES[1:2], ['rise x2']) if a.smoke else (RATIOS, SIZES, list(PATHS))
    shape = (len(RULES), len(ENDS), len(STRATEGIES), len(PRICES), len(LOOKS) + 1, len(ratios), len(sizes), len(paths))
    pv, nominal, wealth = (np.zeros(shape) for _ in range(3))
    disc = (1 + DISC) ** -np.minimum(np.arange(T + 3), T + 1.0)
    for i, rule in enumerate(RULES.values()):
        for j, end in enumerate(ENDS):
            for k, strategy in enumerate(STRATEGIES):
                never = run(ratios, sizes, paths, rule, end, strategy)
                for m, price in enumerate(PRICES):
                    for n, caught in enumerate((*LOOKS, None)):
                        f, w = never if caught is None else run(ratios, sizes, paths, rule, end, strategy, caught, price)
                        cell = (i, j, k, m, n)
                        pv[cell] = (disc @ f).reshape(shape[-3:])
                        nominal[cell] = f.sum(axis=0).reshape(shape[-3:])
                        wealth[cell] = w.reshape(shape[-3:])
                print(list(RULES)[i], end, strategy, flush=True)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    assert all(np.isfinite(z).all() for z in (pv, nominal, wealth))
    np.savez_compressed(out / 'runs.npz', pv=pv, nominal=nominal, wealth=wealth, ratios=ratios, sizes=np.array(sizes), paths=np.array(paths))


if __name__ == '__main__':
    main()
