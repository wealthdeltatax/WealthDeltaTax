"""294c tables (stage 1: 200 paths, one seed, x 10, the 268c council, constant levy; provisional). Reads checks.json, grid.json and cells.jsonl of run.py from OUT; writes OUT/tables.md, OUT/cells.csv, OUT/ceiling.csv, OUT/errors.csv.
Run: python -I results/294c-relaxed-cap/tables.py OUT
M2 = the mean wealth-tax equivalent of the short window, % of the line's start-of-year wealth a year (the evolving base); `M2 init` is the same on the wealth of year 1. A cell the model could not run shows its error class, never a blank.
The ceiling of a tau_m is the largest M2 among the cells that ran, with the shape that reaches it; the arithmetic bound is tau_m x the mean real return (4.3% a year): a tax on gains cannot take more than that share of the gain.
Regimes: tau_m <= 1 'taxation of gains', tau_m > 1 'redistribution of wealth'."""
import sys, os, json, collections
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
rd = lambda f: json.load(open(f'{OUT}/{f}')) if os.path.exists(f'{OUT}/{f}') else {}
CHK, GRD = rd('checks.json'), rd('grid.json')
CELLS = [json.loads(l) for l in open(f'{OUT}/cells.jsonl')] if os.path.exists(f'{OUT}/cells.jsonl') else []
OK = [c for c in CELLS if not c.get('error')]
ERR = [c for c in CELLS if c.get('error')]
SITS = {'a': '1.1% growth, net financial and pension', 'b': '2.1% growth, all four classes'}
RET = GRD.get('real_return_pct', 4.3)


def f(v, d=2):
    return '' if v is None or (isinstance(v, float) and not np.isfinite(v)) else f'{v:.{d}f}'


def klass(e):
    if e is None:
        return ''
    if 'not progressive' in e:
        return 'not progressive'
    if 'I1 fails' in e:
        return 'I1 fails'
    if 'tau_m must be' in e:
        return 'tau_m refused'
    return e[:50]


shape = lambda c: f"tau_0 {c['tau_0']:g}, ratio {c['ratio']:g}, k_ln {c['k_ln']:g}"
L = ['# 294c tables (stage 1: 200 paths, one seed; provisional)', '',
     f"Run record: commit {GRD.get('commit', '?')}, seed {GRD.get('seed', '?')}, paths {GRD.get('paths', '?')}, x {GRD.get('x', '?')}, council 268c, levy {GRD.get('levy', '?')}, scenario none; {len(CELLS)} cells, {len(OK)} ran, {len(ERR)} did not. Brief 294c; the run id is in the job summary.", '']

L += ['## 1. The early check against 286c (run 47648930696)', '']
if CHK:
    L += ['| cell | lam (286c) | 286c stored M2 / success / fund / nine median | this run, mu route | this run, direct schedule | same |', '|---|---:|---|---|---|---|']
    for k, v in CHK.items():
        if isinstance(v, dict) and 'stored' in v:
            g = lambda d: ' / '.join(f(d[x], 4 if x == 'M2_short' else 3) for x in ('M2_short', 'success', 'fund_failure', 'years_nine_median'))
            L.append(f"| {k} | {f(v['lam'], 4)} | {g(v['stored'])} | {g(v['via_mu'])} | {g(v['direct'])} | {v['ok']} |")
    e = CHK.get('mu_route_equivalence')
    if e:
        L.append(f"| mu route = direct build at top rate 0.9 | | | M2 {f(e['via_mu'], 6)} | M2 {f(e['direct'], 6)} | {e['ok']} |")
    L += ['', f"Checks that missed: {CHK.get('stop') or 'none'}.", '']

# ---- what could be built --------------------------------------------------------------------------------------------------------------------------------------------------------------------
L += ['## 2. What ran, by tau_m: cells built, cells the model could not run, and why', '', '| situation | tau_m | regime | cells | ran | not progressive | I1 fails | other | first other error |', '|---|---:|---|---:|---:|---:|---:|---:|---|']
for s in SITS:
    for tm in sorted({c['tau_m'] for c in CELLS}):
        cs_ = [c for c in CELLS if c['sit'] == s and c['tau_m'] == tm]
        if not cs_:
            continue
        kl = collections.Counter(klass(c['error']) for c in cs_ if c['error'])
        oth = [c['error'] for c in cs_ if c['error'] and klass(c['error']) not in ('not progressive', 'I1 fails')]
        L.append(f"| {s} | {tm:g} | {cs_[0]['regime']} | {len(cs_)} | {sum(1 for c in cs_ if not c['error'])} | {kl.get('not progressive', 0)} | {kl.get('I1 fails', 0)} | {len(oth)} | {oth[0][:70] if oth else ''} |")
L.append('')

# ---- the probe: where does the top rate above 100% of the gain break the model -------------------------------------------------------------------------------------------------------------
L += ['## 3. The probe: the central shape (tau_0 0.04, ratio 0.5, k_ln 1) with the top rate raised through 100% of the gain', '', '| situation | tau_m | top rate | M2 | M2 init | political failure at x 10 | ran or error |', '|---|---:|---:|---:|---:|---:|---|']
for s in SITS:
    for c in sorted((c for c in CELLS if c['sit'] == s and c['tau_0'] == 0.04 and c['ratio'] == 0.5 and c['k_ln'] == 1.0), key=lambda c: c['tau_m']):
        L.append(f"| {s} | {c['tau_m']:g} | {c['top_rate']:g} | {f(c.get('M2_short'), 3)} | {f(c.get('M2_on_initial_short'), 3)} | {f(c.get('political_failure'), 3)} | {klass(c['error']) or 'ran'} |")
L.append('')

# ---- the ceiling ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
L += ['## 4. The ceiling per tau_m: the largest M2 among the cells that ran, and the arithmetic bound', '', f'Bound = tau_m x {RET}% a year (the mean real return). Share = M2 over the bound.', '',
      '| situation | tau_m | regime | ceiling M2 | M2 init | shape | bound | share of bound | D8-9 | D10 | median payer | political failure x 10 | fund failure | nine median yr | payers\' wealth/GDP, 30 yr % |', '|---|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
CEIL = []
for s in SITS:
    for tm in sorted({c['tau_m'] for c in CELLS if c['tag'] == 'grid'}):
        cs_ = [c for c in OK if c['sit'] == s and c['tau_m'] == tm and c['tag'] == 'grid' and c.get('M2_short') is not None]
        if not cs_:
            L.append(f"| {s} | {tm:g} | {'taxation of gains' if tm <= 1 else 'redistribution of wealth'} | none ran | | | {f(tm * RET, 2)} | | | | | | | | |")
            continue
        b = max(cs_, key=lambda c: c['M2_short'])
        CEIL.append(dict(sit=s, tau_m=tm, regime=b['regime'], M2=b['M2_short'], M2_on_initial=b.get('M2_on_initial_short'), tau_0=b['tau_0'], ratio=b['ratio'], k_ln=b['k_ln'], bound=tm * RET, share=b['M2_short'] / (tm * RET)))
        L.append(f"| {s} | {tm:g} | {b['regime']} | {f(b['M2_short'], 3)} | {f(b.get('M2_on_initial_short'), 3)} | {shape(b)} | {f(tm * RET, 2)} | {f(b['M2_short'] / (tm * RET), 2)} | {f(b.get('M2_D8_9'), 2)} | {f(b.get('M2_D10'), 2)} | "
                 f"{f(b.get('median_payer_p50'), 2)} | {f(b.get('political_failure'), 3)} | {f(b.get('fund_failure'), 3)} | {f(b.get('years_nine_median'), 0)} | {f(b.get('payer_wealth_gdp_change_30y_pct'), 1)} |")
L.append('')

# ---- the take by shape ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------
cols = sorted({(c['ratio'], c['k_ln']) for c in CELLS if c['tag'] == 'grid'}, key=lambda t: (-t[0], t[1]))
L += ['## 5. The take M2 (% of wealth a year) by shape; "I1" or "np" where the model could not run the cell (I1 fails; not progressive)', '']
for s in SITS:
    L += [f'### Situation {s} ({SITS[s]})', '', '| tau_m | tau_0 | ' + ' | '.join(f'r {r:g} k {k:g}' for r, k in cols) + ' |', '|---:|---:|' + '---:|' * len(cols)]
    for tm in sorted({c['tau_m'] for c in CELLS if c['tag'] == 'grid'}):
        for t0 in sorted({c['tau_0'] for c in CELLS if c['tag'] == 'grid'}):
            row = []
            for r, k in cols:
                c = next((c for c in CELLS if c['tag'] == 'grid' and (c['sit'], c['tau_m'], c['tau_0'], c['ratio'], c['k_ln']) == (s, tm, t0, r, k)), None)
                row.append('' if c is None else (f(c.get('M2_short'), 2) if not c['error'] else {'I1 fails': 'I1', 'not progressive': 'np'}.get(klass(c['error']), 'err')))
            L.append(f'| {tm:g} | {t0:g} | ' + ' | '.join(row) + ' |')
    L.append('')

# ---- errors ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
if ERR:
    L += ['## 6. Cells the model could not run (the first line of each error, one per class and tau_m)', '', '| situation | tau_m | class | count | example shape | error |', '|---|---:|---|---:|---|---|']
    g = collections.defaultdict(list)
    for c in ERR:
        g[(c['sit'], c['tau_m'], klass(c['error']))].append(c)
    for (s, tm, k), v in sorted(g.items()):
        L.append(f"| {s} | {tm:g} | {k} | {len(v)} | {shape(v[0])} | {v[0]['error'][:90]} |")
    L.append('')

open(f'{OUT}/tables.md', 'w').write('\n'.join(L) + '\n')
FIELDS = sorted({k for c in CELLS for k in c})
srt = sorted(CELLS, key=lambda c: (c['sit'], c['tag'], c['tau_m'], c['tau_0'], c['ratio'], c['k_ln']))
open(f'{OUT}/cells.csv', 'w').write(','.join(FIELDS) + '\n' + '\n'.join(','.join('' if c.get(k) is None else str(c.get(k)).replace(',', ';') for k in FIELDS) for c in srt) + '\n')
CF = ('sit', 'tau_m', 'regime', 'M2', 'M2_on_initial', 'tau_0', 'ratio', 'k_ln', 'bound', 'share')
open(f'{OUT}/ceiling.csv', 'w').write(','.join(CF) + '\n' + '\n'.join(','.join('' if c.get(k) is None else str(c.get(k)) for k in CF) for c in CEIL) + '\n')
open(f'{OUT}/errors.csv', 'w').write('sit,tau_m,tau_0,ratio,k_ln,class,error\n' + '\n'.join(f"{c['sit']},{c['tau_m']},{c['tau_0']},{c['ratio']},{c['k_ln']},{klass(c['error'])},{c['error'][:120].replace(',', ';')}" for c in ERR) + '\n')
print(f'tables: {len(CELLS)} cells, {len(OK)} ran, {len(ERR)} errors, {len(CEIL)} ceilings')
