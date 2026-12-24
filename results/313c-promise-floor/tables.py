"""313c: tables of the promise-floor study. Reads OUT/runs.jsonl and meta.json (results/313c-promise-floor/run.py); writes OUT/tables.md and OUT/cells.csv.
Per cell (sit, scenario, cost rule, levy, path) over the seeds: the smallest c with no unpaid refund in any year of 300, per seed and pooled (the largest of the seeds; `none` = no c of the grid holds in some seed);
what the rule costs at the pooled c against c = 0 (the six's and the nine's median years to replace, the share never finished, the reserve S + L as % of GDP, political paths); every residual failure with 310c's severity;
and, for a cell no c holds, why (the reserve held going into the first failing year and the refund then due, as multiples of that year's liability) and the backstop line that would hold (the peak unpaid refund; a measure, not a recommendation).
Where a seed did not try the pooled c, its point at the next c it did try is used. Run: python -I results/313c-promise-floor/tables.py OUT"""
import sys, json, csv, statistics as st
from collections import defaultdict

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
rows = [json.loads(l) for l in open(f'{OUT}/runs.jsonl')]
meta = json.load(open(f'{OUT}/meta.json'))
cells = defaultdict(list)
for r in rows:
    cells[r['sit'], r['adv'], r['rule'], r['levy'], r['path'] or 'fixed'].append(r)


def pooled(rs):
    h = [r['holds_at'] for r in rs]
    return None if any(v is None for v in h) else max(h)


def at(r, c):
    """The seed's point at c, or at the next c it tried; the last point when c is above all it tried."""
    pts = sorted(r['points'], key=lambda p: p['cover'])
    return next((p for p in pts if p['cover'] >= c), pts[-1]) if pts else None


def mean(v):
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if v else None


def f(x, d=1):
    return '-' if x is None else (f'{x:.{d}f}' if isinstance(x, float) else str(x))


def sev(pts, k):
    m = [p['severity'][k] for p in pts if p and p['severity'].get(k)]
    return '-' if not m else f"{st.median([x['median'] for x in m]):.1f} / {max(x['max'] for x in m):.1f}"


out = [f"# 313c: the refund promise for the whole life of the system\n", f"run commit {meta['commit']}, brief 313c, paths {meta['paths']} per seed, seeds {meta['seeds']}, {meta['horizon']} years, c in {meta['covers']}, reference fall {meta['fall']}, jobs {meta['jobs']}, skipped {meta.get('skipped', 0)}.\n",
       "The smallest c with no unpaid refund in any year of the horizon (`none`: no c of the grid holds in some seed). c = 0 is today's rule.\n",
       "| sit | scenario | cost rule | levy | path | opening seed % GDP | per seed | pooled |", "|---|---|---|---|---|---:|---|---|"]
csvr = []
for k in sorted(cells, key=lambda k: (k[0], k[2], k[3], k[1], k[4])):
    rs = sorted(cells[k], key=lambda r: r['seed'])
    pl = pooled(rs)
    seedp = next((p['seed_pct'] for r in rs for p in r['points']), None)
    out.append(f"| {' | '.join(k[:1] + (k[1], k[2], k[3], k[4]))} | {f(seedp, 2)} | {', '.join('none' if r['holds_at'] is None else f(r['holds_at'], 1) for r in rs)} | {'none' if pl is None else f(pl, 1)} |")
    csvr.append(dict(zip(('sit', 'scenario', 'rule', 'levy', 'path'), k)) | dict(pooled='none' if pl is None else pl, per_seed=' '.join('none' if r['holds_at'] is None else str(r['holds_at']) for r in rs)))

out += ["", "## What the rule costs at the pooled c, against c = 0 (cells where c = 0 does not hold and some c does)", "Years to replace the six / the nine from the start year, median over the paths that finish (mean of the seeds); never = share of paths unfinished at the horizon (%); reserve = S + L as % of GDP (median path mean); paused = median paused years; political = paths with a political failure (of all seeds).\n",
        "| sit | scenario | cost rule | levy | path | c | six c=0 | six c | delay six | nine c=0 | nine c | delay nine | never six 0 / c | never nine 0 / c | reserve 0 / c | paused 0 / c | political failure 0 / c (diagnostic) |", "|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---|"]
for k in sorted(cells, key=lambda k: (k[0], k[2], k[3], k[1], k[4])):
    rs = sorted(cells[k], key=lambda r: r['seed'])
    pl = pooled(rs)
    if not pl:
        continue
    a, b = [at(r, 0.0) for r in rs], [at(r, pl) for r in rs]
    m = lambda ps, key: mean([p[key] for p in ps])
    d6, d9 = (None if m(b, 'y6_median') is None or m(a, 'y6_median') is None else m(b, 'y6_median') - m(a, 'y6_median')), (None if m(b, 'y9_median') is None or m(a, 'y9_median') is None else m(b, 'y9_median') - m(a, 'y9_median'))
    out.append(f"| {' | '.join((k[0], k[1], k[2], k[3], k[4]))} | {pl} | {f(m(a, 'y6_median'))} | {f(m(b, 'y6_median'))} | {f(d6)} | {f(m(a, 'y9_median'))} | {f(m(b, 'y9_median'))} | {f(d9)} | {f(100 * m(a, 'never6'))} / {f(100 * m(b, 'never6'))} | {f(100 * m(a, 'never9'))} / {f(100 * m(b, 'never9'))} | {f(m(a, 'reserve_mean_pct_gdp'))} / {f(m(b, 'reserve_mean_pct_gdp'))} | {f(m(a, 'paused_years'))} / {f(m(b, 'paused_years'))} | {sum(p['political'] for p in a)} / {sum(p['political'] for p in b)} |")
    csvr[[i for i, r in enumerate(csvr) if (r['sit'], r['scenario'], r['rule'], r['levy'], r['path']) == k][0]].update(delay6=d6, delay9=d9)

out += ["", "## Residual failures with 310c's severity (paths with a refund unpaid in any year; total, peak, share of the amount due and longest run: median / maximum over the failing paths, over the seeds)",
        "Shown at c = 0 and, for a cell no c holds in, at the largest c tried; a cell where the pooled c holds has no residual at that c.\n",
        "| sit | scenario | cost rule | levy | path | c | paths failing (of all seeds) | first failing years | total % GDP | peak % GDP | peak share of due % | longest run |", "|---|---|---|---|---|---:|---:|---|---|---|---|---|"]
for k in sorted(cells, key=lambda k: (k[0], k[2], k[3], k[1], k[4])):
    rs = sorted(cells[k], key=lambda r: r['seed'])
    for c in sorted({0.0} | ({max(p['cover'] for r in rs for p in r['points'])} if pooled(rs) is None and any(r['points'] for r in rs) else set())):
        ps = [next((p for p in r['points'] if p['cover'] == c), None) for r in rs]
        ps = [p for p in ps if p]
        n = sum(p['refund_fail'] for p in ps)
        if n:
            yrs = sorted(y for p in ps for y in p['refund_fail_years'])[:5]
            out.append(f"| {' | '.join((k[0], k[1], k[2], k[3], k[4]))} | {c} | {n} of {sum(p['n'] for p in ps)} | {', '.join(map(str, yrs))} | {sev(ps, 'refund_total')} | {sev(ps, 'refund_peak')} | {sev(ps, 'refund_share')} | {sev(ps, 'refund_run')} |")

out += ["", "## Cells no c holds in: why, and what would hold (a measure, not a recommendation)",
        "Why: at the first failing year of each failing path, the reserve S + L held going into the year and the refund then due, as multiples of that year's liability (the refund owed if every payer line fell by the reference fall) and as % of GDP. A due above 1 times the liability, or a reserve already below the liability going in, is a shock larger than any reserve the rule lets fill. What would hold: the peak unpaid refund, as % of GDP (the size of a stated backstop line or the amount an early refund cap would have to remove), median / maximum over the failing paths; labelled, not chosen here.\n",
        "| sit | scenario | cost rule | levy | path | reserve going in / liability | refund due / liability | refund due % GDP | reserve going in % GDP | backstop line that would hold: peak unpaid % GDP (median / max) |", "|---|---|---|---|---|---:|---:|---:|---:|---|"]
for k in sorted(cells, key=lambda k: (k[0], k[2], k[3], k[1], k[4])):
    rs = sorted(cells[k], key=lambda r: r['seed'])
    if pooled(rs) is not None:
        continue
    top = [next((p for p in sorted(r['points'], key=lambda p: -p['cover']) if p['refund_fail']), None) for r in rs]
    top = [p for p in top if p]
    w = [p['why'] for p in top if p.get('why')]
    out.append(f"| {' | '.join((k[0], k[1], k[2], k[3], k[4]))} | {f(mean([x['reserve_in_over_liab'] for x in w]), 2)} | {f(mean([x['due_over_liab'] for x in w]), 2)} | {f(mean([x['due_pct_gdp'] for x in w]))} | {f(mean([x['reserve_in_pct_gdp'] for x in w]))} | {sev(top, 'refund_peak')} |")
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon."
out.insert(1, '')
out.insert(2, NO_AXES)
open(f'{OUT}/tables.md', 'w').write('\n'.join(out) + '\n')
with open(f'{OUT}/cells.csv', 'w', newline='') as fh:
    keys = sorted({kk for r in csvr for kk in r})
    w = csv.DictWriter(fh, fieldnames=keys)
    w.writeheader()
    w.writerows(csvr)
print(f'tables.md: {len(out)} lines, {len(cells)} cells')
