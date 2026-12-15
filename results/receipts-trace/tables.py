"""421c: tables.md from run.py's factors.csv, bands.csv, years.csv, lines.csv and meta.json. Usage: python -I results/receipts-trace/tables.py OUT"""
import csv, json, sys

out = sys.argv[1]
rd = lambda n: list(csv.DictReader(open(f'{out}/{n}.csv')))
fac, bands, years, lines = rd('factors'), rd('bands'), rd('years'), rd('lines')
meta = json.load(open(f'{out}/meta.json'))
f = lambda v, d=3: f'{float(v):.{d}f}'
BASE = {'p10': 'none', 'p10_full_pass': 'none', 'p10_flat': 'none_flat'}


def table(title, head, rows):
    return [f'\n## {title}\n', '| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows]


L = [f'# 421c receipts trace: {meta["cells"]} cells, {meta["paths"]} paths, seed {meta["seed"]}, window years {meta["lo"]} to {meta["hi"]}',
     f'early check (419c): receipts ratios {meta["early"]}; max |product of factors / receipts ratio - 1| = {meta["max_product_err"]}; max |tap receipts / run receipts - 1| = {meta["max_tap_err"]}']
cells = {r['cell']: r for r in fac}
keys = [k for k in fac[0] if k != 'cell']
L += table('Factors of the receipts, window mean (units: N thousand adults, wealth per payer million GBP, the rest pure numbers, receipts billion GBP)', ['factor'] + list(cells), [[k] + [f(cells[c][k], 5) for c in cells] for k in keys])
R = [[k] + [f(float(cells[c][k]) / float(cells[BASE[c]][k]), 4) for c in BASE] for k in keys if not k.startswith('lien_') and float(cells['none'][k]) and float(cells['none_flat'][k])]
L += table('Ratio to the base cell (p10 and p10_full_pass over none; p10_flat over none_flat); the factor ratios multiply to the receipts ratio', ['factor'] + list(BASE), R)
b0 = sorted({r['band'] for r in bands})
for m in ('payers', 'wealth', 'headroom', 'delta', 'gains', 'losses', 'receipts', 'wealth_per_payer', 'headroom_per_payer', 'delta_per_payer', 'receipts_per_payer'):
    rows = []
    for b in b0:
        row = [b]
        for c in BASE:
            x = {r['cell']: float(r[m]) for r in bands if r['band'] == b}
            row.append(f(x[c] / x[BASE[c]], 4) if x[BASE[c]] else 'nan')
        rows.append(row)
    L += table(f'By wealth band, {m}: ratio to the base cell, window mean', ['band'] + list(BASE), rows)
ys = sorted({int(r['year']) for r in years})
for m in ('payers', 'wealth_per_payer', 'delta_per_payer', 'receipts'):
    rows = []
    for y in ys:
        x = {r['cell']: float(r[m]) for r in years if int(r['year']) == y}
        rows.append([str(y)] + [f(x[c] / x[BASE[c]], 4) if x[BASE[c]] else 'nan' for c in BASE])
    L += table(f'By year, {m}: ratio to the base cell', ['year'] + list(BASE), rows)
L += table('The fixed lines (the largest by receipts in none, window mean): wealth per adult, million GBP, then taxed delta and receipts per adult, then ratio to base', ['line', 'band', 'cell', 'wealth', 'headroom', 'delta', 'receipts', 'wealth ratio', 'delta ratio', 'receipts ratio'],
           [[r['line'], r['band'], r['cell'], f(r['wealth'], 4), f(r['headroom'], 4), f(r['delta'], 5), f(r['receipts'], 5), f(r['wealth_ratio'], 4), f(r['delta_ratio'], 4), f(r['receipts_ratio'], 4)] for r in lines])
open(f'{out}/tables.md', 'w').write('\n'.join(L) + '\n')
