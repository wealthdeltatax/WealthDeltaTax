"""349c tables: python results/349c-fund-calibration/tables.py DIR  (reads DIR/runs.jsonl and meta.json, writes DIR/tables_<situation>.md). Seeds pooled (the paths of the three seeds together). Events are counted after S first reached its target (the fill years are not a shortage).
Per cell: share of paths (and of path-years) with S below S*, S empty at the refunds, L topping S up, a refund unpaid; S and L over GDP (median over paths) at years 25, 50, 100, 150, 300; the six and the nine (median of finished paths, share never); political failure; where the surplus goes."""
import sys, json
import numpy as np

D = sys.argv[1]
rows = [json.loads(l) for l in open(f'{D}/runs.jsonl')]
meta = json.load(open(f'{D}/meta.json'))
sit, YS = meta['situation'], meta['years']
SHOW = [y for y in (25, 50, 100, 150, 300) if y in YS]
key = lambda c: (c['a'], c['s'], c['sb'], c['lb'], c['cap'])
cells = {}
for r in rows:
    cells.setdefault(key(r['cell']), []).append(r)
f = lambda v, d=1: 'n/a' if v is None or not np.isfinite(v) else f'{v:,.{d}f}'


def lab(k):
    a, s, sb, lb, cap = k
    return (f's_b {sb:g}' if sb is not None else f'{a} s {s:g}'), ('off' if lb == 'off' else ('A3' if lb == 'a3' else f'{lb:g} GDP')), cap


def pool(rs):
    n = sum(r['n'] for r in rs)
    cat = lambda k: np.concatenate([np.asarray(r[k]) for r in rs])
    out = dict(n=n, seeds=len(rs))
    for e in ('s_below', 's_zero_after_refunds', 'l_tops_s'):
        ys, dom = np.concatenate([r['events'][e]['years'] for r in rs]), np.concatenate([r['events'][e]['dom_years'] for r in rs])
        out[e + '_paths'] = 100.0 * float((ys > 0).mean())
        out[e + '_py'] = 100.0 * float(ys.sum() / dom.sum()) if dom.sum() else float('nan')
    out['unpaid_paths'] = 100.0 * float((cat('refund_unpaid') > 0).mean())
    out['political'] = 100.0 * float((cat('political') > 0).mean())
    for k in ('y6', 'y9'):
        v = cat(k)
        out[k] = float(np.median(v[v > 0])) if (v > 0).any() else float('nan')
        out[k + '_never'] = 100.0 * float((v == 0).mean())
    for sk in ('S_gdp', 'L_gdp', 'stock_gdp'):
        for y in SHOW:
            i = YS.index(y)
            v = np.array([x for r in rs for x in r['series'][sk][i] if x is not None], float)
            out[f'{sk}{y}'] = float(np.median(v)) if v.size else float('nan')
    for k in ('release_gdp_sum', 'extra_used_gdp_sum', 'paidL_gdp_sum'):
        out[k] = float(np.median(cat_k)) if (cat_k := np.concatenate([r['surplus'][k] for r in rs])).size else float('nan')
    return out


P = {k: pool(v) for k, v in cells.items()}
H = ('| S sized | L* part | cap | S below S* paths % | years % | S empty paths % | years % | L tops S paths % | years % | refund unpaid paths % | political failure % (diagnostic) | six | never % | nine | never % | ' + ' | '.join(f'S/GDP {y}' for y in SHOW) + ' | ' + ' | '.join(f'L/GDP {y}' for y in SHOW) + ' |\n|---|---|---|' + '---:|' * (14 + 2 * len(SHOW)))


def row(k):
    p, (a, b, c) = P[k], lab(k)
    return (f"| {a} | {b} | {c} | {f(p['s_below_paths'], 0)} | {f(p['s_below_py'])} | {f(p['s_zero_after_refunds_paths'], 0)} | {f(p['s_zero_after_refunds_py'])} | {f(p['l_tops_s_paths'], 0)} | {f(p['l_tops_s_py'])} | {f(p['unpaid_paths'], 0)} | {f(p['political'], 0)} | "
            f"{f(p['y6'], 0)} | {f(p['y6_never'], 0)} | {f(p['y9'], 0)} | {f(p['y9_never'], 0)} | " + ' | '.join(f(p[f'S_gdp{y}'], 0) for y in SHOW) + ' | ' + ' | '.join(f(p[f'L_gdp{y}'], 0) for y in SHOW) + ' |')


base = ('A2', 3.0, None, 'off', 'off')
out = [f"# 349c: the fund's calibration, situation {sit}", '', f"commit {meta['commit']}, brief 349c, {meta['paths']} paths per seed, seeds {meta['seeds']}, {meta['horizon']} years, levy N {meta['net']:g}, anchor {meta['anchor']}, `line_growth: cohort`. Base: A2, s 3, L* part as today, cap off. Failed jobs: {len(meta['failed'])}.", '',
       '## The base', '', H, row(base) if base in P else '(missing)', '']
order = sorted(P, key=lambda k: (P[k]['unpaid_paths'], P[k]['s_zero_after_refunds_py'], P[k][f'L_gdp{SHOW[-1]}']))
out += ['## Ranked: refund unpaid paths first, then years with S empty, then L over GDP at the last year (all cells, the best 20)', '', H] + [row(k) for k in order[:20]] + ['']
out += ['## S sized (cap off, L* part as today)', '', H] + [row(k) for k in P if k[3] == 'off' and k[4] == 'off'] + ['']
out += ['## L* part bounded (A2 s 3 and A3 s 3, cap off)', '', H] + [row(k) for k in P if k[4] == 'off' and k[2] is None and k[1] == 3.0] + ['']
out += ['## The cap flag on (A2 s 3 and A3 s 3)', '', H] + [row(k) for k in P if k[4] == 'on' and k[2] is None and k[1] == 3.0] + ['']
out += ['## Where the surplus goes (median over paths, sum over the run, percent of GDP-years)', '', '| S sized | L* part | cap | release | used for extra cuts | paid from L (refunds) |', '|---|---|---|---:|---:|---:|']
for k in P:
    if k[1] == 3.0 and k[2] is None or k[2] == 2.0:
        a, b, c = lab(k)
        out.append(f"| {a} | {b} | {c} | {f(P[k]['release_gdp_sum'], 0)} | {f(P[k]['extra_used_gdp_sum'], 0)} | {f(P[k]['paidL_gdp_sum'], 0)} |")
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon."
out.insert(1, '')
out.insert(2, NO_AXES)
open(f"{D}/tables_{sit}.md", 'w').write('\n'.join(out) + '\n')
print('\n'.join(out[:40]))
