"""495c: the comparison table from the run's rows.csv (one seed, so no pooling). Usage: python -I results/495c-short-reserve/tables.py ROWS.csv > tables.md"""
import csv
import sys

COLS = (('short >0.5% %', 'shortfall_paths_pct_gt_0p5'), ('tier 2 %', 'tier2_paths_pct'), ('retired P50', 'retired_year_p50'), ('unfinished %', 'unfinished_paths_pct'), ('fund y100 %GDP', 'fund_pct_gdp_p50_y100'),
        *((f'cover y{y} %', f'cover_paths_pct_y{y}') for y in (30, 100, 200, 300)), *((f'cover full y{y} %', f'cover_full_paths_pct_y{y}') for y in (100, 300)), ('stepped', 'stepped'))


def fmt(k, v):
    if k == 'stepped':
        return v
    x = float(v)
    return 'over 300' if k == 'retired_year_p50' and x > 300 else f'{x:.0f}' if k.startswith(('retired', 'fund')) else f'{x:.1f}'


rows = {r['cell']: r for r in csv.DictReader(open(sys.argv[1]))}
for scen in sorted({c.split('|')[1] for c in rows}):
    print(f'\n## {scen}\n\n| policy | S return | ' + ' | '.join(n for n, _ in COLS) + ' |\n|' + '---|' * (len(COLS) + 2))
    for p in ('fast-T2', 'fast-T2-band40-80', 'light75-T2'):
        for m in ('off', 'flat', 'floor'):
            r = rows.get(f'{p}-{m}|{scen}')
            if r:
                print(f'| {p} | {m} | ' + ' | '.join(fmt(k, r[k]) for _, k in COLS) + ' |')
