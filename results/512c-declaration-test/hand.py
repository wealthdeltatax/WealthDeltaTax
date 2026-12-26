"""512c: is there a single winning way to declare? One holder, GBP 10m, ten years, on the kernel of model/model_v3/core; design.md has the choices.
Run from the repo root: PYTHONPATH=model python results/512c-declaration-test/hand.py (writes tables.md, results.csv)."""
import csv
import importlib.util
import sys
from pathlib import Path

import numpy as np

from model_v3.core import kernel as K

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('hand510c', HERE.parent / '510c-rate-rules' / 'hand.py')
H = importlib.util.module_from_spec(spec)
sys.modules['hand510c'] = H
spec.loader.exec_module(H)

RULES = {'units, lower-of cap (as ruled)': dict(refund_units=True, cap_shares='lower', share_sale=3), "today's-refunds form": {}}
Q, TRIGGER, DISC, TOL, V0 = 0.05, 0.10, 0.0474, 0.01, 10.0
TAX, LOSS, T = H.CGT, H.CGT, 10
PENALTIES = {'careless, top': 0.30, 'deliberate, top': 0.70, 'deliberate and concealed, top': 1.00}


def line(*p):
    """Yearly values from (year, value) points, straight between them."""
    return tuple(float(x) for x in np.interp(range(T + 1), *zip(*p)))


FUTURES = {'rise': line((0, 10), (10, 20)), 'flat': line((0, 10), (10, 10)), 'fall': line((0, 10), (10, 5)),
           'rise, fall': line((0, 10), (5, 20), (10, 10)), 'fall, rise': line((0, 10), (5, 5), (10, 10)),
           'volatile': (10., 14., 9., 15., 8., 16., 10., 17., 11., 18., 12.)}
ENDS = ('nothing', 'sale', 'death')
SIZES = (0.8, 0.95, 1.05, 1.2, 2.0)
# name: (kind, size)
STRATEGIES = {**{f'{"low" if m < 1 else "high"} {m:g}': ('after', m) for m in SIZES}, 'hold last figure': ('hold', None), 'not declare': ('none', None),
              **{f'enter {m:g}': ('enter', m) for m in SIZES}}


def factor(strategy, values, t):
    """Declared over true in year t; None: nothing is declared (Route D keeps its basis)."""
    kind, m = strategy
    if kind == 'none':
        return None
    if kind == 'hold':
        return values[0] / values[t]
    return 1.0 if kind == 'true' else m


def run(route, strategy, values, end, kw, checks=False, caught=None):
    """One holder to the end of the future. caught: the first year a corrective auction catches the holder (truthful from then). Returns (end wealth, net tax by year)."""
    kind, m = strategy
    extra = dict(has_cv=True) if route == 'C' else dict(d_timing='reset', death_waiver='any')
    book = K.Book(1, {route: values[0]}, **kw, **extra)
    if kind == 'enter':
        x = book.R[route]
        x['Wp'], x['ppu'] = x['Wp'] * m, x['ppu'] * m
        if route == 'D':
            x['bp'] = x['bp'] * m
    net = []
    record = lambda: net.append(H.one(book.paid) - H.one(book.refunded))

    def reset(a):
        x = book.R['D']
        x['bp'] = a * x['V']
        x['dd'] = x['bp'].copy()
        book.t_reset = np.full(1, float(book.t))
        K.assess(book, H.AREA, 1.0)
        K.rebase(book)

    for t in range(1, T + 1):
        g = values[t] / values[t - 1] - 1.0
        a = factor(strategy, values, t)
        gap = abs((a if a is not None else H.one(book.R[route]['dd']) / (H.one(book.R[route]['V']) * (1 + g))) - 1.0)
        fires = caught is not None and t == caught and gap > TRIGGER
        if caught is not None and (t > caught or fires):
            a = 1.0
        if end == 'sale' and t == T:
            a = 1.0
        x = book.R[route]
        if fires:                                                          # a corrective auction that lowers a value refunds nothing
            x['Wp'] = x['Wp'] - x['f'] * np.maximum(x['ppu'] - x['V'] * (1 + g), 0.0)
        if route == 'C':
            K.step_year(book, H.AREA, 1.0, g, 0.0, alpha_C=1.0 if a is None else a, t=t)
        else:
            K.step_year(book, H.AREA, 1.0, g, 0.0, t=t)
            if a is not None:
                reset(a)
        record()
    if end == 'death':
        K.step_death(book, H.AREA, 1.0, death_verify=checks and route == 'C')
        record()
        K.step_year(book, H.AREA, 1.0, 0.0, 0.0, t=T + 1)                   # the heir sells a year later at the true price
        if route == 'D':
            reset(1.0)
        record()
    return H.one(book.family_true()) + H.one(book.pen) + H.one(K.unit_value(book)), np.diff([0.0] + net)


def pv(flows):
    return float(sum(f / (1 + DISC) ** min(t, T + 1) for t, f in enumerate(flows, 1)))


def measure(route, strategy, values, end, kw, checks):
    """(end wealth gain, discounted gain, extra net tax to the state) against the same path declared truly; expected over the first catch year when checks fire."""
    w0, f0 = run(route, ('true', 1.0), values, end, kw, checks)
    cases = [(None, 1.0)]
    if checks:
        cases = [(k, Q * (1 - Q) ** (k - 1)) for k in range(1, T + 1)] + [(None, (1 - Q) ** T)]
    out = np.zeros(3)
    for k, p in cases:
        w, f = run(route, strategy, values, end, kw, checks, k)
        out += p * np.array([w - w0, pv(f0) - pv(f), f.sum() - f0.sum()])
    return out


# ── today's system ──
TODAY_ENDS = ('nothing', 'sale', 'gift', 'gift, kept', 'death', 'death, kept', 'death, business relief', 'death, business relief, kept')


def today(strategy, values, end):
    """What the holder, or the heir or recipient, has after the event and a later sale at the true price. The filed figure is the only thing misdeclared."""
    kind, m = strategy
    base, v = V0, values[T]
    filed = v * factor(strategy, values, T) if kind in ('after', 'hold') else v
    if kind == 'enter':
        base = V0 * m
    if end == 'nothing':
        return v, 0.0
    if kind == 'none':                                                     # the event is not reported (unlawful)
        return v, 0.0
    if end == 'sale':
        gain = filed - base
        tax = TAX * max(gain - H.EXEMPT, 0.0) - LOSS * max(-gain, 0.0)      # a loss is used against other gains
        return v - tax, tax
    if end == 'gift':                                                      # the donor survives seven years: CGT only; the recipient's cost is the filed value
        gain = filed - base
        now = TAX * max(gain - H.EXEMPT, 0.0) - LOSS * max(-gain, 0.0)
        cost = filed
    else:                                                                  # death: no CGT; IHT on the filed value, which becomes the heir's cost (s274)
        now = filed - H.inherited(filed, 'relief' in end)
        cost = filed
    later = 0.0 if end.endswith('kept') else v - cost                      # kept: the heir or recipient never sells
    tax = now + TAX * max(later - H.EXEMPT, 0.0) - LOSS * max(-later, 0.0)
    return v - tax, tax


def today_measure(strategy, values, end):
    w0, t0 = today(('true', 1.0), values, end)
    w, t = today(strategy, values, end)
    return np.array([w - w0, w - w0, t - t0])


# ── tables ──
def sign(x):
    return '0' if abs(x) < TOL else f'{x:+.2f}'


def grid(cells, strategies, ends, i):
    out = ['| strategy | ended by | ' + ' | '.join(FUTURES) + ' |', '|---|---|' + '---|' * len(FUTURES)]
    for s in strategies:
        for e in ends:
            out.append(f'| {s} | {e} | ' + ' | '.join(sign(cells[s, f, e][i]) for f in FUTURES) + ' |')
    return out


def verdict(cells, s, ends, i):
    v = {(f, e): cells[s, f, e][i] for f in FUTURES for e in ends}
    win, lose = sum(x >= TOL for x in v.values()), sum(x <= -TOL for x in v.values())
    name = 'pays in every future' if win == len(v) else 'never loses' if win and not lose else 'pays in most' if win > len(v) / 2 else 'never gains' if lose and not win else 'no difference' if not win and not lose else 'depends on what happens'
    return [s, name, str(win), str(lose), str(len(v) - win - lose), sign(min(v.values())), sign(max(v.values()))]


def verdicts(cells, ends, i):
    return ['| strategy | verdict | gains | loses | neither | worst | best |', '|---|---|---|---|---|---|---|'] + ['| ' + ' | '.join(verdict(cells, s, ends, i)) + ' |' for s in STRATEGIES]


def check_510c():
    """The 510c spike (5, 15, 15, 5, declaring double the year before): this driver's step must give 510c's numbers."""
    rows = []
    for form, kw in (("today's refunds", {}), ('units, cap at receipt', dict(refund_units=True)), ('units, lower, sold after 3y', RULES['units, lower-of cap (as ruled)'])):
        for name, mults in (('honest', (1.0, 1.0, 1.0)), ('double the year before', (1.0, 2.0, 1.0))):
            old = H.wdt(H.case(name, H.FALL, mults), H.AREA, kw)
            book = K.Book(1, {'C': H.FALL[0]}, has_cv=True, **kw)
            for t, (a, b, m) in enumerate(zip(H.FALL, H.FALL[1:], mults), 1):
                K.step_year(book, H.AREA, 1.0, b / a - 1.0, 0.0, alpha_C=m, t=t)
            new = H.one(book.family_true()) + H.one(K.unit_value(book))
            assert abs(old - new) < 1e-9, (form, name, old, new)
            rows.append(f'| {form} | {name} | {old:.3g} | {new:.3g} |')
    return ['| form | case | 510c | 512c |', '|---|---|---|---|'] + rows


def main():
    rows, out = [], ['# 512c tables', '', f'`hand.py`. Gain to the holder, GBP m, against the same path declared truly; opening {V0:g}m. 0: within {TOL} either way. State: change in net tax.', '',
                     '## 510c overlap', ''] + check_510c()
    for rname, kw in RULES.items():
        for checks in (False, True):
            label = f'WDT, {rname}, {"checks fire" if checks else "checks never fire"}'
            for route in ('C', 'D'):
                cells = {(s, f, e): measure(route, st, v, e, kw, checks) for s, st in STRATEGIES.items() for f, v in FUTURES.items() for e in ENDS if not (route == 'C' and st[0] == 'none')}
                strategies = [s for s, st in STRATEGIES.items() if not (route == 'C' and st[0] == 'none')]
                rows += [dict(system=label, route=route, strategy=s, future=f, end=e, gain=round(c[0], 4), gain_discounted=round(c[1], 4), state=round(c[2], 4)) for (s, f, e), c in cells.items()]
                for i, what in enumerate(('end wealth', f'discounted at {DISC:.2%}', 'net tax to the state')):
                    out += ['', f'## {label}, Route {route}: {what}', ''] + grid(cells, strategies, ENDS, i)
                for i, what in enumerate(('end wealth', 'discounted')):
                    out += ['', f'### Verdicts, {label}, Route {route}, {what}', '', '| strategy | verdict | gains | loses | neither | worst | best |', '|---|---|---|---|---|---|---|'] + ['| ' + ' | '.join(verdict(cells, s, ENDS, i)) + ' |' for s in strategies]
    cells = {(s, f, e): today_measure(st, v, e) for s, st in STRATEGIES.items() for f, v in FUTURES.items() for e in TODAY_ENDS}
    rows += [dict(system='today, no detection', route='-', strategy=s, future=f, end=e, gain=round(c[0], 4), gain_discounted=round(c[1], 4), state=round(c[2], 4)) for (s, f, e), c in cells.items()]
    out += ['', '## Today, no detection: end wealth', ''] + grid(cells, STRATEGIES, TODAY_ENDS, 0)
    out += ['', '## Today, no detection: net tax to the state', ''] + grid(cells, STRATEGIES, TODAY_ENDS, 2)
    out += ['', '### Verdicts, today, no detection', ''] + verdicts(cells, TODAY_ENDS, 0)
    out += ['', '## Today with detection: break-even chance of being caught', '', '| penalty on the extra tax | pays on average while the chance is under |', '|---|---|'] + [f'| {n}: {p:.0%} | {1 / (1 + p):.0%} |' for n, p in PENALTIES.items()]
    (HERE / 'tables.md').write_text('\n'.join(out) + '\n')
    with open(HERE / 'results.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for block in '\n'.join(out).split('\n### Verdicts, ')[1:]:
        print('### ' + block.split('\n## ')[0])
    print('\n'.join(check_510c()))


if __name__ == '__main__':
    main()
