"""434c S4: the report's tables from the study run's results.json (run.py). Reads only; no model. `python -I results/434c-ldw-household/tables.py RESULTS_DIR [OUT.md]` (RESULTS_DIR holds results.json; OUT defaults to RESULTS_DIR/report_tables.md)."""
import json
import sys
from pathlib import Path

NINE = 31.131                                        # the nine's receipts, % of GDP (430c, run.py `nine_receipts`)
LEGACY_430C = Path('results/430c-ldw-majority/results.json')
SHAPES = ('proportional', 'low_logistic', 'council_logistic')
SHOW = (3.0, 8.0, 12.0, 31.13)                       # targets shown line by line and decile by decile (31.13: the peak)


def md(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(x) for x in r) + ' |' for r in rows] + ['']


def pct(q, k='median'):
    return '-' if q[k] is None else f'{100 * q[k]:.1f}'


def spread(q):
    return '-' if q['median'] is None else f"{100 * q['median']:.1f} ({100 * q['p10']:.1f} to {100 * q['p90']:.1f})"


def gbp(x):
    return '-' if x is None else f'{x:,.0f}'


def tg(c):
    return f"{c['target']:g}" + ('' if c['reached'] else ' (peak)')


def find(cells, **kw):
    return [c for c in cells if all(c[k] == v for k, v in kw.items())]


def peaks(res):
    rows = []
    for sit in 'ab':
        for shape in SHAPES:
            row = [sit, shape]
            for cap in (0.9, 1.0, 2.0, 5.0):
                c = find(res['cells'], set='main', sit=sit, shape=shape, cap=cap)
                row.append(f"{max(x['receipts'] for x in c):.2f}" if c else '-')
            rows.append(row)
    return md(['sit', 'shape', 'cap 0.9', 'cap 1', 'cap 2', 'cap 5'], rows)


def blocks(res, cap):
    rows = []
    for c in find(res['cells'], set='main', cap=cap):
        t = c['total']
        rows.append([c['sit'], c['shape'], tg(c), f"{c['receipts']:.2f}", spread(t['share_hh']), pct(t['share_adults']), gbp(t['gain_gbp']['median']), gbp(t['pay_more_gbp']['median']), pct(c['in_life']['share_hh'])])
    return md(['sit', 'shape', 'target', 'receipts', 'block % of households, median (p10 to p90)', 'adults', 'members save £', 'others pay £', 'block in life alone'], rows)


def against_430c(res):
    if not LEGACY_430C.is_file():
        return []
    old = json.loads(LEGACY_430C.read_text())
    rows = []
    for shape in SHAPES:
        for c in old['cells']:
            t = c['target']
            if c['shape'] != shape or t not in (1.5, 3.0, 5.0, 8.0, 12.0, 20.0, None):
                continue
            want = 31.13 if t is None else t
            row = [shape, 'the nine' if t is None else f'{t:g}', f"{c['receipts']:.2f}", f"{100 * c['stats']['share_hh']['median']:.1f}", gbp(c['stats']['pay_more_gbp']['median'])]
            for sit in 'ab':
                n = find(res['cells'], set='main', sit=sit, shape=shape, cap=0.9, target=want)
                row += [f"{n[0]['receipts']:.2f}", pct(n[0]['total']['share_hh']), gbp(n[0]['total']['pay_more_gbp']['median'])] if n else ['-'] * 3
            rows.append(row)
    return md(['shape', 'target', '430c receipts', '430c block', '430c others £', 'a receipts', 'a block', 'a others £', 'b receipts', 'b block', 'b others £'], rows)


def cell_430(res):
    rows = [[c['sit'], c['shape'], f"{c['receipts']:.2f}", spread(c['total']['share_hh']), gbp(c['total']['gain_gbp']['median']), gbp(c['total']['pay_more_gbp']['median'])] for c in find(res['cells'], set='430c_7.68')]
    return md(['sit', 'shape', 'receipts', 'block', 'members save £', 'others pay £'], rows)


def by_line(res, c):
    m, L = res['meta'], c['lines']
    rows = []
    for i, name in enumerate(m['labels']):
        flag = '' if L['implied_rate_pct'][i] is None or L['implied_rate_pct'][i] <= 100 else ' **>100**'
        imp = '-' if L['implied_rate_pct'][i] is None else f"{L['implied_rate_pct'][i]:,.1f}{flag}"
        rows.append([name, gbp(m['wealth_gbp_per_adult'][i]), f"{L['statutory_rate_pct'][i]:.1f}", gbp(L['gain_gbp'][i]), gbp(L['cash_gbp'][i]), gbp(L['in_life_gbp'][i]), gbp(L['death_gbp'][i]), gbp(L['written_off_gbp'][i]), imp,
                     f"{L['share_of_wealth_pct'][i]:.2f}", f"{100 * c['total']['by_line_out']['median'][i]:.0f}"])
    return md(['line', 'wealth £ an adult', 'statutory rate %', 'change in wealth £', 'bill £', 'in life £', 'at death £', 'written off £', 'bill, % of the change', 'bill, % of wealth', '% of line paying more'], rows)


def by_decile(res, c):
    m = res['meta']
    sav = m['saving_etb_gbp'][c['sit']]
    rows = [[f'D{d + 1}', gbp(sav[d]), f"{100 * c['total']['by_decile']['median'][d]:.0f}"] for d in range(10)]
    return md(['income decile', 'saving of the nine £ a household', '% in the block'], rows)


def positions(res, c):
    """Saving less the line's mean bill, pounds a household a year, by wealth line and income decile: positive is the member's saving, negative the extra tax."""
    m = res['meta']
    sav, aph, bill = m['saving_etb_gbp'][c['sit']], m['adults_per_household'], c['lines']['cash_gbp']
    rows = [[name] + [f'{sav[d] - bill[i] * aph[i]:,.0f}' for d in range(10)] for i, name in enumerate(m['labels'])]
    return md(['line'] + [f'D{d + 1}' for d in range(10)], rows)


def tau_k(res):
    rows = []
    for sit in 'ab':
        for shape in ('low_logistic', 'council_logistic'):
            for tau in (0.02, 0.04, 0.1, 0.3):
                for k in (0.5, 1.0, 3.0):
                    base = (tau, k) == (0.04, 1.0)
                    row = [sit, shape, tau, k]
                    for t in (8.0, 15.4, 25.0, 31.13):
                        c = find(res['cells'], set='main' if base else 'tau0_k', sit=sit, shape=shape, cap=1.0, tau_0=tau, k=k, target=t)
                        row.append('-' if not c else f"{pct(c[0]['total']['share_hh'])}" if c[0]['reached'] else f"peak {c[0]['receipts']:.1f}: {pct(c[0]['total']['share_hh'])}")
                    rows.append(row)
    return md(['sit', 'shape', 'tau_0', 'k', 'block at 8', 'at 15.4', 'at 25', 'at 31.13'], rows)


def correlation(res):
    arms = res['meta']['arms']
    rows = []
    for sit in 'ab':
        for shape in ('proportional', 'council_logistic'):
            for c in find(res['cells'], set='main', sit=sit, shape=shape, cap=1.0):
                if c['target'] in (1.5, 5.0, 8.0, 12.0, 31.13):
                    rows.append([sit, shape, tg(c)] + [pct(c['arms'][a]['total']['share_hh']) for a in arms] + [pct(c['proportional_incidence']['share_hh'])])
    return md(['sit', 'shape', 'target'] + list(arms) + ['proportional incidence'], rows)


def lifted(res):
    rows = []
    for c in find(res['cells'], set='both_lifted'):
        h = find(res['cells'], set='main', sit=c['sit'], shape=c['shape'], cap=c['cap'], target=c['target'])[0]
        for name, x in (('heir held at 1.0', h), ('both lifted', c)):
            rows.append([c['sit'], name, tg(x), f"{x['receipts']:.2f}", pct(x['total']['share_hh']), gbp(x['total']['pay_more_gbp']['median'])])
    return md(['sit', 'cap on', 'target', 'receipts', 'block', 'others pay £'], rows)


def path(res):
    wins = [f'{lo}-{hi}' for lo, hi in res['meta']['windows']]
    rows = []
    for c in find(res['cells'], set='main'):
        if 'path' not in c or 'error' in c['path'] or c['cap'] != 1.0:
            continue
        row = [c['sit'], c['shape'], tg(c), pct(c['total']['share_hh'])]
        for x in res['meta']['x']:
            row += [pct(c['path'][str(x)]['share'][w]) for w in wins]
        rows.append(row)
    return md(['sit', 'shape', 'target', 'steady state'] + [f'x {x:g}, years {w}' for x in res['meta']['x'] for w in wins], rows)


def gains_base(res):
    """The change in declared net wealth the bills were assessed on, % of GDP: receipts x (change / bill), households weighted."""
    w = [s * a for s, a in zip(res['meta']['households_share'], res['meta']['adults_per_household'])]
    rows = []
    for sit in 'ab':
        for shape in SHAPES:
            for c in find(res['cells'], set='main', sit=sit, shape=shape, cap=1.0):
                if c['target'] in (1.5, 8.0, 12.0, 31.13):
                    gain = sum(x * g for x, g in zip(w, c['lines']['gain_gbp']))
                    bill = sum(x * g for x, g in zip(w, c['lines']['cash_gbp']))
                    rows.append([sit, shape, tg(c), f"{c['receipts']:.2f}", f"{c['receipts'] * gain / bill:.1f}" if bill > 0 else '-'])
    return md(['sit', 'shape', 'target', 'receipts % GDP', 'gains base % GDP'], rows)


def predictions(res):
    """The numbers each prediction of predictions.md is scored against."""
    cells = res['cells']
    main = find(cells, set='main')
    grid = [c for c in cells if c['set'] in ('main', 'tau0_k')]
    b = lambda c: 100 * c['total']['share_hh']['median']
    out = []
    say = lambda p, text: out.append([p, text])
    say('P1', f"reached targets of 20 or more: {sum(c['reached'] and c['target'] >= 20 for c in grid)}; situation a reached 15.4: {sum(c['reached'] and c['target'] == 15.4 and c['sit'] == 'a' for c in grid)}")
    rise = [max(x['receipts'] for x in find(main, sit=s, shape=h, cap=5.0)) - max(x['receipts'] for x in find(main, sit=s, shape=h, cap=1.0)) for s in 'ab' for h in SHAPES if find(main, sit=s, shape=h, cap=5.0)]
    say('P2', f'peak at cap 5 less peak at cap 1: {min(rise):.2f} to {max(rise):.2f} points' if rise else '-')
    say('P3', f"lowest block in the main grid and table: {min(map(b, grid)):.1f}")
    worst = 0.0
    for s in 'ab':
        for h in SHAPES:
            for cap in (0.9, 1.0, 2.0, 5.0):
                seq = [b(c) for c in sorted(find(main, sit=s, shape=h, cap=cap), key=lambda c: c['target'])]
                worst = max([worst] + [y - x for x, y in zip(seq, seq[1:])])
    say('P4', f'largest rise of the block as the target rises: {worst:.1f} points')
    for s in 'ab':
        p, c = find(main, sit=s, shape='proportional', cap=1.0, target=12.0), find(main, sit=s, shape='council_logistic', cap=1.0, target=12.0)
        if p and c:
            say('P5', f"{s} at 12: block council {b(c[0]):.1f} ({'reached' if c[0]['reached'] else 'peak'}), proportional {b(p[0]):.1f}; others pay £{c[0]['total']['pay_more_gbp']['median']:,.0f} against £{p[0]['total']['pay_more_gbp']['median']:,.0f}")
    d = [100 * c['arms']['rho0.5']['total']['share_hh']['median'] - b(c) for c in main]
    e = [100 * abs(c['arms']['ons']['total']['share_hh']['median'] - c['arms']['rho0.5']['total']['share_hh']['median']) for c in main]
    say('P6', f'rho 0.5 less independence: {min(d):.1f} to {max(d):.1f}; ONS table less rho 0.5, largest: {max(e):.1f}')
    say('P7', f"in life less total, smallest: {min(100 * c['in_life']['share_hh']['median'] - b(c) for c in main):.1f}")
    say('P8', f"proportional less etb incidence, largest size: {max(abs(100 * c['proportional_incidence']['share_hh']['median'] - b(c)) for c in main):.1f}")
    both = [(c, find(main, sit=c['sit'], shape=c['shape'], cap=c['cap'], target=c['target'])[0]) for c in find(cells, set='both_lifted')]
    say('P9', '; '.join(f"{c['sit']}: {b(c) - b(h):.1f} points" for c, h in both))
    rng = []
    for s in 'ab':
        for h in ('low_logistic', 'council_logistic'):
            v = [b(c) for c in grid if (c['sit'], c['shape'], c['cap'], c['target']) == (s, h, 1.0, 8.0)]
            if v:
                rng.append(f'{s} {h}: {max(v) - min(v):.1f}')
    say('P10', 'range of the block at 8% across the pairs: ' + '; '.join(rng))
    d = [100 * (c['path'][str(x)]['share']['71-100']['median'] - c['path'][str(x)]['share']['1-30']['median']) for c in main if 'path' in c and 'error' not in c['path'] for x in res['meta']['x']]
    say('P11', f'years 71-100 less years 1-30: {min(d):.1f} to {max(d):.1f} points over {len(d)} readings' if d else '-')
    n = []
    for s in 'ab':
        for cap in (0.9, 1.0, 2.0, 5.0):
            c = [x for x in find(main, sit=s, shape='council_logistic', cap=cap) if x['reached']]
            if c:
                top = max(c, key=lambda x: x['target'])
                n.append(f"{s} cap {cap:g} at {top['target']:g}: {sum(top['lines']['above_100'])} lines")
    say('P12', '; '.join(n))
    return md(['prediction', 'what the run shows'], out)


def build(res):
    m = res['meta']
    out = ['# 434c report tables', '', f"{m['paths']} paths, seeds {m['seeds']}. Block: households whose bill is below their share of the nine; median over paths. Money: pounds a household or an adult a year, base-year prices.", '']
    out += ['## 1. Largest receipts found, % of GDP', ''] + peaks(res)
    out += ['## 2. The main grid at cap 1.0', ''] + blocks(res, 1.0)
    out += ['## 3. The main grid at cap 5.0 (labelled counterfactual: a rate above 100% takes capital)', ''] + blocks(res, 5.0)
    out += ['## 4. Against 430c (cap 0.9; 430c: legacy arm, one year, no death settlement)', ''] + against_430c(res)
    out += ['## 5. The 7.68% cells', ''] + cell_430(res)
    out += ['## 6. By wealth line and by income decile (council shape, cap 1.0)', '']
    for sit in 'ab':
        for t in SHOW:
            c = find(res['cells'], set='main', sit=sit, shape='council_logistic', cap=1.0, target=t)
            if c:
                out += [f'### Situation {sit}, target {tg(c[0])}, receipts {c[0]["receipts"]:.2f}%', ''] + by_line(res, c[0]) + by_decile(res, c[0])
    out += ['## 7. Saving (positive) or extra tax (negative) by wealth line and income decile, at the line\'s mean bill (council shape, cap 1.0, target 8)', '']
    for sit in 'ab':
        c = find(res['cells'], set='main', sit=sit, shape='council_logistic', cap=1.0, target=8.0)
        if c:
            out += [f'### Situation {sit}', ''] + positions(res, c[0])
    out += ['## 8. tau_0 and k (cap 1.0)', ''] + tau_k(res)
    out += ['## 9. Wealth and income linked (cap 1.0); the last column is the other incidence', ''] + correlation(res)
    out += ['## 10. Both caps lifted', ''] + lifted(res)
    out += ['## 11. Along the council\'s path (cap 1.0)', ''] + path(res)
    out += ['## 12. The gains base', ''] + gains_base(res)
    out += ['## 13. Predictions', ''] + predictions(res)
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    d = Path(sys.argv[1])
    res = json.loads((d / 'results.json').read_text())
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else d / 'report_tables.md'
    out.write_text(build(res))
    print(f'wrote {out}')
