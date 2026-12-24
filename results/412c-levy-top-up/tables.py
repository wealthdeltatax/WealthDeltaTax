"""412c: tables.md from run.py's cells.csv and arr_*.npz. Usage: python -I results/412c-levy-top-up/tables.py OUT"""
import csv, json, sys
import numpy as np

out = sys.argv[1]
cells = list(csv.DictReader(open(f'{out}/cells.csv')))
meta = json.load(open(f'{out}/meta.json'))
f = lambda v, d=2: f'{float(v):.{d}f}'
key = lambda c: (c['sit'], c['setting'], c['phase'])
off = {key(c): c for c in cells if c['on'] == '0'}
L = [f'# 412c levy top-up: {meta["cells"]} cells, {meta["paths"]} paths, seed {meta["seed"]}',
     'default = step 0.22, ceiling 0.9, trigger 0, dwell 1, tau_f false; breach = paths with any year of unmet above 0.01% of GDP; draw = gov_draw % of GDP summed over the horizon']
H = ['sit', 'setting', 'phase', 'sweep', 'step', 'ceiling', 'trigger', 'dwell', 'tau_f', 'breach %', 'd breach', 'sev5 %', 'sev20 %', 'd sev20', 'draw sum', 'd draw %', 'six med', 'topped yrs %', 'receipt/topped yr', 'receipt in short yrs', 'ratio', 'max level']
L += ['\n## Outcomes (d = against the same cell with the top-up off)\n', '| ' + ' | '.join(H) + ' |', '|' + '---|' * len(H)]
for c in cells:
    o = off[key(c)]
    d = lambda k: float(c[k]) - float(o[k])
    base = float(o['draw_sum_mean'])
    dd = 100.0 * d('draw_sum_mean') / base if base > 1e-9 else float('nan')
    tr, ts = float(c['topped_receipt_mean']), float(c['topup_in_short_mean'])
    L.append('| ' + ' | '.join([c['sit'], c['setting'], c['phase'], c['sweep'] if c['on'] == '1' else 'off', c['step'], c['ceiling'], c['trigger'], c['dwell'], c['tau_f'], f(c['breach_pct'], 1), f(d('breach_pct'), 1), f(c['sev5_pct'], 1), f(c['sev20_pct'], 1), f(d('sev20_pct'), 1),
                                    f(c['draw_sum_mean'], 2), f(dd, 1), f(c['six_median'], 0), f(c['topped_years_pct'], 1), f(tr, 4), f(ts, 4), f(ts / tr, 2) if tr else 'nan', c['level_max']]) + ' |')
# P2 paired: receipt in years the OFF cell had a shortfall (the year before) against the receipt in all topped-up years, same paths
L += ['\n## P2: receipt in years after an off-cell shortfall vs in all years the top-up is on (default, % of GDP)\n', '| sit | setting | phase | in baseline-short years | in all topped years | ratio |', '|---|---|---|---|---|---|']
for c in cells:
    if c['sweep'] != 'default':
        continue
    a = np.load(f"{out}/arr_{c['id']}.npz")
    b = np.load(f"{out}/arr_{off[key(c)]['id']}.npz")
    ex, sh = a['extra'][1:].astype(float), b['short'][:-1] > 0
    on = a['extra'][1:] > 0
    x_s, x_t = (ex[sh].mean() if sh.any() else 0.0), (ex[on].mean() if on.any() else 0.0)
    L.append(f"| {c['sit']} | {c['setting']} | {c['phase']} | {x_s:.4f} | {x_t:.4f} | {x_s / x_t if x_t else float('nan'):.2f} |")
open(f'{out}/tables.md', 'w').write('\n'.join(L) + '\n')
