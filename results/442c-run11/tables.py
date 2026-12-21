"""442c S4: the report's tables from the tidy export (results/442c-run11/export/cells.csv.gz, r1.csv.gz and r1-denominators.csv.gz). Standard library only; reads, runs no model.
  python -I results/442c-run11/tables.py [OUT.md]      (default: results/442c-run11/tables.md)"""
import csv
import gzip
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
CELLS = list(csv.DictReader(gzip.open(HERE / 'export' / 'cells.csv.gz', 'rt')))
R1 = list(csv.DictReader(gzip.open(HERE / 'export' / 'r1.csv.gz', 'rt')))
RD = list(csv.DictReader(gzip.open(HERE / 'export' / 'r1-denominators.csv.gz', 'rt')))                    # 473c
PACES = ('5.0', '10.0', '15.0', '20.0', '25.0', '30.0', '40.0', '50.0', '70.0', '100.0')
fl = lambda x, k: float(x[k]) if x.get(k) not in (None, '', 'nan') else float('nan')
mean = lambda rs, k: sum(fl(x, k) for x in rs) / len(rs)
pc = lambda v: ('%g' % round(float(v), 3)) if v == v else ''
out = []


def sec(t, note=''):
    out.extend(['', '## ' + t, ''] + ([note, ''] if note else []))


def table(head, body):
    out.append('| ' + ' | '.join(head) + ' |')
    out.append('|' + '---|' * len(head))
    out.extend('| ' + ' | '.join(str(c) for c in r) + ' |' for r in body)
    out.append('')


G = defaultdict(list)
for x in CELLS:
    G[(x['stage'], x['arm'], x['sit'], x['pace_x'], x['fund_return'], x['death_phases'], x['window_arm'])].append(x)
get = lambda st, arm, sit, p, R, ph, wa='': G.get((st, arm, sit, p, R, ph, wa)) or G.get((st, arm, sit, p, R, ph, '')) or []
out.append('# 442c run 11: tables (from the export; 3 seeds a cell, 1,000 paths, 300 years; situations a and b never pooled)')

sec('1. Run 10 against run 11 with the changes off (paired)', 'Every base and p2 row is paired with run 10\'s stored row. The largest absolute paired change over the stage is the figure; 0 means the headline is unchanged to the digit. The 15-phase rows are paired to run 10 too, but they are an arm with a different death calendar, not an input refresh (section 4).')
ch = [k for k in CELLS[0] if k.startswith('change_')]
body = []
for st in ('base', 'p2', 'ph15'):
    pr = [x for x in CELLS if x['stage'] == st and x['paired_run10'] in ('True', '1', 'true')]
    body.append([st, len(pr)] + [pc(max(abs(fl(x, k)) for x in pr if x[k] not in ('', 'nan'))) for k in ch])
table(['stage', 'paired cell-seeds'] + [k[7:] for k in ch], body)

sec('2. Fund size (R3), arm C at 4.74, 10 phases, mean of 3 seeds', 'Share of paths (%) above each threshold, at years 100 and 300; the fund as % of GDP (p5, p50, p95) and as a multiple of the break-even fund F* (p50). A fund-size flag is not part of any success definition; these are a range for the author\'s decision.')
head = ['sit', 'x', 'fund y100 p5 / p50 / p95 (% GDP)', 'mult F* p50 y100', '>1xF* y100', '>1.5x', '>2x', '>3x', '>100% GDP y100', '>200%', '>300%', '>500%', '>1xF* y300', '>3x', '>100% GDP y300', '>500%', 'fund y300 p50 (% GDP)']
body = []
for sit in 'ab':
    for p in ('10.0', '30.0', '50.0', '70.0', '100.0'):
        rs = get('base', 'C', sit, p, '4.74', '10')
        body.append([sit, p.rstrip('0').rstrip('.'), ' / '.join(pc(mean(rs, f'r3_fund_gdp_p{q}_y100')) for q in (5, 50, 95)), pc(mean(rs, 'r3_mult_p50_y100'))]
                    + [pc(mean(rs, f'r3_gt_{t}_pct_y100')) for t in ('1xFstar', '1.5xFstar', '2xFstar', '3xFstar', '100pctgdp', '200pctgdp', '300pctgdp', '500pctgdp')]
                    + [pc(mean(rs, f'r3_gt_{t}_pct_y300')) for t in ('1xFstar', '3xFstar', '100pctgdp', '500pctgdp')] + [pc(mean(rs, 'r3_fund_gdp_p50_y300'))])
table(head, body)

sec('3. The nine and the failure axes, arm C at 4.74, 10 phases (run 10\'s own numbers, reproduced)')
body = []
for sit in 'ab':
    for p in ('10.0', '30.0', '50.0', '100.0'):
        rs = get('base', 'C', sit, p, '4.74', '10')
        body.append([sit, p.rstrip('0').rstrip('.')] + [pc(mean(rs, k)) for k in ('breach_by_year_100_pct', 'breach_any_year_pct', 'never_six_pct', 'never_nine_pct', 'unpaid_refund_paths_pct', 'kept_by_success_filter_pct', 'six_p50', 'nine_p50')])
table(['sit', 'x', 'breach by y100 %', 'breach any year %', 'never six %', 'never nine %', 'unpaid refund paths %', 'kept by filter %', 'six p50 (yr)', 'nine p50 (yr)'], body)

sec('4. The 15-phase death calendar (R4), arm C: 10 phases then 15 phases (mean of 3 seeds)', 'Breach any year, then by year 100, then the never-nine share. The 10-phase value is run 10\'s cell at 4.74 (base) and the 10-phase twin at 3.5 and 5.5 (ph10).')
for k, lab in (('breach_any_year_pct', 'breach any year %'), ('breach_by_year_100_pct', 'breach by year 100 %'), ('never_nine_pct', 'never nine %')):
    body = []
    for sit in 'ab':
        for R in ('3.5', '4.74', '5.5'):
            row = [sit, R]
            for p in PACES:
                a = get('base' if R == '4.74' else 'ph10', 'C', sit, p, R, '10')
                b = get('ph15', 'C', sit, p, R, '15')
                row.append(f'{pc(mean(a, k))}>{pc(mean(b, k))}')
            body.append(row)
    out.append(f'**{lab}**, 10 > 15 phases, by pace x\n')
    table(['sit', 'return'] + [p.rstrip('0').rstrip('.') for p in PACES], body)
body = []
for sit in 'ab':
    for p in ('10.0', '30.0', '100.0'):
        a, b = get('base', 'U', sit, p, '4.74', '10'), get('ph15', 'U', sit, p, '4.74', '15')
        body.append([sit, p.rstrip('0').rstrip('.')] + [f'{pc(mean(a, k))}>{pc(mean(b, k))}' for k in ('breach_any_year_pct', 'never_six_pct', 'never_nine_pct')])
out.append('**Arm U (unreactive council) at 4.74**, 10 > 15 phases\n')
table(['sit', 'x', 'breach any year %', 'never six %', 'never nine %'], body)

sec('5. The windows arm against A0 (446c on the headline grid; 15 phases, 3 seeds, paces 10, 34, 70, returns 3.5, 4.74, 5.5)', 'A0 is n1-sync-overlay. Changes are paired cell by cell (same situation, pace, return, seed). PV is the present value to year 300 of receipts less refunds, open balance included, at the stated discount rate; it does not depend on pace or return.')
W = [x for x in CELLS if x['stage'] == 'windows']
key = lambda x: (x['sit'], x['pace_x'], x['fund_return'], x['seed'])
A0 = {key(x): x for x in W if x['arm'] == 'n1-sync-overlay'}
body = []
for a in sorted({x['arm'] for x in W} - {'n1-sync-overlay'}):
    rs = [x for x in W if x['arm'] == a]
    d = lambda k: [fl(x, k) - fl(A0[key(x)], k) for x in rs]
    pv = lambda k: [100 * (fl(x, k) / fl(A0[key(x)], k) - 1) for x in rs]
    pk = d('ref_peak_p95')
    body.append([a, len(rs), pc(sum(pk) / len(pk)), f'{sum(v < 0 for v in pk)}/{len(pk)}', pc(max(pk)), pc(sum(pv('pvo300_s4.74')) / len(rs)), pc(sum(pv('pvo300_s3.5')) / len(rs)), pc(max(d('breach_by_year_100_pct'))), pc(max(d('breach_any_year_pct')))])
table(['arm', 'cells', 'p95 peak refund change (pp GDP, mean)', 'cells lowered', 'largest change', 'PV300 change % at 4.74', 'at 3.5', 'breach by y100, largest change (pp)', 'breach any year, largest change (pp)'], body)

sec('6. R1: the burden by line (arm C, 4.74, 3 seeds; net cash as % of start-of-year wealth; identical to every printed digit at paces 10, 30 and 100: not traced)', 'The groups are the 14 wealth lines weighted by adults, pooled over paths: they are not individual payers and the within-line spread is not modelled (guru Q7). `kept` is the share of paths that pass the success filter (nine complete, combined funding met, no refund shortfall). R1 is extracted at paces 10, 30 and 100.')
RG = defaultdict(list)
for x in R1:
    RG[(x['arm'], x['sit'], x['x'], x['ret'], x['group'], x['filter'], x['stat'])].append(x)
body = []
for sit in 'ab':
    for p in ('10.0', '30.0', '100.0'):
        cells = [sit, p.rstrip('0').rstrip('.')]
        for st in ('net_wealth_y10', 'net_wealth_y30', 'net_wealth_m1_30', 'net_wealth_m31_100', 'gross_wealth_m1_30', 'net_cumulative_wealth_m1_30', 'net_cumulative_wealth_m31_100'):
            rs = RG[('C', sit, p, '4.74', 'all', 'all_paths', st)]
            cells.append(f"{pc(mean(rs, 'p50'))} / {pc(mean(rs, 'p99'))}")
        cells.append(pc(mean(RG[('C', sit, p, '4.74', 'all', 'kept_paths', 'net_wealth_m1_30')], 'kept_share_pct')))
        body.append(cells)
table(['sit', 'x', 'net y10 p50 / p99', 'net y30 p50 / p99', 'net mean y1-30', 'net mean y31-100', 'gross mean y1-30', 'CUMULATIVE y1-30 (% of avg wealth)', 'CUMULATIVE y31-100', 'kept paths %'], body)
out.append('**By group (arm C, 4.74, x 30, all paths; annual mean over years 1 to 30 against the CUMULATIVE ratio over years 1 to 30 and 31 to 100; p50, p90, p99)**\n')
for sit in 'ab':
    body = []
    for g in ('all', 'D1-3', 'D4-5', 'D6-7', 'D8-9', 'D10', 'line D10a', 'line D10b', 'line RL1', 'line RL2', 'line RL3'):
        cells = [g]
        for st in ('net_wealth_m1_30', 'net_cumulative_wealth_m1_30', 'net_cumulative_wealth_m31_100'):
            rs = RG[('C', sit, '30.0', '4.74', g, 'all_paths', st)]
            cells.append(' / '.join(pc(mean(rs, q)) for q in ('p50', 'p90', 'p99')))
        body.append(cells)
    out.append(f'situation {sit}\n')
    table(['group', 'annual mean y1-30', 'CUMULATIVE y1-30', 'CUMULATIVE y31-100'], body)

# ---- 473c: the denominators (own file; arm C, x 30, 4.74, three seeds averaged as in section 6; all paths; p50 / p90) ----
DG = defaultdict(list)
for x in RD:
    DG[(x['arm'], x['sit'], x['x'], x['ret'], x['group'], x['filter'], x['stat'])].append(x)
GR = (('all', 'all lines'), ('D10', 'D10'), ('line D10b', 'D10b'), ('line RL1', 'RL1'), ('line RL3', 'RL3'))
WIN = (('m1_30', 'y1-30'), ('m31_100', 'y31-100'))


def dv(sit, g, st):
    rs = DG[('C', sit, '30.0', '4.74', g, 'all_paths', st)] or [x for x in R1 if (x['arm'], x['sit'], x['x'], x['ret'], x['group'], x['filter'], x['stat']) == ('C', sit, '30.0', '4.74', g, 'all_paths', st)]
    return ' / '.join(pc(mean(rs, q)) for q in ('p50', 'p90')) if rs else ''


def block(title, note, cols, wins=WIN):
    sec(title, note)
    for sit in 'ab':
        out.append(f'situation {sit}\n')
        body = [[lab, wl] + [dv(sit, g, st.format(w=w)) for _, st in cols] for g, lab in GR for w, wl in wins]
        table(['line', 'window'] + [h for h, _ in cols], body)


sec('7. 473c: the cumulative burden over other denominators (arm C, 4.74, x 30; % ; p50 / p90 over paths; lines weighted by adults; R1 is identical across paces and arms, not traced)', 'Every figure is a payment over a denominator, never an annual rate. **Wealth-tax equivalent** = payments over wealth; **income-tax equivalent** = payments over the change in net worth before this tax (the model\'s own flow, return plus saving less consumption; missing where it is not positive), not R1\'s fixed income. The payments: **all** = net cash as R1 has it (the death part and the heir\'s tax in); **own** = all less the heir\'s tax, which is the heir\'s, not the line\'s, and is shown apart. One line is one dynasty (the book carries on through a death): about one death in years 1 to 30 and two or three in years 31 to 100. Provisional (run 11 is provisional).')
block('7.1 which denominator makes the figure large: the line\'s own payments', 'The first column is R1\'s cumulative figure (472c, all payments over mean wealth) for the starting point.',
      [('ALL over mean wealth (472c)', 'net_cumulative_wealth_{w}'), ('OWN over mean wealth', 'cum_own_mean_{w}'), ('OWN over start wealth', 'cum_own_start_{w}'), ('OWN over end wealth', 'cum_own_end_{w}'), ('OWN over peak wealth', 'cum_own_peak_{w}'), ('OWN over change in net worth (income-tax equivalent)', 'cum_own_chg_{w}')])
block('7.2 the same with the heir\'s tax in (all payments)', '', [('ALL over start wealth', 'cum_all_start_{w}'), ('ALL over end wealth', 'cum_all_end_{w}'), ('ALL over peak wealth', 'cum_all_peak_{w}'), ('ALL over change in net worth', 'cum_all_chg_{w}')])
block('7.3 the death part in three, over mean wealth', 'In life = all less the death part. Settlement = the deferred balances (death_B, death_D, and the horizon\'s terminal settlement). Final-period assessment = tax_death, tax_death_C: the change in declared wealth since the last assessment at the death price, not a deemed disposal. Heir = tax_heir, the heir\'s.',
      [('in life', 'cum_life_mean_{w}'), ('settlement of liens', 'cum_settle_mean_{w}'), ('final-period assessment', 'cum_assess_mean_{w}'), ('heir\'s tax (the heir\'s)', 'cum_heir_mean_{w}')])
block('7.4 the wealth path and whether the line pays out of its return or its capital', 'Own payments over the change in net worth above 100% means the line pays more than it gained in the window (out of capital).',
      [('wealth end / start', 'wealth_end_start_{w}'), ('mean annual growth of wealth', 'wealth_growth_pa_{w}'), ('OWN over change in net worth', 'cum_own_chg_{w}')])
sec('7.5 the annual burden by year, beside the cumulative', 'Net cash of that year over that year\'s start wealth (wealth-tax equivalent) and over that year\'s change in net worth (income-tax equivalent). Years 10, 30 and 100 are R1\'s own.')
for sit in 'ab':
    out.append(f'situation {sit}\n')
    ys = (1, 5, 10, 20, 30, 60, 100)
    table(['line', 'basis'] + [f'y{y}' for y in ys], [[lab, b] + [dv(sit, g, (f'net_wealth_y{y}' if b == 'over wealth' else f'net_chg_y{y}')) for y in ys] for g, lab in GR for b in ('over wealth', 'over change in net worth')])
sec('7.6 the first complete lifetime inside years 31 to 100', 'A lifetime is the span between two deaths of one line and must fall wholly inside the window; none does in years 1 to 30, so it is missing there. Own payments over the wealth at death (the start of the death year), the lifetime\'s peak wealth and its change in net worth; the heir\'s tax at the first death over the wealth at the start of that year (the heir\'s, apart); wealth at death over the wealth at the heir\'s start.')
for sit in 'ab':
    out.append(f'situation {sit}\n')
    table(['line', 'OWN over wealth at death', 'OWN over peak wealth', 'OWN over change in net worth', 'heir\'s tax over start wealth', 'wealth at death / at heir\'s start'],
          [[lab] + [dv(sit, g, f'life1_{k}_m31_100') for k in ('own_death_wealth', 'own_peak_wealth', 'own_chg', 'heir_start', 'wealth_end_start')] for g, lab in GR])
Path(sys.argv[1] if len(sys.argv) > 1 else HERE / 'tables.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('tables written')
