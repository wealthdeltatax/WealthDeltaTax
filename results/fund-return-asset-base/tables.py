"""413c S3: tables.md from the summary_<sit>_<council>_<block>.json files of a run (any of them present in the folder given as the argument). Reads only; no model."""
import sys, json, glob
d = sys.argv[1] if len(sys.argv) > 1 else 'out'
pc = lambda v: 'n/m' if v is None else f'{100 * v:.1f}%'
n0 = lambda v: 'n/m' if v is None else f'{v:,.0f}'
L = ['# 413c: the fund return, wealth growth and the asset base', '',
     'One seed (20261118), the reference point (x 10, tranche levy N1), 300 years. Breach: share of paths with the replaced revenue short by over 0.01% of GDP in a year. 10+: share of paths whose worst gap is 10% of GDP or more. Six and nine: median year done (never: share of paths not done). Fund: median, % of GDP. Share: the fund over the asset base (median); passed: share of paths that ever reach 10%, 30%, 100% of the base.', '']
for fn in sorted(glob.glob(f'{d}/summary_*.json')):
    S = json.load(open(fn))
    L += [f'## situation {S["situation"]}, {S["council"]} council, block {S["block"]}', '',
          '| cell | breach | 10+ | six | never | nine | never | fund yr 100 | yr 300 | earned yr 100 | share yr 100 | yr 300 | passed 10% / 30% / 100% | share at first breach |',
          '|' + '---|' * 14]
    for c in S['cells']:
        a, dn, sh = c['axes'], c['done'], c['share']
        big = a['severity']['10 to 20'] + a['severity']['20 or more']
        fp, er = c['fund_pct_gdp'], c['earned_return_median']
        L.append(f'| {c["label"]} | {pc(a["paths_with_breach"])} | {pc(big)} | {n0(dn["six"]["median_year"])} | {pc(dn["six"]["never"])} | {n0(dn["nine"]["median_year"])} | {pc(dn["nine"]["never"])} | '
                 f'{n0(fp.get("100", [None] * 3)[1])} | {n0(fp.get("300", [None] * 3)[1])} | {"n/m" if er.get("100") is None else f"{100 * er['100']:.2f}%"} | '
                 + (f'{pc(sh["median"].get("100"))} | {pc(sh["median"].get("300"))} | ' + ' / '.join(pc(v['paths']) for v in sh['passed'].values()) + f' | {pc(sh["first_breach_share"])} |' if sh else '| | | |'))
    L.append('')
open(f'{d}/tables.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
