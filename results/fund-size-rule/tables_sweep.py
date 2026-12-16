"""426c S3: tables_sweep.md from runs.csv of a sweep (the folder given as the argument): per cell and setting, the mean over seeds. Reads only."""
import sys, csv, json
from collections import defaultdict, Counter
d = sys.argv[1] if len(sys.argv) > 1 else 'out'
rows = list(csv.DictReader(open(f'{d}/runs.csv')))
g = defaultdict(list)
for r in rows:
    g[(r['situation'], int(r['x']), r['rule'], r['n'], r['h'], r['share'])].append(r)
num = lambda v: float(v) if v not in ('', 'None') else float('nan')
mean = lambda rs, k: sum(num(r[k]) for r in rs) / len(rs)
L = ['# 426c S3: the fund-size rule on the 14 council cells', '', 'Mean over seeds (500 paths each). fund = % of GDP at year 100; breach = share of paths with a breach; nine = median years to the nine; never = share of paths that never reach the nine.', '',
     '| sit | x | rule | 1-in-n | h | share | seeds | fund P50 | fund P90 | breach | six median | nine median | six never | nine never | binding by decade (1..10) |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
for k in sorted(g, key=lambda k: (k[0], k[1], k[2] != 'off', num(k[3]) if k[3] else 0, num(k[4]) if k[4] else 0, num(k[5]) if k[5] else 0)):
    rs = g[k]
    bind = ' '.join(Counter(r.get(f'dec{b}_binding', '') for r in rs).most_common(1)[0][0] or '-' for b in range(1, 11)) if k[2] == 'on' else ''
    L.append(f'| {k[0]} | {k[1]} | {k[2]} | {k[3]} | {k[4]} | {k[5]} | {len(rs)} | {mean(rs, "fund_y100_p50"):,.0f} | {mean(rs, "fund_y100_p90"):,.0f} | {100 * mean(rs, "breach"):.1f}% | {mean(rs, "six_median"):.0f} | {mean(rs, "nine_median"):.0f} | {100 * mean(rs, "six_never"):.1f}% | {100 * mean(rs, "nine_never"):.1f}% | {bind} |')
open(f'{d}/tables_sweep.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
