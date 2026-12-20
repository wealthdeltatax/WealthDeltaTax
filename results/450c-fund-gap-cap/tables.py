"""450c: the tables of results/450c-fund-gap-cap/runs.csv: per setting and cell the mean over the three seeds, the seed range and a Wilson interval on the pooled paths for the shares. Usage: python -I results/450c-fund-gap-cap/tables.py DIR  (reads DIR/runs.csv, writes DIR/cells.csv and DIR/tables.md).
Tables the report quotes (each is in the study log, checked in the [dry]): 1 the reference cell (a x 34, 4.74) with every setting; 2 the early drain (fund at years 5, 10, 20, release by year 20) in the same cell; 3 the council's D against M1d and F* from each; 4 the margin sweep over all 18 cells;
5 the cost and benefit per cell (years saved on the nine against uncapped, release, reversals); 6 every full cell, every full setting."""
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
FULL = ['uncapped', 'cap5', 'cap5safe', 'gate_t100_m25_step', 'gap_m0', 'gap_m25', 'gap_m50', 'gap_m100']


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


KEYS = ['fund_gdp_p50_y5', 'fund_gdp_p50_y10', 'fund_gdp_p50_y20', 'fund_gdp_p50_y50', 'fund_gdp_p50_y100', 'fund_gdp_p50_y200', 'fund_gdp_p50_y300', 'identity_gdp_p50_y100', 'idyD_gdp_p50_y100', 'gapF_gdp_p50_y100', 'fund_over_gapF_p50_y100', 'D_y_vs_M1d_p50_y100',
        'gap_paths_pct_100', 'gap_paths_pct_300', 'six_median_by300', 'six_never_pct_by300', 'nine_median_by300', 'nine_never_pct_by100', 'nine_never_pct_by300', 'gate_shut_years_pct_300', 'reversal_years_mean_300', 'cap_cut_cum20_gdp_mean', 'cap_cut_cum_gdp_mean',
        'cap_bound_paths_pct', 'cap_bound_year_p50', 'cap_skipped_years_mean', 'ref_unpaid_paths_pct_300', 'gov_draw_paths_pct_300', 'claim_peak_gdp_p99_300', 'w100_covered_rg_pct', 'w300_covered_rg_pct']
with open(f'{d}/cells.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['setting', 'situation', 'x', 'R', 'seeds'] + KEYS)
    for k, rows in g.items():
        w.writerow(list(k) + [len(rows)] + [mean(rows, c) for c in KEYS])

out = ['# 450c tables: the fund cap that follows the residual gap (mean of the three seeds; the fund S + L in % of GDP, median over paths, then mean over seeds)', '',
       'Seeds 20261118, 20261125, 20261201; 1,000 paths each; 300 years. Fund = S + L. Breach = the share of paths on which the replacement promise fails (political failure). Never = the share not finishing within the horizon. Years saved = the nine\'s median year under uncapped less the setting\'s (positive = faster). '
       'Release = the cap\'s cumulative release into replacement, % GDP, mean over paths. Bound = share of paths the cap ever bound on. F* (gapF) = the cap\'s own break-even fund, from the council\'s D, k 3, causal p. Identity = 436c\'s, from M1d, year t+1 growth. Shares carry a Wilson 95% interval on the pooled paths and the seed range.', '']

# 1 and 2: the reference cell
ref = cellrows(*REF)
base = dict(ref).get('uncapped')
out += ['## Table 1. The reference cell: situation a, x 34, fund return 4.74%, every setting', '',
        '| setting | fund y100 | y300 | F* y100 | fund / F* y100 | identity y100 | breach by 100 | breach by 300 | six median | nine median | years saved | never nine by 300 | bound % | reversal yrs | refund unpaid % | Treasury draw % | covered y100 % |', '|' + '---|' * 17]
for s, rows in ref:
    out.append(f'| {s} | ' + ' | '.join([fmt(mean(rows, 'fund_gdp_p50_y100')), fmt(mean(rows, 'fund_gdp_p50_y300')), fmt(mean(rows, 'gapF_gdp_p50_y100')) if s.startswith('gap') else '-', fmt(mean(rows, 'fund_over_gapF_p50_y100'), 2) if s.startswith('gap') else '-',
                                           fmt(mean(rows, 'identity_gdp_p50_y100')), share(rows, 'gap_paths_pct_100'), share(rows, 'gap_paths_pct_300'), fmt(mean(rows, 'six_median_by300'), 1), fmt(mean(rows, 'nine_median_by300'), 1), fmt(saved(rows, base), 1), share(rows, 'nine_never_pct_by300'),
                                           fmt(mean(rows, 'cap_bound_paths_pct'), 1), fmt(mean(rows, 'reversal_years_mean_300'), 1), fmt(mean(rows, 'ref_unpaid_paths_pct_300'), 1), fmt(mean(rows, 'gov_draw_paths_pct_300'), 1), fmt(mean(rows, 'w100_covered_rg_pct'), 1)]) + ' |')
out += ['', '## Table 2. The early drain, the reference cell: the fund before the taxes are retired', '', '| setting | fund y5 | y10 | y20 | y50 | release by y20 | release in all | cap first binds (median year) | cap skipped yrs (reversal) |', '|' + '---|' * 9]
for s, rows in ref:
    out.append(f'| {s} | ' + ' | '.join([fmt(mean(rows, f'fund_gdp_p50_y{y}'), 1) for y in (5, 10, 20, 50)] + [fmt(mean(rows, 'cap_cut_cum20_gdp_mean'), 1), fmt(mean(rows, 'cap_cut_cum_gdp_mean'), 1), fmt(mean(rows, 'cap_bound_year_p50'), 0), fmt(mean(rows, 'cap_skipped_years_mean'), 1)]) + ' |')
out += ['', '## Table 3. The council\'s D against the revenue record M1d, the reference cell (S1 ruling 1)', '',
        '| setting | D less M1d, median, y100 (% GDP) | F* from D (k 3, causal) y50 | y100 | y200 | identity from M1d y100 | y300 |', '|' + '---|' * 7]
for s, rows in ref:
    out.append(f'| {s} | ' + ' | '.join([fmt(mean(rows, 'D_y_vs_M1d_p50_y100'), 2), fmt(mean(rows, 'idyD_gdp_p50_y50')), fmt(mean(rows, 'idyD_gdp_p50_y100')), fmt(mean(rows, 'idyD_gdp_p50_y200')), fmt(mean(rows, 'identity_gdp_p50_y100')), fmt(mean(rows, 'identity_gdp_p50_y300'))]) + ' |')

# 4: margin sweep over all 18 cells
out += ['', '## Table 4. The margin sweep over all 18 cells (mean of seeds): breach by 300 / fund y100 / years saved on the nine; "ok" counts cells with breach by 300 at or under 1% and no unpaid refund', '',
        '| setting | cells ok of 18 | cells ok at x 34 and 70 | breach by 300: min | median | max | never nine by 300: median | years saved: median | release in all: median |', '|' + '---|' * 9]
cells = [(sit, x, Rr) for sit in ('a', 'b') for x in (10, 34, 70) for Rr in (4.74, 3.5, 5.5)]
for s in FULL:
    rr = [(c, g[(s,) + c]) for c in cells if (s,) + c in g]
    if not rr:
        continue
    br = sorted(mean(rows, 'gap_paths_pct_300') for _, rows in rr)
    ok = [c for c, rows in rr if mean(rows, 'gap_paths_pct_300') <= 1.0 and mean(rows, 'ref_unpaid_paths_pct_300') <= 0.0]
    med = lambda v: sorted(v)[len(v) // 2]
    sv = [saved(rows, g.get(('uncapped',) + c)) for c, rows in rr]
    out.append(f'| {s} | {len(ok)} | {len([c for c in ok if c[1] != 10])} | {br[0]:.1f} | {med(br):.1f} | {br[-1]:.1f} | {med([mean(rows, "nine_never_pct_by300") for _, rows in rr]):.1f} | {fmt(med([v for v in sv if v == v] or [float("nan")]), 1)} | {fmt(med([mean(rows, "cap_cut_cum_gdp_mean") for _, rows in rr]), 1)} |')

# 5 and 6: every full cell


for sit in ('a', 'b'):
    for x in (10, 34, 70):
        for Rr in (4.74, 3.5, 5.5):
            rows_ = [(s, rows) for s, rows in cellrows(sit, x, Rr) if s in FULL]
            if not rows_:
                continue
            base = dict(rows_).get('uncapped')
            out += ['', f'## Table 5/6. Situation {sit}, x {x}, fund return {Rr}%', '', '| setting | fund y10 | y20 | y100 | y300 | F* y100 | fund / F* y100 | breach by 100 | breach by 300 | six median | nine median | years saved | never nine by 300 | release y20 | release in all | bound % | reversal yrs | refund unpaid % | Treasury draw % |', '|' + '---|' * 19]
            for s, rows in rows_:
                gp = s.startswith('gap')
                out.append(f'| {s} | ' + ' | '.join([fmt(mean(rows, 'fund_gdp_p50_y10'), 1), fmt(mean(rows, 'fund_gdp_p50_y20'), 1), fmt(mean(rows, 'fund_gdp_p50_y100')), fmt(mean(rows, 'fund_gdp_p50_y300')), fmt(mean(rows, 'gapF_gdp_p50_y100')) if gp else '-', fmt(mean(rows, 'fund_over_gapF_p50_y100'), 2) if gp else '-',
                                                       fmt(mean(rows, 'gap_paths_pct_100'), 1), share(rows, 'gap_paths_pct_300'), fmt(mean(rows, 'six_median_by300'), 1), fmt(mean(rows, 'nine_median_by300'), 1), fmt(saved(rows, base), 1), share(rows, 'nine_never_pct_by300'),
                                                       fmt(mean(rows, 'cap_cut_cum20_gdp_mean'), 1), fmt(mean(rows, 'cap_cut_cum_gdp_mean'), 1), fmt(mean(rows, 'cap_bound_paths_pct'), 1), fmt(mean(rows, 'reversal_years_mean_300'), 1), fmt(mean(rows, 'ref_unpaid_paths_pct_300'), 1), fmt(mean(rows, 'gov_draw_paths_pct_300'), 1)]) + ' |')
open(f'{d}/tables.md', 'w').write('\n'.join(out) + '\n')
