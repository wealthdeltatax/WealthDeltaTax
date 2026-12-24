"""350c: tables from runs.jsonl (paths pooled over the seeds). One row per cell and situation: S short (share of path-years after the fill), S zero after the refunds, L tops S up, refund unpaid (paths %), borrowing (paths %, by year 25 and 100,
peak year % of GDP median and worst, total in GDP multiples median, repaid by the horizon of the paths borrowing), L over GDP at years 25, 100 and the last (median), the six and the nine (median years, 0 never as 'never'), political failure (paths %), release going to no one.
Run: python -I results/350c-fund-middle-path/tables.py out"""
import sys, json
import numpy as np

out = sys.argv[1]
rows = [json.loads(l) for l in open(f'{out}/runs.jsonl')]
meta = json.load(open(f'{out}/meta.json'))
cells = {}
for r in rows:
    cells.setdefault(json.dumps(r['cell'], sort_keys=True), []).append(r)


def med(v):
    v = np.asarray([x for x in v if x is not None and np.isfinite(x)], float)
    return None if not v.size else float(np.median(v))


def f(v, d=1):
    return '-' if v is None else f'{v:.{d}f}'


def yr(rs, key):
    v = np.concatenate([np.asarray(r[key], float) for r in rs])
    return f(med(v[v > 0]), 0) + (f' ({100 * (v == 0).mean():.0f}% never)' if (v == 0).any() else '')


def share(rs, ev):
    n = sum(sum(r['events'][ev]['dom_years']) for r in rs)
    return 100.0 * sum(sum(r['events'][ev]['years']) for r in rs) / n if n else None


L = [f"# 350c: the middle path, situation {meta['situation']}, x {meta.get('x') or 'solved'}, anchor {meta.get('anchor')} (commit {meta['commit']}, {meta['paths']} paths x {len(meta['seeds'])} seeds, {meta['horizon']} years, regime {meta.get('regime')}, smoke {meta['smoke']})", '',
     '| S | cap flag | fund_cap | use | l_bound | S short % py | S zero after refunds % py | L tops S % py | refund unpaid % paths | borrowing % paths | borrowing y25 / y100 % paths | peak % GDP med / worst | total GDP multiple med | repaid by horizon | L % GDP y25 / y100 / last | six | nine | political % paths | rebate + surplus release (% GDP-years, med) |',
     '|---|---|---|---|---|---:|---:|---:|---:|---:|---|---|---:|---|---|---|---|---:|---:|']
for k, rs in cells.items():
    c = rs[0]['cell']
    P = sum(r['n'] for r in rs)
    ry = np.concatenate([np.asarray(r['refund_unpaid']) for r in rs])
    pol = np.concatenate([np.asarray(r['political']) for r in rs])
    b = [r['borrow'] for r in rs]
    nb = sum(x['paths_borrowing'] for x in b)
    ys = rs[0]['years']
    Lg = [f(med(np.concatenate([np.array([v if v is not None else np.nan for v in r['series']['L_gdp'][ys.index(y)]]) for r in rs])), 0) if y in ys else '-' for y in (25, 100, ys[-1])]
    bm = lambda key, sub: med([x[key][sub] for x in b if x[key]])
    bw = lambda key: max([x[key]['worst'] for x in b if x[key]] or [None]) if any(x['peak_year_pct_gdp'] for x in b) else None
    by = lambda y: 100.0 * np.mean([x['share_by_year'].get(str(y), np.nan) for x in b])
    rel = np.concatenate([np.asarray(r['caprel']['rebate_gdp_sum']) + np.asarray(r['surplus']['release_gdp_sum']) for r in rs])
    L.append(f"| {c['a']} s {c['s']:g} | {c['cap']} | {c['fc'] or 'off'} | {c['use'] or '-'} | {c['lb']} | {f(share(rs, 's_below'))} | {f(share(rs, 's_zero_after_refunds'))} | {f(share(rs, 'l_tops_s'))} | {100 * (ry > 0).mean():.1f} | {100 * nb / P:.1f} | "
             f"{f(by(25))} / {f(by(100))} | {f(bm('peak_year_pct_gdp', 'median'), 2)} / {f(bw('peak_year_pct_gdp'), 2)} | {f(bm('total_gdp_multiple', 'median'), 2)} | {sum(x['repaid_by_horizon'] for x in b)} of {nb} | {' / '.join(Lg)} | "
             f"{yr(rs, 'y6')} | {yr(rs, 'y9')} | {100 * (pol > 0).mean():.1f} | {f(med(rel), 0)} |")
open(f"{out}/tables_{meta['situation']}_x{'%g' % meta['x'] if meta.get('x') else 'solved'}{'' if meta.get('net', 3.0) == 3.0 else '_N%g' % meta['net']}.md", 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
