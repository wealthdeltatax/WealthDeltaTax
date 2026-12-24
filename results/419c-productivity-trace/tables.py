"""419c: tables.md from run.py's cells.csv and flips.csv. Usage: python -I results/419c-productivity-trace/tables.py OUT"""
import csv, json, sys

out = sys.argv[1]
cells = {r['cell']: r for r in csv.DictReader(open(f'{out}/cells.csv'))}
flips = list(csv.DictReader(open(f'{out}/flips.csv')))
meta = json.load(open(f'{out}/meta.json'))
f = lambda v, d=2: f'{float(v):.{d}f}'
TERMS = ('seed', 'return', 'wdt', 'levy', 'refund_gap', 'cost', 'replaced', 'planned', 'released', 'gov_repaid')
names = list(cells)


def table(title, head, rows):
    return [f'\n## {title}\n', '| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows]


L = [f'# 419c productivity trace: {meta["cells"]} cells, {meta["paths"]} paths, seed {meta["seed"]}', f'max identity residual: year 100 {meta["max_resid_y100_pct_gdp"]} % of GDP; any year {meta["max_resid_pct_gdp"]} % of GDP, {meta["max_resid_rel"]} relative to stock plus GDP (float rounding on a stock of thousands of % of GDP)',
     'cells: none; p10 = productivity 10%, capital share 0.4, asset pass 0.5 (411c); p10_full_pass = productivity 10%, capital share 1, asset pass 1']
L += table('Breach and the year-100 fund', ['cell', 'breach %', 'fund y100 % GDP', 'sum of terms less stock / GDP'], [[n, f(cells[n]['breach_pct'], 1), f(cells[n]['fund_y100_pct_gdp'], 1), cells[n]['sum_check']] for n in names])
base = lambda n: 'none_flat' if n.endswith('_flat') else 'none'
vs = [n for n in names if n not in ('none', 'none_flat')]
rows = [[t] + [f(cells[n][f'y100_{t}_pct_gdp'], 1) for n in names] + [f(float(cells[n][f'y100_{t}_pct_gdp']) - float(cells[base(n)][f'y100_{t}_pct_gdp']), 1) for n in vs] for t in TERMS]
rows.append(['total'] + [f(cells[n]['fund_y100_pct_gdp'], 1) for n in names] + [f(float(cells[n]['fund_y100_pct_gdp']) - float(cells[base(n)]['fund_y100_pct_gdp']), 1) for n in vs])
L += table('Year-100 fund by term, sum of years 1 to 100 over year-100 GDP (% of year-100 GDP); the last columns are the difference from its base (none, or none_flat for the flat cells)', ['term'] + names + [f'{n} - {base(n)}' for n in vs], rows)
R = ('gdp', 'stock', 'wdt', 'levy', 'D', 'repl_paid', 'due', 'cost_paid')
L += table('Pounds, mean of years 91 to 100 and of paths, ratio to its base (1.000 = no change)', ['line'] + vs, [[k] + [f(float(cells[n][f'pounds_{k}_91_100']) / float(cells[base(n)][f'pounds_{k}_91_100']), 3) for n in vs] for k in R])
L += table('Lines as % of GDP, mean of years 1 to 100 / 91 to 100', ['line'] + names, [[k] + [f'{f(cells[n][f"pct_{k}_1_100"], 3)} / {f(cells[n][f"pct_{k}_91_100"], 3)}' for n in names] for k in ('wdt', 'levy', 'D', 'repl_paid', 'cost_paid')])
L += table('Growth and return (mean of paths)', ['cell', 'GDP growth yrs 1-20', 'GDP growth yrs 81-100', 'fund return yrs 1-20', 'fund return yrs 81-100'], [[n, f(100 * float(cells[n]['g_1_20']), 3), f(100 * float(cells[n]['g_81_100']), 3), f(100 * float(cells[n]['rr_1_20']), 3), f(100 * float(cells[n]['rr_81_100']), 3)] for n in names])
H = [k for k in flips[0] if k != 'group']
L += table('Breach flips, none against p10 (paths); lines at the year before the first breach in the breaching cell, % of GDP', ['group'] + H, [[r['group']] + [f(r[k], 2) if k != 'paths' else r[k] for k in H] for r in flips])
open(f'{out}/tables.md', 'w').write('\n'.join(L) + '\n')
