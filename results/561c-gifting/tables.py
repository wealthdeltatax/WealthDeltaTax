"""561c: tables.md from rows.csv and series.csv.gz (the study's rows). ANALYSIS ONLY, standard library. Mean over three seeds.
  python -I results/561c-gifting/tables.py"""
import csv
import gzip
import math
from pathlib import Path
from statistics import mean

HERE = Path(__file__).parent
BANDS_O = ('none', 'D4-5', 'D6-7', 'D8-9', 'D10')
BANDS_G = ('lower', 'D6-D8', 'D9', 'D10', 'rich')
PERIODS = (('y1_30', 1, 30), ('y31_100', 31, 100), ('y101_300', 101, 300))
MAIN = [('receipts y1-30', 'receipts_pct_gdp_y1_30', 3), ('tier 1 %', 'tier1_paths_pct', 1), ('tier 2 %', 'tier2_paths_pct', 2), ('short >0.5% %', 'shortfall_paths_pct_gt_0p5', 2), ('retired, year', 'retired_year_p50', 1),
        ('fund y100 % GDP', 'fund_pct_gdp_p50_y100', 0), ('fund y300 % GDP', 'fund_pct_gdp_p50_y300', 0), ('fund failure %', 'management_failure_paths_pct', 2), ('floor written off, bn', 'floor_written_off_bn_p50', 2), ('Route D unpaid, bn', 'unpaid_D_bn', 3)]
FLOWS = [('receipts', 'receipts_{}'), ('refunds', 'refunds_{}'), ('gift refund', 'gift_refund_pct_gdp_{}'), ('heirs after tax', 'heir_pct_gdp_{}'), ('refund lost at death', 'death_lost_refund_pct_gdp_{}'), ('written off at death', 'death_written_off_pct_gdp_{}'), ('unpaid at death', 'death_unpaid_pct_gdp_{}')]


def num(x):
    try:
        return float(x)
    except ValueError:
        return float('nan')


def avg(v):
    v = [x for x in v if not math.isnan(x)]
    return mean(v) if v else float('nan')


def main():
    rows = list(csv.DictReader(open(HERE / 'rows.csv')))
    by = {}
    for r in rows:
        tag, _, s = r['cell'].split('|')
        share, arm = tag.split('-', 1)
        by.setdefault((s, arm, int(share[1:])), []).append(r)
    ser = {}
    for r in csv.DictReader(gzip.open(HERE / 'series.csv.gz', 'rt')):
        tag, _, s = r['cell'].split('|')
        share, arm = tag.split('-', 1)
        ser.setdefault((s, arm, int(share[1:])), []).append(r)
    keys = sorted(by)
    assert all(len(by[k]) == 3 for k in keys), {k: len(v) for k, v in by.items()}
    scen = sorted({k[0] for k in keys})
    col = lambda k, c: avg([num(r[c]) for r in by[k]])
    out = ['# 561c tables', '', 'Mean over three seeds. Share: the part of each estate given before death. GDP shares are mean over paths and years. Written by `tables.py`.', '', f'{len(rows)} cell-seeds.', '']

    def table(title, head, line):
        out.extend([f'## {title}', ''])
        for s in scen:
            for arm in ('area', 'endpoint'):
                out.extend([f'### {s}, {arm}', '', '| share | ' + ' | '.join(head) + ' |', '|' + '---|' * (len(head) + 1)])
                out.extend(f'| {g / 100:g} | ' + ' | '.join(line((s, arm, g))) + ' |' for g in (0, 25, 50, 75, 100))
                out.append('')

    table('Fund, retirement, warning tiers', [c[0] for c in MAIN], lambda k: [f'{col(k, c):.{n}f}' for _, c, n in MAIN])
    for p, lo, hi in PERIODS:
        table(f'Flows, years {lo} to {hi}, % of GDP', [f[0] for f in FLOWS], lambda k: [f'{col(k, f.format(p)):.3f}' for _, f in FLOWS])
    for p, lo, hi in PERIODS:
        for stem, what in (('eff_rate_pct', 'settlement at death (O2d)'), ('eff_rate_inlife_pct', 'in life (O2)')):
            table(f'Burden with {what}, years {lo} to {hi}, % a year (median path, mean over years)', BANDS_O,
                  lambda k: [f"{avg([num(r[f'{stem}_{b}_p50']) for r in ser[k] if lo <= int(r['year']) <= hi]):.3f}" for b in BANDS_O])
    out.extend(['## Does giving pay? The same state at each death, with and without the gift', '',
                'By wealth band: share of deaths where the heir ends with more (pays), with less (costs), the share where the giver had paid nothing in that could be refunded, and the mean change in what the heir holds, % of what he would hold without the gift.', ''])
    for s in scen:
        for arm in ('area', 'endpoint'):
            out.extend([f'### {s}, {arm}', '', '| share | band | pays % | costs % | nothing paid in % | heir change % |', '|---|---|---|---|---|---|'])
            for g in (25, 50, 75, 100):
                for b in BANDS_G:
                    k = (s, arm, g)
                    d = col(k, f'band_deaths_{b}')
                    out.append(f"| {g / 100:g} | {b} | {100 * col(k, f'band_pays_{b}') / d:.1f} | {100 * col(k, f'band_costs_{b}') / d:.1f} | {100 * col(k, f'band_nothing_paid_in_{b}') / d:.1f} | {100 * col(k, f'band_gain_{b}') / col(k, f'band_left_{b}'):.2f} |")
            out.append('')
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main()
