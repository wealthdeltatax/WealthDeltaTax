"""444c S3: the tables of the report, from the merged stage 1 and stage 2 results (fund.csv at the three returns, block.csv at 4.74).
  python -I results/443c-beneficiary-envelope/tables.py --r474 DIR --r35 DIR --r55 DIR --out tables.md
Each DIR holds the merged `fund.csv` (and `block.csv` for --r474): the artifact `beneficiary-envelope-results` of a study run, read with .github/workflows/read.yml.
A cell = (rho, level, shape, x, situation); its funding figures are the mean over the seeds that ran (a failed cell-seed is listed and left out); the block's are the mean over three seeds (block.csv)."""
import argparse
import csv
from collections import defaultdict

ap = argparse.ArgumentParser()
ap.add_argument('--r474', required=True)
ap.add_argument('--r35', required=True)
ap.add_argument('--r55', required=True)
ap.add_argument('--out', default='tables.md')
A = ap.parse_args()

RHOS = ['0.0', '0.2', '0.4', '0.6', '0.8', '1.0']
LEVELS = ['L5', 'L8', 'L12', 'Lb']
LNAME = {'L5': '5%', 'L8': '8%', 'L12': '12%', 'Lb': '20% (cap lifted)'}
SHAPES = ['proportional', 'council_logistic']
XS = ['10', '34', '70']
CELL = ('rho', 'level', 'shape', 'x', 'situation')
IX = {k: i for i, k in enumerate(CELL)}


def fl(v):
    return float('nan') if v in ('', 'nan', None) else float(v)


def rd(p):
    return list(csv.DictReader(open(p, newline='')))


def mean(v):
    v = [x for x in v if x == x]
    return sum(v) / len(v) if v else float('nan')


def f1(v, d=1):
    return 'n/a' if v != v else f'{v:.{d}f}'


F = {4.74: rd(f'{A.r474}/fund.csv'), 3.5: rd(f'{A.r35}/fund.csv'), 5.5: rd(f'{A.r55}/fund.csv')}
B = rd(f'{A.r474}/block.csv')
OUT = []


def say(s=''):
    OUT.append(s)


def table(head, rows):
    say('| ' + ' | '.join(head) + ' |')
    say('|' + '|'.join('---' for _ in head) + '|')
    for r in rows:
        say('| ' + ' | '.join(str(c) for c in r) + ' |')
    say()


def cellmeans(rows, keys):
    g = defaultdict(list)
    for r in rows:
        if r.get('status') != 'failed':
            g[tuple(r[c] for c in CELL)].append(r)
    return {c: {k: mean([fl(r[k]) for r in rs]) for k in keys} | {'n': len(rs)} for c, rs in g.items()}


def sel(d, **kw):
    return [v for c, v in d.items() if all(c[IX[k]] == str(w) for k, w in kw.items())]


def failed_key(f):
    return sorted((r['rho'], r['level'], r['shape'], r['x'], r['situation'], r['seed']) for r in f if r.get('status') == 'failed')


say('## 0. What ran')
rows = []
for ret, f in F.items():
    bad = [r for r in f if r.get('status') == 'failed']
    rows.append([ret, len(f), len(f) - len(bad), len(bad), sorted(set(r['seed'] for r in bad)), sorted(set((r['shape'], r['situation']) for r in bad)), sorted(set(r['why'][:70] for r in bad))])
table(['return', 'cell-seeds', 'ran', 'failed', 'seeds failed', 'shape, situation', 'reason'], rows)
n_less = sum(1 for v in cellmeans(F[4.74], ['gap_paths_pct_100']).values() if v['n'] < 3)
say(f'The failed cell-seeds are the same at the three returns: {all(failed_key(F[k]) == failed_key(F[4.74]) for k in F)}. Cells with no seed left: {288 - len(cellmeans(F[4.74], ["gap_paths_pct_100"]))}. Cells run on fewer than three seeds: {n_less} of 288 (the failed ones are the proportional shape, situation a, levels 8, 12 and 20%: each of those cells lost one seed, so rests on two).')
say()

FK = ['gap_paths_pct_100', 'gap_paths_pct_300', 'ref_unpaid_paths_pct_100', 'ref_unpaid_paths_pct_300', 'six_never_pct', 'nine_never_pct', 'six_median_year', 'nine_median_year', 'fund_gdp_p50_y100', 'fund_gdp_p50_y300', 'w100_covered_rg_pct', 'w200_covered_rg_pct',
      'w300_covered_rg_pct', 'phi3_end_mean', 'D_gdp_p50_100', 'receipts_gdp_p50_100']
C = {ret: cellmeans(F[ret], FK) for ret in F}

say('## 1. The viable region (funding side)')
say('Viable = breach (`gap_paths_pct`, unmet replacement) at most 1% and no unpaid refunds (cell mean over the seeds that ran); the looser line is breach at most 5%.')
rows = []
for ret in (3.5, 4.74, 5.5):
    d = C[ret]
    n = len(d)
    v1 = sum(1 for v in d.values() if v['gap_paths_pct_100'] <= 1 and v['ref_unpaid_paths_pct_100'] == 0)
    v5 = sum(1 for v in d.values() if v['gap_paths_pct_100'] <= 5)
    v3 = sum(1 for v in d.values() if v['gap_paths_pct_300'] <= 1 and v['ref_unpaid_paths_pct_300'] == 0)
    rows.append([ret, n, f'{100 * v1 / n:.1f}%', f'{100 * v5 / n:.1f}%', f'{100 * v3 / n:.1f}%', f1(max(v['gap_paths_pct_100'] for v in d.values()), 2), f1(max(v['gap_paths_pct_300'] for v in d.values()), 2), f1(max(v['ref_unpaid_paths_pct_300'] for v in d.values()), 2)])
table(['return %', 'cells', 'viable y100', 'breach <= 5 y100', 'viable y300', 'max breach y100 %', 'max breach y300 %', 'max unpaid y300 %'], rows)
n5 = sum(1 for v in C[3.5].values() if v['gap_paths_pct_300'] > 5)
say(f'Cells above 5% breach at year 300, return 3.5: {n5} of {len(C[3.5])}; at 4.74: {sum(1 for v in C[4.74].values() if v["gap_paths_pct_300"] > 5)}.')
worst = sorted(((v['gap_paths_pct_300'], c) for c, v in C[3.5].items()), reverse=True)[:5]
say('Highest breach at year 300, return 3.5: ' + '; '.join(f'{b:.2f}% at rho {c[0]}, {c[1]}, {c[2]}, x {c[3]}, {c[4]}' for b, c in worst))
say()

say('## 2. The retired part (the six and the nine), return 4.74, mean over cells')
rows = []
for sit in ('a', 'b'):
    for r in RHOS:
        s = sel(C[4.74], rho=r, situation=sit)
        rows.append([sit, r, f1(mean([v['six_never_pct'] for v in s])), f1(mean([v['six_median_year'] for v in s]), 0), f1(mean([v['nine_never_pct'] for v in s])), f1(mean([v['nine_median_year'] for v in s]), 0), f1(mean([v['phi3_end_mean'] for v in s]), 3), f1(mean([v['D_gdp_p50_100'] for v in s]), 2), f1(mean([v['receipts_gdp_p50_100'] for v in s]), 2)])
table(['sit', 'rho', 'six never %', 'six median yr', 'nine never %', 'nine median yr (of those done)', 'phi of the three at the end', 'D % GDP y100 p50', 'receipts % GDP y100 p50'], rows)
say('By pace (all rho, level 8%, council shape):')
rows = []
for sit in ('a', 'b'):
    for x in XS:
        s = sel(C[4.74], level='L8', shape='council_logistic', x=x, situation=sit)
        rows.append([sit, x, f1(mean([v['six_never_pct'] for v in s])), f1(mean([v['six_median_year'] for v in s]), 0), f1(mean([v['nine_never_pct'] for v in s]))])
table(['sit', 'x', 'six never %', 'six median year', 'nine never %'], rows)

say('## 3. The combined-funding condition `T + (r - g) L >= D` (share of paths covered), return 4.74, mean over cells')
for yr in (100, 300):
    say(f'Year {yr}, by level and rho:')
    rows = [[LNAME[lv]] + [f1(mean([v[f'w{yr}_covered_rg_pct'] for v in sel(C[4.74], rho=r, level=lv)]), 0) for r in RHOS] for lv in LEVELS]
    table(['level'] + [f'rho {r}' for r in RHOS], rows)
say('Fund at year 100, % GDP, p50, by return and rho (mean over cells), and the share covered:')
rows = [[ret] + [f1(mean([v['fund_gdp_p50_y100'] for v in sel(C[ret], rho=r)]), 0) for r in RHOS] + [f1(mean([v['w100_covered_rg_pct'] for v in C[ret].values()]), 0), f1(mean([v['w300_covered_rg_pct'] for v in C[ret].values()]), 0)] for ret in (3.5, 4.74, 5.5)]
table(['return'] + [f'rho {r}' for r in RHOS] + ['covered y100 %', 'covered y300 %'], rows)

BK = [f'block_y{y}' for y in (1, 5, 10, 20, 30, 40, 50, 60, 75, 100)] + [f'block_hh_y{y}' for y in (30, 100)] + [f'floor_y{y}' for y in (1, 10, 30, 100)] + ['floor_max_diff_pts', 'floor_years_differ'] + \
     [f'l{n}_{k}' for n in (30, 40, 50) for k in ('reached_pct', 'never_stays_pct', 'first_p10', 'first_p50', 'first_p90', 'stay_p50', 'stay_p90', 'f_below_mean', 'f_after_mean', 's_max_p50', 's_max_p90')] + \
     ['floor_l50_reached_pct', 'floor_l50_first_p50', 'floor_l50_paths_first_differs_pct', 'gain_mean_y30', 'gain_mean_y100', 'gain_p10_y100', 'gain_p50_y100', 'gain_p90_y100', 'phi3_y100'] + \
     [f'mat{m}_{k}' for m in (0, 100, 250, 500, 1000, 2500) for k in ('y100', 'l50_reached_pct', 'l50_first_p50')]
g = defaultdict(list)
for r in B:
    g[tuple(r[c] for c in CELL)].append(r)
BC = {c: {k: mean([fl(r[k]) for r in rs]) for k in BK} for c, rs in g.items()}
P = lambda v: f1(100 * v)

say('## 4. The block (adults, individual unit, smoothed yearly bill, refunds counted), % of adults')
for lv in LEVELS:
    say(f'Level {LNAME[lv]}, situation a, mean over shapes and paces, by year and rho:')
    table(['year'] + [f'rho {r}' for r in RHOS], [[f'year {y}'] + [P(mean([v[f'block_y{y}'] for v in sel(BC, rho=r, level=lv, situation='a')])) for r in RHOS] for y in (1, 10, 30, 50, 100)])
say('Year 100 by shape and situation (levels 5 to 20, mean over paces), by rho:')
table(['shape', 'sit'] + [f'rho {r}' for r in RHOS], [[sh, sit] + [P(mean([v['block_y100'] for v in sel(BC, rho=r, shape=sh, situation=sit)])) for r in RHOS] for sh in SHAPES for sit in ('a', 'b')])
say('Year 100 at rho 1, situation a, by level:')
table(['shape'] + [LNAME[lv] for lv in LEVELS], [[sh] + [P(mean([v['block_y100'] for v in sel(BC, rho='1.0', level=lv, shape=sh, situation='a')])) for lv in LEVELS] for sh in SHAPES])
say(f'Adults against households (G1), mean over cells, year 30 / 100: adults {P(mean([v["block_y30"] for v in BC.values()]))} / {P(mean([v["block_y100"] for v in BC.values()]))}; households {P(mean([v["block_hh_y30"] for v in BC.values()]))} / {P(mean([v["block_hh_y100"] for v in BC.values()]))}.')
say()

say('## 5. The four time measures (line 0.5; council shape, level 8%, situation a), by pace and rho')
for x in XS:
    say(f'x = {x}:')
    rows = []
    for r in RHOS:
        v = sel(BC, rho=r, level='L8', shape='council_logistic', x=x, situation='a')[0]
        rows.append([r, f1(v['l50_reached_pct'], 0), f1(v['l50_first_p10'], 0), f1(v['l50_first_p50'], 0), f1(v['l50_first_p90'], 0), f1(v['l50_stay_p50'], 0), f1(v['l50_never_stays_pct'], 0), f1(v['l50_f_below_mean'], 2), f1(v['l50_s_max_p50'], 0)])
    table(['rho', 'reached %', 'first p10', 'first p50', 'first p90', 'stay p50', 'never stays %', 'share of years below', 'longest spell below p50'], rows)
say('Lines 0.3 / 0.4 / 0.5: first-year p50 and the share of paths that never stay (all cells, mean):')
rows = []
for sit in ('a', 'b'):
    for r in RHOS:
        s = sel(BC, rho=r, situation=sit)
        rows.append([sit, r] + [f'{f1(mean([v[f"l{n}_first_p50"] for v in s]), 0)} / {f1(mean([v[f"l{n}_never_stays_pct"] for v in s]), 0)}%' for n in (30, 40, 50)])
table(['sit', 'rho', 'line 0.3', 'line 0.4', 'line 0.5'], rows)
say('Median first year of line 0.5 by pace and shape (rho >= 0.2, levels 5, 8, 12):')
table(['shape', 'x', 'a', 'b'], [[sh, x] + [f1(mean([v['l50_first_p50'] for c, v in BC.items() if c[2] == sh and c[3] == x and c[4] == sit and c[0] != '0.0' and c[1] != 'Lb']), 0) for sit in ('a', 'b')] for sh in SHAPES for x in XS])

say('## 6. Benefit size and the materiality cut (year 100, mean over cells), share of adults who gain more than the cut, %')
table(['rho', 'cut 0', '100', '250', '500', '1000', '2500', 'gain p50, pounds an adult', 'p90'], [[r] + [P(mean([v[f'mat{m}_y100'] for v in sel(BC, rho=r)])) for m in (0, 100, 250, 500, 1000, 2500)] + [f1(mean([v['gain_p50_y100'] for v in sel(BC, rho=r)]), 0), f1(mean([v['gain_p90_y100'] for v in sel(BC, rho=r)]), 0)] for r in RHOS])
say('Line 0.5 first year at each cut, p50 (share of paths that reach it):')
table(['rho', 'cut 0', '100', '250', '500', '1000', '2500'], [[r] + [f1(mean([v[f'mat{m}_l50_first_p50'] for v in sel(BC, rho=r)]), 0) + ' (' + f1(mean([v[f'mat{m}_l50_reached_pct'] for v in sel(BC, rho=r)]), 0) + '%)' for m in (0, 100, 250, 500, 1000, 2500)] for r in RHOS])

say('## 7. The refunds-floored block (G12) against the headline')
rows = []
for r in RHOS:
    s = sel(BC, rho=r)
    rows.append([r, P(mean([v['floor_y1'] for v in s])), P(mean([v['block_y1'] for v in s])), P(mean([v['floor_y10'] for v in s])), P(mean([v['block_y10'] for v in s])), f1(mean([v['floor_max_diff_pts'] for v in s])), f1(mean([v['floor_years_differ'] for v in s]), 1), f1(mean([v['floor_l50_first_p50'] for v in s]), 0), f1(mean([v['l50_first_p50'] for v in s]), 0), f1(mean([v['floor_l50_paths_first_differs_pct'] for v in s]), 0)])
table(['rho', 'floored y1', 'headline y1', 'floored y10', 'headline y10', 'largest gap (points)', 'years that differ', 'floored first p50', 'headline first p50', 'paths whose first year differs %'], rows)

say('## 8. The open-loop map: where the block is below 0.5, and which direction moves it up')
low = sorted([(c, v) for c, v in BC.items() if v['block_y30'] < 0.5 or v['l50_reached_pct'] < 100], key=lambda cv: cv[1]['block_y30'])
say(f'Cells with the block under 0.5 at year 30, or line 0.5 not reached on every path: {len(low)} of {len(BC)}. Under 0.5 at year 100: {sum(1 for v in BC.values() if v["block_y100"] < 0.5)}. Line 0.5 never reached on any path: {sum(1 for v in BC.values() if v["l50_reached_pct"] == 0)}. Under 0.5 at year 1: {sum(1 for v in BC.values() if v["block_y1"] < 0.5)} (the first year has no relief yet).')
say()
say('Cells (any rho) under 0.5 at year 100, by (level, shape, x, situation): ' + '; '.join(sorted(f'{LNAME[k[0]]} {k[1]} x {k[2]} {k[3]}: {len(v)} rho values, block {P(min(w["block_y100"] for w in v))} to {P(max(w["block_y100"] for w in v))}' for k, v in {kk: [BC[c] for c in BC if c[1:] == kk and BC[c]["block_y100"] < 0.5] for kk in {c[1:] for c in BC if BC[c]["block_y100"] < 0.5}}.items())))
say()
table(['rho', 'level', 'shape', 'x', 'sit', 'block y10', 'y30', 'y100', 'reached 0.5 %', 'first p50'], [[c[0], LNAME[c[1]], c[2], c[3], c[4], P(v['block_y10']), P(v['block_y30']), P(v['block_y100']), f1(v['l50_reached_pct'], 0), f1(v['l50_first_p50'], 0)] for c, v in low[:25]])


def step(axis, order, key):
    out = []
    for c, v in BC.items():
        i = order.index(c[IX[axis]])
        if i + 1 < len(order):
            c2 = list(c)
            c2[IX[axis]] = order[i + 1]
            if tuple(c2) in BC:
                out.append(100 * (BC[tuple(c2)][key] - v[key]))
    return out


def swap(axis, a, b, key):
    out = []
    for c, v in BC.items():
        if c[IX[axis]] == a:
            c2 = list(c)
            c2[IX[axis]] = b
            out.append(100 * (BC[tuple(c2)][key] - v[key]))
    return out


say('One step on each axis, all else held: mean change in the block (points), the share of cells where it falls, the range:')
rows = []
for axis, order, label in (('rho', RHOS, 'rho + 0.2'), ('level', LEVELS, 'rate level up one (5, 8, 12, 20%)'), ('x', XS, 'pace x up one (10, 34, 70)')):
    for key in ('block_y10', 'block_y30', 'block_y100'):
        d = step(axis, order, key)
        rows.append([label, key, f1(mean(d)), f1(100 * sum(1 for x in d if x < -0.05) / len(d), 0) + '%', f1(min(d)), f1(max(d)), len(d)])
for label, axis, a, b in (('situation a to b', 'situation', 'a', 'b'), ('proportional to council shape', 'shape', 'proportional', 'council_logistic')):
    for key in ('block_y30', 'block_y100'):
        d = swap(axis, a, b, key)
        rows.append([label, key, f1(mean(d)), f1(100 * sum(1 for x in d if x < -0.05) / len(d), 0) + '%', f1(min(d)), f1(max(d)), len(d)])
table(['step', 'measure', 'mean change', 'cells where it falls', 'min', 'max', 'n'], rows)
say('Rate against rho jointly (council shape, x 34, situation a), block at year 30 / year 100, %:')
table(['level'] + [f'rho {r}' for r in RHOS], [[LNAME[lv]] + [f'{f1(100 * v["block_y30"], 0)} / {f1(100 * v["block_y100"], 0)}' for r in RHOS for v in sel(BC, rho=r, level=lv, shape='council_logistic', x='34', situation='a')] for lv in LEVELS])

say('## 9. Numbers for scoring the predictions')
for key in ('block_y100', 'block_y30'):
    d = step('rho', RHOS, key)
    say(f'P1 ({key}): rho steps with a fall of more than 10 points: {sum(1 for x in d if x < -10)} of {len(d)} ({100 * sum(1 for x in d if x < -10) / len(d):.1f}%); any fall: {sum(1 for x in d if x < -0.05)} ({100 * sum(1 for x in d if x < -0.05) / len(d):.1f}%).')
say('P2: rho 1, 12% proportional, year 100: ' + ', '.join(f'{c[4]} x {c[3]} {P(v["block_y100"])}' for c, v in BC.items() if c[0] == '1.0' and c[2] == 'proportional' and c[1] == 'L12') + '. At 5%: ' + P(min(v['block_y100'] for c, v in BC.items() if c[0] == '1.0' and c[1] == 'L5')) + ' to ' + P(max(v['block_y100'] for c, v in BC.items() if c[0] == '1.0' and c[1] == 'L5')) + '. 20% minus 12% at rho 1: ' + f1(mean(swap('level', 'L12', 'Lb', 'block_y100'))) + ' points mean.')
say(f'P3: lowest block at year 100 over all cells {P(min(v["block_y100"] for v in BC.values()))}%; at year 30 {P(min(v["block_y30"] for v in BC.values()))}%.')
rows = []
for x in XS:
    s = [v['l50_first_p50'] for c, v in BC.items() if c[3] == x and c[0] in ('0.4', '0.6', '0.8', '1.0') and c[4] == 'a' and c[1] != 'Lb']
    rows.append([x, f1(min(s), 0), f1(mean(s), 0), f1(max(s), 0)])
say('P4: first year of line 0.5 (p50), situation a, rho >= 0.4, levels 5 to 12, by x:')
table(['x', 'min', 'mean', 'max'], rows)
span = []
for c0 in {c[1:] for c in BC}:
    s = [BC[(r,) + c0]['l50_first_p50'] for r in RHOS[1:]]
    span.append(max(s) - min(s))
say(f'P5: spread of the median first year over rho 0.2 to 1 at a fixed (level, shape, x, situation): mean {f1(mean(span), 1)} years; share of cells under 10 years {f1(100 * sum(1 for x in span if x < 10) / len(span), 0)}%.')
rows = []
for sit in ('a', 'b'):
    s = [v for c, v in BC.items() if c[4] == sit and c[0] in ('0.4', '0.6', '0.8', '1.0') and c[1] in ('L8', 'L12')]
    rows.append([sit, f1(mean([v['l50_stay_p50'] - v['l50_first_p50'] for v in s]), 1), f1(mean([v['l50_never_stays_pct'] for v in s]), 1), f1(max(v['l50_never_stays_pct'] for v in s), 1)])
say('P6: stay minus first (p50 years) and the share of paths that never stay, rho >= 0.4, levels 8 and 12:')
table(['sit', 'stay - first', 'never stays % mean', 'max'], rows)
d = swap('situation', 'a', 'b', 'block_y100')
say(f'P9: situation b minus a at year 100: mean {f1(mean(d), 2)} points, range {f1(min(d), 1)} to {f1(max(d), 1)}; first year of line 0.5 a / b (rho >= 0.2): {f1(mean([v["l50_first_p50"] for c, v in BC.items() if c[4] == "a" and c[0] != "0.0"]), 0)} / {f1(mean([v["l50_first_p50"] for c, v in BC.items() if c[4] == "b" and c[0] != "0.0"]), 0)}.')
rows = []
for m in (100, 250, 500, 1000, 2500):
    dd = [100 * (v['block_y100'] - v[f'mat{m}_y100']) for v in BC.values()]
    rows.append([m, f1(mean(dd)), f1(max(dd))])
say('P10: the block at year 100 minus the block at each cut (points), mean and maximum over cells:')
table(['cut', 'mean', 'max'], rows)
dd = [100 * abs(v['block_y100'] - v['floor_y100']) for c, v in BC.items() if c[0] != '0.0']
say(f'P11: |headline - floored| at year 100, rho > 0: mean {f1(mean(dd), 3)}, max {f1(max(dd), 2)} points. The largest gap in any year (cell mean) {f1(mean([v["floor_max_diff_pts"] for v in BC.values()]), 2)} points; at rho 0 {f1(mean([v["floor_max_diff_pts"] for c, v in BC.items() if c[0] == "0.0"]), 2)}. See section 7 for the first year.')
open(A.out, 'w').write('\n'.join(OUT) + '\n')
print(f'wrote {A.out}: {len(OUT)} lines')
