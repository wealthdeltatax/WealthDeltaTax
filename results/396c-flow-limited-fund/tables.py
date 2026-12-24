"""396c: tables.md from out/cells_<sit>_x<x>[_probe].csv. A probe file gives the draw toward the replaced taxes as a share of GDP (sets the gdp levels). A cell file gives each control x stock cap x flow row beside the flow-off row
of the same control and stock cap ("d off") and the unreactive row with no flow rule and no stock cap ("d unreact."). Usage: python -I results/396c-flow-limited-fund/tables.py out"""
import csv, glob, sys
from pathlib import Path

out = Path(sys.argv[1])
M = [('ever_breach_pct', 'ever breach %'), ('sev_20_or_more_pct', 'severity 20+ %'), ('per_100_or_more_pct', 'persistence 100+ yr %'), ('run_under_5_pct', 'runway under 5 yr %'), ('six_y100_mean_pct', 'six y100 %'),
     ('six_y200_mean_pct', 'six y200 %'), ('nine_y300_mean_pct', 'nine y300 %'), ('L_y100_p50', 'L y100 median %GDP'), ('L_y200_p50', 'L y200 median %GDP'), ('unmet_started_year_share_pct', 'started years with unmet %'),
     ('flow_year_share_pct', 'started years the ceiling bound %'), ('flow_unmet_pct_gdp_years_mean', 'refused, % GDP-years per path'), ('flow_carry_max_p90_pct', 'carry max P90 %GDP')]
D = [('draw_max_p50_pct', 'max P50'), ('draw_max_p90_pct', 'max P90'), ('draw_max_p99_pct', 'max P99'), ('draw_started_mean_pct', 'mean of started years'), ('draw_started_p90_pct', 'started-year P90'), ('draw_started_p10_pct', 'started P10'), ('draw_started_p25_pct', 'started P25'), ('draw_started_p50_pct', 'started P50'), ('draw_started_p75_pct', 'started P75'),
     ('draw_pathmed_p10_pct', 'path median P10'), ('draw_pathmed_p50_pct', 'path median P50'), ('draw_pathmed_p90_pct', 'path median P90'), ('draw_y1_10_mean_pct', 'yrs 1-10'), ('draw_y11_30_mean_pct', 'yrs 11-30'),
     ('draw_y31_60_mean_pct', 'yrs 31-60'), ('draw_y61_100_mean_pct', 'yrs 61-100'), ('draw_y101_200_mean_pct', 'yrs 101-200'), ('draw_y201_300_mean_pct', 'yrs 201-300')]
f = lambda v: '' if v in ('', None) else f'{float(v):.2f}'
d = lambda a, b: '' if a in ('', None) or b in ('', None) else f'{float(a) - float(b):+.2f}'
lines = ['# 396c: a flow ceiling on the long reserve\'s draw toward the replaced taxes', '']
for p in sorted(glob.glob(str(out / 'cells_*_probe.csv'))):
    rows = list(csv.DictReader(open(p, encoding='utf-8')))
    if rows:
        lines += [f"## Probe: draw toward the replaced taxes as a share of GDP (rule off), situation {rows[0]['sit']}, x {rows[0]['x']}", '', '| control | ' + ' | '.join(l for _, l in D) + ' |', '|---|' + '---:|' * len(D)]
        lines += [f"| {r['control']} | " + ' | '.join(f(r.get(k)) for k, _ in D) + ' |' for r in rows] + ['']
for p in sorted(glob.glob(str(out / 'cells_*.csv'))):
    if p.endswith('_probe.csv'):
        continue
    rows = list(csv.DictReader(open(p, encoding='utf-8')))
    if not rows:
        continue
    r0 = rows[0]
    lines += [f"## Situation {r0['sit']}, x {r0['x']}, levy {r0['levy']} ({r0['paths']} paths, {r0['horizon']} years)", '']
    base = next((r for r in rows if r['control'] == 'unreactive' and r['cap_x_gdp'] == 'none' and r['flow'] == 'off'), None)
    for key, lab in M:
        lines += [f'**{lab}**', '', '| control | stock cap x GDP | flow | value | d off | d unreact. |', '|---|---|---|---:|---:|---:|']
        for r in rows:
            off = next((q for q in rows if q['control'] == r['control'] and q['cap_x_gdp'] == r['cap_x_gdp'] and q['flow'] == 'off'), None)
            lines.append(f"| {r['control']} | {r['cap_x_gdp']} | {r['flow']} | {f(r.get(key))} | {d(r.get(key), off.get(key) if off else None)} | {d(r.get(key), base.get(key) if base else None)} |")
        lines.append('')
(out / 'tables.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print(f'tables.md: {len(lines)} lines')
