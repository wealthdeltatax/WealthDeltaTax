"""502c: check rates and smoothing (design.md). One holder, one asset, run through the kernel; the first check year is a line (1..30, and never), and check rate, catch chance and cost are weights on those lines.
Run from the repo root: PYTHONPATH=model python results/502c-checks-smoothing/run.py   (writes results.csv and tables.md; --plan prints the grid only)"""
import argparse
import csv
import functools
import json
from pathlib import Path

import numpy as np

from model_v3.core import base, kernel as K, pack as pk, schedule as sc, window as wd

ROOT = Path(__file__).parents[2]
HERE = Path(__file__).parent
ARGS = (1.0, 0.04, 0.9, base.w_min(pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR'), 0.5), 'logistic_ln')
END = sc.rate_function(*ARGS)
AREA = sc.with_area(END, sc.area_function(*ARGS), 0.9)
# rule -> (rate function, Book keywords, window_base). Under the area rule the window only moves the yearly amounts (`overlay`): `delta` would tax the window at one rate and undo the rule.
RULES = {'endpoint': (END, {}, 'delta'), 'area': (AREA, {}, 'overlay'), 'area-capfloor': (AREA, dict(refund_units=True, unit_start='low'), 'overlay')}

V0, T, FALL, SALE, SPIKE_YEAR, SPIKE = 5.0, 30, 10, 10, 9, 2.0
CHECK = (0, 1, 2.5, 5, 10, 20)                 # % a year that a check happens
CATCH = (0.5, 1.0)                             # chance a check catches the misstatement
COST = (0, 0.25, 0.5)                          # extra charge when caught, share of the tax caught; 0 is the design (GOV.B G.6: fees at cost)
LEVY = (0, 1, 2, 4)                            # % a year on the tax caught, from year 1 to the check (author: optional sweep)
TRIGGER = (0.1, 0.25, 0.5)                     # the gap |auction - declared| / declared below which no corrective auction fires (GOV.B G.2, unset)
JUMP = (1.6, 3, 10)
WINDOW = (1, 2, 3, 5, 7)
DISCOUNT = (0.024, 0.0474)                     # safe, fund
SPREAD = (2, 3, 5, 7, 10)
STRATEGY = ('honest', *(f'spread{n}' for n in SPREAD), 'hold-until-shown', 'overstate-before-fall')
ROUTE = {'A': ('honest',), 'C': STRATEGY, 'D-annual': STRATEGY, 'D-reset': ('honest', *(f'reset-year{n}' for n in SPREAD), 'no-reset')}
REVEAL = {'A': ('death',), 'C': ('death', 'sale10', 'death-unchecked'), 'D-annual': ('death', 'sale10'), 'D-reset': ('death', 'sale10')}
NEVER = T                                      # the index of the never-checked line


def true_value(jump, fall, t):
    return V0 if t == 0 or (fall and t >= FALL) else V0 * jump


def wanted(strategy, jump, t, fall):
    """What the holder would declare in year t if nothing has shown the value."""
    v = true_value(jump, fall, t)
    if strategy.startswith('spread'):
        n = int(strategy[6:])
        return V0 + (V0 * jump - V0) * min(t / n, 1.0)
    if strategy.startswith('reset-year'):
        return v if t >= int(strategy[10:]) else V0
    if strategy in ('hold-until-shown', 'no-reset'):
        return V0
    if strategy == 'overstate-before-fall' and t == SPIKE_YEAR:
        return SPIKE * v
    return v


def shown(route, reveal, t):
    """Whether the value is surely known in year t: a sale from year 10, or death in year 30 (not Route C when death does not check it)."""
    return (reveal == 'sale10' and t >= SALE) or (t == T and reveal != 'death-unchecked')


@functools.lru_cache(maxsize=None)
def run(route, strategy, rule, jump, reveal, fall):
    """The holder's years for every first-check year. Returns (T, lines) arrays: value moved to the fund net of units issued, and what a window needs; and per line the tax caught at the check."""
    rate, kw, _ = RULES[rule]
    r = route[0]
    kw = dict(kw, d_timing='reset') if route == 'D-reset' else kw
    n = T + 1
    book = K.Book(n, {r: V0}, **kw)
    k = np.r_[np.arange(1, T + 1), 10 * T]
    out = {a: np.zeros((T, n)) for a in ('flow', 'delta', 'rate', 'L')}
    flush = np.zeros((T, n), bool)
    caught = np.zeros(n)
    for t in range(1, T + 1):
        v0, v = true_value(jump, fall, t - 1), true_value(jump, fall, t)
        over = strategy == 'overstate-before-fall' and t == SPIKE_YEAR
        w = v if shown(route, reveal, t) else wanted(strategy, jump, t, fall)
        hit = (k == t) & (abs(v - w) > 1e-12)
        d = w * np.ones(n) if over else np.where(k <= t, v, w)          # an under-declarer checked in year t declares the truth that year: the tax is due then
        if route == 'D-reset':
            book.R['D']['bp'] = d.copy()
        book.price = np.ones(n) / (v / v0)                                  # units keep their value: the step multiplies the price by the path's return
        paid, issued = book.u_paid.copy(), book.u_issued.copy()
        ops = K.step_year(book, rate, 1.0, v / v0 - 1.0, 0.0, alpha_C=d / v, alpha_D=d / v, t=t)
        tax = next(f for kind, f in ops if kind == 'tax')
        flows = [f for _, f in ops if f.value]
        if route == 'D-annual':                                             # accrued tax falls due at a check, a sale or death
            raised = hit & (not over)                                       # only an auction that raises a value makes tax due
            due = raised | (t == T) | (reveal == 'sale10' and t == SALE)
            keep = np.where(due, 0.0, book.A_D)
            book.A_D = np.where(due, book.A_D, 0.0)
            flows.append(K.settle_D(book))
            book.A_D = keep
            x = book.R['D']                                                 # as the kernel does after a reset: the units sold to pay are not a fall in wealth
            x['Wp'] = x['f'] * x['dd']
        net = sum((val * np.ones(n) for f in flows for val in f.value.values()), np.zeros(n))
        out['flow'][t - 1] = net + (book.u_paid - paid) - (book.u_issued - issued)
        out['delta'][t - 1], out['rate'][t - 1], out['L'][t - 1] = tax.delta, tax.rate * np.ones(n), tax.L
        flush[t - 1] = (hit & (not over)) | (t == T)
        caught = np.where(hit & (not over), np.maximum(tax.L, 0.0), caught)
        if over and np.any(hit):                                            # GOV.B G: the basis falls with no refund
            x = book.R[r]
            x['dd'] = np.where(hit, v, x['dd'])
            x['Wp'] = x['f'] * x['dd']
    return out, flush, caught, book.family_true() + K.unit_value(book)


@functools.lru_cache(maxsize=None)
def present(route, strategy, rule, jump, reveal, fall, window, rd):
    """Per line: present value of the net payments, of the gross payments, and of the tax caught at the check."""
    out, flush, caught, _ = run(route, strategy, rule, jump, reveal, fall)
    cash = out['flow']
    if window > 1 and not route.startswith('D'):
        spec = wd.setting(dict(assessment_window=f'n{window}', window_base=RULES[rule][2], window_stagger='sync', window_deferral=0.0, window_levy=0.0))
        w = wd.Window(spec, T + 1, T + 1)
        cash = np.stack([w.year(t, out['flow'][t - 1], out['delta'][t - 1], out['rate'][t - 1], out['L'][t - 1], np.ones(T + 1), flush[t - 1])[0] for t in range(1, T + 1)])
    disc = (1.0 + rd) ** -np.arange(1, T + 1)
    years = np.r_[np.arange(1, T + 1), 1]
    return disc @ cash, disc @ np.maximum(cash, 0.0), caught * (1.0 + rd) ** -years


def fires(route, strategy, jump, reveal, fall, trigger):
    """Years in which a check would fire: the gap to the true value reaches the trigger."""
    out = []
    for t in range(1, T + 1):
        v = true_value(jump, fall, t)
        w = v if shown(route, reveal, t) else wanted(strategy, jump, t, fall)
        if abs(v - w) > 1e-12 and abs(v - w) / w >= trigger - 1e-12:
            out.append(t)
    return out


def weights(years, q):
    """Probability of each line being the first successful check, q = check rate x catch chance."""
    p = np.zeros(T + 1)
    for m, t in enumerate(years):
        p[t - 1] = q * (1.0 - q) ** m
    p[NEVER] = 1.0 - p.sum()
    return p


def gain(route, strategy, rule, jump, reveal, window, trigger, rd, q, cost=0.0, levy=0.0):
    """(honest PV - strategy PV) / honest gross PV, on the same value path."""
    fall = strategy == 'overstate-before-fall'
    hn = present(route, 'honest', rule, jump, reveal, fall, window, rd)[0]
    hg = present(route, 'honest', rule, jump, reveal, False, window, rd)[1]        # the scale: the honest tax on the rise (with the fall, the net can be nil)
    sn, _, caught = present(route, strategy, rule, jump, reveal, fall, window, rd)
    p = weights(fires(route, strategy, jump, reveal, fall, trigger), q)
    extra = caught * (cost + levy * np.r_[np.arange(1, T + 1), 0])
    return float((hn[NEVER] - p @ (sn + extra)) / hg[NEVER])


def end_wealth(route, strategy, rule, jump, reveal, trigger, q):
    """Strategy minus honest wealth at year 30 (shares still held at the true price, plus units), as % of the honest tax on the rise, undiscounted; annual window."""
    fall = strategy == 'overstate-before-fall'
    p = weights(fires(route, strategy, jump, reveal, fall, trigger), q)
    h = run(route, 'honest', rule, jump, reveal, fall)[3][NEVER]
    tax = run(route, 'honest', rule, jump, reveal, False)[0]['flow'][:, NEVER]
    return float((p @ run(route, strategy, rule, jump, reveal, fall)[3] - h) / np.maximum(tax, 0.0).sum())


def breakeven(*cell, **kw):
    """The lowest q at which the gain is no longer positive (None: still positive at q = 1; 0: never positive)."""
    if gain(*cell, q=0.0, **kw) <= 1e-9:
        return 0.0
    for q in np.linspace(0.0025, 1.0, 400):
        if gain(*cell, q=float(q), **kw) <= 1e-9:
            return float(q)
    return None


def cells():
    out = []
    for route, strategies in ROUTE.items():
        for s in strategies[1:]:
            for rule in RULES:
                for jump in JUMP:
                    for reveal in REVEAL[route]:
                        for window in (WINDOW if not route.startswith('D') else (1,)):
                            for trigger in TRIGGER:
                                out.append((route, s, rule, jump, reveal, window, trigger))
    return out


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(map(str, r)) + ' |' for r in rows] + ['']


def pc(x):
    return f'{0.0 if abs(x) < 5e-4 else 100 * x:.1f}'


def be(x):
    return 'none' if x is None else ('no gain' if x == 0 else f'{100 * x:.1f}')


def main():
    qs = sorted({p * d / 100 for p in CHECK for d in CATCH})
    with open(HERE / 'results.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['route', 'strategy', 'rule', 'jump', 'reveal', 'window', 'trigger', 'discount', *(f'gain_q{100 * q:g}' for q in qs)])
        for c in cells():
            for rd in DISCOUNT:
                w.writerow([*c, rd, *(f'{gain(*c, rd=rd, q=q):.5f}' for q in qs)])

    rd, trig = DISCOUNT[1], 0.25
    out = ['# 502c tables', '', f'Written by `run.py`. Gain over honest declaration as % of the honest holder\'s gross tax, present value at {rd:.2%}; trigger {trig:.0%}; no charge when caught; '
           f'W_min {ARGS[3]:.3f}. q is check rate x catch chance, % a year. Every cell at both discount rates and all triggers is in results.csv. In the last column, 100.0 means the gain ends only if every year\'s check is sure; \'none\' means it never ends.', '']
    head = ['route', 'strategy', 'rule', 'q 0', 'q 2.5', 'q 5', 'q 10', 'q 20', 'q at which the gain ends']
    for jump in JUMP:
        rows = []
        for route, strategies in ROUTE.items():
            for s in strategies[1:]:
                for rule in RULES:
                    cell = (route, s, rule, jump, 'death', 1, trig)
                    rows.append([route, s, rule, *(pc(gain(*cell, rd=rd, q=q)) for q in (0, .025, .05, .1, .2)), be(breakeven(*cell, rd=rd))])
        out += [f'## Jump {jump:g}x, shown at death, annual window', ''] + table(head, rows)

    rows = []
    for route in ('C', 'D-annual', 'D-reset'):
        for s in (('spread5', 'hold-until-shown', 'overstate-before-fall') if route != 'D-reset' else ('reset-year5', 'no-reset')):
            for rule in RULES:
                for reveal in REVEAL[route]:
                    rows.append([route, s, rule, reveal, *(pc(gain(route, s, rule, 3, reveal, 1, trig, rd=r, q=q)) for r in DISCOUNT for q in (0, .05))])
    out += ['## What reveals the value (jump 3x)', ''] + table(['route', 'strategy', 'rule', 'shown by', '2.40%, q 0', '2.40%, q 5', '4.74%, q 0', '4.74%, q 5'], rows)

    rows = [[route, rule, f'{jump:g}x', reveal, *(pc(gain(route, 'overstate-before-fall', rule, jump, reveal, 1, trig, rd=rd, q=q)) for q in (0, .1)),
             *(pc(end_wealth(route, 'overstate-before-fall', rule, jump, reveal, trig, q)) for q in (0, .1))]
            for route in ('C', 'D-annual') for rule in RULES for jump in JUMP for reveal in ('death', 'sale10')]
    out += ['## Overstating 2x in year 9, fall back to 5 in year 10: present value, and wealth at year 30', ''] + table(['route', 'rule', 'jump', 'shown by', 'PV, q 0', 'PV, q 10', 'year 30, q 0', 'year 30, q 10'], rows)

    rows = []
    for rule in RULES:
        for n in WINDOW:
            a = present('A', 'honest', rule, 3, 'death', False, 1, rd)
            b = present('A', 'honest', rule, 3, 'death', False, n, rd)
            af = present('A', 'honest', rule, 3, 'death', True, 1, rd)
            bf = present('A', 'honest', rule, 3, 'death', True, n, rd)
            rows.append([rule, n, pc((a[0][NEVER] - b[0][NEVER]) / a[1][NEVER]), pc((af[0][NEVER] - bf[0][NEVER]) / af[1][NEVER]),
                         *(pc(gain('C', s, rule, 3, 'death', n, trig, rd=rd, q=.05)) for s in ('spread5', 'hold-until-shown', 'overstate-before-fall'))])
    out += ['## Windows (jump 3x). Priced asset: gain from the window itself over annual. Route C: gain over an honest holder with the same window, q 5', ''] + table(
        ['rule', 'window', 'priced, rise', 'priced, rise then fall', 'C spread5', 'C hold', 'C overstate'], rows)

    rows = [[rule, f'{t:.0%}', *(pc(gain(route, s, rule, j, 'death', 1, t, rd=rd, q=.1)) for route, s, j in (('C', 'hold-until-shown', 1.6), ('C', 'spread5', 1.6), ('C', 'spread5', 3), ('C', 'spread10', 3), ('C', 'overstate-before-fall', 3)))]
            for rule in RULES for t in TRIGGER]
    out += ['## Trigger (q 10, annual window)', ''] + table(['rule', 'trigger', 'hold 1.6x', 'spread5 1.6x', 'spread5 3x', 'spread10 3x', 'overstate 3x'], rows)

    rows = []
    for route, s in (('C', 'hold-until-shown'), ('D-annual', 'hold-until-shown'), ('D-reset', 'no-reset')):
        for rule in RULES:
            cell = (route, s, rule, 3, 'death', 1, trig)
            rows.append([route, s, rule, *(be(breakeven(*cell, rd=rd, cost=c)) for c in COST), *(be(breakeven(*cell, rd=rd, levy=l / 100)) for l in LEVY[1:])])
    out += ['## q at which the gain ends, with a charge when caught (jump 3x)', ''] + table(['route', 'strategy', 'rule', *(f'charge {c:.0%}' for c in COST), *(f'levy {l}%/yr' for l in LEVY[1:])], rows)
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--plan', action='store_true')
    if ap.parse_args().plan:
        print(json.dumps(dict(brief='502c', cells=len(cells()), discount_rates=len(DISCOUNT), lines_per_run=T + 1), indent=1))
    else:
        main()
