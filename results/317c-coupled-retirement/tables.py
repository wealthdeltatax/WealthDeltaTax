"""317c tables. Run: python -I results/317c-coupled-retirement/tables.py DIR. Reads runs.jsonl and meta.json of one stage (a situation and a GDP mode); writes DIR/tables.md.
Pooled over the seeds (200 paths each). Table 1, one row a cell: the end threshold reached (median year of the paths that get there, share that never do: a stall), fund failure, political failure, refund promise broken (an unpaid refund or cost), the six's and the nine's median
time to 100% replaced and never-share, the median wait (years) of a step by condition (a milestone, b fund floor, c dwell), passes and the share of paths still moving. Table 2 (by decade, medians over paths): threshold (GBP), payers (share, number),
six and nine replaced, net WDT and fund (% of GDP). A section that raises prints 'This section failed' with the last traceback line."""
import sys, json, traceback
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
META = json.load(open(f'{OUT}/meta.json'))
RUNS = [json.loads(l) for l in open(f'{OUT}/runs.jsonl')]
MD = []
w = lambda s='': MD.append(s)
END = META['end_gbp']


def cat(rs, k):
    return np.concatenate([np.asarray(r[k], float) for r in rs])


def cat2(rs, k):
    return np.concatenate([np.asarray(r[k], float) for r in rs], axis=1)


def med(a):
    a = np.asarray(a, float)
    a = a[~np.isnan(a)]
    return float(np.median(a)) if a.size else float('nan')


def pct(x):
    return f'{100 * float(np.mean(x)):.0f}%'


def timing(a):
    a = np.asarray(a, float)
    got = a > 0
    return f"{med(a[got]):.0f}" if got.any() else 'never', f'{100 * (1 - got.mean()):.0f}%'


def table1():
    w(f"# 317c, situation {META['situation']}, GDP {META['gdp']}: decoupled against coupled retirement")
    w()
    w(f"Run record: commit {META['commit']}, {META['minutes']} min, {META['paths']} paths by {len(META['seeds'])} seeds, {META['horizon']} years, start £{META['w_hi_gbp'] / 1e6:g}m to £{END:,.0f}, a ladder of {META['steps']} steps; failed jobs: {len(META['failed'])}.")
    if META['failed']:
        w('Failed: ' + '; '.join(META['failed'][:6]))
    w()
    w('| cell | end threshold: median year / never | fund fail | political fail | refund promise broken | six: median / never | nine: median / never | waited (a / b / c), median years | passes (max) | unsettled |')
    w('|---|---|---:|---:|---:|---|---|---|---:|---:|')
    for name in META['cells']:
        rs = [r for r in RUNS if r['cell'] == name]
        if not rs:
            continue
        e, s6, s9 = timing(cat(rs, 'end_year')), timing(cat(rs, 'six_years')), timing(cat(rs, 'nine_years'))
        brk = (cat(rs, 'refund_unpaid') > 0) | (cat(rs, 'cost_unpaid') > 0)
        wt = ' / '.join(f"{med(cat(rs, 'wait_' + q)):.0f}" for q in 'abc') if 'wait_a' in rs[0] else 'n/a'
        ps = f"{max(r['passes'] for r in rs)}" if 'passes' in rs[0] else '1'
        un = pct(cat(rs, 'unsettled')) if 'unsettled' in rs[0] else '0%'
        w(f"| {name} | {e[0]} / {e[1]} | {pct(cat(rs, 'fund_fail'))} | {pct(1 - cat(rs, 'success'))} | {pct(brk)} | {s6[0]} / {s6[1]} | {s9[0]} / {s9[1]} | {wt} | {ps} | {un} |")
    w()
    w('Waited: the years of the live ladder (before the end threshold) in which a step was due and the condition failed; a year can fail more than one. The staircase calendars (`cal_d5`, `cal_d10`) are the always-met trigger.')
    w()


def table2():
    ys = META['years']
    for name in META['cells']:
        rs = [r for r in RUNS if r['cell'] == name]
        if not rs:
            continue
        ak = rs[0]['adults_k']
        w(f'## {name}: by year, median over paths')
        w()
        w('| year | threshold £ | payers % | payers (thousands) | six replaced | nine replaced | net WDT % GDP | fund % GDP |')
        w('|---:|---:|---:|---:|---:|---:|---:|---:|')
        th_, pp, s6, s9, nt, st = (cat2(rs, k) for k in ('thr', 'payers_pct', 'six', 'nine', 'net_pct', 'stock_pct'))
        for i, y in enumerate(ys):
            p = med(pp[i])
            w(f'| {y} | {END * med(th_[i]):,.0f} | {p:.1f} | {p / 100 * ak:,.0f} | {med(s6[i]):.2f} | {med(s9[i]):.2f} | {med(nt[i]):.2f} | {med(st[i]):.1f} |')
        w()


def table3():
    w('## Severity of the refund promise (310c, `refund_total`, % of GDP over failing paths), median / max')
    w()
    w('| cell | failing paths | median | max |')
    w('|---|---:|---:|---:|')
    for name in META['cells']:
        rs = [r for r in RUNS if r['cell'] == name]
        if not rs:
            continue
        fail = (cat(rs, 'refund_unpaid') > 0) | (cat(rs, 'cost_unpaid') > 0)
        sv = np.concatenate([np.asarray(r['sev']['refund_total'], float) for r in rs])[fail]
        w(f"| {name} | {int(fail.sum())} | {med(sv):.2f} | {float(np.nanmax(sv)) if sv.size else float('nan'):.2f} |")
    w()


for name, f in (('table1', table1), ('table2', table2), ('table3', table3)):
    try:
        f()
    except Exception:
        w(f'*This section failed ({name}): {traceback.format_exc().splitlines()[-1]}*')
        w()
open(f'{OUT}/tables.md', 'w').write('\n'.join(MD))
