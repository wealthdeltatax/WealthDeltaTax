"""456c: the tables of results/456c-gate-break-even/runs.csv: per arm and cell the mean over the three seeds, the seed range and a Wilson interval on the pooled paths for the shares. Usage: python -I results/456c-gate-break-even/tables.py DIR  (reads DIR/runs.csv, writes DIR/cells.csv and DIR/tables.md).
Tables the report quotes (each is in the study log, checked in the [dry]): 1 the reference cell (a x 34, 4.74), every arm: the promise, the nine, the Treasury draw; 2 the fund against F* and the release in the tail; 3 the gate's mechanics (shut years, reinstatement years, the S + L envelope against L);
4 over all 18 cells (cells stage): the arms against g0 and uncapped; 5 every cell, every arm (cells stage)."""
import sys, csv, math, collections

d = sys.argv[1]
R = list(csv.DictReader(open(f'{d}/runs.csv', newline='')))
f = lambda r, k: float(r[k]) if r.get(k, '') not in ('', None) else float('nan')
g = collections.defaultdict(list)
for r in R:
    g[(r['setting'], r['situation'], int(r['x']), float(r['R']))].append(r)
order = list(dict.fromkeys(r['setting'] for r in R))
mean = lambda rows, k: sum(f(r, k) for r in rows) / len(rows)
fmt = lambda v, n=0: '-' if v != v else (f'{v:,.{n}f}' if abs(v) < 1e12 else 'inf')
REF = ('a', 34, 4.74)


def wilson(p, n):
    p, z = p / 100.0, 1.96
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return 100 * (c - h), 100 * (c + h)


def share(rows, k):
    m = mean(rows, k)
    lo, hi = wilson(m, int(float(rows[0]['paths'])) * len(rows))
    sp = [f(r, k) for r in rows]
    return f'{m:.1f} ({lo:.1f} to {hi:.1f}; seeds {min(sp):.1f} to {max(sp):.1f})'


def cellrows(sit, x, Rr):
    return [(s, g[(s, sit, x, Rr)]) for s in order if (s, sit, x, Rr) in g]


def saved(rows, base):
    return float('nan') if base is None else mean(base, 'nine_median_by300') - mean(rows, 'nine_median_by300')


KEYS = ['gap_paths_pct_100', 'gap_paths_pct_300', 'ref_unpaid_paths_pct_300', 'gov_draw_paths_pct_300', 'claim_peak_gdp_p99_300', 'six_median_by300', 'nine_median_by300', 'nine_never_pct_by100', 'nine_never_pct_by300', 'reversal_years_mean_300', 'gate_shut_years_mean', 'reinst_years_mean',
        *[f'{k}_y{y}' for y in (30, 50, 100, 200, 300) for k in ('fs_p05', 'fs_p50', 'fs_p95', 'fm_p05', 'fm_p50', 'fm_p95', 'over1_pct', 'over2_pct', 'over3_pct')],
        'rel_years_mean', 'rel_years_p50_of_releasing', 'rel_by100_mean', 'rel_by100_p50', 'rel_start_year_p50', 'reinst_first_year_p50', 'reinst_paths_pct', 'after_cap_reinst_pct', 'after_cap_breach_pct', 'after_cap_draw_pct', 'before_cap_breach_pct', 'nine_done_paths_pct', 'fstar_at_nine_y100_p50', 'fstar_at_nine_y300_p50', 'fstar_at_nine_pos_pct',
        'fund_gdp_p50_y20', 'fund_gdp_p50_y50', 'fund_gdp_p50_y100', 'fund_gdp_p50_y300', 'idyD_gdp_p50_y20', 'idyD_gdp_p50_y50', 'idyD_gdp_p50_y100', 'idyD_gdp_p50_y300', 'over1_pct_y100', 'over2_pct_y100', 'over2_pct_y300', 'rel_mean', 'rel_p50', 'rel_p95', 'rel_paths_pct', 'rel_by20_p95', 'rel_by100_p95', 'env_sl_over_L_p50_y20', 'env_sl_over_L_p50_y100']
with open(f'{d}/cells.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['setting', 'situation', 'x', 'R', 'seeds'] + KEYS)
    for k, rows in g.items():
        w.writerow(list(k) + [len(rows)] + [mean(rows, c) if c in rows[0] else float('nan') for c in KEYS])

out = ['# 456c tables: the gate on the break-even fund and the late cap (mean of the three seeds; the fund S + L in % of GDP, median over paths, then mean over seeds)', '',
       'Seeds 20261118, 20261125, 20261201; 1,000 paths each; 300 years. Arms: g0 the plain gate; g1_cNNN the gate on the break-even fund at cover NNN/100 (L alone); g2_mNN g0 plus the late cap at margin NN/100; g3_mNN g1_c100 plus the late cap. Breach = the share of paths on which the replacement promise fails (political failure); never = the share not finishing within the horizon. '
       'Years saved = the nine\'s median year under the comparator less the arm\'s (positive = faster), the median taken over paths that finish by 300 and 301 for those that do not. F* = max(D - T, 0) / p from the council\'s own D, k 3, causal p, the same in every arm. Release = the cap\'s cumulative release (cap cut plus rebate), % GDP, per path. Shares carry a Wilson 95% interval on the pooled paths and the seed range.', '']
ref = cellrows(*REF)
base, g0 = dict(ref).get('uncapped'), dict(ref).get('g0')
out += ['## Table 1. The reference cell: situation a, x 34, fund return 4.74%, every arm', '',
        '| arm | breach by 100 | breach by 300 | refund unpaid % | Treasury draw % | draw p99 claim (% GDP) | six median | nine median | saved vs uncapped | saved vs g0 | never nine by 100 | never nine by 300 | reversal yrs |', '|' + '---|' * 13]
for s_, rows in ref:
    out.append(f'| {s_} | ' + ' | '.join([share(rows, 'gap_paths_pct_100'), share(rows, 'gap_paths_pct_300'), fmt(mean(rows, 'ref_unpaid_paths_pct_300'), 1), fmt(mean(rows, 'gov_draw_paths_pct_300'), 1), fmt(mean(rows, 'claim_peak_gdp_p99_300'), 2), fmt(mean(rows, 'six_median_by300'), 1), fmt(mean(rows, 'nine_median_by300'), 1),
                                           fmt(saved(rows, base), 1), fmt(saved(rows, g0), 1), share(rows, 'nine_never_pct_by100'), share(rows, 'nine_never_pct_by300'), fmt(mean(rows, 'reversal_years_mean_300'), 1)]) + ' |')
out += ['', 'Table 2. The fund against F* and the release in the tail, the reference cell', '', '| arm | fund y20 | y50 | y100 | y300 | F* y20 | y50 | y100 | y300 | paths over 1 x F* y100 % | over 2 x F* y100 % | over 2 x F* y300 % | release: paths that release % | mean | median | 95th pct | 95th pct by y20 | by y100 |', '|' + '---|' * 18]
for s_, rows in ref:
    out.append(f'| {s_} | ' + ' | '.join([fmt(mean(rows, f'fund_gdp_p50_y{y}')) for y in (20, 50, 100, 300)] + [fmt(mean(rows, f'idyD_gdp_p50_y{y}')) for y in (20, 50, 100, 300)] + [fmt(mean(rows, 'over1_pct_y100'), 1), fmt(mean(rows, 'over2_pct_y100'), 1), fmt(mean(rows, 'over2_pct_y300'), 1),
                                           fmt(mean(rows, 'rel_paths_pct'), 1), fmt(mean(rows, 'rel_mean'), 1), fmt(mean(rows, 'rel_p50'), 1), fmt(mean(rows, 'rel_p95'), 1), fmt(mean(rows, 'rel_by20_p95'), 1), fmt(mean(rows, 'rel_by100_p95'), 1)]) + ' |')
out += ['', 'Table 3. The gate\'s mechanics, the reference cell', '', '| arm | gate shut years (mean of 300) | council reinstatement years | S + L envelope over L envelope, median, y20 | y100 |', '|' + '---|' * 5]
for s_, rows in ref:
    out.append(f'| {s_} | ' + ' | '.join([fmt(mean(rows, 'gate_shut_years_mean'), 1), fmt(mean(rows, 'reinst_years_mean'), 1), fmt(mean(rows, 'env_sl_over_L_p50_y20'), 2), fmt(mean(rows, 'env_sl_over_L_p50_y100'), 2)]) + ' |')

out += ['', 'Table 6. Both horizons, the reference cell: the fund as % of GDP (5th / median / 95th percentile over paths) and as a multiple of F* (F* floored at 1% of GDP), years 30, 50, 100, 200, 300', '', '| arm | ' + ' | '.join(f'fund y{y}' for y in (30, 50, 100, 200, 300)) + ' | ' + ' | '.join(f'x F* y{y}' for y in (30, 50, 100, 200, 300)) + ' |', '|' + '---|' * 11]
for s_, rows in ref:
    out.append(f'| {s_} | ' + ' | '.join(' / '.join(fmt(mean(rows, f'fs_{q}_y{y}')) for q in ('p05', 'p50', 'p95')) for y in (30, 50, 100, 200, 300)) + ' | ' + ' | '.join(' / '.join(fmt(mean(rows, f'fm_{q}_y{y}'), 1) for q in ('p05', 'p50', 'p95')) for y in (30, 50, 100, 200, 300)) + ' |')
out += ['', 'Table 7. The share of paths with the fund above 1, 2 and 3 times F* (%), years 30, 50, 100, 200, 300, the reference cell', '', '| arm | ' + ' | '.join(f'y{y}: 1x / 2x / 3x' for y in (30, 50, 100, 200, 300)) + ' |', '|' + '---|' * 6]
for s_, rows in ref:
    out.append(f'| {s_} | ' + ' | '.join(' / '.join(fmt(mean(rows, f'over{m}_pct_y{y}'), 0) for m in (1, 2, 3)) for y in (30, 50, 100, 200, 300)) + ' |')
out += ['', 'Table 8. The late cap: what it releases and what follows, the reference cell (cap start = the first year it releases; paths that release only)', '',
        '| arm | paths that release % | cap starts (median year) | years of release (mean over all paths) | released by y100: mean | median | 95th pct | council first reversal (median year) | paths with a reversal % | after the cap: reversal % | breach % | Treasury draw % | breach before the cap % | nine done by 300 % | F* after the nine y100 | y300 (median) | paths with F* above 0.01% of GDP at y300 % |', '|' + '---|' * 17]
for s_, rows in ref:
    out.append(f'| {s_} | ' + ' | '.join([fmt(mean(rows, 'rel_paths_pct'), 1), fmt(mean(rows, 'rel_start_year_p50'), 0), fmt(mean(rows, 'rel_years_mean'), 1), fmt(mean(rows, 'rel_by100_mean'), 0), fmt(mean(rows, 'rel_by100_p50'), 0), fmt(mean(rows, 'rel_by100_p95'), 0), fmt(mean(rows, 'reinst_first_year_p50'), 0), fmt(mean(rows, 'reinst_paths_pct'), 1),
                                           fmt(mean(rows, 'after_cap_reinst_pct'), 1), fmt(mean(rows, 'after_cap_breach_pct'), 1), fmt(mean(rows, 'after_cap_draw_pct'), 1), fmt(mean(rows, 'before_cap_breach_pct'), 1), fmt(mean(rows, 'nine_done_paths_pct'), 1), fmt(mean(rows, 'fstar_at_nine_y100_p50'), 1), fmt(mean(rows, 'fstar_at_nine_y300_p50'), 1), fmt(mean(rows, 'fstar_at_nine_pos_pct'), 1)]) + ' |')

cells = [(sit, x, Rr) for sit in ('a', 'b') for x in (10, 34, 70) for Rr in (4.74, 3.5, 5.5)]
arms = [s_ for s_ in order if (s_, 'a', 10, 4.74) in g]
if arms:
    out += ['', 'Table 4. Over the 18 cells (mean of seeds): "ok" counts cells with breach by 300 at or under 1% and no unpaid refund; years saved against uncapped and against g0, median over cells', '',
            '| arm | cells ok of 18 (breach by 300) | cells ok by year 100 | breach by 300: min | median | max | breach by 100: median | max | Treasury draw %: max | never nine by 300: median | saved vs uncapped: median | saved vs g0: median | release 95th pct: max | reinstatement yrs: median |', '|' + '---|' * 14]
    med = lambda v: sorted(v)[len(v) // 2] if v else float('nan')
    for s_ in arms:
        rr = [(c, g[(s_,) + c]) for c in cells if (s_,) + c in g]
        br = sorted(mean(rows, 'gap_paths_pct_300') for _, rows in rr)
        ok = [c for c, rows in rr if mean(rows, 'gap_paths_pct_300') <= 1.0 and mean(rows, 'ref_unpaid_paths_pct_300') <= 0.0]
        sv, sg = [saved(rows, g.get(('uncapped',) + c)) for c, rows in rr], [saved(rows, g.get(('g0',) + c)) for c, rows in rr]
        ok100 = [c for c, rows in rr if mean(rows, 'gap_paths_pct_100') <= 1.0 and mean(rows, 'ref_unpaid_paths_pct_300') <= 0.0]
        out.append(f'| {s_} | {len(ok)} | {len(ok100)} | {br[0]:.1f} | {med(br):.1f} | {br[-1]:.1f} | {med(sorted(mean(rows, "gap_paths_pct_100") for _, rows in rr)):.1f} | {max(mean(rows, "gap_paths_pct_100") for _, rows in rr):.1f} | {max(mean(rows, "gov_draw_paths_pct_300") for _, rows in rr):.1f} | {med([mean(rows, "nine_never_pct_by300") for _, rows in rr]):.1f} | '
                   f'{fmt(med([v for v in sv if v == v]), 1)} | {fmt(med([v for v in sg if v == v]), 1)} | {fmt(max(mean(rows, "rel_p95") for _, rows in rr), 1)} | {fmt(med([mean(rows, "reinst_years_mean") for _, rows in rr]), 1)} |')
    for sit, x, Rr in ((s_, x_, r_) for s_ in ('a', 'b') for x_ in (10, 34, 70) for r_ in (4.74, 3.5, 5.5)):
        rows_ = cellrows(sit, x, Rr)
        if not rows_:
            continue
        base, g0 = dict(rows_).get('uncapped'), dict(rows_).get('g0')
        out += ['', f'## Table 5. Situation {sit}, x {x}, fund return {Rr}%', '', '| arm | fund y100 | F* y100 | breach by 100 | breach by 300 | nine median | saved vs uncapped | saved vs g0 | never nine by 300 | release: paths % | 95th pct | reinstatement yrs | refund unpaid % | Treasury draw % |', '|' + '---|' * 14]
        for s_, rows in rows_:
            out.append(f'| {s_} | ' + ' | '.join([fmt(mean(rows, 'fund_gdp_p50_y100')), fmt(mean(rows, 'idyD_gdp_p50_y100')), fmt(mean(rows, 'gap_paths_pct_100'), 1), share(rows, 'gap_paths_pct_300'), fmt(mean(rows, 'nine_median_by300'), 1), fmt(saved(rows, base), 1), fmt(saved(rows, g0), 1), share(rows, 'nine_never_pct_by300'),
                                                   fmt(mean(rows, 'rel_paths_pct'), 1), fmt(mean(rows, 'rel_p95'), 1), fmt(mean(rows, 'reinst_years_mean'), 1), fmt(mean(rows, 'ref_unpaid_paths_pct_300'), 1), fmt(mean(rows, 'gov_draw_paths_pct_300'), 1)]) + ' |')
open(f'{d}/tables.md', 'w').write('\n'.join(out) + '\n')
