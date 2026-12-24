"""248c: CSV tables from results.json (run index_sens.py first). Run from the repo root: python -I results/248c-index-sensitivity/tables.py"""
import json, csv
OUT = 'results/248c-index-sensitivity'
r = json.load(open(f'{OUT}/results.json'))
def w(name, rows):
    keys = list(dict.fromkeys(k for x in rows for k in x))
    with open(f'{OUT}/{name}', 'w', newline='') as f:
        d = csv.DictWriter(f, keys, restval=''); d.writeheader(); d.writerows(rows)
fac, fund, rate, who, lyr = [], [], [], [], []
for key, t in r['tables'].items():
    h = dict(case=t['case'], x=t['x'])
    fac += [{**h, **v} for v in t['factors']]; fund += [{**h, **v} for v in t['fund']]
    rate += [{**h, **v} for v in t['rate']]; who += [{**h, **v} for v in t['who']]
    lyr += [{**h, 'year': int(y), **v} for y, v in t['L_year'].items()]
for n, rows in (('factors_by_decade.csv', fac), ('fund_by_decade.csv', fund), ('rate_distribution.csv', rate), ('who_pays.csv', who), ('L_by_year.csv', lyr), ('political_success.csv', r['success'])):
    w(n, rows)
w('index_path.csv', [dict(case=k.split('/')[0], x=int(k.split('/x')[1]), stat=s, **v2) for k, v in r['index'].items() for s, v2 in v.items() if isinstance(v2, dict)])
w('boundary.csv', [dict(case=c, x_at_75=v) for c, v in r['boundary_x_at_75'].items()])
