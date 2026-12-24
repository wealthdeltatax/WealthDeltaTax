"""288c S0: the tables of the driver run's files. Run from the repo root: python -I results/292c-headline/dry_tables.py DIR   (DIR holds headline.json, fan.csv, ribbons.csv, cube.csv, run-info.json)
Writes tables.md: (1) the six and the nine: the share of paths replaced by each year, the median, P10, P90 and the never-share; (2) the marks: unpaid refunds, political failure; (3) payers, net WDT, bloc, half and maj50 by decade;
(4) the ribbons: the six's median time and never-share, one lever at a time, with skipped cells and their reasons; (5) the cube. Every table carries run, brief and commit. Status labels are written by hand in the report (S2), not here."""
import sys, csv, json
D = sys.argv[1]
H = json.load(open(f'{D}/headline.json'))
I = json.load(open(f'{D}/run-info.json'))
NB = f"not by year {H['horizon']}"                                                    # 370c: a completion that has not happened by the horizon is "not by year N", not "never" (OA-20261211-01, item 1)
f = lambda v, d=1: 'n/a' if v is None or v == '' else f'{float(v):.{d}f}'
pc = lambda v: 'n/a' if v is None else f'{100 * v:.1f}'
AXN = {'severity': ('under 5', '5 to 10', '10 to 20', '20 or more'), 'persistence': ('1 to 9', '10 to 49', '50 to 99', '100 or more'), 'runway': ('30 or more', '20 to 30', '10 to 20', '5 to 10', 'under 5')}


def axes_tables(ax):
    """370c: the three axes of failure (author ruling 2026-12-12; 382c), each band a share of all paths: severity (maximum gap, % of GDP) and persistence (years in breach) are among paths with a breach, the rest never breach; the lowest runway from year 50 is over all paths."""
    out = [f"Breach: the replaced revenue not raised above {ax['breach_threshold_pct_gdp']}% of GDP in a year; censored at {ax['horizon']} years. Paths with a breach {pc(ax['paths_with_breach'])}%; never in breach {pc(ax['never_breach'])}%.", '']
    for k, ttl in (('severity', 'Severity: maximum gap, % of GDP'), ('persistence', 'Persistence: years in breach'), ('runway', 'Lowest runway from year 50: years (L over the structural gap)')):
        out += [f'| {ttl} | ' + ' | '.join(AXN[k]) + ' |', '|---|' + '---:|' * len(AXN[k]), '| share of all paths % | ' + ' | '.join(pc(ax[k][n]) for n in AXN[k]) + ' |', '']
    return out


NOAX = 'No axes for {w}: this run predates the axes (342c) and its files do not hold them. The retired flags are not read in their place; a run from the current branch writes the axes (and `paths.csv` at the reference point).'
BANDS = dict(severity=((0, 5), (5, 10), (10, 20), (20, 1e9)), persistence=((1, 10), (10, 50), (50, 100), (100, 1e9)), runway=((30, 1e9), (20, 30), (10, 20), (5, 10), (0, 5)))          # the edges of run.py's AX_SEV, AX_PER and AX_RUN


def axes_block(ax, where):
    return [NOAX.format(w=where), ''] if not ax else axes_tables(ax)


def axes_from_paths(rows):
    """388c: the same shares as `axes` of the run, from the per-path rows of paths.csv (one situation): severity and persistence among paths with a breach, the rest never breach."""
    n = len(rows)
    mg, yb, rw = [float(r['max_gap_pct_gdp']) for r in rows], [int(float(r['years_in_breach'])) for r in rows], [float(r['lowest_runway_from_year_50']) for r in rows]
    hit = [y > 0 for y in yb]
    sh = lambda ok: sum(1 for i in range(n) if ok(i)) / n
    ax = dict(horizon=H['horizon'], breach_threshold_pct_gdp=0.01, paths_with_breach=sh(lambda i: hit[i]), never_breach=sh(lambda i: not hit[i]))
    for k, v in (('severity', mg), ('persistence', yb)):
        ax[k] = {n_: sh(lambda i, lo=lo, hi=hi: hit[i] and lo <= v[i] < hi) for n_, (lo, hi) in zip(AXN[k], BANDS[k])}
    ax['runway'] = {n_: sh(lambda i, lo=lo, hi=hi: lo <= rw[i] < hi) for n_, (lo, hi) in zip(AXN['runway'], BANDS['runway'])}
    return ax


import os
PATHS = list(csv.DictReader(open(f'{D}/paths.csv', encoding='utf-8'))) if os.path.exists(f'{D}/paths.csv') else None


def paths_block(sit, ax):
    """The reference point read from paths.csv (every path), checked against the run's own `axes`; says so when the file is absent."""
    if PATHS is None:
        return [f'`paths.csv` is not in this folder: the reference point is read from `axes` of `headline.json` only.', '']
    rows = [r for r in PATHS if r['situation'] == sit]
    if not rows:
        return [f'`paths.csv` has no rows for situation {sit}.', '']
    got = axes_from_paths(rows)
    same = 'the same as `axes` of `headline.json`' if ax and all(abs(got[k][n] - ax[k][n]) < 1e-9 for k in ('severity', 'persistence', 'runway') for n in AXN[k]) and abs(got['paths_with_breach'] - ax['paths_with_breach']) < 1e-9 else 'NOT the same as `axes` of `headline.json`' if ax else 'not compared (no `axes` in `headline.json`)'
    yb = sorted(int(float(r['years_in_breach'])) for r in rows if int(float(r['years_in_breach'])) > 0)
    fb = sorted(int(float(r['first_breach_year'])) for r in rows if int(float(r['years_in_breach'])) > 0)
    med = lambda v: 'n/a' if not v else f'{v[len(v) // 2]}'
    return [f'Reference point read from `paths.csv` ({len(rows)} paths, x {rows[0]["x"]}, levy {rows[0]["levy"]}): {same}. Among paths with a breach: median first breach year {med(fb)}, median years in breach {med(yb)}. The columns for the retired flags in `paths.csv` are numerical diagnostics, not read here.', ''] + axes_tables(got) + ['']

md = [f"# 288c: the headline run: tables", '', f'Labels (370c): a completion not reached by the horizon is "not by year {H["horizon"]}", not "never"; the failure flags at 1e-9 of GDP are "numerical, not material" (the tiers above 0.01% and 0.1% of GDP are in section 2c).', '', f"Run `{H['run']}`, brief {H['brief']}, commit `{H['commit']}`, mode {H['mode']}, {H['paths']} paths in chunks of {H['chunk']}, {H['horizon']} years, point seed {H['seeds'][0]}; ribbons and cube pooled over seeds {H['seeds']}. "
      f"Gaps (lever not merged): {I['gaps']}. Cells that failed: {H['failed'] or 'none'}. Ribbons are a range across the grid, not a probability.", '']
for s in ('a', 'b'):
    h = H['point'][s]
    yrs = [y for y in h['six']['by_year']]
    md += [f'## Situation {s}', '', '### 1. Replaced: share of paths by year (%), and time from the start year (years)', '', '| | ' + ' | '.join(f'by {y}' for y in yrs) + ' | median | P10 | P90 | ' + NB + ', % |', '|---|' + '---:|' * (len(yrs) + 4)]
    for g, name in (('six', 'the six'), ('nine', 'the nine')):
        x = h[g]
        md.append(f'| {name} | ' + ' | '.join(pc(x['by_year'][y]) for y in yrs) + f" | {f(x['median'])} | {f(x['p10'])} | {f(x['p90'])} | {pc(x['never'])} |")
    r = h['refund']
    fs_ = h.get('from_start')
    if fs_:
        md += ['', 'Completion time, two counts: **calendar years from launch** (the table above) and years from the start of replacement (the count of 359c and 366c); first replacement year, median: ' + f(fs_['first_replacement_year_median']) + f"; started {pc(fs_['started_share'])}% of paths.", '',
               '| | from launch, median | from the start of replacement: median (P10 to P90) | ' + NB + ', % |', '|---|---:|---|---:|']
        md += [f"| {nm} | {f(h[g]['median'])} | {f(fs_[g]['median'])} ({f(fs_[g]['p10'])} to {f(fs_[g]['p90'])}) | {pc(fs_[g]['never'])} |" for g, nm in (('six', 'the six'), ('nine', 'the nine'))]
    md += ['', '### 2. The three axes of failure', ''] + axes_block(h.get('axes'), 'situation ' + s) + paths_block(s, h.get('axes')) + ['', '### 2b. The marks: the retired flags are numerical diagnostics (the axes above are the reading)', '', f"Paths with an unpaid refund (any year above 1e-9, numerical, not material): {pc(r['paths_with_unpaid'])}%; total to date at the end, median {f(r['total_median'], 3)}% of GDP; peak median {f(r['peak_median'], 3)}, maximum {f(r['peak_max'], 3)}; paths with political failure (any year above 1e-9 of GDP, numerical, not material; the materiality tiers are in section 2c): {pc(h['political_failure_share'])}%.", '',
           '### 3. Payers, net WDT and the bloc by decade (mean over paths)', '', '| decade ending | payers | net WDT % GDP | bloc | half | maj50 |', '|---:|---:|---:|---:|---:|---:|']
    md += [f"| {d} | {f(v['payer_share'], 3)} | {f(v['net_wdt_pct_gdp'], 2)} | {f(v['bloc'], 3)} | {f(v['half'], 3)} | {f(v['maj50'], 3)} |" for d, v in h['by_decade'].items()]
    md.append('')

def sev_rows(key, g):
    out = []
    for nm, label in (('shortfall', 'annual shortfall (replaced revenue not raised)'), ('unpaid_refund', 'unpaid refund stock')):
        v = g['severity'][nm]
        fb, mx, mg, tr = v['first_breach_year'], v['max_pct_gdp'], v['max_gbp'], v['tiers']
        out.append(f"| {key} | {label} | {pc(v['paths_with_breach'])} | {f(fb['p50'])} ({f(fb['p10'])} to {f(fb['p90'])}), {pc(fb['censored_at_horizon'])}% censored at {fb['horizon']} | {f(mx['p50'], 3)} / {f(mx['p90'], 3)} / {f(mx['p95'], 3)} | {f(mg['p50'], 3)} / {f(mg['p90'], 3)} / {f(mg['p95'], 3)} | "
                   f"{f(v['expected_shortfall_5pct'], 3)} | {f((v['gap_years_affected'] or {}).get('p50'))} / {f((v['gap_years_affected'] or {}).get('p90'))} | {f((v['longest_spell_affected'] or {}).get('p50'))} / {f((v['longest_spell_affected'] or {}).get('p90'))} | "
                   f"{f(v['cumulative_pct_gdp_years']['p50'], 3)} / {f(v['cumulative_pct_gdp_years']['p90'], 3)} | {' / '.join(pc(x) for x in tr.values())} |")
    return out


md += ['## 2c. Severity tiers: how bad, beside how often (not the ruled bands; the tiers above 1e-9, 0.01% and 0.1% of GDP; the point run, then the grid)', '',
       'Gap in % of GDP unless the column says pounds (the run\'s own GDP path, real pounds a year). Tiers: paths whose maximum is above 1e-9 ("numerical, not material"), above 0.01% of GDP, above 0.1% of GDP. A path with no breach has its first-breach year at the horizon (censored, never "never"). Gap-years and spell: among affected paths only (median / P90). Maximum: median / P90 / P95 across paths. Expected shortfall: mean of the maximum over the worst 5% of paths.', '',
       '| case | measure | paths with a breach % | first breach year, median (P10 to P90) | maximum gap % GDP (P50 / P90 / P95) | maximum gap, pounds (P50 / P90 / P95) | expected shortfall 5% | gap-years | longest spell | cumulative % GDP-years (P50 / P90) | tiers % (1e-9 / 0.01% / 0.1%) |', '|---|---|---:|---|---|---|---:|---|---|---|---|']
for s_ in ('a', 'b'):
    md += sev_rows(f'point, situation {s_}', H['point'][s_])
for key, g in H['grid'].items():
    md += sev_rows(key.replace('|', ' / '), g)
md += ['', 'Cumulative event shares (% of paths) by year 30, 50, 100, 300, the point run:', '', '| situation | year | unpaid refund (1e-9, numerical, not material) | political failure (1e-9, numerical, not material) | government draw | six not done | nine not done |', '|---|---:|---:|---:|---:|---:|---:|']
for s_ in ('a', 'b'):
    for y, e in H['point'][s_]['severity']['event_shares'].items():
        md.append(f"| {s_} | {y} | {pc(e['unpaid_refund'])} | {pc(e['political_failure'])} | {pc(e['government_draw'])} | {pc(e['six_not_done'])} | {pc(e['nine_not_done'])} |")
md += ['', 'The completion curves (share of paths with the six and the nine replaced, by year; the horizon is censoring) are in `completion.csv`; the fan of the annual shortfall (P10, P25, median, P75, P90, P95) in `shortfall_fan.csv`.', '']

md += ['## 0. The x by levy grid (every case a point run): the six\'s median time (years), share of the six and the nine not complete by the horizon, refund failure, borrowing', '',
       '| situation | x | levy | six median, calendar years from launch (P10 to P90) | six ' + NB + ', % | nine ' + NB + ', % | paths with an unpaid refund % (1e-9, numerical, not material) | paths with a borrowing draw % | peak draw, median % GDP | peak claim, median % GDP |', '|---|---:|---|---|---:|---:|---:|---:|---:|---:|']
for key, g in H['grid'].items():
    sit_, x_, lev_ = key.split('|')
    bo = g['borrowing']
    pk, cl = bo['peak_year_pct_gdp'], bo['peak_claim_pct_gdp']
    md.append(f"| {sit_} | {x_} | {lev_} | {f(g['six']['median'])} ({f(g['six']['p10'])} to {f(g['six']['p90'])}) | {pc(g['six']['never'])} | {pc(g['nine']['never'])} | {pc(g['refund']['paths_with_unpaid'])} | {pc(bo['paths_with_draw'])} | {f(pk['median'], 3) if pk else 'n/a'} | {f(cl['median'], 3) if cl else 'n/a'} |")
md += ['', 'Labels. Every completion time above is **calendar years from launch**; the years from the start of replacement are in `headline.json` (`from_start`) and in the point tables, with the first replacement year. The borrowing draw share is for the headline fund (A2, s 6, cap flag off, a labelled choice, not a result); the 359c rows (a 6.7%, b 2.8% at x 10, N1) are the base fund A2 s 3, and 361c has 5.5% for the base against 0.7% for A2 s 6 (a). Severity (section 2b) covers the 32 grid and point cases, not the ribbon and cube cells.', '',
       '### Accepted limits (the run record)', ''] + [f'- {x}' for x in H.get('accepted_limits', [])]
md += ['', '## 0a. The three axes of failure, every case (shares of all paths %; severity and persistence are among paths with a breach; breach above 0.01% of GDP, censored at the horizon)', '',
       '| situation | x | levy | breach | sev under 5 | 5 to 10 | 10 to 20 | 20 or more | pers 1 to 9 | 10 to 49 | 50 to 99 | 100 or more | runway 30 or more | 20 to 30 | 10 to 20 | 5 to 10 | under 5 |', '|---|---:|---|' + '---:|' * 14]
for key, g in H['grid'].items():
    sit_, x_, lev_ = key.split('|')
    ax = g.get('axes')
    if not ax:
        md.append(f'| {sit_} | {x_} | {lev_} | no axes in this run |' + ' |' * 14)
        continue
    md.append(f'| {sit_} | {x_} | {lev_} | {pc(ax["paths_with_breach"])} | ' + ' | '.join(pc(ax[k][n]) for k in ('severity', 'persistence', 'runway') for n in AXN[k]) + ' |')
md += ['', '## 0b. Acceptance checks of the run', '', '```', json.dumps(I['acceptance'], indent=1, default=str), '```', '']
rows = list(csv.DictReader(open(f'{D}/ribbons.csv', encoding='utf-8')))
md += ['## 4. One lever at a time: the six\'s median time (years) and the share not complete by the horizon, the nine\'s share', '', '| situation | lever | value | six median (P10 to P90) | six ' + NB + ' | nine ' + NB + ' |', '|---|---|---|---|---|---|']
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
md += ['', '## 5. The cube', '', '| situation | levy | x | end threshold | gap | six median time | nine ' + NB + ', % | promise severity | fund failure % (1e-9, numerical, not material) |', '|---|---|---:|---|---|---:|---:|---:|---:|']
md += [f"| {c['situation']} | {c['levy']} | {c['x']} | {c['end_threshold']} | {c['gap']} | {f(c['six_median_time'])} | {pc(float(c['nine_never_share'] or 0))} | {f(c['promise_severity'], 3)} | {pc(float(c['fund_failure'] or 0))} |" for c in cube]
open(f'{D}/tables.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
print('\n'.join(md))
