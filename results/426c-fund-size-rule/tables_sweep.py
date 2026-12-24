"""426c S3: tables_sweep.md from runs.csv of a sweep (the folder given as the argument): per cell and arm, the mean over seeds. Reads only. Three tables: the outcomes, the diagnostics (which promise fails) and the fund against the provisions by decade."""
import sys, csv
from collections import defaultdict, Counter
d = sys.argv[1] if len(sys.argv) > 1 else 'out'
rows = list(csv.DictReader(open(f'{d}/runs.csv')))
g = defaultdict(list)
for r in rows:
    g[(r['situation'], int(r['x']), r['rule'], r.get('basis', ''), r['n'], r['h'], r['share'])].append(r)
DEC = [b for b in range(1, 11) if f'dec{b}_ge_a' in rows[0]]                      # a smoke run has fewer decades
num = lambda v: float(v) if v not in ('', 'None') else float('nan')
mean = lambda rs, k: sum(num(r[k]) for r in rs) / len(rs)
key = lambda k: (k[0], k[1], k[2] != 'off', k[3], num(k[4]) if k[4] else 0, num(k[5]) if k[5] else 0, num(k[6]) if k[6] else 0)
arm = lambda k: 'none' if k[2] == 'off' else f'{k[3]} 1-in-{k[4]} {k[5]}y s{k[6]}'
L = ['# 426c S3: the fund-size rule on the 14 council cells, the unconstrained council beside', '', 'Mean over seeds (500 paths each). fund = % of GDP at year 100; breach = share of paths with a political shortfall (the replacement not raised); nine = median years to the nine; never = share of paths that never reach it. `none` is the unconstrained council.', '',
     '## Outcomes', '', '| sit | x | arm | seeds | fund P50 | fund P90 | breach | six median | nine median | six never | nine never | binding by decade (1..10) |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
for k in sorted(g, key=key):
    rs = g[k]
    bind = ' '.join(Counter(r.get(f'dec{b}_binding', '') for r in rs).most_common(1)[0][0] or '-' for b in DEC) if k[2] == 'on' else ''
    L.append(f'| {k[0]} | {k[1]} | {arm(k)} | {len(rs)} | {mean(rs, "fund_y100_p50"):,.0f} | {mean(rs, "fund_y100_p90"):,.0f} | {100 * mean(rs, "breach"):.1f}% | {mean(rs, "six_median"):.0f} | {mean(rs, "nine_median"):.0f} | {100 * mean(rs, "six_never"):.1f}% | {100 * mean(rs, "nine_never"):.1f}% | {bind} |')
L += ['', '## Diagnostics: which promise fails', '', 'Political shortfall = the replacement not raised (ever = share of paths, annual = share of path-years above the breach line, cum = mean cumulative gap, % of GDP-years). Unpaid refunds and unpaid costs after S and L: paths = share of paths with any, peak = the median path\'s peak, cum = mean cumulative (% of GDP-years). L backstop = mean years L backstops S.', '',
      '| sit | x | arm | political ever | annual | cum | refund unpaid paths | peak | cum | cost unpaid paths | peak | cum | L backstop years |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
for k in sorted(g, key=key):
    rs = g[k]
    L.append(f'| {k[0]} | {k[1]} | {arm(k)} | {100 * mean(rs, "breach"):.1f}% | {100 * mean(rs, "pol_annual"):.1f}% | {mean(rs, "pol_cum"):,.0f} | {100 * mean(rs, "ref_unpaid_paths"):.1f}% | {mean(rs, "ref_unpaid_peak"):.2f} | {mean(rs, "ref_unpaid_cum"):.2f} | {100 * mean(rs, "cost_unpaid_paths"):.1f}% | {mean(rs, "cost_unpaid_peak"):.2f} | {mean(rs, "cost_unpaid_cum"):.2f} | {mean(rs, "l_backstop_years"):.1f} |')
L += ['', '## The fund against the accrued provisions (a) and the refund-and-stress requirement (T0), by decade', '', 'Share of path-years in each decade (1..10) in which the fund (S + L) is at least a, and at least T0 (a + b + stress at the arm\'s confidence and horizon, 1-in-20 and 1 year for `none`; no commitment).', '',
      '| sit | x | arm | fund >= a, decades 1..10 | fund >= T0, decades 1..10 |', '|---|---|---|---|---|']
for k in sorted(g, key=key):
    rs = g[k]
    L.append(f'| {k[0]} | {k[1]} | {arm(k)} | {" ".join(f"{100 * mean(rs, f"dec{b}_ge_a"):.0f}" for b in DEC)} | {" ".join(f"{100 * mean(rs, f"dec{b}_ge_T0"):.0f}" for b in DEC)} |')
open(f'{d}/tables_sweep.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
