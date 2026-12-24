"""339c: tables of the promise-regimes study. Reads OUT/runs.jsonl and meta.json (results/339c-promise-regimes/run.py); writes OUT/tables.md and OUT/cells.csv.
Per cell (sit, scenario, cost rule, levy, path) pooled over the seeds (counts summed; a statistic is the median of the seeds' medians and the largest maximum). A point skipped because today's rule holds in that seed counts as no failure and no draw.
1 side by side per cell: the three regimes in one row. 2 rule: failing paths at today's rule, the multi-year floors (k 3 and 5, c 1). 3 backstop: paths drawing, peak and cumulative draw, years, claim outstanding, by ceiling. 4 backstop draw by year.
5 capped: share of claims paid, worst-year share, deferral, lost share, by cap. 6 what each regime costs the fund: pace and reserve against today's rule. Run: python -I results/339c-promise-regimes/tables.py OUT"""
import sys, json, csv, statistics as st
from collections import defaultdict

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
rows = [json.loads(l) for l in open(f'{OUT}/runs.jsonl')]
meta = json.load(open(f'{OUT}/meta.json'))
cells = defaultdict(list)
for r in rows:
    cells[r['sit'], r['adv'], r['rule'], r['levy'], r['path'] or 'fixed'].append(r)
KEYS = sorted(cells, key=lambda k: (k[0], k[2], k[3], k[1], k[4]))
LEAD = '| sit | scenario | cost rule | levy | path |'
SEP = '|---|---|---|---|---|'


def get(rs, pid):
    """The seeds' points of `pid` that ran, and the number of paths of the seeds that did not run it (skipped: today's rule holds)."""
    ran, off = [], 0
    for r in rs:
        p = next((p for p in r.get('points', []) if p['id'] == pid), None)
        if p and 'skipped' not in p and 'error' not in p:
            ran.append(p)
        elif p and 'skipped' in p and r.get('points'):
            off += r['points'][0]['n']
    return ran, off


def pool(ps, *path):
    """Median of the seeds' medians and the largest maximum of the statistic at `path` (keys) in the points."""
    v = []
    for p in ps:
        x = p
        for k in path:
            x = None if x is None else x.get(k)
        if x:
            v.append(x)
    return None if not v else dict(median=st.median(x['median'] for x in v), p90=max(x.get('p90', x['max']) for x in v), max=max(x['max'] for x in v))


def f(x, d=1):
    return '-' if x is None else f'{x:.{d}f}'


def mm(s, d=1):
    return '-' if s is None else f"{f(s['median'], d)} / {f(s['max'], d)}"


def pct(a, b):
    return '-' if not b else f'{100 * a / b:.1f}'


def cnt(ps, key, off=0):
    return sum(p[key] for p in ps), sum(p['n'] for p in ps) + off


def fails(rs, pid):
    ps, off = get(rs, pid)
    return cnt(ps, 'refund_fail', off)


def mean(v):
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if v else None


out = [f"# 339c: three promise regimes\n", f"run commit {meta['commit']}, brief 339c, paths {meta['paths']} per seed, seeds {meta['seeds']}, {meta['horizon']} years, jobs {meta['jobs']}, skipped {meta.get('skipped', 0)}, points with an error {meta.get('errors', 0)}, wall {meta.get('wall_s')} s. Cells and opening reserves are 313c's (72 cells). Today's rule is `rule`; the multi-year rule reads the next k years' falls ahead (foresight, labelled).\n"]
csvr = []

out += ["## 1. The three regimes side by side, per cell", "rule = failing paths at today's rule (% of paths); backstop = paths the government draws on (%) with the peak draw (% of GDP, median / max over those paths) at no ceiling; capped = share of refund claims paid (%, median over paths) and years deferred (median / max) at q = 1 x levy receipts, deferred; lost = share of claims lost at q = 1, not deferred.\n",
        f"{LEAD} rule fail % | backstop paths drawing % | backstop peak draw % GDP | capped share paid % | capped years deferred | lost share % |", SEP + "---:|---:|---|---:|---|---:|"]
for k in KEYS:
    rs = cells[k]
    b, _ = get(rs, 'rule')
    u, uo = get(rs, 'backstop_unl')
    d, _ = get(rs, 'capped_levy_q1_defer')
    l, _ = get(rs, 'capped_levy_q1_lost')
    a, an = cnt(b, 'refund_fail')
    n_draw = sum(p['backstop']['paths_drawing'] for p in u)
    row = dict(sit=k[0], scenario=k[1], rule=k[2], levy=k[3], path=k[4], rule_fail_pct=pct(a, an), backstop_draw_pct=pct(n_draw, an), backstop_peak=mm(pool(u, 'backstop', 'peak_pct_gdp')), capped_share_paid=f((lambda s: None if s is None else 100 * s['median'])(pool(d, 'capped', 'share_paid'))),
               capped_years_deferred=mm(pool(d, 'capped', 'years_deferred'), 0), lost_share=f((lambda s: None if s is None else 100 * s['median'])(pool(l, 'capped', 'lost_share'))))
    csvr.append(row)
    out.append(f"| {' | '.join(k)} | {row['rule_fail_pct']} | {row['backstop_draw_pct']} | {row['backstop_peak']} | {row['capped_share_paid']} | {row['capped_years_deferred']} | {row['lost_share']} |")

out += ["", "## 2. Rule: failing paths (% of paths) at today's rule and at the multi-year floor c = 1 (k = 3, 5)", "Peak unpaid refund % of GDP (median / max over the failing paths) at today's rule and at k = 5; a cell where the floor holds in every seed is marked `holds`.\n",
        f"{LEAD} today | k = 3 | k = 5 | peak unpaid today | peak unpaid k = 5 | holds at k = 5 |", SEP + "---:|---:|---:|---|---|---|"]
for k in KEYS:
    rs = cells[k]
    z = {i: get(rs, i) for i in ('rule', 'rule_k3', 'rule_k5')}
    r5 = z['rule_k5'][0]
    out.append(f"| {' | '.join(k)} | {pct(*fails(rs, 'rule'))} | {pct(*fails(rs, 'rule_k3'))} | {pct(*fails(rs, 'rule_k5'))} | {mm(pool(z['rule'][0], 'severity', 'refund_peak'))} | {mm(pool(r5, 'severity', 'refund_peak'))} | {'holds' if fails(rs, 'rule_k5')[0] == 0 else 'no'} |")

out += ["", "## 3. Backstop: the government's draw by ceiling b", "Paths drawing (% of paths); peak draw and cumulative draw (median / max over the drawing paths; % of GDP and % of GDP-years); years drawing (median / max); peak claim on the fund and paths where it is not repaid by the horizon; paths with a refund still unpaid (the ceiling is below the need).\n",
        f"{LEAD} b | paths drawing % | peak draw % GDP | cumulative draw | years drawing | peak claim % GDP | unrepaid at horizon (paths) | still unpaid % |", SEP + "---|---:|---|---|---|---|---:|---:|"]
for k in KEYS:
    rs = cells[k]
    for pid, name in (('backstop_b1', '1'), ('backstop_b2', '2'), ('backstop_b5', '5'), ('backstop_unl', 'unlimited')):
        ps, off = get(rs, pid)
        if not ps or sum(p['backstop']['paths_drawing'] for p in ps) == 0:
            continue
        a, an = cnt(ps, 'refund_fail', off)
        out.append(f"| {' | '.join(k)} | {name} | {pct(sum(p['backstop']['paths_drawing'] for p in ps), an)} | {mm(pool(ps, 'backstop', 'peak_pct_gdp'))} | {mm(pool(ps, 'backstop', 'cum_pct_gdp_years'))} | {mm(pool(ps, 'backstop', 'years_drawing'), 0)} | {mm(pool(ps, 'backstop', 'peak_claim_pct_gdp'))} | {sum(p['backstop']['unrepaid_at_horizon'] for p in ps)} | {pct(a, an)} |")

out += ["", "## 4. Backstop at no ceiling: the draw by year", "Mean draw over all paths, % of GDP, at the year shown (and the share of paths drawing that year, %); cells where it ever draws.\n",
        f"{LEAD} " + ' | '.join(f'y{y}' for y in (1, 2, 3, 5, 10, 20, 30, 50, 100, 200, 300)) + " |", SEP + "---|" * 11]
for k in KEYS:
    ps, _ = get(cells[k], 'backstop_unl')
    if not ps or sum(p['backstop']['paths_drawing'] for p in ps) == 0:
        continue
    cellv = []
    for y in ('1', '2', '3', '5', '10', '20', '30', '50', '100', '200', '300'):
        v = [p['backstop']['by_year'].get(y) for p in ps]
        v = [x for x in v if x]
        cellv.append('-' if not v else f"{mean([x['mean'] for x in v]):.3f} ({100 * mean([x['share_paths'] for x in v]):.1f})")
    out.append(f"| {' | '.join(k)} | {' | '.join(cellv)} |")

out += ["", "## 5. Capped: what a household sees", "Share of refund claims paid (%, median over paths with a claim; claims paid + deferred + lost to the horizon), worst-year share of the year's claim paid (median over paths), paths with a part of a claim unpaid that year (%), years deferred and longest deferral (median / max over paths that defer), peak deferred % of GDP, share lost (%).\n",
        f"{LEAD} cap | share paid % | worst year % | paths cut % | years deferred | longest | peak deferred % GDP | lost % | fund failure % (diagnostic) |", SEP + "---|---:|---:|---:|---|---|---|---:|---:|"]
NAMES = (('capped_levy_q05_defer', 'q 0.5 levy, deferred'), ('capped_levy_q1_defer', 'q 1 levy, deferred'), ('capped_levy_q2_defer', 'q 2 levy, deferred'), ('capped_levy_q1_lost', 'q 1 levy, lost'), ('capped_share_q05_defer', 'share 0.5, deferred'))
pc = lambda s: None if s is None else dict(median=100 * s['median'], p90=100 * s['p90'], max=100 * s['max'])
for k in KEYS:
    for pid, name in NAMES:
        ps, _ = get(cells[k], pid)
        if not ps:
            continue
        n = sum(p['n'] for p in ps)
        out.append(f"| {' | '.join(k)} | {name} | {f((pc(pool(ps, 'capped', 'share_paid')) or {}).get('median'))} | {f((pc(pool(ps, 'capped', 'worst_year_share_paid')) or {}).get('median'))} | {pct(sum(p['capped']['paths_partly_unpaid'] for p in ps), n)} | "
                   f"{mm(pool(ps, 'capped', 'years_deferred'), 0)} | {mm(pool(ps, 'capped', 'longest_deferral'), 0)} | {mm(pool(ps, 'capped', 'peak_deferred_pct_gdp'))} | {f((pc(pool(ps, 'capped', 'lost_share')) or {}).get('median'))} | {pct(sum(p['refund_fail'] for p in ps), n)} |")

out += ["", "## 6. What each regime costs the fund: pace and reserve against today's rule", "Years to replace the six and the nine from the start year (median over the paths that finish, mean of the seeds), the share never finished in the horizon (%), the reserve S + L as % of GDP (median path mean) and the repayment of the government's claim (cumulative, % of GDP-years, median over drawing paths; the cost to the budget's release). Cells where today's rule fails in some seed.\n",
        f"{LEAD} regime | six | nine | never six % | never nine % | reserve % GDP | claim repaid |", SEP + "---|---:|---:|---:|---:|---:|---|"]
for k in KEYS:
    rs = cells[k]
    if fails(rs, 'rule')[0] == 0:
        continue
    for pid in ('rule', 'rule_k5', 'backstop_unl', 'backstop_b2', 'capped_levy_q1_defer', 'capped_levy_q1_lost'):
        ps, _ = get(rs, pid)
        if not ps:
            continue
        m = lambda key: mean([p[key] for p in ps])
        rp = pool(ps, 'backstop', 'repaid_cum_pct_gdp_years') if pid.startswith('backstop') else None
        out.append(f"| {' | '.join(k)} | {pid} | {f(m('y6_median'))} | {f(m('y9_median'))} | {f(100 * m('never6'))} | {f(100 * m('never9'))} | {f(m('reserve_mean_pct_gdp'))} | {mm(rp)} |")

NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon."
out.insert(1, '')
out.insert(2, NO_AXES)
open(f'{OUT}/tables.md', 'w').write('\n'.join(out) + '\n')
with open(f'{OUT}/cells.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(csvr[0]))
    w.writeheader()
    w.writerows(csvr)
print(f'tables.md: {len(out)} lines, {len(cells)} cells')
