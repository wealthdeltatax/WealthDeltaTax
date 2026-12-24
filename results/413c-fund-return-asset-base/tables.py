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
# The break-point map: each cell's breach share and the nine's never share, unreactive | proactive, with the fund's share of the base at year 100 (proactive, median).
C = {}
for fn in glob.glob(f'{d}/summary_*.json'):
    S = json.load(open(fn))
    for c in S['cells']:
        C[(S['situation'], S['council'], S['block'], c['label'])] = c
M = []
if all(any(key[:3] == (s, k, b) for key in C) for s in 'ab' for k in ('unreactive', 'proactive') for b in ('return', 'base')):
    cell = lambda s, b, l: [C[(s, k, b, l)] for k in ('unreactive', 'proactive')]
    two = lambda cs, f: ' / '.join(f'{100 * f(c):.1f}' for c in cs)
    breach, never = (lambda c: c['axes']['paths_with_breach']), (lambda c: c['done']['nine']['never'])
    M = ['# The map', '', 'Every entry is unreactive / proactive, % of paths. Wealth growth at the situation\'s own value (a 1.1, b 2.1) unless stated.', '',
         '## Against the fund\'s mean return', '', '| R | a breach | a nine never | b breach | b nine never |', '|---|---|---|---|---|']
    for r in ('2.5', '3', '3.5', '4', '4.74', '5.5'):
        a, b = cell('a', 'return', f'R {r}%, W 1.1'), cell('b', 'return', f'R {r}%, W 2.1')
        M.append(f'| {r}% | {two(a, breach)} | {two(a, never)} | {two(b, breach)} | {two(b, never)} |')
    M += ['', '## Against the asset base', '', '| B0 (UK GDPs), g | z | share of base yr 100, a / b | a breach | a nine never | b breach | b nine never |', '|---|---|---|---|---|---|---|']
    labels = [c['label'] for c in json.load(open(f'{d}/summary_a_proactive_base.json'))['cells']]
    for l in labels:
        a, b = cell('a', 'base', l), cell('b', 'base', l)
        sh = ' / '.join(f'{100 * c[1]["share"]["median"]["100"]:.1f}%' if c[1]['share'] else 'n/a' for c in (a, b))
        name, z = (l.rsplit(', z ', 1) + ['-'])[:2] if ', z ' in l else (l, '-')
        M.append(f'| {name} | {z} | {sh} | {two(a, breach)} | {two(a, never)} | {two(b, breach)} | {two(b, never)} |')
    open(f'{d}/map.md', 'w').write('\n'.join(M) + '\n')
    print('\n'.join(M))
open(f'{d}/tables.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
