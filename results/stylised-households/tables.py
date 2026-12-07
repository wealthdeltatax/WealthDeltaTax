"""305c: tables of the stylised households. Run from the repo root: python -I results/stylised-households/tables.py DIR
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
    n, inc = T['names'], np.array(T['inc'])
    out = ['## Today\'s tax by income decile (ETB FYE 2024, Table 2b; pounds a household a year)', '',
           '| decile | gross income | direct | indirect | total | total % of gross | direct + indirect less pack total | saving at the limit, six | six % of total | saving at the limit, nine | nine % of total |', '|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for d in range(10):
        b = T['bill'][d]
        out.append(f"| {d + 1} | {f0(T['income'][d])} | {f0(T['direct'][d])} | {f0(T['indirect'][d])} | {f0(b)} | {f1(100 * b / T['income'][d])} | {f0(T['direct_plus_indirect_minus_bill'][d])} | {f0(T['saving_full_six'][d])} | {f1(100 * T['saving_full_six'][d] / b)} | {f0(T['saving_full_nine'][d])} | {f1(100 * T['saving_full_nine'][d] / b)} |")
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
open(f'{D}/tables.md', 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))
