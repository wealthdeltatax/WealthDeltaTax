"""411c: tables.md from run.py's cells.csv and decades.csv. Usage: python -I results/411c-corporate-burden/tables.py OUT"""
import csv, json, sys

out = sys.argv[1]
cells = list(csv.DictReader(open(f'{out}/cells.csv')))
decades = list(csv.DictReader(open(f'{out}/decades.csv')))
meta = json.load(open(f'{out}/meta.json'))
f = lambda v, d=2: f'{float(v):.{d}f}'


def table(title, head, rows):
    return [f'\n## {title}\n', '| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows]


L = [f'# 411c corporate burden: {meta["cells"]} cells, {meta["paths"]} paths, seed {meta["seed"]}', f'max identity residual (% of GDP): {meta["max_residual_pct_gdp"]}']
T = ['all_cash', 'all_after_reclaim', 'native_after_reclaim', 'foreign_attributed', 'unattributed']
L += table('Company bill change, % of profit base (minus is a cut), mean of years 1-100 / 101-300', ['sit', 'setting', 'phase', 'tau_h %', 'tau_prov %'] + T + ['break-even rate %'],
           [[c['sit'], c['setting'], c['phase'], f(c['tau_h_pct'], 1), f(c['tau_prov_pct'], 1)] + [f"{f(c[k + '_1_100'], 1)} / {f(c[k + '_101_end'], 1)}" for k in T] + [f(c['breakeven_rate_pct'], 0)] for c in cells if c['kind'] == 'burden'])
for sit in 'ab':
    for s in ('central', 'native100', 'high_tau_h'):
        rows = [d for d in decades if d['sit'] == sit and d['setting'] == s and d['phase'] == 'with_retirement' and int(d['decade']) in (1, 2, 3, 5, 8, 10, 15, 20, 30)]
        L += table(f'By decade: situation {sit}, {s}, with_retirement', ['decade', 'retired % GDP', 'paid', 'reclaim', 'net'] + [k + ' % profit' for k in T] + ['unattributed rises, % paths'],
                   [[d['decade'], f(d['retired_pct_gdp']), f(d['gross_pct_gdp']), f(d['reclaim_pct_gdp']), f(d['net_pct_gdp'])] + [f(d[k + '_pct_profit'], 1) for k in T] + [f(d['unattributed_rises_paths_pct'], 0)] for d in rows])
O = ['six_median', 'six_never_pct', 'nine_median', 'nine_never_pct', 'breach_pct', 'sev5_pct', 'sev20_pct', 'breach_years_mean', 'fund_y100', 'net_levy_1_100']
for title, keep in (('Outcomes: levy phase and holders (no effect)', lambda c: c['kind'] == 'burden'), ('Outcomes: productivity effect (assumed) and the no-corporation-tax counterfactual', lambda c: c['setting'] in ('central', 'native100') and (c['kind'] != 'burden' or c['phase'] == 'with_retirement'))):
    L += table(title, ['sit', 'setting', 'kind', 'phase', 'p %', 'capital share', 'asset pass'] + O,
               [[c['sit'], c['setting'], c['kind'], c['phase'], f(c['p'], 0), f(c['share'], 1), f(c['asset_pass'], 1)] + [f(c[k], 1 if k != 'net_levy_1_100' else 3) for k in O] for c in cells if keep(c)])
open(f'{out}/tables.md', 'w').write('\n'.join(L) + '\n')
