"""301c S1 tables: reads OUT/runs.jsonl and OUT/grid.json from `run.py`; writes OUT/tables.md and OUT/cells.csv. Run: python -I results/301c-levy-baseline/tables.py OUT
Three seeds of 1,000 paths are pooled (counts added). Shares of failures are of the failing paths of the cell. A section that raises prints 'This section failed' and the rest still runs."""
import sys, os, json, csv, collections, traceback
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
G = json.load(open(f'{OUT}/grid.json')) if os.path.exists(f'{OUT}/grid.json') else {}
R = [json.loads(l) for l in open(f'{OUT}/runs.jsonl')]
CELLS = collections.OrderedDict()
for r in sorted(R, key=lambda r: (r['sit'], r['case'] != 'constant', r['case'], r['x'], r['seed'])):
    CELLS.setdefault((r['sit'], r['case'], r['x']), []).append(r)


def wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def pool(rs):
    n = sum(r['n'] for r in rs)
    d = dict(n=n, seeds=len(rs))
    for k in ('political_failures', 'fund_failures', 'L_start_empty', 'L_start_below', 'L_start_at_or_above', 'fail_year_is_loss', 'loss_run_1', 'loss_run_5', 'loss_run_10', 'before_fill', 'never_filled', 'refund_first', 'cost_first',
              'cause_slow_fill', 'cause_loss_run', 'cause_pace_rule', 'cause_other', 'fill_never'):
        d[k] = sum(r[k] for r in rs)
    yrs = np.array([y for r in rs for y in r['first_year']])
    d['y10'], d['y50'], d['y90'] = ([float(np.percentile(yrs, q)) for q in (10, 50, 90)] if len(yrs) else [None] * 3)
    d['success'] = 1 - d['political_failures'] / n
    d['ff'] = d['fund_failures'] / n
    d['ff_lo'], d['ff_hi'] = wilson(d['fund_failures'], n)
    d['loss_years_share'] = float(np.mean([r['loss_years_share'] for r in rs]))
    fy = [r['fill_year_mean'] for r in rs if r['fill_year_mean'] is not None]
    d['fill_year_mean'] = float(np.mean(fy)) if fy else None
    return d


P = {k: pool(v) for k, v in CELLS.items()}
pc = lambda v: '-' if v is None else f'{100 * v:.1f}%'
sh = lambda k, d: '-' if d['fund_failures'] == 0 else f"{100 * d[k] / d['fund_failures']:.0f}%"
label = lambda c: 'constant 2.82%' if c == 'constant' else 'K ' + c[1:]
L = ['# 301c S1: where the fund failures come from (pace fixed; 1,000 paths by three seeds; the 268c council, scenario none)', '',
     f"Run record: commit {G.get('commit', '?')}, seeds {G.get('seeds')}, {G.get('runs', len(R))} runs, wall {G.get('wall_s', '?')} s. A failure = the first year with an unpaid refund or cost. Loss run = a loss year (levy 0) within the 5 years before the failure (1 and 10 in the cause table). 'L start' = L at the start of the failure year against its floor L*.", '']


def section(name, fn):
    try:
        fn()
    except Exception:
        L.extend([f'## {name}', '', 'This section failed:', '```', traceback.format_exc()[-1500:], '```', ''])


def early():
    L.extend(['## Early check against 293c (200 paths by five seeds at its boundary pace)', '', '| situation | case | x | success | fund failure (95%) | 293c |', '|---|---|---:|---:|---|---|'])
    ref = {('constant', 'a'): '0% at 23.4', ('constant', 'b'): '0% at 48.5', ('K0.00', 'a'): '33% at 16.9', ('K0.00', 'b'): '12% at 35.6'}
    for (c, s), x in (G.get('early_check_points') and {tuple(k.split('|')): v for k, v in G['early_check_points'].items()} or {}).items():
        d = P.get((s, c, x))
        if d:
            L.append(f"| {s} | {label(c)} | {x:g} | {pc(d['success'])} | {pc(d['ff'])} ({pc(d['ff_lo'])} to {pc(d['ff_hi'])}) | {ref[(c, s)]} |")
    L.append('')


def failure_map():
    for sit in 'ab':
        xs = sorted({k[2] for k in P if k[0] == sit and k[2] in (5, 10, 15, 20, 25)})
        cs = list(dict.fromkeys(k[1] for k in P if k[0] == sit))
        L.extend([f'## situation {sit}: fund failure and political success at fixed pace', '', '| levy | ' + ' | '.join(f'x {x:g}: fund failure (success)' for x in xs) + ' |', '|---|' + '---|' * len(xs)])
        for c in cs:
            L.append(f'| {label(c)} | ' + ' | '.join(f"{pc(P[(sit, c, x)]['ff'])} ({pc(P[(sit, c, x)]['success'])})" if (sit, c, x) in P else '-' for x in xs) + ' |')
        L.append('')


def causes():
    for sit in 'ab':
        L.extend([f'## situation {sit}: the failing paths (pooled over x 5 to 25 with at least 20 failing paths in the cell)', '',
                  '| levy | x | failures | first year p10 / p50 / p90 | refund first | before fill | loss run w1 / w5 / w10 | failure year a loss year | L start empty / below L* / at or above | cause: slow fill / loss run / pace rule / other |', '|---|---:|---:|---|---:|---:|---|---:|---|---|'])
        for (s, c, x), d in P.items():
            if s != sit or d['fund_failures'] < 20 or x not in (5, 10, 15, 20, 25):
                continue
            f = d['fund_failures']
            L.append(f"| {label(c)} | {x:g} | {f} ({pc(d['ff'])}) | {d['y10']:.0f} / {d['y50']:.0f} / {d['y90']:.0f} | {sh('refund_first', d)} | {sh('before_fill', d)} | {sh('loss_run_1', d)} / {sh('loss_run_5', d)} / {sh('loss_run_10', d)} | {sh('fail_year_is_loss', d)} | "
                     f"{sh('L_start_empty', d)} / {sh('L_start_below', d)} / {sh('L_start_at_or_above', d)} | {sh('cause_slow_fill', d)} / {sh('cause_loss_run', d)} / {sh('cause_pace_rule', d)} / {sh('cause_other', d)} |")
        L.append('')


def statement():
    L.extend(['## Which cause dominates (failing paths pooled over the tranche cells with at least 20 failures)', ''])
    for sit in 'ab':
        tot = collections.Counter()
        for (s, c, x), d in P.items():
            if s == sit and c != 'constant' and d['fund_failures'] >= 20:
                for k in ('fund_failures', 'cause_slow_fill', 'cause_loss_run', 'cause_pace_rule', 'cause_other', 'loss_run_5', 'before_fill', 'L_start_at_or_above', 'L_start_empty'):
                    tot[k] += d[k]
        n = tot['fund_failures']
        if n:
            L.append(f"- situation {sit}: {n} failing paths. Slow fill {100 * tot['cause_slow_fill'] / n:.0f}%, loss-year run (not slow fill) {100 * tot['cause_loss_run'] / n:.0f}%, pace rule not holding {100 * tot['cause_pace_rule'] / n:.0f}%, other {100 * tot['cause_other'] / n:.0f}%. "
                     f"Any loss year in the 5 years before: {100 * tot['loss_run_5'] / n:.0f}%; before the reserves fill: {100 * tot['before_fill'] / n:.0f}%; L at or above L* at the start: {100 * tot['L_start_at_or_above'] / n:.0f}%; L empty at the start: {100 * tot['L_start_empty'] / n:.0f}%.")
    L.append('')


def csv_out():
    rows = [dict(sit=k[0], case=k[1], x=k[2], **{a: b for a, b in d.items() if not isinstance(b, list)}) for k, d in P.items()]
    with open(f'{OUT}/cells.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


for nm, fn in (('early check', early), ('failure map', failure_map), ('causes', causes), ('statement', statement)):
    section(nm, fn)
open(f'{OUT}/tables.md', 'w').write('\n'.join(L) + '\n')
csv_out()
print(f'tables: {len(P)} cells from {len(R)} runs')
