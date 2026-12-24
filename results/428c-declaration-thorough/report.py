"""428c S2: the tables of measure.md from measure.csv (the text is report_head.md).  python -I results/428c-declaration-thorough/report.py"""
import csv
from pathlib import Path

D = Path('results/428c-declaration-thorough')
rows = list(csv.DictReader(open(D / 'measure.csv')))
for r in rows:
    for k, v in r.items():
        if k not in ('set', 'sit', 'mix', 'opening', 'persist'):
            r[k] = float(v)
OPEN = dict(alpha='grandfathered', honest='honest open')


def curve(sit, mix, opening, persist='all'):
    """{alpha: row} for one cell; alpha 1 is the honest run."""
    one = next(r for r in rows if (r['sit'], r['mix'], r['alpha'], r['haircut']) == (sit, mix, 1.0, 0.0))
    got = {r['alpha']: r for r in rows if (r['sit'], r['mix'], r['opening'], r['persist'], r['haircut']) == (sit, mix, opening, persist, 0.0) and r['set'] != 'haircut'}
    return dict(sorted({**got, 1.0: one}.items()))


def zone(c, key, eps):
    """The alphas around 1 with |ratio - 1| <= eps, interpolated between grid points; a bound at the grid's end is marked."""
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


L = []
L += ['## A. Final wealth against honest declaration (headline), UK mix with business wealth', '',
      'Mean ratio over paths and lines, weighted by adults. "Deciles" are the household deciles that pay; "rich" the three Rich List lines. "Gain" is the share of cases (line, path, death year) that end richer than by declaring honestly.', '']
for sit in 'ab':
    for op in ('alpha', 'honest'):
        c = curve(sit, 'business', op)
        L += [f'### Situation {sit}, {OPEN[op]}', ''] + table(['α', 'deciles', 'rich', 'deciles: gain', 'rich: gain', 'against current: deciles', 'against current: rich', 'year 30', 'CE γ=4', 'tax paid to death'],
                                                          [[f'{a:g}', f"{r['wealth_vs_honest_deciles']:.3f}", f"{r['wealth_vs_honest_rich']:.3f}", f"{r['share_gain_deciles']:.0%}", f"{r['share_gain_rich']:.0%}",
                                                            f"{r['wealth_vs_current_deciles']:.3f}", f"{r['wealth_vs_current_rich']:.3f}", f"{r['y30_vs_honest']:.3f}", f"{r['ce4_vs_honest']:.3f}", f"{r['paid_vs_honest']:.3f}"] for a, r in c.items()])
L += ['## B. The tolerant zone: α where final wealth stays within ε of honest', '']
body = []
for mix in ('business', 'full_self'):
    for sit in 'ab':
        for op in ('alpha', 'honest'):
            c = curve(sit, mix, op)
            for name, key in (('deciles', 'wealth_vs_honest_deciles'), ('rich', 'wealth_vs_honest_rich')):
                body.append([mix, sit, OPEN[op], name] + [zone(c, key, e) for e in (0.01, 0.02, 0.05)])
L += table(['mix', 'sit', 'opening', 'who', 'ε 1%', 'ε 2%', 'ε 5%'], body)
L += ['## C. Government: present value of WDT receipts against honest', '', 'True value received. "Assessed" is the credited (declared-pound) assessment. 6.4% tax gap on the same basis would read 0.936 at every rate and horizon.', '']
for mix in ('business', 'full_self'):
    for sit in 'ab':
        for op in ('alpha', 'honest'):
            c = curve(sit, mix, op)
            L += [f'### {mix}, situation {sit}, {OPEN[op]}', ''] + table(['α', 'safe 30y', 'safe 100y', 'safe 300y', 'fund 300y', 'social 300y', 'assessed, safe 300y', '% GDP 1-30', '% GDP 31-100', 'fund stock y100'],
                                                                   [[f'{a:g}'] + [f"{r[k]:.3f}" for k in ('pv_safe_30', 'pv_safe_100', 'pv_safe_300', 'pv_fund_300', 'pv_social_300', 'pv_assessed_safe_300')] +
                                                                    [f"{r['wdt_pct_gdp_1_30']:.2f}", f"{r['wdt_pct_gdp_31_100']:.2f}", f"{r['fund_stock_y100_vs_honest']:.3f}"] for a, r in c.items()])
L += ['## D. Persistence bookends (UK mix with business wealth, grandfathered)', '', 'Every generation at α, against α at entry and honest after the first death. Final wealth to the first death is the same by construction, so only the government differs.', '']
body = []
for sit in 'ab':
    p, f = curve(sit, 'business', 'alpha'), curve(sit, 'business', 'alpha', 'first')
    for a in (0.1, 0.5, 0.8, 1.25, 2.0, 5.0):
        body.append([sit, f'{a:g}'] + [f"{x[a][k]:.3f}" for k in ('pv_safe_300', 'pv_fund_300') for x in (p, f)])
L += table(['sit', 'α', 'safe 300y: every generation', 'first only', 'fund 300y: every generation', 'first only'], body)
L += ['## E. Route mix (α 0.8 and 1.25, grandfathered)', '', 'Fungible share f: ONS 0.22, with business wealth 0.33, register 0.58. Self-declared: 10% ("little"), register take-up, 100% ("all"; full self is f 0.33, 0/0/33/67).', '']
body = []
for mix in ('business', 'ons', 'business_little', 'ons_little', 'ons_all', 'full_self', 'register'):
    for sit in 'ab':
        c = curve(sit, mix, 'alpha')
        body.append([mix, sit] + [f"{c[a][k]:.3f}" for k in ('wealth_vs_honest_deciles', 'wealth_vs_honest_rich', 'pv_safe_30', 'pv_safe_300') for a in (0.8, 1.25)])
L += table(['mix', 'sit', 'deciles .8', 'deciles 1.25', 'rich .8', 'rich 1.25', 'safe 30y .8', 'safe 30y 1.25', 'safe 300y .8', 'safe 300y 1.25'], body)
L += ['## F. Haircut on all WDT receipts (honest, UK mix with business wealth)', '']
L += table(['sit', 'haircut', 'PV (every rate)', 'nine retired: median year', 'p90', 'not by 300', 'government borrows', 'refunds unpaid', 'fund stock y100'],
           [[r['sit'], f"{r['haircut']:.0%}", f"{r['pv_safe_300']:.3f}", f"{r['nine_p50']:.0f}", f"{r['nine_p90']:.0f}", f"{r['nine_never']:.1%}", f"{r['borrow_paths']:.1%}", f"{r['unpaid_paths']:.1%}", f"{r['fund_stock_y100_vs_honest']:.3f}"]
            for r in sorted((r for r in rows if r['set'] == 'haircut'), key=lambda r: (r['sit'], r['haircut']))])
(D / 'measure.md').write_text((D / 'report_head.md').read_text() + '\n' + '\n'.join(L))
print('\n'.join(x for x in L[L.index('## B. The tolerant zone: α where final wealth stays within ε of honest'):][:24]))
