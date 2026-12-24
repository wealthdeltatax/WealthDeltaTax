"""303c: tables of the bloc (M16) and the transition burden (M17) along a descending threshold. Run from the repo root: python -I results/303c-path-aware-support/tables.py DIR
Reads run.py's output in DIR; writes tables.md and by_year.csv. Cells are the median over paths. The payer share is the share of households in payer lines in the year (every income decile holds it: independence)."""
import sys, json, csv
sys.path.insert(0, 'model')
import numpy as np
from model_v3.core import support as su

D = sys.argv[1]
M = json.load(open(f'{D}/meta.json'))
CASES = list(M['cases'])
YEARS = (1, 5, 10, 15, 20, 25, 30, 40, 50, 60, 80, 100)
MARKS = (0.01, 0.10, 0.50)
R = {k: np.load(f'{D}/run_{k}.npz') for k in CASES}
label = lambda k: 'fixed' if k == 'fixed' else f"start {M['cases'][k]['w_start']:g}x, N = {M['cases'][k]['years']}"
med = lambda v: float(np.nanmedian(v)) if np.isfinite(v).any() else float('nan')
fmt = lambda v, d=1: 'n/a' if not np.isfinite(v) else f'{v:.{d}f}'

md = ['# 303c: the bloc and the burden follow the threshold path', '',
      f"Study run: brief 303c, commit `{M['commit']}`, situation {M['sit']}, 268c council, scenario none, seed {M['seed']}, {M['paths']} paths. Cells are the median over paths. The payer share is the share of households in payer lines in the year "
      "(a line is a payer in a year when its start-of-year wealth is at or above the threshold of that year, or it pays WDT); the bloc and the burden are the six retired taxes unless marked nine.", '']
md += ['## Checks', '', '| case | launch flag: group cells differing | launch flag: payers statistic cells differing | flag adult share vs the walk: largest gap | year 1 payers (walk / flag, % of adults) |', '|---|---:|---:|---:|---|']
for k in CASES:
    c = M['checks'][k]
    md.append(f"| {label(k)} | {c['launch_flag_six']['cells_differing_group']} | {c['launch_flag_six']['cells_differing_payers_stat']} | {c['flag_adult_share_vs_walk_payers']['max_abs_gap']:.2e} | "
              f"{c['flag_adult_share_vs_walk_payers']['walk_year1_pct']:.2f} / {c['flag_adult_share_vs_walk_payers']['flag_year1_pct']:.2f} |")
rows = []
for tag, name in (('six', 'six retired taxes'), ('nine', 'nine retired taxes')):
    md += ['', f'## Payer share, bloc share and burden by year ({name}; percent of households, median over paths)', '',
           '| year | ' + ' | '.join(f'{label(k)}: payers / bloc / in burden' for k in CASES) + ' |', '|---:|' + '---:|' * len(CASES)]
    for y in YEARS:
        c = []
        for k in CASES:
            z = R[k]
            pa, bl, bu = (100 * med(z[f'{a}_{tag}'][y - 1]) for a in ('bloc_payer', 'bloc_share', 'burden_share'))
            c.append(f'{pa:.1f} / {bl:.1f} / {bu:.1f}')
            rows.append(dict(case=k, tag=tag, year=y, payer_pct=pa, bloc_pct=bl, burden_share_pct=bu, burden_agg_gbp=med(z[f'burden_agg_{tag}'][y - 1])))
        md.append(f'| {y} | ' + ' | '.join(c) + ' |')
md += ['', '## The years the payer share passes 1%, 10% and 50% of households, and the bloc and the burden in them (six; median over paths, year 0 = never)', '',
       '| case | mark | year | payer share % | bloc % | in burden % | burden, £ a household a year (all households) |', '|---|---:|---:|---:|---:|---:|---:|']
for k in CASES:
    z = R[k]
    for m in MARKS:
        yr = np.array([su.first_pass(z['bloc_payer_six'][:, [p]], m)[0][0] for p in range(z['bloc_payer_six'].shape[1])])
        ok = yr > 0
        y = int(np.median(yr[ok])) if ok.any() else 0
        at = lambda key: med(su.at_years(z[key], yr))
        md.append(f"| {label(k)} | {100 * m:.0f}% | {y} | {fmt(100 * at('bloc_payer_six'))} | {fmt(100 * at('bloc_share_six'))} | {fmt(100 * at('burden_share_six'))} | {fmt(at('burden_agg_six'), 0)} |")
md += ['', '## The year the non-payer share first falls below 50% (the payer share passes 50%), by income decile', '',
       'Under independence every decile holds the base payer share, so the year is the same in all ten deciles; the table gives it once per case (median over paths; 0 = never within the horizon).', '',
       '| case | year | share of paths that get there |', '|---|---:|---:|']
for k in CASES:
    yr = np.array([su.first_pass(R[k]['bloc_payer_six'][:, [p]], 0.5)[0][0] for p in range(R[k]['bloc_payer_six'].shape[1])])
    md.append(f"| {label(k)} | {int(np.median(yr[yr > 0])) if (yr > 0).any() else 0} | {(yr > 0).mean():.2f} |")
md += ['', '## Payer group of the path against the payer share of the year (the burden statistics use the first)', '',
       '| case | share of households ever in a payer line | payer share in year 1 | in year 100 |', '|---|---:|---:|---:|']
for k in CASES:
    z = R[k]
    md.append(f"| {label(k)} | {100 * med(z['payers_six']):.1f} | {100 * med(z['bloc_payer_six'][0]):.1f} | {100 * med(z['bloc_payer_six'][-1]):.1f} |")
md += ['', 'Limits: the pack has no joint income-by-wealth table (independence); the payer set is a step function of the base lines; a line that falls below the threshold pays and is refunded nothing, so it is a non-payer again from that year.']
open(f'{D}/tables.md', 'w').write('\n'.join(md) + '\n')
with open(f'{D}/by_year.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
print('\n'.join(md))
