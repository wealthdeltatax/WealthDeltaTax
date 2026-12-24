"""505c S1: hand cases under both assessment rules, run through the kernel (model/model_v3/core). One line, GBP m, threshold index held at 1, no growth but the stated jumps, the central lever-grid schedule
(tau_0 0.04, tau_m 0.7, k_ln 1, ratio 0.5, logistic_ln), lifetime caps as in the kernel. Run from the repo root: PYTHONPATH=model python results/505c-area-rule/hand.py  (writes hand.md)."""
from pathlib import Path

import numpy as np

from model_v3.core import base, kernel as K, pack as pk, schedule as sc

ROOT = Path(__file__).parents[2]
W_MIN = base.w_min(pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR'), 0.5)
ARGS = (1.0, 0.04, 0.7, W_MIN, 'logistic_ln')
END = sc.rate_function(*ARGS)
RATES = {'end-point': END, 'area': sc.with_area(END, sc.area_function(*ARGS), 0.7)}
ROWS = []


def one(x):
    return float(np.asarray(x).reshape(-1)[0])


def run(rate, values, pay):
    """Declared true values year by year; the holder's holding follows the growth of values[i+1] / values[i]. `pay`: 'cash' (paid from outside income, refunds return it), 'shares' (units handed over, Route C), 'deferred' (lien, no interest).
    Returns (tax of each year, end holding net of lien, net cash paid from outside)."""
    route, kw = dict(cash=('B', dict(b_mode='income', inc_allow=1e12)), shares=('C', {}), deferred=('B', dict(b_mode='lien')))[pay]
    book = K.Book(1, {route: values[0]}, **kw)
    taxes = []
    for t, (a, b) in enumerate(zip(values, values[1:]), 1):
        ops = K.step_year(book, rate, 1.0, b / a - 1.0, 0.0, t=t)
        taxes.append(one(dict(ops)['tax'].L))
    end = one(book.family_true()) - one(book.LB)
    return taxes, end, one(book.inc_paid)


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows] + ['']


def g(x):
    return f'{0.0 if abs(x) < 5e-10 else x:.4g}'


def main():
    out = ['# 505c hand cases', '', f'Kernel runs (`hand.py`), one line, GBP m. W_min {W_MIN:.4f}; tau_0 0.04, tau_m 0.7, k_ln 1; threshold index 1. A tax is +, a refund -. `assessed` is what the rule computes; a refund is paid only up to the kernel's caps (in shares, only the units handed over come back), so read the settled result in the last two columns. End holding is net of any unpaid lien; paid from outside is the net cash of the income mode.', '']
    for title, values in (('Rise 5 to 8', [5.0, 8.0]), ('Round trip 10, 100, 10', [10.0, 100.0, 10.0])):
        rows = []
        for pay in ('cash', 'shares', 'deferred'):
            for name, rate in RATES.items():
                t, end, paid = run(rate, values, pay)
                rows.append([pay, name, ', '.join(g(x) for x in t), g(sum(t)), g(end), g(paid)])
        out += [f'## {title}', ''] + table(['paid in', 'rule', 'assessed by year', 'assessed, net', 'end holding less lien', 'paid from outside'], rows)
    rows = []
    for w in (1.0, 10.0, 100.0, 1000.0):
        t = {}
        for name, rate in RATES.items():
            book = K.Book(1, {'A': w})
            t[name] = one(K.assess(book, rate, 1.0, {'A': np.array([w])}, {'A': np.zeros(1)}).L)
        rows.append([g(w), g(t['end-point']), g(t['area']), f'{100 * t["end-point"] / w:.3g}%', f'{100 * t["area"] / w:.3g}%'])
    out += ['## Heir from zero', ''] + table(['received', 'end-point', 'area', 'end-point share', 'area share'], rows)
    rows = []
    for a, b in ((5.0, 8.0), (10.0, 100.0)):
        for name, rate in RATES.items():
            jump = run(rate, [a, b], 'cash')[0]
            steps = run(rate, list(np.geomspace(a, b, 6)), 'cash')[0]
            rows.append([f'{g(a)} to {g(b)}', name, g(sum(jump)), g(sum(steps)), g(sum(jump) - sum(steps))])
    out += ['## One jump against the same growth over five years (paid in cash)', ''] + table(['growth', 'rule', 'one year', 'five years', 'jump less steps'], rows)
    text = '\n'.join(out)
    (Path(__file__).parent / 'hand.md').write_text(text)
    print(text)


if __name__ == '__main__':
    main()
