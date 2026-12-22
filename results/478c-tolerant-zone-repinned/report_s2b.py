"""478c S2b: tables-s2b.md from measure-s2b.csv, S2's measure.csv beside.  python -I results/478c-tolerant-zone-repinned/report_s2b.py"""
import csv
from pathlib import Path

D = Path('results/478c-tolerant-zone-repinned')
TEXT = ('set', 'sit', 'mix', 'opening', 'persist', 'council', 'seed')


def load(p):
    rows = list(csv.DictReader(open(p)))
    for r in rows:
        for k, v in r.items():
            if k not in TEXT:
                r[k] = float(v)
    return rows


NEW, S2 = load(D / 'measure-s2b.csv'), load(D / 'measure.csv')
MIX = ('business', 'register', 'full_self')
OPEN = dict(alpha='grandfathered', honest='honest open')
SEEDS = sorted({r['seed'] for r in NEW if r['seed'] != 'pooled'})
V = (0.0, 2.5, 5.0, 10.0, 20.0)


def curve(rows, sit, mix, opening, persist='all', verify=5.0, x=10.0, council='proactive', seed='pooled'):
    """alpha -> row for one setting; the cell at alpha 1 (run once) closes every curve."""
    base = [r for r in rows if (r['sit'], r['mix'], r.get('verify', 5.0), r.get('x', 10.0), r.get('council', 'proactive'), r.get('seed', 'pooled'), r['haircut']) == (sit, mix, verify, x, council, seed, 0.0)]
    one = [r for r in base if r['alpha'] == 1.0]
    got = {r['alpha']: r for r in base if (r['opening'], r['persist']) == (opening, persist) and r['set'] != 'haircut'}
    if not one or len(got) < 4:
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


KEY = dict(deciles='wealth_vs_honest_deciles', rich='wealth_vs_honest_rich')
L = ['# 478c S2b tables', '', 'Pooled over three seeds of 1,000 paths unless a seed is named. Zone: lower to upper α with final wealth within ε of honest; ≤ or ≥ is the grid end.', '']
L += ['## A. The zone, x 10, verification 5% (S2 in brackets: one seed, 200 paths). Last column: the three seeds at ε 2%', '']
body = []
for mix in MIX:
    for sit in 'ab':
        for op in OPEN:
            for who, key in KEY.items():
                c, o = curve(NEW, sit, mix, op), curve(S2, sit, mix, op)
                body.append([mix, sit, OPEN[op], who] + [f'{zone(c, key, e)} ({zone(o, key, e)})' for e in (0.01, 0.02, 0.05)] + ['; '.join(zone(curve(NEW, sit, mix, op, seed=s), key, 0.02) for s in SEEDS)])
L += table(['mix', 'sit', 'opening', 'who', 'ε 1%', 'ε 2%', 'ε 5%', 'seeds, ε 2%'], body)
L += ['## B. The zone over the verification rate (x 10). The verify arm has fewer α points than the grid, so 5% here is the grid cut to the same points', '']
body = []
for mix in ('business', 'register'):
    for sit in 'ab':
        for op in OPEN:
            for who, key in KEY.items():
                for e in (0.01, 0.02, 0.05):
                    pts = set(curve(NEW, sit, mix, op, verify=0.0))
                    cs = [curve(NEW, sit, mix, op, verify=v) for v in V]
                    body.append([mix, sit, OPEN[op], who, f'{e:.0%}'] + [zone({a: r for a, r in c.items() if a in pts}, key, e) for c in cs])
L += table(['mix', 'sit', 'opening', 'who', 'ε'] + [f'{v:g}%' for v in V], body)
L += ['## C. Revenue: PV of receipts against honest at the same verification rate (grandfathered, persistent, x 10)', '']
for key, name in (('pv_safe_300', 'safe 2.40%, 300 years'), ('pv_fund_300', 'fund 4.74%, 300 years'), ('pv_social_300', 'social, 300 years'), ('pv_safe_30', 'safe, 30 years'), ('wdt_pct_gdp_1_30', 'undiscounted % of GDP, years 1-30'), ('wdt_pct_gdp_31_100', '% of GDP, years 31-100')):
    body = []
    for mix in ('business', 'register'):
        for sit in 'ab':
            for v in V:
                c = curve(NEW, sit, mix, 'alpha', verify=v)
                body.append([mix, sit, f'{v:g}%'] + [f'{c[a][key]:.3f}' for a in (0.1, 0.5, 0.8, 1.0, 1.25, 2.0, 5.0)])
    L += [f'### {name}', ''] + table(['mix', 'sit', 'verify', 'α 0.1', '0.5', '0.8', '1', '1.25', '2', '5'], body)
L += ['## D. Persistence (business, grandfathered, verification 5%)', '']
body = []
for sit in 'ab':
    p, f = curve(NEW, sit, 'business', 'alpha'), curve(NEW, sit, 'business', 'alpha', 'first')
    for a in (0.5, 0.8, 1.25, 2.0, 5.0):
        body.append([sit, f'{a:g}'] + [f'{c[a][k]:.3f}' for k in ('wealth_vs_honest_rich', 'pv_safe_300', 'pv_fund_300') for c in (p, f)])
L += table(['sit', 'α', 'rich wealth: every generation', 'first only', 'PV safe: every', 'first', 'PV fund: every', 'first'], body)
L += ['## E. Pace x 30 against x 10, and the proactive council against the unreactive one at x 30 (grandfathered, verification 5%)', '']
body = []
for mix, x, council in (('business', 10.0, 'proactive'), ('business', 30.0, 'proactive'), ('business', 30.0, 'unreactive'), ('register', 10.0, 'proactive'), ('register', 30.0, 'proactive')):
    for sit in 'ab':
        c = curve(NEW, sit, mix, 'alpha', x=x, council=council)
        body.append([mix, sit, f'{x:g}', council] + [zone(c, KEY['rich'], e) for e in (0.01, 0.02, 0.05)] + [f'{c[a][k]:.4f}' for a, k in ((0.5, 'pv_safe_300'), (2.0, 'pv_safe_300'))]
                    + [f"{c[a]['nine_p50']:.1f}" for a in (0.5, 1.0, 2.0)] + [f"{c[1.0]['nine_never']:.1%}", f"{c[1.0]['borrow_paths']:.2%}", f"{c[1.0]['unpaid_paths']:.2%}"])
L += table(['mix', 'sit', 'x', 'council', 'rich ε 1%', 'ε 2%', 'ε 5%', 'PV α 0.5', 'PV α 2', 'nine median α 0.5', '1', '2', 'never (α 1)', 'borrows', 'unpaid'], body)
L += ['## F. Burden pair (verification 5%, x 10, grandfathered, persistent): median line and path, percent, cumulative over the window', '',
      'Per wealth: net WDT paid over the mean start-of-year wealth. Per income: over the change in net worth before the tax. Not yearly rates. In brackets: per income P10 to P90.', '']
body = []
for mix in MIX:
    for sit in 'ab':
        c = curve(NEW, sit, mix, 'alpha')
        for who in ('deciles', 'rich'):
            for w in ('1_30', '31_100'):
                for a in (0.1, 0.5, 0.8, 1.0, 1.25, 2.0, 5.0):
                    r = c[a]
                    body.append([mix, sit, who, w.replace('_', '-'), f'{a:g}', f"{r[f'bw_{w}_{who}_p50']:.2f}", f"{r[f'bi_{w}_{who}_p50']:.2f} ({r[f'bi_{w}_{who}_p10']:.2f} to {r[f'bi_{w}_{who}_p90']:.2f})", f"{r[f'bi_{w}_{who}_missing']:.1%}"])
L += table(['mix', 'sit', 'who', 'years', 'α', 'per wealth', 'per income', 'no income (missing)'], body)
(D / 'tables-s2b.md').write_text('\n'.join(L))
print(len(NEW), 'rows;', len(L), 'lines')
