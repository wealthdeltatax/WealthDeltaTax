"""338c tables: python results/338c-line-growth/tables.py DIR  (reads DIR/line_growth.json, writes DIR/tables.md)."""
import sys, json

d = json.load(open(f'{sys.argv[1]}/line_growth.json'))
C = d['cases']
pc = lambda v: 'n/a' if v is None else f'{100 * v:.2f}%'
o = [f"# 338c: persons against cohort (n = {d['n']}, seed {d['seed']}, commit {d['commit']})", '']
for sit in ('a', 'b'):
    ks = [f'{sit}/persons', f'{sit}/cohort']
    if any('failed' in C.get(k, {'failed': 1}) for k in ks):
        o += [f'## Situation {sit}: FAILED', '', *[f"`{k}`: {C.get(k, {}).get('failed', 'missing')}" for k in ks], '']
        continue
    P, K = (C[k] for k in ks)
    o += [f'## Situation {sit}', '', '| Measure | persons | cohort |', '|---|---:|---:|']
    yrs = [1, 10, 20, 30, 50, 75, 100]
    for y in yrs:
        o.append(f"| payer share, median, year {y} | {pc(P['payers_median'][y - 1])} | {pc(K['payers_median'][y - 1])} |")
    for lab, f in (('six: median year', 'six_median_year'), ('six: never finish', 'six_never'), ('nine: median year', 'nine_median_year'), ('nine: never finish', 'nine_never'), ('political failure (share of paths)', 'political_failure'), ('fund failure (share of paths)', 'fund_failure'), ('maj50 ever (share of paths)', 'maj50_ever')):
        g = (lambda v: 'n/a' if v is None else (f'{v:.1f}' if 'median' in f else pc(v)))
        o.append(f'| {lab} | {g(P[f])} | {g(K[f])} |')
    for y in ('10', '30', '100'):
        o.append(f"| maj50, share of paths, year {y} | {pc(P['maj50_by_year'].get(y))} | {pc(K['maj50_by_year'].get(y))} |")
    o += ['', f"Growth check on the mean-path walk (index {pc(P['index_growth'])}):", '', '| | persons | cohort |', '|---|---:|---:|', f"| aggregate growth, 100-year rate | {pc(P['growth']['agg_cagr'])} | {pc(K['growth']['agg_cagr'])} |"]
    for y in ('1', '10', '50', '100'):
        o.append(f"| aggregate growth, year {y} | {pc(P['growth']['agg_year'][y])} | {pc(K['growth']['agg_year'][y])} |")
    o += [f"| D1-D5 highest excess over aggregate, any year (pp) | {100 * P['growth']['d1_d5_max_over_agg_year']:.2f} | {100 * K['growth']['d1_d5_max_over_agg_year']:.2f} |",
          f"| lines above the aggregate over 100 years | {P['growth']['lines_over_agg_cagr']} | {K['growth']['lines_over_agg_cagr']} |", '', '| Line | persons 100-yr growth | cohort 100-yr growth |', '|---|---:|---:|']
    for i, lab in enumerate(P['growth']['labels'][:10]):
        o.append(f"| {lab} | {pc(P['growth']['line_cagr'][i])} | {pc(K['growth']['line_cagr'][i])} |")
    o.append('')
open(f'{sys.argv[1]}/tables.md', 'w').write('\n'.join(o))
print('\n'.join(o))
