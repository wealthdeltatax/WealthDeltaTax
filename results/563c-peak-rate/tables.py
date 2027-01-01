"""563c: tables.md from rows.csv (run.py's policy-model cells). ANALYSIS ONLY, standard library. Mean over three seeds; holders.md is holders.py's own.
  python -I results/563c-peak-rate/tables.py"""
import csv
import gzip
import math
from pathlib import Path
from statistics import mean

HERE = Path(__file__).parent
RULES = ('area', 'endpoint', 'peak')
COLS = [
    ('Receipts, % of GDP', [('y1-30', 'receipts_pct_gdp_y1_30', 3), ('y31-100', 'receipts_y31_100', 3), ('y101-300', 'receipts_y101_300', 3)]),
    ('Refunds, % of GDP', [('y1-30', 'refunds_y1_30', 3), ('y31-100', 'refunds_y31_100', 3), ('y101-300', 'refunds_y101_300', 3), ("gift's, y31-100", 'gift_refund_pct_gdp_y31_100', 3)]),
    ('Fund and warnings', [('tier 1 %', 'tier1_paths_pct', 1), ('tier 2 %', 'tier2_paths_pct', 2), ('short >0.5% %', 'shortfall_paths_pct_gt_0p5', 2), ('retired, year', 'retired_year_p50', 1), ('fund y100 % GDP', 'fund_pct_gdp_p50_y100', 0),
                           ('fund y300 % GDP', 'fund_pct_gdp_p50_y300', 0), ('fund failure %', 'management_failure_paths_pct', 2), ('written off, GBP bn', 'floor_written_off_bn_p50', 2)]),
    ('Crash years apart (return below -10%), % of GDP', [('share of years %', 'crash_years_pct', 1), ('cash refunds, crash year', 'refunds_crash_year', 2), ('other year', 'refunds_other_year', 2), ("path's worst year, median", 'refunds_worst_year_p50', 2),
                                                        ('95th', 'refunds_worst_year_p95', 2), ('lowest fund after year 50, 10th percentile path', 'fund_low_y50', 0)]),
]


def main():
    rows = list(csv.DictReader(open(HERE / 'rows.csv')))
    by = {}
    for r in rows:
        tag, _, s = r['cell'].split('|')
        share, rule = tag.split('-', 1)
        by.setdefault((int(share[1:]), s, rule), []).append(r)
    low = {}                                                                          # the run's fund_low columns take every year, so they only show the fund's first filling
    for r in csv.DictReader(gzip.open(HERE / 'series.csv.gz', 'rt')):
        if int(r['year']) >= 50:
            k = (r['cell'], r['seed'])
            low[k] = min(low.get(k, math.inf), float(r['fund_pct_gdp_p10']))
    for r in rows:
        r['fund_low_y50'] = low[r['cell'], r['seed']]
    assert len(rows) == 153 and all(len(v) == 3 for v in by.values()), (len(rows), len(by))

    def val(k, c, n):
        v = [float(r[c]) for r in by[k] if r.get(c) not in (None, '', 'nan')]
        return f'{mean(v):.{n}f}' if v and not math.isnan(mean(v)) else '-'
    out = ['# 563c tables, policy model', '', 'Run 53197955950. Mean over three seeds. Share: the part of each estate given before death. Written by `tables.py`.', '']
    for title, cols in COLS:
        out += [f'## {title}', '', '| scenario | given | rule | ' + ' | '.join(c[0] for c in cols) + ' |', '|' + '---|' * (len(cols) + 3)]
        for share, s in sorted({(k[0], k[1]) for k in by}):
            out += [f'| {s} | {share / 100:g} | {rule} | ' + ' | '.join(val((share, s, rule), c, n) for _, c, n in cols) + ' |' for rule in RULES]
        out.append('')
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main()
