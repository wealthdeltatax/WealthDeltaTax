"""543c S2: the tables of model.py's rows. Run: python -I results/543c-declaration-envelope/model_tables.py DIR [DIR ...] > model-tables.md (each DIR holds a job's rows.csv).
A cell is the mean over its 3 seeds. Differences are against `honest` of the same sigma (the check, everyone true); `honest` is set against `off`."""
import csv
import sys
from pathlib import Path

COLS = (('receipts y1-30, % GDP', 'receipts_pct_gdp_y1_30', 3), ('levy y1-30, % GDP', 'levy_pct_gdp_y1_30', 3), ('net tax y91-100, % GDP', 'net_tax_pct_gdp_y91_100', 3), ('fund y100, % GDP', 'fund_pct_gdp_p50_y100', 1),
        ('retired P50', 'retired_year_p50', 1), ('tier 1 %', 'tier1_paths_pct', 2), ('tier 2 %', 'tier2_paths_pct', 2), ('short >0.5% GDP %', 'shortfall_paths_pct_gt_0p5', 2), ('fund failure %', 'management_failure_paths_pct', 2),
        ('basis raised, bn', 'corr_up_bn', 0), ('basis lowered, bn', 'corr_down_bn', 0))


def main(dirs):
    rows = [r for d in dirs for r in csv.DictReader(open(Path(d) / 'rows.csv'))]
    cells = {}
    for r in rows:
        cells.setdefault((r['arm508'], r['cell'].split('|')[-1], r['variant']), {})[r['seed']] = r
    assert len(rows) == 144 and len(cells) == 48 and all(len(v) == 3 for v in cells.values()), (len(rows), len(cells))
    mean = {k: {c: sum(float(r[c] or 'nan') for r in v.values()) / len(v) for _, c, _ in COLS} for k, v in cells.items()}
    order = list(dict.fromkeys(k[2] for k in sorted(cells, key=lambda k: (k[2] != 'off', k[2].split('-')[0], 'honest' not in k[2], k[2]))))
    print('# 543c S2: the check in the household model\n')
    for rule, s in sorted({k[:2] for k in cells}):
        print(f'## {rule}, {s}\n\n| variant | ' + ' | '.join(h for h, _, _ in COLS) + ' |\n|---' * 1 + '|---' * len(COLS) + '|')
        for v in order:
            ref = None if v == 'off' else 'off' if v.endswith('honest') else v.split('-')[0] + '-honest'
            out = []
            for _, c, d in COLS:
                x = mean[rule, s, v][c]
                out.append(f'{x:.{d}f}' + ('' if ref is None else f' ({x - mean[rule, s, ref][c]:+.{d}f})'))
            print(f'| {v} | ' + ' | '.join(out) + ' |')
        print()


if __name__ == '__main__':
    main(sys.argv[1:])
