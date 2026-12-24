"""440c S4: tables.md from honest.csv, zone.csv and block.csv (run 50272352774, commit 83966c86 is the driver's). Run: python -I results/440c-route-split/report.py"""
import csv
import statistics as st
from pathlib import Path

D = Path(__file__).parent
rd = lambda n: list(csv.DictReader(open(D / n, newline='')))
H, Z, B = rd('honest.csv'), rd('zone.csv'), rd('block.csv')
ORDER = ['register', 'ons', 'business', 'business_little', 'business_all', 'biz_s000', 'biz_s025', 'biz_s050', 'biz_s075', 'ons_s050']
SHARES = {}
import json
for k, v in json.load(open(D / 'meta.json'))['mixes'].items():
    SHARES[k] = v['shares']
f = lambda r, k: float(r[k])
out = []


def mixrow(m):
    s = SHARES[m]
    return f"{m} ({100 * s['A']:.0f}/{100 * s['B']:.0f}/{100 * s['C']:.0f}/{100 * s['D']:.0f})"


def avg(rows, k):
    return st.mean(f(r, k) for r in rows)


def rng(rows, k, d=0):
    v = [f(r, k) for r in rows]
    return f'{min(v):.{d}f} to {max(v):.{d}f}'


METRICS = [('Tax y1-30 (% GDP)', 'wdt_1_30', 2), ('Tax y31-100', 'wdt_31_100', 2), ('Tax y101-300', 'wdt_101_300', 2), ('Nine, median year', 'nine_median_year', 0), ('Nine never by 300, %', 'nine_never_pct_by300', 1),
           ('Fund y100, % GDP', 'fund_gdp_p50_y100', 0), ('Breach, % paths', 'gap_paths_pct_100', 2), ('Unpaid, % paths', 'ref_unpaid_paths_pct_100', 2)]
for x in (10, 34, 70):
    for sit in 'ab':
        out += [f'## Honest, situation {sit}, x {x}: mean of three seeds (min to max over seeds for the nine)', '', '| mix (A/B/C/D %) | ' + ' | '.join(m[0] for m in METRICS) + ' |', '|' + '---|' * (len(METRICS) + 1)]
        for m in ORDER:
            rows = [r for r in H if r['mix'] == m and r['situation'] == sit and int(r['x']) == x]
            cells = [f"{avg(rows, k):.{d}f}" + (f' ({rng(rows, k)})' if k == 'nine_median_year' else '') for _, k, d in METRICS]
            out.append(f'| {mixrow(m)} | ' + ' | '.join(cells) + ' |')
        out.append('')
out += ['## The zone: final wealth at first death over all-honest, mean of three seeds (current-system ratio beside)', '']
for x in (10, 34):
    for sit in 'ab':
        out += [f'### Situation {sit}, x {x}', '', '| mix | alpha | deciles | Rich List | best line | deciles / current | Rich List / current | PV receipts 300y safe | PV 30y safe |', '|---|---|---|---|---|---|---|---|---|']
        for m in ORDER[:5]:
            for a in (0.5, 0.9, 1.0, 1.25, 2.0):
                rows = [r for r in Z if r['mix'] == m and r['sit'] == sit and int(r['x']) == x and float(r['alpha']) == a]
                pv = {k: avg(rows, k) for k in rows[0] if k.startswith('pv_safe')}
                hon = [r for r in Z if r['mix'] == m and r['sit'] == sit and int(r['x']) == x and float(r['alpha']) == 1.0]
                k300 = next((k for k in pv if k.endswith('300')), None)
                k30 = next((k for k in pv if k.endswith('_30')), None)
                rel = lambda k: avg(rows, k) / avg(hon, k) if k else float('nan')
                out.append(f"| {m} | {a} | {avg(rows, 'wealth_deciles'):.3f} | {avg(rows, 'wealth_rich'):.3f} | {avg(rows, 'best_line'):.3f} | {avg(rows, 'current_deciles'):.3f} | {avg(rows, 'current_rich'):.3f} | {rel(k300):.3f} | {rel(k30):.3f} |")
        out.append('')
out += ['## Block at receipts 8% of GDP (council shape, cap 1.0, independent), median of paths, three seeds', '', '| mix | sit | scale | receipts | peak receipts | block, % households (p10 / median / p90) | in life |', '|---|---|---|---|---|---|---|']
for r in B:
    out.append(f"| {r['mix']} | {r['sit']} | {float(r['scale']):.2f} | {float(r['receipts']):.2f} | {float(r['peak_receipts_seed1']):.1f} | {100 * float(r['block_hh_p10']):.1f} / {100 * float(r['block_hh_median']):.1f} / {100 * float(r['block_hh_p90']):.1f} | {100 * float(r['in_life_block_median']):.1f} |")
(D / 'tables.md').write_text('\n'.join(out) + '\n')
