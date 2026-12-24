"""305c: tables of the stylised households. Run from the repo root: python -I results/305c-stylised-households/tables.py DIR
Reads run.py's output in DIR (meta.json, and for the core stage cell_*.npz); writes tables.md. Pounds a household a year, base-year pounds; the replaced share is the council's, per path.
The wealth-by-income reading is Table 2.6 as published (percentiles of household wealth inside each income decile), an approximation: no joint file exists. The independent reading beside it gives every household the mean WDT of all households."""
import sys, os, json
import numpy as np

D = sys.argv[1]
M = json.load(open(f'{D}/meta.json'))
f0 = lambda v: 'n/a' if v is None or v != v else f'{v:,.0f}'
f1 = lambda v: 'n/a' if v is None or v != v else f'{v:,.1f}'
md = [f"# 305c: stylised households", '', f"Study run: brief 305c, commit `{M['commit']}`, stage {M['stage']}, seed {M['seed']}. Approximation named: wealth by income decile is Table 2.6 (Round 8, April 2020 to March 2022) as published; it is not a joint distribution. "
      'A household takes the WDT of the model\'s wealth line nearest its wealth (the lines are 14 representative adults, so WDT is a step function of wealth); the independent reading gives it the mean WDT of all households.', '']


def today_tables(T):
    n, inc = T.get('names9') or T['names'], np.array(T.get('inc9') or T['inc'])
    sav6, sav9 = inc[:6].sum(0), inc.sum(0)
    out = ['## Today\'s tax by income decile (ETB FYE 2024, Table 2b; pounds a household a year)', '',
           '| decile | gross income | direct | indirect | total | total % of gross | direct + indirect less pack total | saving at the limit, six | six % of total | saving at the limit, nine | nine % of total |', '|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for d in range(10):
        b = T['bill'][d]
        out.append(f"| {d + 1} | {f0(T['income'][d])} | {f0(T['direct'][d])} | {f0(T['indirect'][d])} | {f0(b)} | {f1(100 * b / T['income'][d])} | {f0(T['direct_plus_indirect_minus_bill'][d])} | {f0(sav6[d])} | {f1(100 * sav6[d] / b)} | {f0(sav9[d])} | {f1(100 * sav9[d] / b)} |")
    out += ['', 'The saving at the limit is the retired taxes\' pounds by decile (the model\'s incidence, `burden.incidence`), all replaced. The six are the first six taxes retired, the nine all; the order and the split by tax are below. '
            'The incidence of a tax with no published decile split follows gross income (proportional), not the ETB\'s indirect tax by decile, which is regressive: the saving of the low deciles from VAT and the NI taxes is the model\'s, and a line for the ETB shows how far it differs.', '',
            '### Pounds a household of each retired tax, by income decile (the model\'s incidence)', '', '| tax | ' + ' | '.join(f'D{d}' for d in range(1, 11)) + ' |', '|---|' + '---:|' * 10]
    for k, nm in enumerate(n):
        out.append(f"| {k + 1}. {nm} | " + ' | '.join(f0(v) for v in inc[k]) + ' |')
    out += ['', '## The households and the line each takes', '', '| household | income decile | wealth a household | wealth an adult | line | line wealth a household |', '|---|---:|---:|---:|---|---:|']
    for k, h in T['households'].items():
        out.append(f"| {k}: {h['label']} | {h['dec']} | {f0(h['wealth'])} | {f0(h['wealth_per_adult'])} | {h['line_label']} | {f0(h['line_wealth_hh'])} |")
    out += ['', f"Adults per household {T['per_hh']:.2f}; the threshold is per adult (end state GBP 150,000 an adult = {f0(T['w_min_gbp'])} at ratio 0.5). Table 2.6 (Round 8, pounds, income decile by percentile) is in `table26.csv`.", '']
    L = T['lines']
    out += ['### The model\'s lines', '', '| line | wealth a household at launch | share of households |', '|---|---:|---:|'] + [f"| {a} | {f0(b)} | {100 * c:.2f}% |" for a, b, c in zip(L['labels'], L['wealth_hh'], L['hh_share'])] + ['']
    return out


md += today_tables(M['today']) if 'today' in M else []
YEARS = (1, 5, 10, 20, 30, 40, 50, 60, 80, 100, 150, 200)
LIMIT_YEARS = (30, 60, 100, 200)
END_MAIN = 150_000.0
KEYS = ('i', 'ii', 'iii', 'iv', 'v')
T = M['today']
HHD = T['households']
tol = lambda k: 1e-3 * T['income'][HHD[k]['dec'] - 1]
bill = lambda k: T['bill'][HHD[k]['dec'] - 1]
verdict = lambda v, k: 'better' if v > tol(k) else 'worse' if v < -tol(k) else 'same'
cells = M.get('cells', {})
PATH_LIST = [None, next((c['path'] for c in cells.values() if c['path']), None)]               # fixed, then the descending path
Z = {k: np.load(f'{D}/cell_{k}.npz') for k in cells if os.path.exists(f'{D}/cell_{k}.npz')}
ptag = lambda c: 'fixed' if c['path'] is None else 'descending (start 5m, 40 years, linear in ln W)'
sel = lambda sit, path, end: next((k for k, c in cells.items() if c['sit'] == sit and c['path'] == path and c['end'] == end and k in Z), None)
pos = lambda z, k, r, s, m, st: z[f'{k}|{r}|{s}|{m}|{st}']
cellfmt = lambda z, k, r, s, m, y: (lambda v: f"{v:,.0f} ({100 * v / bill(k):+.1f}%) {verdict(v, k)}")(float(pos(z, k, r, s, m, 'med')[y - 1]))
if cells:
    md += ['## Early checks', '', f"- The independent reading's mean position equals the model's own bloc mean position (M16 `net_gbp`, six, first 50 paths): largest absolute difference over cells {max(M['check_bloc_net_max_abs_diff'].values()):.3g} pounds (the flagged-lines reading, as M16). Refunds on lines that are never payers, if counted, move the mean WDT by up to {max(M.get('unflagged_refund_max', {'x': float('nan')}).values()):.3g} pounds a household (the first run counted them and missed M16 by 5.4e3 to 6.1e4).",
           f"- Cells run {len(Z)} of {len(cells)}; failed: {M['failed'] or 'none'}. Horizon {M['horizon']} years, {M['paths']} paths, seed {M['seed']}; pace x {M['x_base']}.", '']
    md += ['## Reading the tables', '', 'Each cell is the median over paths of the household\'s net position, pounds a household a year in base-year pounds (saving of its income decile less the WDT of its line), then in brackets the position as a percent of the household\'s old total tax bill, then the verdict. '
           '`Same` is within 0.1% of the decile\'s gross income of zero. Positive is better off than today. At the limit every retired tax is replaced (the six or the nine); at the run\'s share the replaced share of each path at that year.', '']
    for sit in sorted({c['sit'] for c in cells.values()}):
        for path in PATH_LIST:
            k0 = sel(sit, path, END_MAIN)
            if not k0:
                continue
            z = Z[k0]
            md += [f"## Situation {sit}, {ptag(cells[k0])}, end threshold GBP 150,000, pace x {cells[k0]['x']}", '',
                   f"Median share of the six replaced at years {', '.join(map(str, LIMIT_YEARS))}: " + ', '.join(f"{100 * float(z['phi6_med'][y - 1]):.0f}%" for y in LIMIT_YEARS) + '; of the nine: ' + ', '.join(f"{100 * float(z['phi9_med'][y - 1]):.0f}%" for y in LIMIT_YEARS) + '.', '']
            for sname in ('nine', 'six'):
                md += [f'### Verdict at the limit (all {sname} replaced), joint reading', '', '| household | ' + ' | '.join(f'year {y}' for y in LIMIT_YEARS) + ' | share of paths its WDT is paid, year 100 |', '|---|' + '---|' * (len(LIMIT_YEARS) + 1)]
                for k in KEYS:
                    md.append(f"| {k}: {HHD[k]['label']} | " + ' | '.join(cellfmt(z, k, 'joint', sname, 'limit', y) for y in LIMIT_YEARS) + f" | {100 * float(z[f'{k}|payer'][99]):.0f}% |")
                md += ['', f'### The same at the run\'s replaced share ({sname}), joint reading', '', '| household | ' + ' | '.join(f'year {y}' for y in LIMIT_YEARS) + ' |', '|---|' + '---|' * len(LIMIT_YEARS)]
                for k in KEYS:
                    md.append(f"| {k}: {HHD[k]['label']} | " + ' | '.join(cellfmt(z, k, 'joint', sname, 'run', y) for y in LIMIT_YEARS) + ' |')
                md += ['', f'### The independent reading beside it (every household holds the mean WDT of all households), limit, {sname}', '', '| household | ' + ' | '.join(f'year {y}' for y in LIMIT_YEARS) + ' |', '|---|' + '---|' * len(LIMIT_YEARS)]
                for k in KEYS:
                    md.append(f"| {k}: {HHD[k]['label']} | " + ' | '.join(cellfmt(z, k, 'indep', sname, 'limit', y) for y in LIMIT_YEARS) + ' |')
                md.append('')
            md += ['### Verdict by year, nine replaced at the run\'s share, joint reading: median position (verdict), share of paths worse off', '', '| household | ' + ' | '.join(f'y{y}' for y in YEARS) + ' |', '|---|' + '---|' * len(YEARS)]
            for k in KEYS:
                md.append(f"| {k} | " + ' | '.join(f"{float(pos(z, k, 'joint', 'nine', 'run', 'med')[y - 1]):,.0f} ({verdict(float(pos(z, k, 'joint', 'nine', 'run', 'med')[y - 1]), k)[0]}), {100 * float(pos(z, k, 'joint', 'nine', 'run', 'worse')[y - 1]):.0f}%" for y in YEARS) + ' |')
            md += ['', '### The same for six replaced', '', '| household | ' + ' | '.join(f'y{y}' for y in YEARS) + ' |', '|---|' + '---|' * len(YEARS)]
            for k in KEYS:
                md.append(f"| {k} | " + ' | '.join(f"{float(pos(z, k, 'joint', 'six', 'run', 'med')[y - 1]):,.0f} ({verdict(float(pos(z, k, 'joint', 'six', 'run', 'med')[y - 1]), k)[0]}), {100 * float(pos(z, k, 'joint', 'six', 'run', 'worse')[y - 1]):.0f}%" for y in YEARS) + ' |')
            md += ['', '### Spread over paths at year 100, nine replaced at the run\'s share, joint (P10 / median / P90)', '', '| household | P10 | median | P90 |', '|---|---:|---:|---:|']
            for k in KEYS:
                md.append(f"| {k} | " + ' | '.join(f"{float(pos(z, k, 'joint', 'nine', 'run', st)[99]):,.0f}" for st in ('p10', 'med', 'p90')) + ' |')
            md.append('')
    md += ['## The end threshold swept (limit, nine replaced, joint, median; years 100 and 200)', '', '| situation | path | end threshold | ' + ' | '.join(f'{k} y100 / y200' for k in KEYS) + ' |', '|---|---|---:|' + '---|' * len(KEYS)]
    for sit in sorted({c['sit'] for c in cells.values()}):
        for path in PATH_LIST:
            for e in sorted({c['end'] for c in cells.values()}):
                kk = sel(sit, path, e)
                if kk:
                    md.append(f"| {sit} | {'fixed' if path is None else 'descending'} | {e:,.0f} | " + ' | '.join(f"{float(pos(Z[kk], k, 'joint', 'nine', 'limit', 'med')[99]):,.0f} ({verdict(float(pos(Z[kk], k, 'joint', 'nine', 'limit', 'med')[99]), k)[0]}) / {float(pos(Z[kk], k, 'joint', 'nine', 'limit', 'med')[199]):,.0f} ({verdict(float(pos(Z[kk], k, 'joint', 'nine', 'limit', 'med')[199]), k)[0]})" for k in KEYS) + ' |')
    md += ['', '## Decile-1 variants of the minimum-wage households (end threshold GBP 150,000, nine, limit, joint; years 30, 100, 200)', '', '| situation | path | household | ' + ' | '.join(f'y{y}' for y in (30, 100, 200)) + ' |', '|---|---|---|---|---|---|']
    for sit in sorted({c['sit'] for c in cells.values()}):
        for path in PATH_LIST:
            kk = sel(sit, path, END_MAIN)
            if kk:
                for k in ('i1', 'ii1'):
                    md.append(f"| {sit} | {'fixed' if path is None else 'descending'} | {k}: {HHD[k]['label']} | " + ' | '.join(cellfmt(Z[kk], k, 'joint', 'nine', 'limit', y) for y in (30, 100, 200)) + ' |')
    md.append('')
open(f'{D}/tables.md', 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))
