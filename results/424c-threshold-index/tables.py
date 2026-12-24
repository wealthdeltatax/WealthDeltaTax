"""424c: tables.md from run.py's cells.csv. Usage: python -I results/424c-threshold-index/tables.py OUT"""
import csv, json, sys

out = sys.argv[1]
cells = {r['cell']: r for r in csv.DictReader(open(f'{out}/cells.csv'))}
meta = json.load(open(f'{out}/meta.json'))
f = lambda v, d=2: f'{float(v):.{d}f}'
IX = ('gdp_pc', 'asset', 'none')
L = [f'# 424c threshold index: {meta["cells"]} cells, {meta["paths"]} paths, seed {meta["seed"]}',
     'situation a, levy coupled to retirement, holder settings central, x 10, end threshold GBP 150k; each index a scenario, not a recommendation; p10 = productivity 10%, capital share 0.4, asset pass 0.5 (419c); breach = a path with any year of replaced revenue not raised above 0.01% of GDP']
H = ['productivity', 'index', 'breach %', 'severity 20%+ %', 'fund y100 % GDP', 'payers y1 (k)', 'payers y50 (k)', 'payers y100 (k)', 'WDT % GDP y91-100', 'levy % GDP y91-100', 'six replaced, median year']
rows = [[c['prod'], c['index'], f(c['breach_pct'], 1), f(c['sev20_pct'], 1), f(c['fund_y100_pct_gdp'], 1), f(c['payers_y1_k'], 0), f(c['payers_y50_k'], 0), f(c['payers_y100_k'], 0), f(c['wdt_pct_gdp_91_100'], 3), f(c['levy_pct_gdp_91_100'], 3), f(c['six_median'], 0)] for c in cells.values()]
L += ['\n## The six cells\n', '| ' + ' | '.join(H) + ' |', '|' + '---|' * len(H)] + ['| ' + ' | '.join(r) + ' |' for r in rows]
G = ['index', 'breach none %', 'breach p10 %', 'd breach (pp)', 'fund y100 none', 'fund y100 p10', 'd fund %', 'payers y100 p10 / none', 'stock pounds p10 / none', 'GDP index p10 / none']
rows = []
for ix in IX:
    a, b = cells[f'none_{ix}'], cells[f'p10_{ix}']
    rows.append([ix, f(a['breach_pct'], 1), f(b['breach_pct'], 1), f(float(b['breach_pct']) - float(a['breach_pct']), 1), f(a['fund_y100_pct_gdp'], 1), f(b['fund_y100_pct_gdp'], 1),
                 f(100 * (float(b['fund_y100_pct_gdp']) / float(a['fund_y100_pct_gdp']) - 1), 1), f(float(b['payers_y100_k']) / float(a['payers_y100_k']), 3), f(float(b['stock_y100_pounds']) / float(a['stock_y100_pounds']), 3),
                 f(float(b['gdp_y100_over_y1']) / float(a['gdp_y100_over_y1']), 3)])
L += ['\n## What the productivity gain does under each index (p10 against none)\n', '| ' + ' | '.join(G) + ' |', '|' + '---|' * len(G)] + ['| ' + ' | '.join(r) + ' |' for r in rows]
open(f'{out}/tables.md', 'w').write('\n'.join(L) + '\n')
