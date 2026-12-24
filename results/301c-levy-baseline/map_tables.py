"""301c S3 tables: reads OUT from `map.py` (cases.json ruling.jsonl grid.json runs.jsonl bloc.jsonl h300.jsonl meta.json); writes OUT/tables.md and OUT/cells.csv. Run: python -I results/301c-levy-baseline/map_tables.py OUT
Three seeds are pooled (counts added). Fund failure = `insolvent_year > 0` (the first unpaid refund or cost), the definition used; the 293c definition is shown where the ruling asks. A section that raises prints
'This section failed' and the rest runs. Medians of years are read from the histograms of the year the six (nine) are fully replaced, among paths that finished within the horizon."""
import sys, os, json, csv, collections, traceback
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
rd = lambda f: [json.loads(l) for l in open(f'{OUT}/{f}')] if os.path.exists(f'{OUT}/{f}') else []
C, G, META = (json.load(open(f'{OUT}/{f}')) if os.path.exists(f'{OUT}/{f}') else {} for f in ('cases.json', 'grid.json', 'meta.json'))
RUL, RUNS, BLOC, H3 = rd('ruling.jsonl'), rd('runs.jsonl'), rd('bloc.jsonl'), rd('h300.jsonl')
CASES = C.get('cases', {})
order = list(CASES)
pc = lambda v: '-' if v is None else f'{100 * v:.1f}%'
f1 = lambda v: '-' if v is None or v != v else f'{v:.1f}'
rows, L = [], ['# 301c S3: the corporate levy baseline map', '',
               f"Run record: commit {META.get('commit', '?')}, seeds {META.get('seeds')}, {META.get('n_small')} paths a seed for the pace search, {META.get('n_big')} for the cells, {META.get('n_bloc')} for the bloc, "
               f"wall {META.get('minutes', '?')} min. K for a net levy target N is N over the mean calm unit levy {C.get('mean_unit', float('nan')):.3f} (100-year mean over {C.get('unit_paths')} paths), so N is the 100-year mean net receipt "
               'at full phase; P is the ramp in years (0 = full from year 1). Situation a: 1.1% growth; b: 2.1%. Scenario none, the 268c council. Fund failure = the first year with an unpaid refund or cost (`insolvent_year`). '
               "Today's corporation tax and business rates are 2.89% of GDP.", '']


def wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def section(name, fn):
    try:
        fn()
    except Exception:
        L.extend([f'## {name}', '', 'This section failed:', '```', traceback.format_exc()[-1500:], '```', ''])


def ruling():
    L.extend(['## The ruling: K 0 in (a), fund failure across the pace (1,000 paths by three seeds)', '', '| x | paths | fund failure, insolvent_year > 0 | fund failure, 293c definition | political failure |', '|---:|---:|---:|---:|---:|'])
    by = collections.defaultdict(list)
    for r in RUL:
        by[r['x']].append(r)
    for x in sorted(by):
        rs = by[x]
        n = sum(r['n'] for r in rs)
        i, f, p = (sum(r[k] for r in rs) for k in ('insolvent', 'fund_fail_293c', 'political_failures'))
        lo, hi = wilson(i, n)
        L.append(f'| {x:g} | {n} | {pc(i / n)} ({pc(lo)} to {pc(hi)}) | {pc(f / n)} | {pc(p / n)} |')
        rows.append(dict(section='ruling', case='N0', sit='a', x=x, paths=n, fund_failure=i / n, fund_failure_293c=f / n, political_failure=p / n))
    L.append('')


def medyear(h, q=0.5):
    h = np.asarray(h, float)
    return float(np.searchsorted(np.cumsum(h) / h.sum(), q) + 1) if h.sum() else None


def pooled(kind):
    d = collections.defaultdict(list)
    for r in RUNS:
        if r['kind'] == kind:
            d[(r['sit'], r['case'], r['x'])].append(r)
    return d


def stats(rs):
    n = sum(r['n'] for r in rs)
    o = dict(n=n, success=1 - sum(r['political_failures'] for r in rs) / n, ff=sum(r['insolvent'] for r in rs) / n, ff293=sum(r['fund_fail_293c'] for r in rs) / n, started=sum(r['started'] for r in rs))
    for k in ('six', 'nine'):
        h = np.sum([r[f'hist_{k}'] for r in rs], axis=0)
        o[k + '_done'] = sum(r[k + '_done'] for r in rs) / max(o['started'], 1)
        o[k + '_p50'], o[k + '_p90'] = medyear(h, 0.5), medyear(h, 0.9)
    for k in ('M1b_mean', 'levy_gross_mean'):
        o[k] = float(np.mean([r[k] for r in rs]))
    o['M1_dec'] = np.mean([r['M1_dec'] for r in rs], axis=0)
    o['M1b_dec'] = np.mean([r['M1b_dec'] for r in rs], axis=0)
    o['gross_dec'] = np.mean([r['levy_gross_dec'] for r in rs], axis=0)
    return o


def pace():
    L.extend(['## The map at the solved pace (the 75% line): 1,000 paths by three seeds', '', 'x is the pace at which 75% of paths stay politically successful (200 paths by three seeds; 293c\'s search). '
              'Six and nine: median and P90 year of full replacement among the paths that start, and the share that finish within 100 years.', '',
              '| situation | case | K | x | success | fund failure (95%) | six: median / P90; finished | nine: median / P90; finished | levy net, mean % GDP | levy gross, mean % GDP | levy share of inflow, decade 1 / 3 / 10 |', '|---|---|---:|---:|---:|---|---|---|---:|---:|---|'])
    for sit in ('a', 'b'):
        for c in order:
            for (s, cc, x), rs in sorted(pooled('pace').items()):
                if s != sit or cc != c:
                    continue
                o = stats(rs)
                lo, hi = wilson(round(o['ff'] * o['n']), o['n'])
                dec = lambda d: o['M1b_dec'][d]
                K = CASES[c].get('K')
                L.append(f"| {sit} | {c} | {'-' if K is None else f'{K:.3f}'} | {x:g} | {pc(o['success'])} | {pc(o['ff'])} ({pc(lo)} to {pc(hi)}) | {f1(o['six_p50'])} / {f1(o['six_p90'])}; {pc(o['six_done'])} | "
                         f"{f1(o['nine_p50'])} / {f1(o['nine_p90'])}; {pc(o['nine_done'])} | {o['M1b_mean']:.2f} | {o['levy_gross_mean']:.2f} | {dec(0):.2f} / {dec(2):.2f} / {dec(9):.2f} |")
                rows.append(dict(section='pace', sit=sit, case=c, K=K, x=x, paths=o['n'], success=o['success'], fund_failure=o['ff'], six_p50=o['six_p50'], six_p90=o['six_p90'], six_done=o['six_done'],
                                 nine_p50=o['nine_p50'], nine_p90=o['nine_p90'], nine_done=o['nine_done'], levy_net=o['M1b_mean'], levy_gross=o['levy_gross_mean']))
    L.append('')


def fixed():
    L.extend(['## Fund failure at a fixed pace x = 10 and 20 (1,000 paths by three seeds; insolvent_year > 0)', '', '| situation | case | K | x 10: fund failure (success) | x 20: fund failure (success) |', '|---|---|---:|---|---|'])
    d = pooled('fixed')
    for sit in ('a', 'b'):
        for c in order:
            cells = []
            for x in (10, 20):
                rs = d.get((sit, c, float(x))) or d.get((sit, c, x))
                cells.append('-' if not rs else (lambda o: f"{pc(o['ff'])} ({pc(o['success'])})")(stats(rs)))
                if rs:
                    o = stats(rs)
                    rows.append(dict(section='fixed', sit=sit, case=c, K=CASES[c].get('K'), x=x, paths=o['n'], success=o['success'], fund_failure=o['ff']))
            K = CASES[c].get('K')
            L.append(f"| {sit} | {c} | {'-' if K is None else f'{K:.3f}'} | {cells[0]} | {cells[1]} |")
    L.append('')


def bloc():
    L.extend(['## The beneficiary bloc (M16) at the solved pace (200 paths of the first seed)', '', 'Share of households with a position above zero at years 30 / 50 / 100, `six` and `nine` replaced; "first" is the mean first year above 50%; "held" the share that stay above.', '',
              '| situation | case | six: y30 / y50 / y100; first; held | nine: y30 / y50 / y100; first; held |', '|---|---|---|---|'])
    for sit in ('a', 'b'):
        for c in order:
            for r in (r for r in BLOC if r['sit'] == sit and r['case'] == c):
                cell = lambda k: ' / '.join(pc(r[k]['share_y'][y]) for y in ('30', '50', '100')) + f"; {f1(r[k]['first_year_mean'])}; {pc(r[k]['held_share'])}"
                L.append(f"| {sit} | {c} | {cell('six')} | {cell('nine')} |")
    L.append('')


def h300():
    L.extend(['## 300 years at the solved pace (200 paths of the first seed; the pace is not re-solved)', '', '| situation | case | six finished by 100 / 300 | six median year | nine finished by 100 / 300 | nine median year | political failure |', '|---|---|---|---|---|---|---:|'])
    for sit in ('a', 'b'):
        for c in order:
            for r in (r for r in H3 if r['sit'] == sit and r['case'] == c):
                row = []
                for k in ('six', 'nine'):
                    h = np.asarray(r[f'hist_{k}'], float)
                    row += [f"{pc(h[:100].sum() / r['n'])} / {pc(h.sum() / r['n'])}", f1(medyear(h))]
                L.append(f"| {sit} | {c} | {row[0]} | {row[1]} | {row[2]} | {row[3]} | {pc(r['political_failures'] / r['n'])} |")
    L.append('')


for nm, fn in (('ruling', ruling), ('pace', pace), ('fixed', fixed), ('bloc', bloc), ('h300', h300)):
    section(nm, fn)
open(f'{OUT}/tables.md', 'w').write('\n'.join(L) + '\n')
if rows:
    names = list({k: 0 for r in rows for k in r})
    with open(f'{OUT}/cells.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=names, restval='')
        w.writeheader()
        w.writerows(rows)
print('\n'.join(L))
