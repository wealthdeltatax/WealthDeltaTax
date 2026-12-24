"""294c S2 tables (a first reading; S3 writes the report). Reads solve.json, grid_solve.json, cells_solve.jsonl, cells_pace.jsonl, grid_pace.json of run.py (stages solve and pace) from OUT; writes OUT/tables2.md, OUT/solve.csv, OUT/pace.csv, OUT/ceiling2.csv, OUT/probe.csv.
Run: python -I results/294c-relaxed-cap/tables2.py OUT
Pace rows: three seeds of 1,000 paths pooled by the mean of the seeds (equal weights). Success = share of paths with no political failure. The 75% line is shown as one column (the first x at which pooled success falls under 0.75, linear between the run x), not used as a filter.
M2 is % of the start-of-year (evolving) wealth a year; M2 init is on year-1 wealth."""
import sys, os, json, collections
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out2'
rd = lambda f: json.load(open(f'{OUT}/{f}')) if os.path.exists(f'{OUT}/{f}') else {}
rl = lambda f: [json.loads(l) for l in open(f'{OUT}/{f}')] if os.path.exists(f'{OUT}/{f}') else []
SOL, GS, GP = rd('solve.json'), rd('grid_solve.json'), rd('grid_pace.json')
CS, PC = rl('cells_solve.jsonl'), rl('cells_pace.jsonl')
RET = 4.3


def f(v, d=2):
    return '' if v is None or (isinstance(v, float) and not np.isfinite(v)) else f'{v:.{d}f}'


mean = lambda v: float(np.mean([x for x in v if x is not None])) if any(x is not None for x in v) else None
L = ['# 294c S2 tables (first reading)', '',
     f"S2a: commit {GS.get('commit', '?')}, {GS.get('cells', '?')} ceiling and probe cells at 200 paths, {GS.get('solves', '?')} target solves. S2b: commit {GP.get('commit', '?')}, {GP.get('cells', '?')} runs of {GP.get('paths', '?')} paths by seeds {GP.get('seeds', '?')}, {GP.get('schedules', '?')} schedules. Brief 294c.", '']

# ---- the targets ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
L += ['## 1. The schedule that gives each target M2 (tau_0 solved; ratio and k_ln fixed by the shape)', '', '| situation | tau_m | regime | shape (ratio, k_ln) | target M2 | status | tau_0 | M2 reached | largest M2 of the shape (tau_0 = 0.97 tau_m) |', '|---|---:|---|---|---:|---|---:|---:|---:|']
SV = []
for r in sorted(SOL.get('targets', []), key=lambda r: (r['sit'], r['tau_m'], r.get('shape', ''), r.get('target_M2') or 0)):
    if r.get('status') == 'error':
        L.append(f"| {r['sit']} | {r['tau_m']:g} | | {r['shape']} | | error: {r['error'][:60]} | | | |")
        continue
    L.append(f"| {r['sit']} | {r['tau_m']:g} | {r['regime']} | {r['shape']} ({r['ratio']:g}, {r['k_ln']:g}) | {r['target_M2']:g} | {r['status']} | {f(r['tau_0'], 4)} | {f(r['M2'], 3)} | {f(r['max_M2'], 3)} |")
    SV.append({k: r.get(k) for k in ('sit', 'tau_m', 'shape', 'ratio', 'k_ln', 'target_M2', 'status', 'tau_0', 'M2', 'max_M2')})
L.append('')

# ---- the ceiling ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
L += ['## 2. The ceiling per tau_m (S2a search: tau_0 0.2 to the flat limit, ratio 0.25 to 0.15, k_ln 4 to 16) and the arithmetic bound', '', f'Bound = tau_m x {RET}% a year. "edge": the maximum sits on an edge of the searched box (flat limit, ratio 0.15, k_ln 16), so it is a lower bound on the true ceiling of that direction.', '',
      '| situation | tau_m | regime | ceiling M2 | M2 init | shape | share of bound | edge | D10 M2 | median payer | D10 wealth/GDP 30 yr % |', '|---|---:|---|---:|---:|---|---:|---|---:|---:|---:|']
CE = []
for c in sorted(SOL.get('ceilings', []), key=lambda c: (c['sit'], c['tau_m'])):
    cells = [x for x in CS if x['sit'] == c['sit'] and x['tau_m'] == c['tau_m'] and x['tag'] == 'ceiling' and not x['error']]
    b = max(cells, key=lambda x: x['M2_short']) if cells else {}
    edge = [n for n, v in (('flat', abs(c['tau_0'] - 0.95 * c['tau_m']) < 1e-9), ('ratio 0.15', c['ratio'] == 0.15), ('k_ln 16', c['k_ln'] == 16.0)) if v]
    L.append(f"| {c['sit']} | {c['tau_m']:g} | {c['regime']} | {f(c['M2'], 3)} | {f(b.get('M2_on_initial_short'), 3)} | tau_0 {c['tau_0']:g}, ratio {c['ratio']:g}, k_ln {c['k_ln']:g} | {f(c['M2'] / (c['tau_m'] * RET), 2)} | {', '.join(edge) or 'interior'} | {f(b.get('M2_dec10'), 2)} | {f(b.get('median_payer_p50'), 2)} | {f(b.get('D10_wealth_gdp_change_30y_pct'), 1)} |")
    CE.append(dict(sit=c['sit'], tau_m=c['tau_m'], M2=c['M2'], tau_0=c['tau_0'], ratio=c['ratio'], k_ln=c['k_ln'], bound=c['tau_m'] * RET, edge='|'.join(edge)))
L.append('')

# ---- the probe -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
L += ['## 3. Where the top rate above 100% of the gain stops running, and the state at the I1 failure', '', '| situation | shape | tau_m | ran | M2 | political failure x 10 | first line to fail: year, line, family value, class total, year\'s tax, lien |', '|---|---|---:|---|---:|---:|---|']
PR = []
for c in sorted((x for x in CS if x['tag'].startswith('probe_')), key=lambda x: (x['sit'], x['tag'], x['tau_m'])):
    d = c.get('diag') or {}
    ds = f"y {d.get('year')}, {d.get('label')}, {f(d.get('family_true'), 4)}, {f(d.get('class_total'), 4)}, {f(d.get('tax_year'), 4)}, {f(d.get('lien'), 4)}" if d and 'year' in d else (d.get('diag_error', '') if d else '')
    L.append(f"| {c['sit']} | {c['tag'][6:]} (tau_0 {c['tau_0']:g}, ratio {c['ratio']:g}, k_ln {c['k_ln']:g}) | {c['tau_m']:g} | {'yes' if not c['error'] else 'no'} | {f(c.get('M2_short'), 3)} | {f(c.get('political_failure'), 3)} | {ds if c['error'] else ''} |")
    PR.append(dict(sit=c['sit'], shape=c['tag'][6:], tau_m=c['tau_m'], ran=not c['error'], M2=c.get('M2_short'), **{k: (c.get('diag') or {}).get(k) for k in ('year', 'label', 'family_true', 'class_total', 'tax_year', 'lien', 'n_bad')}))
L.append('')

# ---- pace ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def key(r):
    return (r['sit'], r['tau_m'], r['shape'], r['target_M2'], r['adv'])


groups = collections.defaultdict(lambda: collections.defaultdict(list))
for r in PC:
    if not r['error']:
        groups[key(r)][r['x']].append(r)
XS = sorted({r['x'] for r in PC})
L += ['## 4. The pace and the political line at the solved schedules (scenario none; 1,000 paths by 3 seeds)', '',
      'Cells: pooled success by x. 75% line: the first x at which pooled success falls under 0.75 (interpolated; "above" if none of the run x does, "below" if the smallest x already does). Nine = median years to replace the nine among paths that finish; never = share of paths that never finish.', '',
      '| situation | tau_m | shape | target M2 | M2 | ' + ' | '.join(f'x {x:g}' for x in XS) + ' | 75% line x | nine median yr (x 10) | nine never (x 10) | six median yr (x 10) | fund fail (x 10) | M2 D10 | median payer | D10 30 yr % | payer-years wealth falls |', '|---|---:|---|---:|---:|' + '---:|' * len(XS) + '---:|---:|---:|---:|---:|---:|---:|---:|---:|']
PV = []
for k in sorted(groups, key=lambda k: (k[0], k[1], k[2], k[3] if k[3] is not None else 99)):
    if k[4] != 'none':
        continue
    g = groups[k]
    succ = {x: mean([r['success'] for r in g[x]]) for x in g}
    xs = sorted(succ)
    cr = 'above' if all(succ[x] >= 0.75 for x in xs) else ('below' if succ[xs[0]] < 0.75 else next(f'{xs[i - 1] + (succ[xs[i - 1]] - 0.75) / (succ[xs[i - 1]] - succ[xs[i]]) * (xs[i] - xs[i - 1]):.1f}' for i in range(1, len(xs)) if succ[xs[i]] < 0.75))
    r10 = g.get(10.0) or next(iter(g.values()))
    m = lambda name, rows=r10: mean([r.get(name) for r in rows])
    L.append(f"| {k[0]} | {k[1]:g} | {k[2]} | {'ceiling' if k[3] is None else f'{k[3]:g}'} | {f(m('solved_M2'), 2)} | " + ' | '.join(f(succ.get(x), 3) for x in XS) + f" | {cr} | {f(m('years_nine_median'), 0)} | {f(m('nine_never'), 2)} | {f(m('years_six_median'), 0)} | {f(m('fund_failure'), 3)} | {f(m('M2_dec10'), 2)} | {f(m('median_payer_p50'), 2)} | {f(m('D10_wealth_gdp_change_30y_pct'), 1)} | {f(m('payer_years_wealth_falls'), 2)} |")
    PV.append(dict(sit=k[0], tau_m=k[1], shape=k[2], target_M2=k[3], M2=m('solved_M2'), line75=cr, **{f'success_x{x:g}': succ.get(x) for x in XS}, nine_median_x10=m('years_nine_median'), nine_never_x10=m('nine_never')))
L.append('')
adv_rows = [k for k in groups if k[4] != 'none']
if adv_rows:
    L += ['### The ceilings under the adversary scenarios (pooled success by x)', '', '| situation | tau_m | scenario | ' + ' | '.join(f'x {x:g}' for x in sorted({r['x'] for r in PC if r['adv'] != 'none'})) + ' |', '|---|---:|---|' + '---:|' * len(sorted({r['x'] for r in PC if r['adv'] != 'none'}))]
    XA = sorted({r['x'] for r in PC if r['adv'] != 'none'})
    for k in sorted(adv_rows):
        g = groups[k]
        L.append(f'| {k[0]} | {k[1]:g} | {k[4]} | ' + ' | '.join(f(mean([r['success'] for r in g.get(x, [])]) if g.get(x) else None, 3) for x in XA) + ' |')
    L.append('')
errs = [r for r in PC if r['error']]
if errs:
    L += [f'## 5. Pace runs that raised an error: {len(errs)}', '', '| situation | tau_m | shape | target | x | scenario | error |', '|---|---:|---|---:|---:|---|---|']
    for r in errs[:40]:
        L.append(f"| {r['sit']} | {r['tau_m']:g} | {r['shape']} | {r['target_M2']} | {r['x']:g} | {r['adv']} | {r['error'][:80]} |")
    L.append('')
open(f'{OUT}/tables2.md', 'w').write('\n'.join(L) + '\n')


def csvw(name, rows):
    if not rows:
        return
    K = sorted({k for r in rows for k in r})
    open(f'{OUT}/{name}', 'w').write(','.join(K) + '\n' + '\n'.join(','.join('' if r.get(k) is None else str(r.get(k)).replace(',', ';') for k in K) for r in rows) + '\n')


csvw('solve.csv', SV)
csvw('ceiling2.csv', CE)
csvw('probe.csv', PR)
csvw('pace.csv', [{k: v for k, v in r.items() if k != 'diag'} for r in PC])
print(f'tables2: {len(SV)} target rows, {len(CE)} ceilings, {len(PR)} probe cells, {len(PC)} pace runs, {len(errs)} errors')
