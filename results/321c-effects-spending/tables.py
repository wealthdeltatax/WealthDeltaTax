"""321c tables from the study's cells.jsonl, breakeven.json, checks.json and meta.json (written by run.py). E is assumed, none is estimated."""
import sys, json, math
from collections import defaultdict

d = sys.argv[1] if len(sys.argv) > 1 else 'out'
sys.path.insert(0, 'results/311c-effects-stage-one')
import be

recs = [json.loads(l) for l in open(f'{d}/cells.jsonl')]
meta, chk, bes = (json.load(open(f'{d}/{f}.json')) for f in ('meta', 'checks', 'breakeven'))
assert not any('error' in r for r in recs), 'a cell failed'
grp = defaultdict(list)
for r in recs:
    c = r['cell']
    grp[(c['sit'], c['levy'], c['lab'], c.get('pkg'), c.get('part'), c['e'])].append(r)
SEEDS = len(meta['seeds'])
for k, v in grp.items():
    assert len(v) == SEEDS, f'{k} pooled over {len(v)} seeds, not {SEEDS}'


def col(rs, key):
    return [x for r in rs for x in r[key]]


def med(vals):
    v = sorted(math.inf if z is None else z for z in vals)
    m = v[len(v) // 2] if len(v) % 2 else (v[len(v) // 2 - 1] + v[len(v) // 2]) / 2
    return 'never' if math.isinf(m) else f'{m:g}'


def p90(vals):
    v = pct = be.pct_years(vals, 0.9)
    return 'never' if math.isinf(v) else f'{v:g}'


def nmed(vals):
    v = sorted(x for x in vals if x is not None)
    return '-' if not v else f'{v[len(v) // 2]:.2f}'


def stats(rs):
    n = len(col(rs, 'y6'))
    pol = sum(1 for z in col(rs, 'pol_years') if z) / n
    fund = sum(1 for z in col(rs, 'insolvent') if z) / n
    return [f"{med(col(rs, 'y6'))} / {p90(col(rs, 'y6'))}", f"{100 * be.share_never(col(rs, 'y6')):.1f}%", f"{med(col(rs, 'y9'))}", f"{100 * be.share_never(col(rs, 'y9')):.1f}%", f'{100 * fund:.1f}%', f'{100 * pol:.1f}%',
            f"{100 * sum(col(rs, 'bloc30_six')) / n:.1f}%" if all(z is not None for z in col(rs, 'bloc30_six')) else '-', *[nmed(col(rs, f'gap{t}')) for t in (25, 50, 100)]]


HEAD = '| six median / P90 | six never | nine median | nine never | fund failure (diagnostic) | political failure (diagnostic) | bloc, six, yr 30 | gap yr 25 | gap yr 50 | gap yr 100 |'
L = [f"# 321c: spending that does not grow with GDP\n\nrun commit {meta['commit']}, brief 321c, {meta['paths']} paths x {SEEDS} seeds (every cell pooled over three seeds, {SEEDS * meta['paths']} paths), {meta['horizon']} years, `fund_cost: government` ({meta['gov']}). **e is assumed, none is estimated.** The gap is payers' wealth growth minus the replaced revenue's growth, points a year, median over paths: positive means payers' wealth outgrows the revenue to replace. The 310c severity marks are merged and are not in this run.\n",
     '## 0. Checks', '', '| situation | every 311c lever at 0 | e = 1 | e = 1 leaves the base untouched (F None) | e = 0.5 changes M1d (live) | base reproduces 268c (political, fund) | stored |', '|---|---|---|---|---|---|---|']
for s in ('a', 'b'):
    c = chk[s]
    L.append(f"| {s} | {c['zero_differences']} differences | {c['e1_differences']} differences | {c['e1_F_is_none']} | {c['e_half_differs']} | {c['political']}, {c['fund']} ({c['same_as_268c']}) | {c['stored']} |")
for sit in ('a', 'b'):
    for lv in meta['levies']:
        L += ['', f"## 1. Situation {sit}, {lv} levy: e from 0.5 to 1.5", '', '| e ' + HEAD, '|---|' + '---|' * 10]
        for e in meta['egrid']:
            rs = grp.get((sit, lv, 'e', None, None, e))
            if rs:
                L.append(f"| {e:g} | " + ' | '.join(stats(rs)) + ' |')
L += ['', '## 2. Break-evens (311c targets, linear interpolation on the e grid, never extrapolated)', '',
      'e below 1: the e at which the six\'s median saves 5 and 10 years against e = 1, the nine\'s never-finish share falls to 10% and 5% (situation a, base 19.5% on the constant levy), and the six are within 25 years in 90% of paths. e above 1: the e at which the nine\'s never share reaches 40% (a), and whether the six keep finishing in every path (their never share at each e in section 1).', '',
      '| situation | levy | six saves 5 years | six saves 10 years | nine never to 10% | nine never to 5% | six within 25 years, 90% | e above 1: nine never reaches 40% |', '|---|---|---|---|---|---|---|---|']
fe = lambda b, up=False: 'not reached in range' if b['status'] == 'not reached in range' else 'at base (e = 1)' if b['status'] == 'at base' else f"{(1 + b['size'] if up else 1 - b['size']):.3g}" if b['status'] == 'interpolated' else f"between e {1 - b['bracket'][1]:.3g} and {1 - b['bracket'][0]:.3g} (not interpolated)"
for sit in ('a', 'b'):
    for lv in meta['levies']:
        b = bes.get(sit, {}).get(lv)
        if b:
            D = b['down']
            L.append(f"| {sit} | {lv} | {fe(D['save5']['years'])} | {fe(D['save10']['years'])} | {fe(D['never10']['years'])} | {fe(D['never5']['years'])} | {fe(D['p90_25']['years'])} | {fe(b['up40'], True)} |")
L += ['', '## 3. The spending package: e at the break-even that saves 5 years on the six, with S1 0.2 and the debt inflow 0.5% of GDP, and with T1 0.75', '',
      'e* is the e that saves 5 years on the six (section 2); where it is not reached in range e* = 0.5 and the row is marked `at max`. Each package has three cells (e alone, the package alone, both) so the sum of the two single effects can be set against the joint one. S1 and e both lower the replaced revenue: they overlap, so the joint effect is expected to be less than the sum.', '',
      '| situation | levy | e* | cell ' + HEAD, '|---|---|---|---|' + '---|' * 10]
for sit in ('a', 'b'):
    for lv in meta['levies']:
        rows = [(k, v) for k, v in grp.items() if k[:3] == (sit, lv, 'pkg')]
        for (_, _, _, pkg, part, e), rs in sorted(rows, key=lambda kv: (str(kv[0][3]), str(kv[0][4]))):
            es = rs[0]['cell']
            tag = ' (at max)' if es.get('at_max') else ''
            L.append(f"| {sit} | {lv} | {es.get('e_star', e):g}{tag} | {pkg}: {part} " + '| ' + ' | '.join(stats(rs)) + ' |')
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon."
L.insert(1, '')
L.insert(2, NO_AXES)
open(f'{d}/tables.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
