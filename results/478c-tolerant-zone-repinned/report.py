"""478c S2: the tables of s2-zone.md from measure.csv (478c, model of record) with 428c's measure.csv beside (labelled OLD).  python -I results/478c-tolerant-zone-repinned/report.py [--tag base]"""
import csv
import sys
from pathlib import Path

D = Path('results/478c-tolerant-zone-repinned')
SRC = D / (sys.argv[sys.argv.index('--csv') + 1] if '--csv' in sys.argv else 'measure.csv')


def load(p):
    rows = list(csv.DictReader(open(p)))
    for r in rows:
        for k, v in r.items():
            if k not in ('set', 'sit', 'mix', 'opening', 'persist'):
                r[k] = float(v)
    return rows


NEW, OLD = load(SRC), load('results/428c-declaration-thorough/measure.csv')
OPEN = dict(alpha='grandfathered', honest='honest open')


def curve(rows, sit, mix, opening, persist='all'):
    one = [r for r in rows if (r['sit'], r['mix'], r['alpha'], r['haircut']) == (sit, mix, 1.0, 0.0)]
    got = {r['alpha']: r for r in rows if (r['sit'], r['mix'], r['opening'], r['persist'], r['haircut']) == (sit, mix, opening, persist, 0.0) and r['set'] != 'haircut'}
    if not one or len(got) < 8:
        return None
    return dict(sorted({**got, 1.0: one[0]}.items()))


def zone(c, key, eps):
    if c is None:
        return 'n/a'
    a = list(c)
    i = a.index(1.0)

    def walk(step, end):
        j = i
        while j != end:
            x0, x1 = a[j], a[j + step]
            d0, d1 = c[x0][key] - 1.0, c[x1][key] - 1.0
            if abs(d1) > eps:
                edge = eps if d1 > 0 else -eps
                return f'{x0 + (x1 - x0) * (edge - d0) / (d1 - d0):.2f}'
            j += step
        return ('≤' if step < 0 else '≥') + f'{a[end]:g}'
    return f'{walk(-1, 0)} to {walk(1, len(a) - 1)}'


def table(head, body):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(x) for x in r) + ' |' for r in body] + ['']


L = ['## B. The tolerant zone: α where final wealth stays within ε of honest', '',
     'NEW is the model of record (proactive council lag 1, lien on, 30 death phases, run 11 seeds, the council\'s own pace, arm C at x 10). OLD is 428c as published (unreactive, lien off, 10 phases). Each cell: lower to upper α; ≤ or ≥ marks a bound at the grid end (0.1 or 5.0).', '']
body = []
for mix in ('business', 'register', 'full_self'):
    for sit in 'ab':
        for op in ('alpha', 'honest'):
            for who, key in (('deciles', 'wealth_vs_honest_deciles'), ('rich', 'wealth_vs_honest_rich')):
                cn, co = curve(NEW, sit, mix, op), curve(OLD, sit, mix, op)
                if cn is None:
                    continue
                body.append([mix, sit, OPEN[op], who] + [f'{zone(cn, key, e)} (OLD {zone(co, key, e)})' for e in (0.01, 0.02, 0.05)])
L += table(['mix', 'sit', 'opening', 'who', 'ε 1%', 'ε 2%', 'ε 5%'], body)
L += ['## C. Government: present value of WDT receipts against honest (persistent bookend)', '', 'True value received, honest = 1. NEW (OLD in brackets). Rates: safe 2.40%, fund 4.74%, social 3.0/2.5/2.25%.', '']
for mix in ('business', 'register', 'full_self'):
    for sit in 'ab':
        cn, co = curve(NEW, sit, mix, 'alpha'), curve(OLD, sit, mix, 'alpha')
        if cn is None:
            continue
        g = lambda k, a: f"{cn[a][k]:.3f}" + (f" ({co[a][k]:.3f})" if co and a in co else '')
        L += [f'### {mix}, situation {sit}, grandfathered', ''] + table(['α', 'safe 300y', 'fund 300y', 'social 300y', 'safe 30y', '% GDP 1-30', '% GDP 31-100'],
                                                                            [[f'{a:g}', g('pv_safe_300', a), g('pv_fund_300', a), g('pv_social_300', a), g('pv_safe_30', a), g('wdt_pct_gdp_1_30', a), g('wdt_pct_gdp_31_100', a)] for a in cn])
L += ['## D. Persistence bookends (grandfathered): every generation at α against first generation only', '']
body = []
for mix in ('business', 'register'):
    for sit in 'ab':
        p, f = curve(NEW, sit, mix, 'alpha'), curve(NEW, sit, mix, 'alpha', 'first')
        if p is None or f is None:
            continue
        for a in (0.1, 0.5, 0.8, 1.25, 2.0, 5.0):
            body.append([mix, sit, f'{a:g}'] + [f"{x[a][k]:.3f}" for k in ('pv_safe_300', 'pv_fund_300') for x in (p, f)])
L += table(['mix', 'sit', 'α', 'safe 300y: every generation', 'first only', 'fund 300y: every generation', 'first only'], body)
L += ['## F. Haircut on all WDT receipts (honest)', '']
L += table(['sit', 'haircut', 'PV (every rate)', 'nine: median year', 'p90', 'not by 300', 'borrows', 'refunds unpaid'],
           [[r['sit'], f"{r['haircut']:.0%}", f"{r['pv_safe_300']:.3f}", f"{r['nine_p50']:.0f}", f"{r['nine_p90']:.0f}", f"{r['nine_never']:.1%}", f"{r['borrow_paths']:.1%}", f"{r['unpaid_paths']:.1%}"]
            for r in sorted((r for r in NEW if r['set'] == 'haircut'), key=lambda r: (r['sit'], r['haircut']))])
(D / ('tables-' + SRC.stem + '.md')).write_text('\n'.join(L))
print('\n'.join(L[:30]))
