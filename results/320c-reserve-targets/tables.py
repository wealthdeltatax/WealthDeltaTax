"""320c S1: tables from runs.jsonl (results/320c-reserve-targets/run.py). Usage: python results/320c-reserve-targets/tables.py DIR  -> DIR/tables.md.
Per (situation, cell): the three seeds pooled: medians are the median over the seeds' medians, counts are summed (of 600 paths). Years saved = the base cell's median less the cell's (positive: faster).
Tables: the base; one factor at a time from the base; the marginal mean of each factor level over the full grid; the ranking of the four factors; the ten fastest cells with their promise cost."""
import sys, json
import numpy as np

D = sys.argv[1]
R = [json.loads(l) for l in open(f'{D}/runs.jsonl')]
M = json.load(open(f'{D}/meta.json'))
BASE = M['base']
SK = [r for r in R if r.get('skipped')]
R = [r for r in R if not r.get('skipped')]
K = ('n', 'p', 's', 'a')
key = lambda r: tuple(r[k] for k in K)
cells = {}
for r in R:
    cells.setdefault((r['sit'], key(r)), []).append(r)


def mv(rs, k):
    v = [r[k] for r in rs if r[k] is not None]
    return float(np.median(v)) if v else float('nan')


def pool(rs):
    return dict(y6=mv(rs, 'y6_median'), y9=mv(rs, 'y9_median'), n6=100 * mv(rs, 'never6'), n9=100 * mv(rs, 'never9'), pol=sum(r['political'] for r in rs), rf=sum(r['refund_fail'] for r in rs),
                cf=sum(r['cost_fail'] for r in rs), res=mv(rs, 'reserve_mean_pct_gdp'), ls=mv(rs, 'Lstar_mean_pct_gdp'), pz=100 * mv(rs, 'paused_share'), n=sum(r['n_paths'] for r in rs), seeds=len(rs))


P = {k: pool(v) for k, v in cells.items()}
bkey = lambda: (BASE['n'], BASE['p'], BASE['s'], BASE['a'])
f = lambda v, d=1: '-' if v != v else f'{v:.{d}f}'
out = [f"# 320c: the reserve targets as the council's pace lever", '',
       f"run commit {M['commit']}, brief 320c, {M['paths']} paths per seed, seeds {M['seeds']}, {M['horizon']} years; base n {BASE['n']}, p {BASE['p']}, s {BASE['s']}, A from the receipts; tranche levy net {M['net']}% of GDP, cost rule government, 313c cover c = {M['cover']}.",
       f"GDP-tied A: g (percent of GDP, per situation and seed) {M['g']}.", '']
if SK:
    out += [f'{len(SK)} jobs skipped by the time guard.', '']
HEAD = '| sit | n | p | s | A | six | saved | nine | saved | never six % | never nine % | political | refund-fail paths | cost-fail paths | S+L % GDP | L* % GDP | paused % |\n|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|'


def row(sit, k):
    p, b = P[sit, k], P[sit, bkey()]
    return f"| {sit} | {k[0]} | {k[1]} | {k[2]} | {k[3]} | {f(p['y6'])} | {f(b['y6'] - p['y6'])} | {f(p['y9'])} | {f(b['y9'] - p['y9'])} | {f(p['n6'])} | {f(p['n9'])} | {p['pol']} | {p['rf']} | {p['cf']} | {f(p['res'], 0)} | {f(p['ls'], 0)} | {f(p['pz'])} |"


out += ['## The base cell', '', HEAD] + [row(s, bkey()) for s in 'ab' if (s, bkey()) in P] + ['']
out += ['## One factor at a time from the base', '', HEAD]
for sit in 'ab':
    for i, name in enumerate(K):
        for v in M['grid'][name]:
            k = list(bkey()); k[i] = v; k = tuple(k)
            if (sit, k) in P and k != bkey():
                out.append(row(sit, k))
out.append('')
out += ['## Marginal mean of each factor level over the full grid (the other three factors at all their values)', '',
        '| sit | factor | level | six | nine | never nine % | political | refund-fail paths | cost-fail paths | S+L % GDP |', '|---|---|---|---:|---:|---:|---:|---:|---:|---:|']
for sit in 'ab':
    for i, name in enumerate(K):
        for v in M['grid'][name]:
            ps = [P[sit, k] for (s, k) in P if s == sit and k[i] == v]
            if ps:
                m = lambda q: float(np.mean([x[q] for x in ps if x[q] == x[q]])) if any(x[q] == x[q] for x in ps) else float('nan')
                out.append(f"| {sit} | {name} | {v} | {f(m('y6'))} | {f(m('y9'))} | {f(m('n9'))} | {f(m('pol'), 0)} | {f(m('rf'), 0)} | {f(m('cf'), 0)} | {f(m('res'), 0)} |")
out.append('')
out += ['## The four factors ranked: the range of the six\'s median over the factor\'s levels, the other three at the base, and what the fastest level costs the promise', '',
        '| sit | factor | years saved by the fastest level | at | extra refund-fail paths there | extra political failures there | years saved per extra refund-fail path | the slowest level costs (years) |', '|---|---|---:|---|---:|---:|---:|---:|']
for sit in 'ab':
    b = P.get((sit, bkey()))
    if not b:
        continue
    rk = []
    for i, name in enumerate(K):
        lv = []
        for v in M['grid'][name]:
            k = list(bkey()); k[i] = v; k = tuple(k)
            if (sit, k) in P:
                lv.append((v, P[sit, k]))
        best = min(lv, key=lambda t: t[1]['y6']); worst = max(lv, key=lambda t: t[1]['y6'])
        sv = b['y6'] - best[1]['y6']; dr = best[1]['rf'] - b['rf']
        rk.append((sv, f"| {sit} | {name} | {f(sv)} | {best[0]} | {dr} | {best[1]['pol'] - b['pol']} | {f(sv / dr, 3) if dr > 0 else 'no extra'} | {f(worst[1]['y6'] - b['y6'])} |"))
    out += [r for _, r in sorted(rk, key=lambda t: -t[0])]
out.append('')
out += ['## The ten fastest cells to replace the six, with the promise', '', HEAD]
for sit in 'ab':
    ks = sorted((k for (s, k) in P if s == sit), key=lambda k: P[sit, k]['y6'])[:10]
    out += [row(sit, k) for k in ks]
open(f'{D}/tables.md', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
