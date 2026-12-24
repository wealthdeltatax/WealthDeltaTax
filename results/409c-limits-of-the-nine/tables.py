"""409c tables: decades.csv and summary.json to tables.md. Usage: python -I results/409c-limits-of-the-nine/tables.py DIR"""
import csv, json, sys
d = sys.argv[1]
rows = list(csv.DictReader(open(f'{d}/decades.csv')))
info = json.load(open(f'{d}/summary.json'))
f = lambda v, n=1: 'n/m' if v in ('', None, 'None') else f'{float(v):.{n}f}'
o = ['# 409c S1: what limits the nine, years 1 to 50 (proactive council, lag 1, levy N1)', '', f"Checks all ok: {info['all_checks_ok']}", '']
for sit in ('a', 'b'):
    o += [f'## Situation {sit}', '', '| x | decade | D % GDP | take | levy | fund net | return | L % GDP | top share | throttled | f mean | nine replaced | binding |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        if r['situation'] == sit:
            o.append(f"| {r['x']} | {r['decade']} | {f(r['D_pct_gdp'], 2)} | {f(r['sh_take'], 2)} | {f(r['sh_levy'], 2)} | {f(r['sh_fund'], 2)} | {f(r['sh_return'], 2)} | {f(r['L_close_pct_gdp'])} | {f(r['top_share'], 2)} | {f(r['throttled_share'], 2)} | {f(r['level_f_mean'], 2)} | {f(r['phi_nine_close'], 2)} | {r['binding']} |")
    o.append('')
o += ['## Checks by cell', '', '| situation | x | decade sums rel err | sources | stock | years at | share sum dev | breach share |', '|---|---|---|---|---|---|---|---|']
o += [f"| {i['situation']} | {i['x']} | {i['decade_sums_rel_err']:.1e} | {i['sources_identity_ok']} | {i['stock_identity_ok']} | {i['years_at_ok']} | {i['share_sum_max_dev']:.1e} | {i['breach_share']:.3f} |" for i in info['cells']]
open(f'{d}/tables.md', 'w').write('\n'.join(o) + '\n')
