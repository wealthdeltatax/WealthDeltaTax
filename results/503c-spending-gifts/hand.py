"""503c S1: the reviewer's gift, heir and spending examples run through the kernel, on the study's schedule and on the schedule that reproduces the reviewer's figures. One line a party, GBP m,
threshold index 1. From the repo root: PYTHONPATH=model python results/503c-spending-gifts/hand.py  (writes hand.md)."""
from pathlib import Path

import numpy as np

from model_v3.core import base, kernel as K, pack as pk, schedule as sc

ROOT = Path(__file__).parents[2]
PACK = pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR')
SCHED = {'study (top 0.9, ratio 0.5)': (0.9, 0.5), 'reviewer fit (top 0.7, ratio 1.0)': (0.7, 1.0)}


def rates(tau_m, ratio):
    args = (1.0, 0.04, tau_m, base.w_min(PACK, ratio), 'logistic_ln')
    end = sc.rate_function(*args)
    return {'end-point': end, 'area': sc.with_area(end, sc.area_function(*args), tau_m)}


def one(x):
    return float(np.asarray(x).reshape(-1)[0])


def due(rate, old, new):
    """Assessed tax (+) or refund (-) on declared wealth moving from old to new, before the lifetime caps."""
    book = K.Book(1, {'A': max(old, new)})
    return one(K.assess(book, rate, 1.0, {'A': np.array([new])}, {'A': np.array([old])}).L)


def settled(rate, history, give):
    """The donor in shares (Route C): wealth follows `history`, then a gift of `give`. Returns (tax paid before, refund assessed, refund received)."""
    book = K.Book(1, {'C': history[0]})
    for t, (a, b) in enumerate(zip(history, history[1:]), 1):
        K.step_year(book, rate, 1.0, b / a - 1.0, 0.0, t=t)
    paid = one(book.paid)
    before = one(book.declared()['C'])
    ops = K.step_year(book, rate, 1.0, -give / before, 0.0, t=len(history))
    return paid, -one(dict(ops)['tax'].L), one(book.refunded)


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows] + ['']


def f(x):
    return f'{0.0 if abs(x) < 5e-10 else x:.3g}'


def main():
    out = ['# 503c hand cases', '', 'Kernel runs (`hand.py`), GBP m. tau_0 4%, k_ln 1, threshold index 1. `end-point` reads the rate at the new wealth; `area` charges the area under the curve. Positive net = the state gets less.', '']
    for name, (tau_m, ratio) in SCHED.items():
        R = rates(tau_m, ratio)
        rows = []
        for case, gifts in (('100 gives 10 to each of 9 heirs', [(9, 0.0, 10.0, 100.0, 10.0)]), ('100 gives 1 to a holder of 0.3', [(1, 0.3, 1.3, 100.0, 99.0)])):
            (n, r0, r1, d0, d1), = gifts
            for rule, rate in R.items():
                ref, tax = -due(rate, d0, d1), n * due(rate, r0, r1)
                rows.append([case, rule, f(ref), f(tax), f(ref - tax)])
        out += [f'## {name}', ''] + table(['case', 'rule', 'donor refund assessed', 'recipients pay', 'net refund to the family'], rows)
        rows = [['10 to 11, kept', f(due(R['end-point'], 10, 11)), f(due(R['area'], 10, 11))], ['10 to 11, the gain spent in the year', f(due(R['end-point'], 10, 10)), f(due(R['area'], 10, 10))],
                ['1 to 10 in one year', f(due(R['end-point'], 1, 10)), f(due(R['area'], 1, 10))]]
        out += table(['holder', 'end-point', 'area'], rows)
    R = rates(0.9, 0.5)
    rows = []
    for label, hist in (('held 100 at launch, nothing paid', [100.0]), ('rose from 10 to 100 and paid', [10.0, 100.0])):
        for rule, rate in R.items():
            paid, claim, got = settled(rate, hist, 1.0 if len(hist) == 1 else 1.0)
            rows.append([label, rule, f(paid), f(claim), f(got)])
    out += ['## The refund is capped by what was paid (study schedule, shares; a gift of 1)', ''] + table(['donor', 'rule', 'paid before', 'refund assessed', 'refund received'], rows)
    Path(__file__).with_name('hand.md').write_text('\n'.join(out))
    print('\n'.join(out))


if __name__ == '__main__':
    main()
