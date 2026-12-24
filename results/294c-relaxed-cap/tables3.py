"""294c S3a tables: the decile table, the wealth erosion and the replacement times of the S2 schedules at x 10 and 20, by three seeds of 1,000 paths (mean of the seeds).
Reads cells_detail.jsonl and grid_detail.json of `run.py detail` from OUT; writes OUT/tables3.md and OUT/detail.csv.
Run: python -I results/294c-relaxed-cap/tables3.py OUT   (S3b, the high-tau_m job, is read with tables2.py: the same files)
Success = share of paths with no political failure; the 75% line is one column (success at that x against 0.75), not a filter. M2 is % of start-of-year wealth a year; M2 init on year-1 wealth. Labels: tau_m <= 1.0 taxation of gains, above 1.0 redistribution of wealth."""
import sys, os, json, collections, csv
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out3'
rows = [json.loads(l) for l in open(f'{OUT}/cells_detail.jsonl')] if os.path.exists(f'{OUT}/cells_detail.jsonl') else []
G = json.load(open(f'{OUT}/grid_detail.json')) if os.path.exists(f'{OUT}/grid_detail.json') else {}
f = lambda v, d=2: '' if v is None or (isinstance(v, float) and not np.isfinite(v)) else f'{v:.{d}f}'
ok = [r for r in rows if not r.get('error')]
grp = collections.defaultdict(list)
for r in ok:
    grp[(r['sit'], r['tau_m'], r['shape'], r.get('target_M2'), r['x'], r['p2'])].append(r)


def mean(rs, k):
    v = [r[k] for r in rs if r.get(k) is not None and np.isfinite(r[k])]
    return float(np.mean(v)) if v else None


keys = sorted(grp, key=lambda k: (k[0], k[1], k[2], k[3] or 99, k[4], k[5] or 0))
L = ['# 294c S3a tables', '', f"Commit {G.get('commit', '?')}, {G.get('cells', '?')} runs ({len(rows) - len(ok)} errors), seeds {G.get('seeds', '?')}, 1,000 paths each, {G.get('schedules', '?')} schedules. p2 = the phase-two multiplier (register or 1.0).", '']
L += ['## 1. Decile table (x 10, phase-two multiplier 1.0): M2 by decile (% of start-of-year wealth a year), share of the taxed rise taken, payers, wealth erosion', '',
      '| sit | tau_m | regime | schedule | M2 | M2 init | ' + ' | '.join(f'D{i}' for i in range(1, 11)) + ' | payers whose wealth falls (%) | D10 wealth/GDP 30 yr % | success | six (med) | nine (med) |', '|---|---:|---|---|---:|---:|' + '---:|' * 10 + '---:|---:|---:|---:|---:|']
for k in keys:
    sit, tm, shape, tg, x, p2 = k
    if x != 10 or p2 != 1.0:
        continue
    rs = grp[k]
    L.append(f"| {sit} | {tm:g} | {rs[0]['regime']} | {shape}{'' if tg is None else f' M2 {tg:g}'} | {f(mean(rs, 'M2_short'))} | {f(mean(rs, 'M2_on_initial_short'))} | " + ' | '.join(f(mean(rs, f'M2_dec{i}')) for i in range(1, 11))
             + f" | {f(mean(rs, 'payer_years_wealth_falls'), 1)} | {f(mean(rs, 'D10_wealth_gdp_change_30y_pct'), 1)} | {f(mean(rs, 'success'), 3)} | {f(mean(rs, 'years_six_median'), 1)} | {f(mean(rs, 'years_nine_median'), 1)} |")
L += ['', '## 2. Replacement times and the 75% line at x 10 and 20, both phase-two multipliers (political success at the x; "75%" = at or above)', '',
      '| sit | tau_m | schedule | x | p2 | success | 75% | six med | six p75 | nine med | nine p75 |', '|---|---:|---|---:|---|---:|---|---:|---:|---:|---:|']
for k in keys:
    sit, tm, shape, tg, x, p2 = k
    rs = grp[k]
    s = mean(rs, 'success')
    L.append(f"| {sit} | {tm:g} | {shape}{'' if tg is None else f' M2 {tg:g}'} | {x:g} | {'register' if p2 is None else p2} | {f(s, 3)} | {'' if s is None else ('yes' if s >= 0.75 else 'no')} | {f(mean(rs, 'years_six_median'), 1)} | {f(mean(rs, 'years_six_p75_all'), 1)} | {f(mean(rs, 'years_nine_median'), 1)} | {f(mean(rs, 'years_nine_p75_all'), 1)} |")
open(f'{OUT}/tables3.md', 'w').write('\n'.join(L) + '\n')
cols = sorted({c for r in ok for c in r})
with open(f'{OUT}/detail.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, cols)
    w.writeheader()
    w.writerows(ok)
print('\n'.join(L))
