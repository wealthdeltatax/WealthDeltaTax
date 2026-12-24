"""391c: tables.md from out/cells_<sit>_x<x>.csv: per cell, each control x cap row beside the uncapped row of the same control and the unreactive uncapped baseline.
Usage: python -I results/391c-fund-cap-council/tables.py out"""
import csv, glob, sys
from pathlib import Path

out = Path(sys.argv[1])
M = [('ever_breach_pct', 'ever breach %'), ('sev_20_or_more_pct', 'severity 20+ %'), ('per_100_or_more_pct', 'persistence 100+ yr %'), ('run_under_5_pct', 'runway under 5 yr %'), ('six_y100_mean_pct', 'six retired y100 %'),
     ('six_y200_mean_pct', 'six y200 %'), ('six_y300_mean_pct', 'six y300 %'), ('nine_y100_mean_pct', 'nine y100 %'), ('nine_y300_mean_pct', 'nine y300 %'), ('L_y100_p50', 'L y100 median %GDP'), ('L_y200_p50', 'L y200 median'),
     ('bind_paths_pct', 'paths where the cap binds %'), ('bind_year_share_pct', 'binding share of started years %'), ('skip_paths_pct', 'paths with a skipped release %')]
f = lambda v: '' if v in ('', None) else f'{float(v):.2f}'
d = lambda a, b: '' if '' in (a, b) or a is None or b is None else f'{float(a) - float(b):+.2f}'
lines = ['# 391c: a fund-size cap (multiple of GDP, release `replace`) beside the uncapped cells', '',
         'Control: unreactive (the 268c council) or proactive (364c base control, lag 1). Cap: none or g x GDP. "d capped" = the row less the uncapped row of the same control; "d unreact." = the row less the unreactive uncapped row. Same 1,000 paths in every row of a cell. Not a forecast; no cap is chosen here.', '']
for p in sorted(glob.glob(str(out / 'cells_*.csv'))):
    rows = list(csv.DictReader(open(p, encoding='utf-8')))
    if not rows:
        continue
    r0 = rows[0]
    lines += [f"## Situation {r0['sit']}, x {r0['x']}, levy {r0['levy']} ({r0['paths']} paths, {r0['horizon']} years)", '']
    base_un = next((r for r in rows if r['control'] == 'unreactive' and r['cap_x_gdp'] == 'none'), None)
    for key, lab in M:
        lines += [f'**{lab}**', '', '| control | cap x GDP | value | d capped | d unreact. |', '|---|---|---:|---:|---:|']
        for r in rows:
            unc = next((q for q in rows if q['control'] == r['control'] and q['cap_x_gdp'] == 'none'), None)
            lines.append(f"| {r['control']} | {r['cap_x_gdp']} | {f(r.get(key))} | {d(r.get(key), unc.get(key) if unc else None)} | {d(r.get(key), base_un.get(key) if base_un else None)} |")
        lines.append('')
(out / 'tables.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print(f'tables.md: {len(lines)} lines')
