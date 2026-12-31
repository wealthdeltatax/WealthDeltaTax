"""554c: tables.md from rows.csv (the study's rows), and the base rows against 508c's core rows. ANALYSIS ONLY, standard library.
  python -I results/554c-lien-as-ruled/tables.py"""
import csv
from pathlib import Path
from statistics import mean

HERE = Path(__file__).parent
COLS = [('receipts y1-30', 'receipts_pct_gdp_y1_30', mean, 2), ('y31-100', 'receipts_pct_gdp_y31_100', mean, 2), ('y91-100', 'receipts_pct_gdp_y91_100', mean, 2),
        ('tier 1 %', 'tier1_paths_pct', mean, 1), ('tier 2 %', 'tier2_paths_pct', mean, 2), ('short >0.5% %', 'shortfall_paths_pct_gt_0p5', mean, 2), ('six taxes gone, year', 'six_median', mean, 1),
        ('retired, year', 'retired_year_p50', mean, 1), ('fund y100 % GDP', 'fund_pct_gdp_p50_y100', mean, 0), ('fund failure %', 'management_failure_paths_pct', mean, 2)]


def read(path):
    rows = list(csv.DictReader(open(path)))
    for r in rows:
        r['tag'], r['policy'], r['scenario'] = r['cell'].split('|')
    return rows


def main():
    rows = read(HERE / 'rows.csv')
    by = {}
    for r in rows:
        by.setdefault((r['scenario'], r['arm508'], r['variant']), []).append(r)
    out = ['# 554c tables', '', 'Mean over three seeds; receipts are wealth tax net of refunds, % of GDP.', '']
    for s in sorted({k[0] for k in by}):
        out += [f'## {s}', '', '| arm | levers | ' + ' | '.join(c[0] for c in COLS) + ' |', '|' + '---|' * (len(COLS) + 2)]
        for arm in ('area', 'endpoint'):
            for v in ('base', 'falls', 'rate', 'both'):
                rs = by[s, arm, v]
                assert len(rs) == 3, (s, arm, v, len(rs))
                out.append(f'| {arm} | {v} | ' + ' | '.join(f'{f([float(r[k]) for r in rs]):.{n}f}' for _, k, f, n in COLS) + ' |')
        out.append('')
    # base against 508c: every shared column of the same cell and seed
    old = {(r['arm508'], r['scenario'], r['seed']): r for r in read(HERE.parent / '508c-new-design' / 'rows-core.csv') if r['policy'] == rows[0]['policy']}
    seen, diff = 0, {}
    for r in rows:
        if r['variant'] != 'base':
            continue
        o = old[r['arm508'], r['scenario'], r['seed']]
        seen += 1
        for k in sorted(set(r) & set(o) - {'cell', 'tag', 'variant'}):
            if r[k] != o[k]:
                diff[k] = diff.get(k, 0) + 1
    out += ['## Base against 508c', '', f'{seen} base cell-seeds against `rows-core.csv`; columns that differ (count of cell-seeds): {diff or "none"}.', '']
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main()
