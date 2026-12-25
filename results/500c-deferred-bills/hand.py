"""500c S1: hand cases for Route D and Route B liens. "today" columns run the kernel; "decision" columns are the author's 25 December rules worked from the area function (no lever exists yet).
One line, GBP m, threshold index 1, no consumption. Schedule as 505c (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5, logistic_ln). Run from the repo root:
NPY_DISABLE_CPU_FEATURES=X86_V4 PYTHONPATH=model python results/500c-deferred-bills/hand.py  (writes hand.md)."""
from pathlib import Path

import numpy as np

from model_v3.core import base, kernel as K, pack as pk, schedule as sc

ROOT = Path(__file__).parents[2]
W_MIN = base.w_min(pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR'), 0.5)
ARGS = (1.0, 0.04, 0.9, W_MIN, 'logistic_ln')
END = sc.rate_function(*ARGS)
F = sc.area_function(*ARGS)
RATES = {'area': sc.with_area(END, F, 0.9), 'end-point': END}


def one(x):
    return float(np.asarray(x).reshape(-1)[0])


def g(x):
    return f'{0.0 if abs(x) < 5e-9 else x:.2f}'


def bill(rule, a, b):
    """The bill (+) or refund (-) on a change of basis from a to b, other wealth zero."""
    return one(F(b) - F(a)) if rule == 'area' else one(END(b)) * (b - a)


def today_d(rule, reset):
    """Kernel: a Route D line 10 -> 100 -> 10, a reset in year 1 (at the top) or none, settled at the horizon."""
    book = K.Book(1, {'D': 10.0})
    out = []
    for t, grow in ((1, 9.0), (2, -0.9)):
        ops = K.step_year(book, RATES[rule], 1.0, grow, 0.0, reset_D=reset and t == 1, t=t)
        out.append([f'year {t}: value {g(one(book.R["D"]["V"]))}', g(one(dict(ops)['tax'].L)), g(one(book.A_D)), g(one(book.family_true())), g(one(book.family_true() - book.A_D))])
    K.settle_terminal(book)
    out.append(['horizon settlement', '-', g(one(book.A_D)), g(one(book.family_true())), g(one(book.family_true()))])
    return out, one(book.unpaid_D), one(book.lost_refund)


def b_run(rule, path, mode, r_def=0.0):
    """Kernel: a Route B line following `path` (true value of the asset), paid by sale of units or deferred on the lien."""
    book = K.Book(1, {'B': path[0]}, b_mode=mode, r_def=r_def)
    rows = []
    for t, (a, b) in enumerate(zip(path, path[1:]), 1):
        ops = K.step_year(book, RATES[rule], 1.0, b / a - 1.0, 0.0, t=t)
        rows.append((one(dict(ops)['tax'].L), one(book.family_true() - book.LB), one(book.LB)))
    K.settle_terminal(book)
    return rows, one(book.family_true()), one(book.unpaid_B), one(book.lost_refund)


def heir(rule):
    """Kernel: a Route D line worth 10, death with no change in value: what the death's assessments leave owed."""
    book = K.Book(1, {'D': 10.0})
    ops = dict(K.step_death(book, RATES[rule], 1.0))
    return one(ops['tax_heir'].L), one(book.A_D), one(book.family_true())


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows] + ['']


def main():
    out = ['# 500c S1 hand cases', '', f'Written by `hand.py`. GBP m, one line holding one asset, W_min {W_MIN:.3f}, the 505c study schedule. + is tax, - refund. `area` is the recommended rule; `end-point` is today\'s default.', '']
    out += ['## 1. Route D today (kernel)', '', 'The bill accrues in `A_D` at each assessment and is not netted from net worth. A refund cancels it first.', '']
    for reset, title in ((False, 'No reset: 10, 100, 10'), (True, 'Soft reset at the top')):
        for rule in RATES:
            rows, unpaid, lost = today_d(rule, reset)
            out += [f'### {title}, {rule}', ''] + table(['step', 'assessed', 'owed (A_D)', 'holding', 'holding less owed'], rows) + [f'Unpaid (bill above the holding): {g(unpaid)}. Refund held back by the caps: {g(lost)}.', '']
    rows = [[rule] + [g(x) for x in heir(rule)] for rule in RATES]
    out += ['### Death: the heir\'s tax (value 10, unchanged)', ''] + table(['rule', 'heir\'s tax', 'owed after the death (A_D)', 'heir\'s holding'], rows)
    out += ['## 2. Route D under the decisions (worked by hand, not the kernel)', '', 'The basis moves only at a reset, sale or death. A reset bill is due at once. "Outside cash": the bill and refund do not touch the asset. "Sells part": the owner sells a share of the asset to pay.', '']
    for rule in RATES:
        up, down = bill(rule, 10, 100), bill(rule, 100, 10)
        kept = max(1 - up / 100, 0.0)
        later = bill(rule, 100 * kept, 10 * kept)
        rows = [['no reset', '0.00', '0.00 at any later reset at 10', '10.00', '0.00'],
                ['soft reset at 100, outside cash, later reset at 10', g(up), g(down), '10.00', g(up + down)],
                ['soft reset at 100, sells part, later reset at 10', g(up), g(later), g(10 * kept - later), g(up + later)],
                ['sold at 100, holds the cash', g(up), 'none', g(100 - up), g(up)],
                ['sold at 100, puts the cash in an asset that then falls 90%', g(up), g(later) + ' when that loss is assessed', g(10 * kept - later), g(up + later)]]
        out += [f'### {rule}', ''] + table(['case', 'bill at 100', 'second event', 'end net worth', 'net tax'], rows)
    out += ['Today the model has no sale event; "sold at the top" is the reset bill with the proceeds held as cash. These rows apply no refund cap. The kernel caps a refund at the tax paid and at the current value of the units the state took; under that second cap the "sells part" rows end at the kernel\'s soft-reset figures in section 1 (10.00 area, 9.13 end-point).', '',
            '## 3. Route B: immediate payment (sale of units) against the lien (kernel)', '', '`net` is holding less lien. `lien` mode is in the kernel but no run uses it (finding B1).', '']
    for title, path, r_def in (('Constant after one rise, lien rate 0', [10, 100, 100, 100], 0.0), ('Constant after one rise, lien rate 2%', [10, 100, 100, 100], 0.02),
                               ('Falls back: 10, 100, 10', [10, 100, 10], 0.0), ('Rises again: 10, 100, 200', [10, 100, 200], 0.0),
                               ('Small rise, then constant, lien rate 0', [10, 12, 12], 0.0), ('Small rise and fall: 10, 12, 10', [10, 12, 10], 0.0)):
        for rule in RATES:
            (a, ea, ua, la), (b, eb, ub, lb) = b_run(rule, path, 'sale', r_def), b_run(rule, path, 'lien', r_def)
            rows = [[t, path[t], g(x[0]), g(x[1]), g(y[0]), g(y[1]), g(y[2])] for t, (x, y) in enumerate(zip(a, b), 1)]
            rows.append(['horizon', path[-1], '-', g(ea), '-', g(eb), '0.00'])
            out += [f'### {title}, {rule}', ''] + table(['year', 'asset value', 'payer: bill', 'payer: net', 'deferrer: bill', 'deferrer: net', 'lien'], rows) + [f'Deferrer unpaid at the horizon: {g(ub)}.', '']
    (ROOT / 'results' / '500c-deferred-bills' / 'hand.md').write_text('\n'.join(out))
    print('\n'.join(out))


if __name__ == '__main__':
    main()
