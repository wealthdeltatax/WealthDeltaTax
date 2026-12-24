"""336c: tables of the fund-cap study. Reads OUT/runs.jsonl and meta.json (results/207c-fund-cap/run.py); writes OUT/tables.md. Each figure is the mean over the seeds of the per-seed median (counts are summed).
Run: python -I results/207c-fund-cap/tables.py OUT"""
import sys, json
from collections import defaultdict

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
rows = [json.loads(l) for l in open(f'{OUT}/runs.jsonl')]
meta = json.load(open(f'{OUT}/meta.json'))
cells = defaultdict(list)
for r in rows:
    cells[r['sit'], r['use'], r['c'] or 0].append(r)
KEYS = sorted(cells, key=lambda k: (k[0], k[1] != 'off', k[1], k[2]))
YEARS = [y for y in ('50', '100', '150', '300') if y in rows[0]['fund']]


def mean(v):
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if v else None


def f(x, d=1):
    return '-' if x is None else (f'{x:.3g}' if abs(x) >= 1000 else f'{x:.{d}f}')


def table(title, head, line):
    out = ['', f'## {title}', '', '| sit | use | c | ' + ' | '.join(head) + ' |', '|---|---|---:|' + '---:|' * len(head)]
    for k in KEYS:
        out.append(f"| {k[0]} | {k[1]} | {k[2] or '-'} | " + ' | '.join(line(cells[k])) + ' |')
    return out


out = ['# 336c: a cap on the fund above its target', '', f"run commit {meta['commit']}, brief 336c, {meta['paths']} paths per seed, seeds {meta['seeds']}, {meta['horizon']} years."]
out += table('Where the cap binds and the pace', ['paths bound %', 'first year', 'six years', 'nine years', 'never six %', 'never nine %'],
             lambda rs: [f(100 * mean([r['bound_share'] for r in rs])), f(mean([r['bound_year_median'] for r in rs])), f(mean([r['y6_median'] for r in rs])), f(mean([r['y9_median'] for r in rs])),
                         f(100 * mean([r['never6'] for r in rs])), f(100 * mean([r['never9'] for r in rs]))])
out += table('The fund, % of GDP (median path), and L over L* in the last year', [f'year {y}' for y in YEARS] + ['L / L* end'],
             lambda rs: [f(mean([r['fund'][y][1] for r in rs])) for y in YEARS] + [f(mean([r['L_over_target_end'] for r in rs]), 2)])
for key, name in (('net', 'Net WDT (after refunds and rebate)'), ('wdt', 'WDT before the rebate'), ('rebate', 'Rebate'), ('cap_cut', 'Cap release spent on cuts')):
    out += table(f'{name}, % of GDP, mean of the ten years to', [f'year {y}' for y in YEARS], lambda rs, key=key: [f(mean([r['window'][y][key] for r in rs]), 2) for y in YEARS])
out += table('Unpaid refunds and political failure', ['paths with unpaid refunds', 'paths with political failure (diagnostic)'] ,
             lambda rs: [str(sum(r['refund_fail'] for r in rs)), str(sum(r['political'] for r in rs))])
names = sorted({k for r in rows for k, v in r['severity'].items() if v})
if names:
    out += table('Severity of unpaid refunds (median over failing paths / worst), 310c marks', names,
                 lambda rs: [(lambda m: '-' if not m else f"{f(mean([x['median'] for x in m]), 2)} / {f(max(x['max'] for x in m), 2)}")([r['severity'][n] for r in rs if r['severity'].get(n)]) for n in names])
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon."
out.insert(1, '')
out.insert(2, NO_AXES)
open(f'{OUT}/tables.md', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
