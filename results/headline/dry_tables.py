"""288c S0: the tables of the driver run's files. Run from the repo root: python -I results/headline/dry_tables.py DIR   (DIR holds headline.json, fan.csv, ribbons.csv, cube.csv, run-info.json)
Writes tables.md: (1) the six and the nine: the share of paths replaced by each year, the median, P10, P90 and the never-share; (2) the marks: unpaid refunds, political failure; (3) payers, net WDT, bloc, half and maj50 by decade;
(4) the ribbons: the six's median time and never-share, one lever at a time, with skipped cells and their reasons; (5) the cube. Every table carries run, brief and commit. Status labels are written by hand in the report (S2), not here."""
import sys, csv, json
D = sys.argv[1]
H = json.load(open(f'{D}/headline.json'))
I = json.load(open(f'{D}/run-info.json'))
f = lambda v, d=1: 'n/a' if v is None or v == '' else f'{float(v):.{d}f}'
pc = lambda v: 'n/a' if v is None else f'{100 * v:.1f}'
md = [f"# 288c: the headline run: tables", '', f"Run `{H['run']}`, brief {H['brief']}, commit `{H['commit']}`, mode {H['mode']}, {H['paths']} paths in chunks of {H['chunk']}, {H['horizon']} years, point seed {H['seeds'][0]}; ribbons and cube pooled over seeds {H['seeds']}. "
      f"Gaps (lever not merged): {I['gaps']}. Cells that failed: {H['failed'] or 'none'}. Ribbons are a range across the grid, not a probability.", '']
for s in ('a', 'b'):
    h = H['point'][s]
    yrs = [y for y in h['six']['by_year']]
    md += [f'## Situation {s}', '', '### 1. Replaced: share of paths by year (%), and time from the start year (years)', '', '| | ' + ' | '.join(f'by {y}' for y in yrs) + ' | median | P10 | P90 | never % |', '|---|' + '---:|' * (len(yrs) + 4)]
    for g, name in (('six', 'the six'), ('nine', 'the nine')):
        x = h[g]
        md.append(f'| {name} | ' + ' | '.join(pc(x['by_year'][y]) for y in yrs) + f" | {f(x['median'])} | {f(x['p10'])} | {f(x['p90'])} | {pc(x['never'])} |")
    r = h['refund']
    md += ['', '### 2. The marks', '', f"Paths with an unpaid refund: {pc(r['paths_with_unpaid'])}%; total to date at the end, median {f(r['total_median'], 3)}% of GDP; peak median {f(r['peak_median'], 3)}, maximum {f(r['peak_max'], 3)}; paths with political failure: {pc(h['political_failure_share'])}%.", '',
           '### 3. Payers, net WDT and the bloc by decade (mean over paths)', '', '| decade ending | payers | net WDT % GDP | bloc | half | maj50 |', '|---:|---:|---:|---:|---:|---:|']
    md += [f"| {d} | {f(v['payer_share'], 3)} | {f(v['net_wdt_pct_gdp'], 2)} | {f(v['bloc'], 3)} | {f(v['half'], 3)} | {f(v['maj50'], 3)} |" for d, v in h['by_decade'].items()]
    md.append('')

md += ['## 0. The x by levy grid (every case a point run): the six\'s median time (years), never-share of the six and the nine, refund failure, borrowing', '',
       '| situation | x | levy | six median (P10 to P90) | six never % | nine never % | paths with an unpaid refund % | paths with a borrowing draw % | peak draw, median % GDP | peak claim, median % GDP |', '|---|---:|---|---|---:|---:|---:|---:|---:|---:|']
for key, g in H['grid'].items():
    sit_, x_, lev_ = key.split('|')
    bo = g['borrowing']
    pk, cl = bo['peak_year_pct_gdp'], bo['peak_claim_pct_gdp']
    md.append(f"| {sit_} | {x_} | {lev_} | {f(g['six']['median'])} ({f(g['six']['p10'])} to {f(g['six']['p90'])}) | {pc(g['six']['never'])} | {pc(g['nine']['never'])} | {pc(g['refund']['paths_with_unpaid'])} | {pc(bo['paths_with_draw'])} | {f(pk['median'], 3) if pk else 'n/a'} | {f(cl['median'], 3) if cl else 'n/a'} |")
md += ['', '## 0b. Acceptance checks of the run', '', '```', json.dumps(I['acceptance'], indent=1, default=str), '```', '']
rows = list(csv.DictReader(open(f'{D}/ribbons.csv', encoding='utf-8')))
md += ['## 4. One lever at a time: the six\'s median time (years) and never-share, nine\'s never-share', '', '| situation | lever | value | six median (P10 to P90) | six never | nine never |', '|---|---|---|---|---|---|']
seen = {}
for r in rows:
    seen.setdefault((r['situation'], r['lever'], r['value']), {})[r['metric']] = r
for (s, lev, val), m in seen.items():
    if 'skipped' in m:
        md.append(f"| {s} | {lev} | {val} | skipped: {m['skipped']['label'][9:]} | | |")
        continue
    a, b, c = m['six_median_time'], m['six_never_share'], m['nine_never_share']
    md.append(f"| {s} | {lev} | {val} | {f(a['p50'])} ({f(a['p10'])} to {f(a['p90'])}) | {pc(float(b['p50']))} | {pc(float(c['p50']))} |")
cube = list(csv.DictReader(open(f'{D}/cube.csv', encoding='utf-8')))
md += ['', '## 5. The cube', '', '| situation | levy | x | end threshold | gap | six median time | nine never % | promise severity | fund failure % |', '|---|---|---:|---|---|---:|---:|---:|---:|']
md += [f"| {c['situation']} | {c['levy']} | {c['x']} | {c['end_threshold']} | {c['gap']} | {f(c['six_median_time'])} | {pc(float(c['nine_never_share'] or 0))} | {f(c['promise_severity'], 3)} | {pc(float(c['fund_failure'] or 0))} |" for c in cube]
open(f'{D}/tables.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
print('\n'.join(md))
