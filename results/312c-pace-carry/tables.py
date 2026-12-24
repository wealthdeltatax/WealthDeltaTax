"""312c tables from OUT/cells.jsonl (three seeds of 200 paths a cell, pooled), checks.json and meta.json: writes OUT/tables.md and OUT/cells.csv. Run: python -I results/312c-pace-carry/tables.py OUT
Years are from the start year (the fill year counts 1); never = not complete within the horizon (100 years); median and P90 count never as infinity. Fund failure is any unpaid refund or running cost in the 100 years (`insolvent_year`);
refund and cost are the two parts (a path can have both). Political failure: a year with revenue replaced unmet. Smoothness: the largest difference between neighbouring paces of the grid x 14 to 24 (steps 0.5 and the added points),
in percentage points of paths, per situation and levy; a step above 2 points is listed."""
import sys, os, json, csv, collections
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
M = json.load(open(f'{OUT}/meta.json')) if os.path.exists(f'{OUT}/meta.json') else {}
CK = json.load(open(f'{OUT}/checks.json')) if os.path.exists(f'{OUT}/checks.json') else {}
recs = [json.loads(l) for l in open(f'{OUT}/cells.jsonl')]
bad = [r for r in recs if 'error' in r]
grp = collections.defaultdict(list)
for r in recs:
    if 'error' not in r:
        c = r['cell']
        grp[c['sit'], c['levy'], c['lever'], c['x'], c['carry']].append(r)
A = lambda rs, k: np.array([np.nan if v is None else v for r in rs for v in r[k]], float)
pc_ = lambda v: f'{100 * v:.1f}%'


def q(v, p):
    z = np.percentile(np.where(np.isfinite(v), v, np.inf), p, method='higher')
    return 'never' if not np.isfinite(z) else f'{z:.0f}'


def stat(rs):
    y6, y9 = A(rs, 'y6'), A(rs, 'y9')
    return dict(n=len(y6), m6=q(y6, 50), p6=q(y6, 90), nv6=1 - np.isfinite(y6).mean(), m9=q(y9, 50), nv9=1 - np.isfinite(y9).mean(), fund=(np.nan_to_num(A(rs, 'insolvent')) > 0).mean(),
                refund=(np.nan_to_num(A(rs, 'refund_unpaid')) > 0).mean(), cost=(np.nan_to_num(A(rs, 'cost_unpaid')) > 0).mean(), pol=(np.nan_to_num(A(rs, 'pol_years')) > 0).mean())


S = {k: stat(v) for k, v in grp.items()}
LV = {'const': 'constant levy 2.82% of GDP', 'N3': 'tranche levy, net N 3', 'N1': 'tranche levy, net N 1'}
L = ['# 312c tables: the pace carry (off against on)', '',
     f"Brief 312c, commit `{M.get('commit', '?')}`, seeds {M.get('seeds', '?')} of {M.get('paths', '?')} paths (pooled), horizon {M.get('horizon', '?')} years, {M.get('runs', len(recs))} runs ({len(bad)} errors). The 268c council, central schedule, end threshold GBP 150,000, "
     'scenario none. `on` hands the unused part of a year\'s step to the next tax of the six the same year; `off` is the rule as it was. Nothing here changes a default.', '',
     '## 0. Checks before the study (first 1,000 paths, 100 years)', '', '| situation | carry key absent vs off: differences | political failures | fund failures | 268c stored | match | on against off at 1/x an integer (x 10, 20, 25): record fields that differ; paths whose six time differs |', '|---|---:|---:|---:|---|---|---|']
for sit, v in CK.items():
    L.append(f"| {sit} | {v['off_differences']} | {v['political']} | {v['fund']} | {v['stored'][0]} and {v['stored'][1]} | {v['same_as_268c']} | {v['integer_reciprocal']}; {v.get('int_paths_y6')} |")
if bad:
    L += ['', '## Errors', ''] + [f"- {r['cell']['val']} {r['cell']['sit']} seed {r['seed']}: {r['error']}" for r in bad]
cell_ = lambda d: f"{d['m6']} / {d['p6']} / {pc_(d['nv6'])} | {d['m9']} / {pc_(d['nv9'])} | {pc_(d['fund'])} ({pc_(d['refund'])} / {pc_(d['cost'])}) | {pc_(d['pol'])}"
HD = '| x | off: six median / P90 / never | off: nine median / never | off: fund failure (refund / cost) | off: political | on: six median / P90 / never | on: nine median / never | on: fund failure (refund / cost) | on: political |'
SEP = '|---:|---|---|---|---:|---|---|---|---:|'
L += ['', 'The last column is informational: the first tax of the six starts part replaced in the central schedule, so its first year has a remainder to carry even where 1/x is an integer; `on` equals `off` from a zero start (unit test).', '', '## 1. The pace grid, off beside on', '']
for sit in ('a', 'b'):
    for lv in ('const', 'N3'):
        xs = sorted({k[3] for k in S if k[:2] == (sit, lv)})
        L += [f'### Situation {sit}, {LV[lv]}', '', HD, SEP]
        for x in xs:
            if (sit, lv, 'grid', x, False) in S and (sit, lv, 'grid', x, True) in S:
                L.append(f"| {x:g} | {cell_(S[sit, lv, 'grid', x, False])} | {cell_(S[sit, lv, 'grid', x, True])} |")
        L.append('')
L += ['## 2. Smoothness in x: the largest step between neighbouring paces', '',
      '| situation | levy | rule | largest step in fund failure (points), between x | largest step in political failure (points), between x | steps above 2 points (fund or political) |', '|---|---|---|---|---|---|']
for sit in ('a', 'b'):
    for lv in ('const', 'N3'):
        xs = sorted({k[3] for k in S if k[:3] == (sit, lv, 'grid')})
        for carry in (False, True):
            best = {}
            big = []
            for key in ('fund', 'pol'):
                d = [(abs(S[sit, lv, 'grid', b, carry][key] - S[sit, lv, 'grid', a, carry][key]) * 100, a, b) for a, b in zip(xs, xs[1:]) if (sit, lv, 'grid', a, carry) in S and (sit, lv, 'grid', b, carry) in S]
                best[key] = max(d) if d else (float('nan'), 0, 0)
                big += [f'{key} {s:.1f} ({a:g} to {b:g})' for s, a, b in d if s > 2.0]
            L.append(f"| {sit} | {LV[lv]} | {'on' if carry else 'off'} | {best['fund'][0]:.1f} ({best['fund'][1]:g} to {best['fund'][2]:g}) | {best['pol'][0]:.1f} ({best['pol'][1]:g} to {best['pol'][2]:g}) | {'; '.join(big) or 'none'} |")
L += ['', '## 3. The headline paces of earlier studies, off beside on', '', '299c: base pace x 18.6 (a) and 39.8 (b), tranche N 1 (interpolated, not re-solved). 301c: the 75% line (a), N 3, pace 22.7. 268c: x_used 23.7 (a) and 49.4 (b), constant levy.', '',
      '| situation | levy | x | rule | six median / P90 / never | nine median / never | fund failure (refund / cost) | political |', '|---|---|---:|---|---|---|---|---:|']
for k in sorted(S):
    if k[2] == 'extra':
        d = S[k]
        L.append(f"| {k[0]} | {LV[k[1]]} | {k[3]:g} | {'on' if k[4] else 'off'} | {d['m6']} / {d['p6']} / {pc_(d['nv6'])} | {d['m9']} / {pc_(d['nv9'])} | {pc_(d['fund'])} ({pc_(d['refund'])} / {pc_(d['cost'])}) | {pc_(d['pol'])} |")
open(f'{OUT}/tables.md', 'w').write('\n'.join(L) + '\n')
with open(f'{OUT}/cells.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['sit', 'levy', 'kind', 'x', 'carry', 'paths', 'six_med', 'six_p90', 'six_never', 'nine_med', 'nine_never', 'fund', 'refund', 'cost', 'political'])
    for k, d in sorted(S.items()):
        w.writerow([*k, d['n'], d['m6'], d['p6'], round(d['nv6'], 4), d['m9'], round(d['nv9'], 4), round(d['fund'], 4), round(d['refund'], 4), round(d['cost'], 4), round(d['pol'], 4)])
print('\n'.join(L))
