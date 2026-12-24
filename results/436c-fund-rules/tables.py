"""436c: the tables of results/436c-fund-rules/runs.csv: per setting and cell the mean over the three seeds, with the seed range and a Wilson interval on the pooled paths for the two shares. Usage: python -I results/436c-fund-rules/tables.py DIR  (reads DIR/runs.csv, writes DIR/tables.md and DIR/cells.csv)."""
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


def wilson(p, n):
    p = p / 100.0
    z = 1.96
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return 100 * (c - h), 100 * (c + h)


def share(rows, k):
    m = mean(rows, k)
    n = int(float(rows[0]['paths'])) * len(rows)
    lo, hi = wilson(m, n)
    sp = [f(r, k) for r in rows]
    return f'{m:.1f} ({lo:.1f} to {hi:.1f}; seeds {min(sp):.1f} to {max(sp):.1f})'


KEYS = ['fund_gdp_p50_y50', 'fund_gdp_p50_y100', 'fund_gdp_p50_y200', 'fund_gdp_p50_y300', 'fund_base_pct_p50_y100', 'identity_gdp_p50_y100', 'identity_gdp_p50_y300', 'gap_paths_pct_100', 'gap_paths_pct_300', 'six_median_by300', 'six_never_pct_by300',
        'nine_median_by300', 'nine_never_pct_by100', 'nine_never_pct_by200', 'nine_never_pct_by300', 'gate_shut_years_pct_300', 'reversal_years_mean_300', 'cap_cut_cum_gdp_mean', 'ref_unpaid_paths_pct_300', 'gov_draw_paths_pct_300', 'claim_peak_gdp_p99_300',
        'w100_covered_rg_pct', 'w200_covered_rg_pct', 'w300_covered_rg_pct', 'w300_T_gdp_p50', 'w300_D_gdp_p50', 'w300_pF_rg_gdp_p50', 'w300_breakeven_F_rg_gdp_p50']
with open(f'{d}/cells.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['setting', 'situation', 'x', 'R', 'seeds'] + KEYS)
    for k, rows in g.items():
        w.writerow(list(k) + [len(rows)] + [mean(rows, c) for c in KEYS])
out = ['# 436c tables: fund rules side by side (mean of the seeds; the fund in % of GDP, S + L)', '',
       'Fund is S + L, % GDP, median over paths, then mean over seeds. Identity = max(D - (M1a + M1b), 0) / (r - g - 0.002), % GDP. Fund over asset base: fund / (40 x GDP). Shares in % of paths with a Wilson 95% interval on the pooled paths and the seed range. Breach: the political gap above 1% of GDP in a year (by year 100 / 300).', '']
for sit in ('a', 'b'):
    for x in (10, 34, 70):
        for Rr in (4.74, 3.5, 5.5):
            rows_ = [(s, g[(s, sit, x, Rr)]) for s in order if (s, sit, x, Rr) in g]
            if not rows_:
                continue
            out += [f'## Situation {sit}, x {x}, fund return {Rr}%', '', '| setting | fund y50 | y100 | y200 | y300 | y100 / asset base % | identity y100 | breach by 100 | breach by 300 | six median | nine median | never six | never nine by 100 | by 200 | by 300 | gate shut % yrs | reversal yrs | cap release (cum % GDP) | unpaid refund paths % | covered w300 (p = r - g) % |', '|' + '---|' * 20]
            for s, rows in rows_:
                out.append(f'| {s} | ' + ' | '.join([fmt(mean(rows, 'fund_gdp_p50_y50')), fmt(mean(rows, 'fund_gdp_p50_y100')), fmt(mean(rows, 'fund_gdp_p50_y200')), fmt(mean(rows, 'fund_gdp_p50_y300')), fmt(mean(rows, 'fund_base_pct_p50_y100'), 1), fmt(mean(rows, 'identity_gdp_p50_y100')),
                                                    fmt(mean(rows, 'gap_paths_pct_100'), 1), share(rows, 'gap_paths_pct_300'), fmt(mean(rows, 'six_median_by300'), 1), fmt(mean(rows, 'nine_median_by300'), 1), fmt(mean(rows, 'six_never_pct_by300'), 1), fmt(mean(rows, 'nine_never_pct_by100'), 1), fmt(mean(rows, 'nine_never_pct_by200'), 1),
                                                    share(rows, 'nine_never_pct_by300'), fmt(mean(rows, 'gate_shut_years_pct_300'), 1), fmt(mean(rows, 'reversal_years_mean_300'), 1), fmt(mean(rows, 'cap_cut_cum_gdp_mean'), 1), fmt(mean(rows, 'ref_unpaid_paths_pct_300'), 2), fmt(mean(rows, 'w300_covered_rg_pct'), 1)]) + ' |')
            out.append('')
open(f'{d}/tables.md', 'w').write('\n'.join(out) + '\n')
