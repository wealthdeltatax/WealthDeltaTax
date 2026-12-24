"""425c tables: cells.csv to tables.md. Usage: python -I results/425c-pension-lien/tables.py DIR"""
import csv, json, sys
d = sys.argv[1]
rows = list(csv.DictReader(open(f'{d}/cells.csv')))
by = {r['cell']: r for r in rows}
f = lambda r, k, n=1: f'{float(r[k]):.{n}f}'
o = ['# 425c: the pension-gain lien, off and on (years 91 to 100 mean, billions of pounds a year; the 419c cells, situation a, x 10, 1,000 paths)', '', json.dumps(json.load(open(f'{d}/meta.json'))), '']
o += ['| effect | index | switch | assessed | to a route | to the lien (unit-free) | to nothing | receipts | payers % adults | lien stock y100 % GDP | lien new | settled | written off | fund y100 % GDP | breach % | severity % GDP |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
for r in rows:
    o.append(f"| {r['effect']} | {r['index']} | {r['switch']} | {f(r, 'assessed_bn')} | {f(r, 'charged_routes_bn')} | {f(r, 'pgl_carried_bn')} | {f(r, 'charged_to_nothing_bn')} | {f(r, 'receipts_bn')} | {f(r, 'payers_pct_adults', 2)} | {f(r, 'lien_bal_y100_pct_gdp', 2)} | "
             f"{f(r, 'lien_new')} | {f(r, 'lien_settled')} | {f(r, 'lien_wo')} | {f(r, 'fund_y100_pct_gdp')} | {f(r, 'breach_pct')} | {f(r, 'severity_pct_gdp', 2)} |")
o += ['', '## Productivity p10 over none, and on over off', '', '| index | switch | receipts p10/none | fund y100 p10/none | breach (none, p10) |', '|---|---|---|---|---|']
for ix in ('gdp_pc', 'asset', 'none'):
    for sw in ('off', 'on'):
        a, b = by[f'none_{ix}_{sw}'], by[f'p10_{ix}_{sw}']
        o.append(f"| {ix} | {sw} | {float(b['receipts_bn']) / float(a['receipts_bn']):.4f} | {float(b['fund_y100_pct_gdp']) / float(a['fund_y100_pct_gdp']):.4f} | {f(a, 'breach_pct')}, {f(b, 'breach_pct')} |")
o += ['', '| cell | receipts on/off | fund y100 on/off | breach on - off (pp) |', '|---|---|---|---|']
for e in ('none', 'p10'):
    for ix in ('gdp_pc', 'asset', 'none'):
        a, b = by[f'{e}_{ix}_off'], by[f'{e}_{ix}_on']
        o.append(f"| {e} {ix} | {float(b['receipts_bn']) / float(a['receipts_bn']):.4f} | {float(b['fund_y100_pct_gdp']) / float(a['fund_y100_pct_gdp']):.4f} | {float(b['breach_pct']) - float(a['breach_pct']):+.1f} |")
open(f'{d}/tables.md', 'w').write('\n'.join(o) + '\n')
