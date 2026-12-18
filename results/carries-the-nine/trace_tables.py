"""435c S5 step 2: tables from the trace outputs (trace_cells.csv, trace_years.csv, trace_paths.csv, meta.json). Usage: python -I results/carries-the-nine/trace_tables.py out -> out/trace_tables.md.
A path is paired by (seed, path) between its `scaled` and `kept` cell: the market draws are the same. Decomposition of a breach: `both` (it breaches with the deviation scaled and kept: the transition, H2), `scaled only` (the scaling made it: H1/H3), `kept only` (the kept variant breaches and the scaled does not), `neither`."""
import sys, csv, json
from pathlib import Path
from collections import defaultdict
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else 'out')
rd = lambda n: list(csv.DictReader(open(OUT / n)))
C, Y, P = rd('trace_cells.csv'), rd('trace_years.csv'), rd('trace_paths.csv')
M = json.load(open(OUT / 'meta.json'))
f = lambda v: float(v) if v not in ('', None) else float('nan')
nm = lambda a, d=1: 'n/a' if a != a else f'{a:,.{d}f}'
base = lambda cid: cid.rsplit('|', 1)[0]
variant = lambda cid: cid.rsplit('|', 1)[1]
groups = sorted({base(r['cell']) for r in C})
L = ['# 435c S5 step 2: the trace', '', f'{M["paths"]} paths x {len(M["seeds"])} seeds, horizon {M["horizon"]}, {M["cells"]} cell runs, failed {len(M["failed"])}, wall {M["wall_s"]} s. Neutrality (the instrumented run equals the plain run): {"met" if M["neutral_ok"] else "NOT met " + str(M["neutral_bad"])}. smoke: {M["smoke"]}.', '']
L += ['## 1. Breach share, scaled against kept (means over the seeds; the range in brackets)', '', '| cell | scaled breach % | kept breach % | scaled first breach median | kept first breach median | L y100 p50 scaled | L y100 p50 kept |', '|---|---|---|---|---|---|---|']
for g in groups:
    cell = {v: [r for r in C if r['cell'] == f'{g}|{v}'] for v in ('scaled', 'kept')}
    m = lambda v, k: np.nanmean([f(r[k]) for r in cell[v]]) if cell[v] else float('nan')
    rg = lambda v: (min(f(r['fail_pct']) for r in cell[v]), max(f(r['fail_pct']) for r in cell[v])) if cell[v] else (float('nan'),) * 2
    L.append(f'| {g} | {nm(m("scaled", "fail_pct"))} [{nm(rg("scaled")[0])} to {nm(rg("scaled")[1])}] | {nm(m("kept", "fail_pct"))} [{nm(rg("kept")[0])} to {nm(rg("kept")[1])}] | {nm(m("scaled", "first_breach_med"), 0)} | {nm(m("kept", "first_breach_med"), 0)} | {nm(m("scaled", "L100_p50"), 0)} | {nm(m("kept", "L100_p50"), 0)} |')
L.append('')
pp = defaultdict(dict)
for r in P:
    pp[(base(r['cell']), variant(r['cell']), r['seed'], r['path'])] = r
L += ['## 2. Decomposition of the breach, paired on the same paths (percent of all paths)', '', '| cell | both (transition) | scaled only (the scaling) | kept only | neither | scaled-only: median first breach | both: median first breach | scaled-only: median deviation / amplified deviation in the 3 years to the breach | both: same |', '|---|---|---|---|---|---|---|---|---|']
for g in groups:
    keys = sorted({k[2:] for k in pp if k[0] == g})
    cat = defaultdict(list)
    for sd, pa in keys:
        s_, k_ = pp.get((g, 'scaled', sd, pa)), pp.get((g, 'kept', sd, pa))
        if s_ is None or k_ is None:
            continue
        bs, bk = int(s_['fb']) > 0, int(k_['fb']) > 0
        cat['both' if bs and bk else 'scaled only' if bs else 'kept only' if bk else 'neither'].append((s_, k_))
    n = sum(len(v) for v in cat.values()) or 1
    fbm = lambda c: nm(float(np.median([f(a['fb']) for a, b in cat[c]])), 0) if cat[c] else 'n/a'
    dv = lambda c: (f'{nm(float(np.nanmedian([f(a["dv_min3"]) for a, b in cat[c]])), 3)} / {nm(float(np.nanmedian([f(a["dvmu_min3"]) for a, b in cat[c]])), 3)}' if cat[c] else 'n/a')
    L.append(f'| {g} | {nm(100 * len(cat["both"]) / n)} | {nm(100 * len(cat["scaled only"]) / n)} | {nm(100 * len(cat["kept only"]) / n)} | {nm(100 * len(cat["neither"]) / n)} | {fbm("scaled only")} | {fbm("both")} | {dv("scaled only")} | {dv("both")} |')
L.append('')
yy = defaultdict(list)
for r in Y:
    yy[(r['cell'], int(r['t']))].append(r)
YRS = [1, 10, 30, 100, 300]
L += ['## 3. By year (mean over paths and seeds): T take, D replacement, fund draw, L, % of GDP; mu (median over lines, max); the share of lines in each branch; spread of the deviation; the lowest scaled class gain', '']
for cid in sorted({r['cell'] for r in Y}):
    L += [f'### {cid}', '', '| year | T | D | draw | L | unmet | breach share % | mu med | mu max | below / flows / returns / raise | deviation sd | min scaled gain |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for t in YRS:
        rows = yy.get((cid, t), [])
        if rows:
            m = lambda k: np.nanmean([f(r[k]) for r in rows])
            L.append(f'| {t} | {nm(m("T"), 2)} | {nm(m("D"), 2)} | {nm(m("draw"), 3)} | {nm(m("L"), 0)} | {nm(m("unmet"), 3)} | {nm(m("breach_share"), 1)} | {nm(m("mu_med"), 2)} | {nm(m("mu_max"), 2)} | {nm(m("k_below"), 2)} / {nm(m("k_flows"), 2)} / {nm(m("k_returns"), 2)} / {nm(m("k_raise"), 2)} | {nm(m("dv_sd"), 3)} | {nm(m("min_scaled_gain"), 2)} |')
    low = [f(r['min_scaled_gain']) for r in Y if r['cell'] == cid and f(r['min_scaled_gain']) < -1.0]
    L.append(f'\nLine-years with a scaled class gain below -100%: {len(low)} year-records (lowest {nm(min(low) if low else float("nan"), 2)}).\n')
(OUT / 'trace_tables.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
print(f'wrote {OUT / "trace_tables.md"}')
