"""431c S3: tables from runs.csv: per setting and pace, the mean over the 14 cells' seeds and the worst cell, the four outcome groups; then by situation and by scenario for the main settings at tolerance 1.00. Usage: python -I results/431c-architecture/tables.py DIR"""
import sys, csv
from collections import defaultdict

d = sys.argv[1]
rows = list(csv.DictReader(open(f'{d}/runs.csv', newline='')))
num = lambda v: float(v) if v not in ('', None) else None
GROUPS = {
    '1 Refund payment (years 1 to 100)': ['ref_fund_share_pct_100', 'ref_unpaid_paths_pct_100', 'ref_unpaid_max_gdp_p99_100', 'gov_draw_paths_pct_100', 'gov_draw_cum_gdp_p99_100', 'claim_peak_gdp_p50_100', 'claim_peak_gdp_p99_100', 'claim_peak_over_fund_p90_100', 'claim_end_gdp_mean_100'],
    '1 Refund payment (years 1 to 300)': ['ref_unpaid_paths_pct_300', 'gov_draw_cum_gdp_p99_300', 'claim_peak_gdp_p99_300', 'claim_end_gdp_mean_300', 'claim_end_gdp_p99_300'],
    '2 Refund solvency': ['fund_below_capital_years_pct_100', 'fund_below_capital_spell_p90_100', 'recovery_years_p50', 'recovery_never_pct'],
    '3 Replacement stability (years 1 to 100)': ['gap_paths_pct_100', 'gap_years_mean_100', 'gap_spell_p90_100', 'gap_cum_gdp_p99_100', 'paused_years_mean_100', 'reversal_years_mean_100', 'gate_shut_years_pct_100', 'take_vol_pp_100', 'gap_paths_pct_300'],
    'Pace of replacement': ['six_median_year', 'six_never_pct', 'nine_median_year', 'nine_never_pct'],
    '4 Fund scale': ['fund_gdp_p50_100', 'fund_peak_gdp_p90_100', 'fund_gdp_p50_300', 'return_income_over_fund_p50_100', 'draw_rate_pct_p50_100', 'return_after_cost_pct_100', 'D_gdp_p50_100', 'receipts_gdp_p50_100', 'endow_gdp_p50_100'],
}
WORSE_LOW = ('ref_fund_share_pct_100', 'six_median_year_', 'receipts_gdp_p50_100')


def table(title, keys, by, cols, stat):
    out = [f'\n### {title}', '| ' + ' | '.join(list(by) + cols) + ' |', '|' + '---|' * (len(by) + len(cols))]
    for k, rs in keys:
        cells = []
        for c in cols:
            v = [num(r[c]) for r in rs if num(r[c]) is not None]
            cells.append('' if not v else f'{stat(c, rs, v):.4g}')
        out.append('| ' + ' | '.join([str(z) for z in k] + cells) + ' |')
    return out


def group(rs, by):
    g = defaultdict(list)
    for r in rs:
        g[tuple(r[k] for k in by)].append(r)
    return list(g.items())


mean = lambda c, rs, v: sum(v) / len(v)


def worst(c, rs, v):
    """The worst cell's mean over seeds."""
    cells = group([r for r in rs if num(r[c]) is not None], ('situation', 'scenario'))
    m = [sum(num(r[c]) for r in x) / len(x) for _, x in cells]
    return min(m) if c in WORSE_LOW else max(m)


main_ = [r for r in rows if r['variant'] == '0']
var = [r for r in rows if r['variant'] == '1'] + [r for r in main_ if r['scenario'] == 'none' and r['setting'].endswith('_t100')]
out = [f'# 431c tables: {len(rows)} runs. Every setting is a scenario; none is chosen.']
for title, cols in GROUPS.items():
    out += table(f'{title}: mean over the 14 cells', group(main_, ('setting', 'x')), ('setting', 'x'), cols, mean)
    out += table(f'{title}: worst cell', group(main_, ('setting', 'x')), ('setting', 'x'), cols, worst)
    ref = [r for r in main_ if r['setting'] in ('current', 'rule426') or r['setting'].endswith('_t100')]
    out += table(f'{title}: by situation (tolerance 1.00), mean over scenarios', group(ref, ('setting', 'x', 'situation')), ('setting', 'x', 'situation'), cols, mean)
    out += table(f'{title}: by scenario (x 34, tolerance 1.00)', group([r for r in ref if r['x'] == '34'], ('setting', 'scenario')), ('setting', 'scenario'), cols, mean)
    out += table(f'{title}: variants, no-shock cells', group(var, ('setting', 'x')), ('setting', 'x'), cols, mean)
open(f'{d}/tables.md', 'w').write('\n'.join(out) + '\n')
