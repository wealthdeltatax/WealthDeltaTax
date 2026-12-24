"""441c: the tables of results/140c-death-phases/{runs.csv,block.csv}: per situation and pace, each headline measure by phase count (mean over the three seeds, the seed range beside it) and the range across counts against the 10-phase seed range. Usage: python -I results/140c-death-phases/tables.py DIR"""
import sys, csv, os

d = sys.argv[1]
R = list(csv.DictReader(open(f'{d}/runs.csv', newline='')))
f = lambda r, k: float(r[k]) if r.get(k, '') not in ('', None) else float('nan')
KEYS = [('fail_pct', 'breach % (300 y)', 1), ('fail100_pct', 'breach % by 100', 1), ('six_p50', 'six median', 1), ('nine_p50', 'nine median', 1), ('nine_never_pct', 'never nine %', 1), ('six_never_pct', 'never six %', 1),
        ('fund_pct_gdp_p50_y100', 'fund y100 % GDP', 0), ('fund_pct_gdp_p50_y200', 'y200', 0), ('fund_pct_gdp_p50_y300', 'y300', 0), ('fund_pct_base_p50_y100', 'fund y100 % base', 1),
        ('unpaid_refund_paths_pct', 'unpaid refund paths %', 2), ('backstop_paths_pct', 'backstop paths %', 2), ('wdt_pct_gdp_y91_100', 'M1a y91-100', 2), ('levy_pct_gdp_y91_100', 'M1b y91-100', 2),
        ('M1a_mean_w5_30', 'M1a y5-30', 2), ('M1a_swing_range_w5_30', 'M1a range y5-30', 2), ('M1a_swing_sd_w5_30', 'M1a year-to-year sd y5-30', 2), ('refund_mean_w5_30', 'refunds y5-30 % GDP', 3), ('refund_swing_sd_w5_30', 'refund sd y5-30', 3),
        ('heir_mean_w5_30', 'heir tax y5-30', 2), ('death_D_mean_w5_30', 'death settlement y5-30', 2), ('cf_T1_pct_gdp_p50_w101_200', 'T y101-200', 2), ('cf_D_pct_gdp_p50_w101_200', 'D y101-200', 2), ('cf_p1_pF_pct_gdp_p50_w101_200', 'pF (r-g) y101-200', 2),
        ('cf_p1_ok_pct_w101_200', 'covered % y101-200 (r-g)', 1), ('cf_p1_ok_pct_w201_300', 'covered % y201-300 (r-g)', 1), ('cf_p2_ok_pct_w201_300', 'covered % y201-300 (r)', 1)]
g = {}
for r in R:
    g.setdefault((r['situation'], float(r['pace']), int(r['phases'])), []).append(r)
ph = sorted({k[2] for k in g})
out = ['# 441c tables: the death-phase count on the headline (mean of the three seeds; seed range in brackets)', '', 'Arm C (proactive council lag 1), lien on, 1,000 paths, 300 years. 10 phases is the headline (run 10). "range" is the max minus the min of the seed means across counts; "seed" the largest seed range of the 10-phase cell and the largest of any count.', '']
vr = []
for (sit, x) in sorted({(k[0], k[1]) for k in g}):
    out += [f'## Situation {sit}, x {x:g}', '', '| measure | ' + ' | '.join(f'{n} phases' for n in ph) + ' | range across counts | seed range (10) | range / seed range |', '|' + '---|' * (len(ph) + 4)]
    for k, lab, nd in KEYS:
        cells, means = [], []
        for n in ph:
            v = [f(r, k) for r in g[(sit, x, n)]]
            m = sum(v) / len(v)
            means.append(m)
            cells.append(f'{m:.{nd}f} ({min(v):.{nd}f} to {max(v):.{nd}f})')
        v10 = [f(r, k) for r in g[(sit, x, 10)]]
        sr, rg = max(v10) - min(v10), max(means) - min(means)
        ratio = rg / sr if sr > 1e-12 else float('inf') if rg > 1e-12 else 0.0
        vr.append((sit, x, lab, rg, sr, ratio))
        out.append(f'| {lab} | ' + ' | '.join(cells) + f' | {rg:.{nd}f} | {sr:.{nd}f} | {ratio:.1f} |')
    out.append('')
if os.path.exists(f'{d}/block.csv'):
    B = list(csv.DictReader(open(f'{d}/block.csv', newline='')))
    out += ['## The majority block at the 8% receipts target (434c, 200 paths, three seeds; block: median share of households %)', '', '| situation | shape | ' + ' | '.join(f'{n} phases: block / receipts / others pay £' for n in sorted({int(b["phases"]) for b in B})) + ' |', '|' + '---|' * (2 + len({b["phases"] for b in B}))]
    for sit in ('a', 'b'):
        for sh in ('council_logistic', 'proportional'):
            row = []
            for n in sorted({int(b['phases']) for b in B}):
                b = [x for x in B if x['sit'] == sit and x['shape'] == sh and int(x['phases']) == n][0]
                row.append(f"{100 * f(b, 'block_hh'):.1f} / {f(b, 'receipts'):.2f} / {f(b, 'others_pay_more_gbp'):,.0f}")
            out.append(f'| {sit} | {sh} | ' + ' | '.join(row) + ' |')
    out.append('')
open(f'{d}/tables.md', 'w').write('\n'.join(out) + '\n')
with open(f'{d}/ranges.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['situation', 'x', 'measure', 'range_across_counts', 'seed_range_10', 'ratio'])
    w.writerows(vr)
