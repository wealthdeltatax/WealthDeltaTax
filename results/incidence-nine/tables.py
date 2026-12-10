"""354c: tables.md and the numbers of the report from the study's out directory (run.py). Usage: python tables.py out"""
import sys, json
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
M = json.load(open(f'{OUT}/meta.json'))
SIT, METHODS, YEARS = ('a', 'b'), ('proportional', 'etb'), (30, 50, 100)
D = [f'D{i}' for i in range(1, 11)]
NAME = {'a': '(a) 1.1% growth, net financial and pension', 'b': '(b) 2.1% growth, all classes'}
LAB = {'proportional': 'proportional: the three by gross income (FALLBACK, not data)', 'etb': 'etb: the three by the ONS published decile shares (I-H9a to I-H11j)'}
bill, income = np.array(M['tax_bill_gbp']), np.array(M['income_gbp'])
P = {(s, m): np.load(f'{OUT}/per_{s}_{m}.npz') for s in SIT for m in METHODS}
q = lambda v: '%.1f (%.1f to %.1f)' % (np.nanmedian(v), *np.nanpercentile(v, [10, 90])) if np.isfinite(v).any() else 'n/a'
L = [f"# 354c tables ({M['paths']} paths, seed {M['seed']}, commit {M['commit']})", '', 'Order of the nine: ' + ', '.join(M['order']) + '. The median worker is decile D5 (burden.REF_DECILE p50).', '']
L += ['## Data status of each tax\'s decile shares', '', '| tax | ' + ' | '.join(METHODS) + ' |', '|---|' + '---|' * len(METHODS)]
for t in M['order']:
    L.append(f'| {t} | ' + ' | '.join(M['by_method'][m]['status'][t] for m in METHODS) + ' |')
L += ['', '## Full replacement: the saving when all nine are retired (pounds a month; % of income; % of the nine\'s tax bill, by decile)', '']
for s in SIT:
    L += [f'**{NAME[s]}**', '', '| method | scope | ' + ' | '.join(D) + ' |', '|---|---|' + '---|' * 10]
    for m in METHODS:
        inc = np.array([M['by_method'][m]['inc_gbp_by_tax_decile'][s][t] for t in M['order']])
        for scope, rows in (('six', inc[:6]), ('nine', inc)):
            sv = rows.sum(0)
            L.append(f'| {m} | {scope} | ' + ' | '.join(f'{v / 12:,.0f}; {100 * v / income[i]:.1f}; {100 * v / bill[i]:.1f}' for i, v in enumerate(sv)) + ' |')
    L.append('')
L += ['## Reconciliation: the nine taxes\' pounds against the recorded household tax bill (mean pounds per household a year, all deciles)', '', f"Recorded bill (the pack's `total_tax`, the M4a denominator): {bill.mean():,.0f}.", '',
      '| situation | method | six | the three | nine | nine over the bill |', '|---|---|---|---|---|---|']
for s in SIT:
    for m in METHODS:
        inc = np.array([M['by_method'][m]['inc_gbp_by_tax_decile'][s][t] for t in M['order']])
        a6, a3 = inc[:6].sum() / 10, inc[6:].sum() / 10
        L.append(f'| {NAME[s]} | {m} | {a6:,.0f} | {a3:,.0f} | {a6 + a3:,.0f} | {100 * (a6 + a3) / bill.mean():.0f}% |')
L += ['', 'A share above 100% means the nine\'s national receipts per household exceed the recorded household bill, so the saving read against that bill (M4a) can pass 100%.', '']
L += ['## The median worker (D5) over the paths: saving as % of the tax bill (M4a), median (P10 to P90), by year read', '']
for s in SIT:
    L += [f'**{NAME[s]}**', '', '| method | scope | ' + ' | '.join(f'y{y}' for y in YEARS) + ' |', '|---|---|' + '---|' * len(YEARS)]
    for m in METHODS:
        p = P[s, m]
        L.append(f'| {m} | six | ' + ' | '.join(q(p[f'M4a_six_y{y}_D5']) for y in YEARS) + ' |')
        L.append(f'| {m} | nine | ' + ' | '.join(q(p[f'M4a_y{y}_D5']) for y in YEARS) + ' |')
    L.append('')
L += ['## The median worker (D5): M4b (% of income) and M4c (pounds a month), nine, median over paths', '']
for s in SIT:
    L += [f'**{NAME[s]}**', '', '| method | ' + ' | '.join(f'y{y}: M4b; M4c' for y in YEARS) + ' |', '|---|' + '---|' * len(YEARS)]
    for m in METHODS:
        p = P[s, m]
        L.append(f'| {m} | ' + ' | '.join(f"{np.nanmedian(p[f'M4b_y{y}_D5']):.1f}; {np.nanmedian(p[f'M4c_y{y}_p50']):,.0f}" for y in YEARS) + ' |')
    L.append('')
L += ['## Share of paths with all nine retired by the year read', '', '| situation | ' + ' | '.join(f'y{y}' for y in YEARS) + ' |', '|---|' + '---|' * len(YEARS)]
for s in SIT:
    yr = P[s, 'proportional']['years']
    L.append(f'| {NAME[s]} | ' + ' | '.join('%.0f%%' % (100 * ((yr > 0) & (yr <= y)).all(axis=1).mean()) for y in YEARS) + ' |')
L += ['', '## Range of the D5 share of the nine\'s tax bill across the two methods (full replacement, and the median path at each year)', '']
for s in SIT:
    full = []
    for m in METHODS:
        inc = np.array([M['by_method'][m]['inc_gbp_by_tax_decile'][s][t] for t in M['order']])
        full.append(100 * inc.sum(0)[4] / bill[4])
    L.append(f'- {NAME[s]}: full replacement {min(full):.1f}% (proportional {full[0]:.1f}, etb {full[1]:.1f}) to {max(full):.1f}%; at y100 median path ' + ' to '.join('%.1f%%' % v for v in sorted(np.nanmedian(P[s, m]['M4a_y100_D5']) for m in METHODS)))
L += ['', '## Checks', '', '```', json.dumps(M['checks'], indent=1), '```']
open(f'{OUT}/tables.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
