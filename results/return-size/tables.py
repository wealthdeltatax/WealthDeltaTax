"""401c S2: tables.md from the four summary_<sit>_<council>.json files of a run (one or all present in the folder given as the argument). Reads only; no model."""
import sys, json, glob
d = sys.argv[1] if len(sys.argv) > 1 else 'out'
f1 = lambda v, n=1: 'n/m' if v is None else f'{v:,.{n}f}'
pc = lambda v: 'n/m' if v is None else f'{100 * v:.1f}%'
L = ['# 401c: the fund return that falls with the fund\'s size', '',
     'One seed (20261118), the reference point (x 10, tranche levy N1), 300 years. Each block is one situation and council; the first row is the fixed return (the baseline). Shares are of all paths. Severity is the maximum gap in % of GDP among breaching paths, persistence the years in breach among breaching paths, runway the lowest from year 50 (years); a breach is the replaced revenue not raised above 0.01% of GDP in a year, censored at the horizon.', '']
for fn in sorted(glob.glob(f'{d}/summary_*.json')):
    S = json.load(open(fn))
    L += [f'## situation {S["situation"]}, {S["council"]} council', '',
          '| cell | breach | sev <5 | 5-10 | 10-20 | 20+ | per 1-9 | 10-49 | 50-99 | 100+ | run 30+ | 20-30 | 10-20 | 5-10 | <5 | fund % GDP yr 100 P10 / P50 / P90 | yr 300 P50 | earned yr 10 / 100 / 300 | first breach (median) |',
          '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for c in S['cells']:
        a = c['axes']
        sv, pr, rw = (list(a[k].values()) for k in ('severity', 'persistence', 'runway'))
        fp = c['fund_pct_gdp']
        er = c['earned_return_median']
        L.append(f'| {c["label"]} | {pc(a["paths_with_breach"])} | ' + ' | '.join(pc(v) for v in sv + pr + rw) + f' | {" / ".join(f1(v, 0) for v in fp.get("100", [None] * 3))} | {f1(fp.get("300", [None, None])[1], 0)} | '
                 f'{" / ".join(("n/m" if er.get(y) is None else f"{100 * er[y]:.2f}%") for y in ("10", "100", "300"))} | {f1(c["first_breach_year_median_of_breaching"], 0)} |')
    L.append('')
open(f'{d}/tables.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
