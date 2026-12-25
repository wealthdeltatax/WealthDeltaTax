"""499c: hand cases run through the kernel (model/model_v3/core). One holder, GBP m, threshold index 1, the study's schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5, logistic_ln).
The holder is on Route C (tax in shares) and declares a chosen multiple of the true value in the chosen year. Run from the repo root: PYTHONPATH=model python results/499c-share-refunds/hand.py (writes hand.md)."""
from pathlib import Path

import numpy as np

from model_v3.core import base, kernel as K, pack as pk, schedule as sc

ROOT = Path(__file__).parents[2]
ARGS = (1.0, 0.04, 0.9, base.w_min(pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR'), 0.5), 'logistic_ln')
END = sc.rate_function(*ARGS)
AREA = sc.with_area(END, sc.area_function(*ARGS), 0.9)
RULES = {'today, end-point': (END, {}), 'today, area': (AREA, {}),
         'units, start entry': (AREA, dict(refund_units=True, unit_start='entry')), 'units, start low': (AREA, dict(refund_units=True, unit_start='low'))}


def one(x):
    return float(np.asarray(x).reshape(-1)[0])


def run(values, multiples, rule, lam=0.0):
    """True values year by year from values[0]; multiples[t] is declared over true in year t + 1. Returns (end wealth, units, book): end wealth is shares still held at the true price plus units."""
    rate, kw = RULES[rule]
    book = K.Book(1, {'C': values[0]}, has_cv=lam > 0, **kw)
    for t, (a, b, m) in enumerate(zip(values, values[1:], multiples), 1):
        K.step_year(book, rate, 1.0, b / a - 1.0, 0.0, alpha_C=m, lam_C=lam, t=t)
    return one(book.family_true()) + one(K.unit_value(book)), one(K.unit_value(book)), book


def uncapped(entry, true, declared):
    """The guru's comparison, not a kernel rule: tax in shares at the declared price, then an uncapped cash refund when the truth is declared."""
    area = lambda w: one(AREA.area(np.array([w])))
    tax = area(declared) - area(entry)
    f = 1.0 - tax / declared
    return true * f + area(declared * f) - area(true * f)


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows] + ['']


def g(x):
    return f'{0.0 if abs(x) < 5e-10 else x:.4g}'


def main():
    out = ['# 499c hand cases', '', f'`hand.py`, one Route C holder, GBP m; W_min {ARGS[3]:.4f}. End wealth is shares still held at the true price plus units held (plus any cash refunded, in the uncapped row).', '']
    for lam in (0.0, 0.05):
        rows = []
        for d in (8.0, 15.0, 50.0, 150.0):
            ends = [run((5.0, 8.0, 8.0), (d / 8.0, 1.0), r, lam)[0] for r in RULES]
            rows.append([g(d), g(uncapped(5.0, 8.0, d)) if lam == 0 else '-', *map(g, ends)])
        out += [f'## True 5 then 8, declared high for one year; verification {lam:.0%}', ''] + table(['declared', 'uncapped cash', *RULES], rows)
    rows = []
    for name, values in (('10, 100, 10', (10.0, 100.0, 10.0)), ('10, 5, 10', (10.0, 5.0, 10.0)), ('10, 100, 10, 100, 10', (10.0, 100.0, 10.0, 100.0, 10.0)),
                         ('10, 100, 2', (10.0, 100.0, 2.0)), ('10, 100, 0.15', (10.0, 100.0, 0.15))):
        for r in RULES:
            end, units, book = run(values, (1.0,) * (len(values) - 1), r)
            rows.append([name, r, g(end), g(units), g(one(book.paid)), g(one(book.refunded)), g(one(book.lost_refund))])
    out += ['## Real rises and falls, honestly declared', ''] + table(['true values', 'rule', 'end wealth', 'of which units', 'paid to fund', 'refunded', 'refund refused'], rows)
    multiples, growths = (1.5, 2.0, 3.0, 5.0, 10.0, 30.0), (0.5, 0.8, 1.0, 1.25, 1.6, 2.0, 4.0)
    for lam in (0.0, 0.05):
        for r in RULES:
            rows, best = [], (-np.inf, None, None)
            for gr in growths:
                honest = run((5.0, 5.0 * gr, 5.0 * gr), (1.0, 1.0), r, lam)[0]
                adv = [run((5.0, 5.0 * gr, 5.0 * gr), (m, 1.0), r, lam)[0] - honest for m in multiples]
                best = max(best, *((a, m, gr) for a, m in zip(adv, multiples)))
                rows.append([g(gr), *map(g, adv)])
            out += [f'## Gain over honest declaration, {r}, verification {lam:.0%} (entry 5; columns: declared over true in year 1)', '',
                    f'Largest: {g(best[0])} at {g(best[1])} times the true value, true growth {g(best[2])}.', ''] + table(['true growth', *map(g, multiples)], rows)
    rows = []
    for start in ('units, start entry', 'units, start low'):
        for values, mult in (((10.0, 5.0, 8.0, 8.0), (1.0, 6.25, 1.0)), ((10.0, 5.0, 5.0, 8.0), (10.0, 1.0, 1.0)), ((5.0, 8.0, 8.0, 8.0), (1.0, 6.25, 1.0))):
            honest, hb = run(values, (1.0,) * 3, start)[::2]
            end = run(values, mult, start)[0]
            rows.append([start, ', '.join(map(g, values)), ', '.join(map(g, mult)), g(honest), g(end), g(end - honest)])
    out += ['## Spikes after a fall or a year later', ''] + table(['rule', 'true values', 'declared over true', 'honest', 'spiked', 'gain'], rows)
    text = '\n'.join(out)
    (Path(__file__).parent / 'hand.md').write_text(text)
    print(text)


if __name__ == '__main__':
    main()
