"""319c tables. Run: python -I results/319c-threshold-map/tables.py DIR. Reads runs.jsonl and meta.json of one stage (a situation and a group of cells); writes DIR/tables.md.
Pooled over the seeds (200 paths each). Table 1, one row a cell: the end threshold reached (median year of the paths that get there, share that never do), the year both reserves fill (median, never), fund failure, political failure, refund promise broken,
the six's and the nine's median time to 100% replaced and never-share, and `maj50`: the median first year it reaches 50% of households (of the paths that get there) and the share that never do, the share of paths where it then stays above 50% for 10, 25 and 50 more years,
the median year it falls back, and the mean share of the horizon above 50%, for the nine and for the six taxes retired. Table 2 (by decade, medians over paths; the bloc, `half` and `maj50` are means over paths of shares of households): threshold, payers (share, number), six and nine replaced, net WDT and fund (S + L),
% of GDP. Table 3: severity of the refund promise (310c). A section that raises prints 'This section failed' with the last traceback line."""
import sys, json, traceback
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
META = json.load(open(f'{OUT}/meta.json'))
RUNS = [json.loads(l) for l in open(f'{OUT}/runs.jsonl')]
MD = []
w = lambda s='': MD.append(s)
CELLS = META['cells']


def rows(name):
    return [r for r in RUNS if r['cell'] == name]


def cat(rs, k):
    return np.concatenate([np.asarray(r[k], float) for r in rs])


def cat2(rs, k):
    return np.concatenate([np.asarray(r[k], float) for r in rs], axis=1)


def dur(rs, k, tag):
    return np.concatenate([np.asarray(r['support'][tag]['dur'][k], float) for r in rs])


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
    w(f"# 319c, situation {META['situation']}, group {META['group']}: the threshold map")
    w()
    w(f"Run record: commit {META['commit']}, {META['minutes']} min, {META['paths']} paths by {len(META['seeds'])} seeds, {META['horizon']} years, opening reserve {META['reserve_pct']}% of year-1 GDP, government pays the fund's running cost for {META['gov_years']} years; failed jobs: {len(META['failed'])}.")
    w(f"All adults: {META['all_adults']}.")
    if META['failed']:
        w('Failed: ' + '; '.join(META['failed'][:6]))
    w()
    w('| cell | levy | carry | incidence | end £ | end reached: median year / never | reserves fill: median / never | fund fail (diagnostic) | political fail (diagnostic) | refund promise broken | six: median / never | nine: median / never '
      '| maj50 (nine) first: median / never | holds 10 / 25 / 50 y | falls back: median year | years above 50% | maj50 (six) first: median / never | holds 10 / 25 / 50 y | falls back: median year | years above 50% |')
    w('|---|---|---|---|---:|---|---|---:|---:|---:|---|---|---|---|---:|---:|---|---|---:|---:|')
    for name, c in CELLS.items():
        rs = rows(name)
        if not rs:
            continue
        e, fl, s6, s9 = timing(cat(rs, 'end_year')), timing(cat(rs, 'fill')), timing(cat(rs, 'six_years')), timing(cat(rs, 'nine_years'))
        brk = (cat(rs, 'refund_unpaid') > 0) | (cat(rs, 'cost_unpaid') > 0)

        def mj(tag):
            mf, fb = timing(dur(rs, 'first', tag)), dur(rs, 'fall', tag)
            return (f"{mf[0]} / {mf[1]} | " + ' / '.join(pct(dur(rs, f'hold{k}', tag)) for k in META['hold']) + f" | {med(fb[fb > 0]) if (fb > 0).any() else 'none'} | {pct(dur(rs, 'above', tag))}")
        w(f"| {name} | {c['levy']} | {'on' if c['carry'] else 'off'} | {c['inc']} | {c['end_gbp']:,.0f} | {e[0]} / {e[1]} | {fl[0]} / {fl[1]} | {pct(cat(rs, 'fund_fail'))} | {pct(1 - cat(rs, 'success'))} | {pct(brk)} | {s6[0]} / {s6[1]} | {s9[0]} / {s9[1]} "
          f"| {mj('nine')} | {mj('six')} |")
    w()
    w('`maj50`: at least 50% of households with a net tax cut of at least half their old bill after the WDT (M16b). "Holds" is the share of all paths where it reaches 50% and stays at or above it for that many more years (a window cut at the horizon). Both readings are given: the nine taxes retired (the headline of 315c, the author benchmark) and the six, under the cell\'s incidence method.')
    w()


def table2():
    ys = META['years']
    for name, c in CELLS.items():
        rs = rows(name)
        if not rs:
            continue
        ak = rs[0]['adults_k']
        w(f'## {name}: by year')
        w()
        w('| year | threshold £ | payers % | payers (thousands) | six replaced | nine replaced | net WDT % GDP | fund % GDP | bloc six / nine | half six / nine | maj50 six / nine |')
        w('|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|')
        th_, pp, s6, s9, nt, st = (cat2(rs, k) for k in ('thr', 'payers_pct', 'six', 'nine', 'net_pct', 'stock_pct'))
        sp = {(g, q): np.mean([r['support'][g][q] for r in rs], axis=0) for g in ('six', 'nine') for q in ('share', 'half', 'maj50')}
        for i, y in enumerate(ys):
            p = med(pp[i])
            w(f"| {y} | {c['end_gbp'] * med(th_[i]):,.0f} | {p:.1f} | {p / 100 * ak:,.0f} | {med(s6[i]):.2f} | {med(s9[i]):.2f} | {med(nt[i]):.2f} | {med(st[i]):.1f} | " + ' | '.join(f"{100 * sp['six', q][i]:.0f}% / {100 * sp['nine', q][i]:.0f}%" for q in ('share', 'half', 'maj50')) + ' |')
        w()


def table3():
    w('## Severity of the refund promise (310c, `refund_total`, % of GDP over failing paths), median / max')
    w()
    w('| cell | failing paths | median | max |')
    w('|---|---:|---:|---:|')
    for name in CELLS:
        rs = rows(name)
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
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon."
MD.insert(1, '')
MD.insert(2, NO_AXES)
open(f'{OUT}/tables.md', 'w').write('\n'.join(MD))
