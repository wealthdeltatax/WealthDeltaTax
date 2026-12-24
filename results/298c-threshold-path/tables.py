"""298c: tables of the descending threshold. Run from the repo root: python -I results/298c-threshold-path/tables.py DIR
Reads run.py's output in DIR; writes tables.md and by_year.csv. Cells are the median over paths (P10 / P90 for payers). Payers are shares of adults: a line is a representative adult."""
import sys, json, csv
import numpy as np

D = sys.argv[1]
M = json.load(open(f'{D}/meta.json'))
CASES = list(M['cases'])
YEARS = (1, 2, 3, 5, 10, 15, 20, 25, 30, 40, 50, 60, 70, 80, 100)
R = {k: np.load(f'{D}/run_{k}.npz') for k in CASES}
A = float(R['fixed']['adults_k'])
net = lambda z: sum(z[k].astype(float) for k in ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D'))
share = lambda z: 100.0 * z['payers'].astype(float) / A
med = lambda v: np.nanmedian(v, axis=1)
first = lambda s, p: next((t + 1 for t in range(len(s)) if s[t] > p), 0)
label = lambda k: 'fixed' if k == 'fixed' else f"start {M['cases'][k]['w_start']:g}x, N = {M['cases'][k]['years']}"

md = [f"# 298c: a threshold that descends over time", '', f"Study run: brief 298c, commit `{M['commit']}`, situation {M['sit']}, 268c council, seed {M['seed']}, {M['paths']} paths. Shape log_linear. "
      f"End threshold £{R['fixed']['w_min']:.3f}m. Payers are percent of adults (a line is a representative adult); receipts are net WDT in £bn a year (tax, refunds, death and heir flows).", '']
chk = M['checks']
md += ['## Early checks', '', '| check | cells differing from the unset run |', '|---|---:|'] + [f"| {k} | {chk[k]['cells_differing']} |" for k in ('unset', 'fixed', 'degenerate')]
st = chk['stored_272c_D5_a_x3']
md += ['', f"268c's stored D5 row ({st['paths']} paths, x 3): largest absolute difference {st['max_abs_diff']:.2e} (got {json.dumps(st['got'])}; stored {json.dumps(st['stored'])}).", '']
rows = []
md += ['## Payers (percent of adults; median [P10, P90] over paths)', '', '| year | ' + ' | '.join(label(k) for k in CASES) + ' |', '|---:|' + '---:|' * len(CASES)]
for y in YEARS:
    c = []
    for k in CASES:
        s = share(R[k])[y - 1]
        c.append(f'{np.nanmedian(s):.2f} [{np.nanpercentile(s, 10):.2f}, {np.nanpercentile(s, 90):.2f}]')
        rows.append(dict(case=k, year=y, payers_pct=float(np.nanmedian(s)), net_bn=float(np.nanmedian(net(R[k])[y - 1])), entrants_share_pct=0.0))
    md.append(f'| {y} | ' + ' | '.join(c) + ' |')
md += ['', '## First year the payer count passes 1% and 10% of adults (median path; 0 = never)', '', '| case | 1% | 10% | 25% | end share (year 100) |', '|---|---:|---:|---:|---:|']
for k in CASES:
    s = med(share(R[k]))
    md.append(f'| {label(k)} | {first(s, 1)} | {first(s, 10)} | {first(s, 25)} | {s[-1]:.1f} |')
md += ['', '## Net WDT receipts (£bn a year, median over paths)', '', '| year | ' + ' | '.join(label(k) for k in CASES) + ' |', '|---:|' + '---:|' * len(CASES)]
for y in YEARS:
    md.append(f'| {y} | ' + ' | '.join(f'{np.nanmedian(net(R[k])[y - 1]):.1f}' for k in CASES) + ' |')
md += ['', '## Share of in-life tax from entrants (percent; the lines that entered that year; median over paths)', '', '| year | ' + ' | '.join(label(k) for k in CASES if k != 'fixed') + ' |', '|---:|' + '---:|' * (len(CASES) - 1)]
for y in YEARS:
    c = []
    for k in CASES:
        if k == 'fixed': continue
        t = R[k]['tax'][y - 1].astype(float)
        e = np.where(t > 0, 100.0 * R[k]['tax_entrants'][y - 1] / np.where(t > 0, t, 1.0), np.nan)
        c.append('n/a' if np.isnan(e).all() else f'{np.nanmedian(e):.1f}')
        for r in rows:
            if r['case'] == k and r['year'] == y and not np.isnan(e).all(): r['entrants_share_pct'] = float(np.nanmedian(e))
    md.append(f'| {y} | ' + ' | '.join(c) + ' |')
md += ['', 'Limits: the payer set is a step function of the base lines; outputs that read the base at launch (burden by decile, the bloc) ignore the path.']
open(f'{D}/tables.md', 'w').write('\n'.join(md) + '\n')
with open(f'{D}/by_year.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
print('\n'.join(md))
