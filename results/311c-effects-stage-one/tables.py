"""311c tables: from OUT/cells.jsonl (three seeds of 200 paths per cell, pooled), OUT/checks.json, OUT/meta.json. Writes OUT/tables.md and OUT/cells.csv.
Run: python -I results/311c-effects-stage-one/tables.py OUT
EVERY EFFECT IS ASSUMED, NONE IS ESTIMATED: a row is the fiscal consequence of a stated size. Definitions as 306c: years to replace from the start year (the fill year counts 1) and as a calendar year; never = not complete within
300 years; the median and P90 count never as infinity. The bloc (M16, `support.bloc`) is read at year 30: the share of households better off (a position above zero) with the six, and the nine, taxes replaced at the run's share,
independent reading (income and wealth taken as independent), median over paths. 310c's severity marks are merged and are not in this run. Break-even: be.py (linear interpolation on the grid; never an extrapolation)."""
import sys, os, json, csv, math, collections, importlib.util
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
s_ = importlib.util.spec_from_file_location('be311', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'be.py'))
be = importlib.util.module_from_spec(s_)
s_.loader.exec_module(be)
M = json.load(open(f'{OUT}/meta.json')) if os.path.exists(f'{OUT}/meta.json') else {}
CK = json.load(open(f'{OUT}/checks.json')) if os.path.exists(f'{OUT}/checks.json') else {}
recs = [json.loads(l) for l in open(f'{OUT}/cells.jsonl')]
bad = [r for r in recs if 'error' in r]
grp = collections.OrderedDict()
for r in recs:
    if 'error' in r:
        continue
    c = r['cell']
    grp.setdefault((c['sit'], c['lever'], c['val'] if c['lever'] != 'combo' else c['val']), []).append(r)
A = lambda rs, key: np.array([np.nan if v is None else v for r in rs for v in r[key]], float)
pct = lambda v: f'{100 * v:.1f}%'
LEV = M.get('levers', {})
GRID = M.get('grid', {})
NAMES = {'base': 'none (today)', 'E1': 'E1 output level boost, %', 'E2': 'E2 extra growth, points a year', 'E3': 'E3 productivity, %', 'E4': 'E4 efficiency dividend, %', 'B1': 'B1 taxable base growth, points a year',
         'M1': 'M1 inbound (+) or flight (-), % of payers\' wealth a year for 10 years', 'T1': 'T1 shock dampening, share', 'S1': 'S1 spending response, share', 'S1d': 'S1 debt-service inflow, % of GDP a year', 'combo': 'combination'}


def q(v, p):
    v = np.where(np.isfinite(v), v, np.inf)
    z = np.percentile(v, p, method='higher')
    return 'never' if not np.isfinite(z) else f'{z:.0f}'


def stats(rs):
    y6, y9 = A(rs, 'y6'), A(rs, 'y9')
    pol, ins = A(rs, 'pol_years') > 0, np.nan_to_num(A(rs, 'insolvent')) > 0
    b6, b9, n6, n9 = A(rs, 'bloc30_six'), A(rs, 'bloc30_nine'), A(rs, 'net30_six'), A(rs, 'net30_nine')
    return dict(paths=len(y6), six_med=q(y6, 50), six_p90=q(y6, 90), six_never=1 - np.isfinite(y6).mean(), nine_med=q(y9, 50), nine_p90=q(y9, 90), nine_never=1 - np.isfinite(y9).mean(),
                six_cal_med=q(A(rs, 'c6'), 50), pol=pol.mean(), fund=ins.mean(), bloc6=float(np.nanmedian(b6)), bloc9=float(np.nanmedian(b9)), net6=float(np.nanmedian(n6)), net9=float(np.nanmedian(n9)),
                errors=0)


S = {k: stats(v) for k, v in grp.items()}
L = ['# 311c tables: economic effect scenarios, stage one', '',
     f"Brief 311c, commit `{M.get('commit', '?')}`, seeds {M.get('seeds', '?')}, {M.get('paths', '?')} paths each (pooled, {3 * M['paths'] if M.get('paths') else '?'} a cell), horizon {M.get('horizon', '?')} years, {len(recs)} runs ({len(bad)} errors), "
     f"x_used {M.get('x_used', '')}. **Every effect is assumed, none is estimated:** a row is the fiscal consequence of a stated size of an effect the data cannot show. 310c's severity marks are merged and are not in this run. Constants (levers.json, judgement): {M.get('constants', '')}.", '',
     'Years are from the start year (the fill year is year 1) unless "calendar"; never = not complete within the horizon; the median and the P90 count never as infinity. The bloc is the share of households better off at year 30 (M16, independent reading), median over paths.', '']
L += ['## 0. Checks before the study', '', '| situation | every lever at 0 against the base cell: differences | political failures (of the first 1,000 paths, 100 years) | fund failures | 268c stored | match |', '|---|---:|---:|---:|---|---|']
for sit, v in CK.items():
    L.append(f"| {sit} | {v['zero_differences']} | {v['political']} | {v['fund']} | {v['stored'][0]} and {v['stored'][1]} | {v['same_as_268c']} |")
L += ['', 'The levers at 0 are also checked byte for byte through the command line by `tests/model/model_v3/test_effects.py` E8 (run on the pull request).', '']
if bad:
    L += ['## Errors', ''] + [f"- {r['cell']['sit']} {r['cell']['lever']} {r['cell']['val']} seed {r['seed']}: {r['error']}" for r in bad] + ['']
hdr = '| sit | size | six: median / P90 / never | nine: median / P90 / never | fund failure (diagnostic) | political failure (diagnostic) | bloc at year 30, six / nine (net pounds a household, six) |'
sep = '|---|---:|---|---|---:|---:|---|'


def row(k, d, size=None):
    return (f"| {k[0]} | {size if size is not None else k[2]} | {d['six_med']} / {d['six_p90']} / {pct(d['six_never'])} | {d['nine_med']} / {d['nine_p90']} / {pct(d['nine_never'])} | {pct(d['fund'])} | {pct(d['pol'])} | "
            f"{pct(d['bloc6'])} / {pct(d['bloc9'])} ({d['net6']:,.0f}) |")


L += ['## 1. Each lever, one at a time (both situations)', '']
for lv in ('base', *GRID):
    L += [f'### {NAMES[lv]}', '', hdr, sep]
    for sit in ('a', 'b'):
        for k, d in S.items():
            if k[0] == sit and k[1] == lv:
                L.append(row(k, d, 'base' if lv == 'base' else f'{k[2]:g}'))
    L.append('')
# break-evens from the pooled records, the same function as run.py's combination sizing (be.compute)
BE = {}
for sit in ('a', 'b'):
    base = grp.get((sit, 'base', None))
    for lv in GRID:
        sz = {k[2]: rs for k, rs in grp.items() if k[0] == sit and k[1] == lv and k[2] > 0}
        if base and sz:
            BE[sit, lv] = be.compute(base, sz)
UNIT = {'E1': ' %', 'E2': ' points a year', 'E3': ' %', 'E4': ' %', 'B1': ' points a year', 'M1': ' % a year', 'T1': '', 'S1': '', 'S1d': ' % of GDP a year'}
ST = {s_: S.get((s_, 'base', None)) for s_ in ('a', 'b')}
bm = {s_: (ST[s_]['six_med'], ST[s_]['six_cal_med'], pct(ST[s_]['nine_never']), ST[s_]['six_p90']) for s_ in ('a', 'b') if ST[s_]}
rng = lambda lv: f"{min(x for x in GRID[lv] if x > 0):g} to {max(x for x in GRID[lv] if x > 0):g}"
cell_ = lambda sit, lv, nm, basis: be.fmt(BE[sit, lv][nm][basis], UNIT[lv]) if (sit, lv) in BE and nm in BE[sit, lv] and basis in BE[sit, lv][nm] else 'n/a'
L += ['## 2. Break-even sizes (targets set by the author, 2026-12-08)', '',
      f"The base is far from the old 50 and 25 year targets (the six take a median of {bm['a'][0]} years in (a) and {bm['b'][0]} in (b), from the start year; {bm['a'][1]} and {bm['b'][1]} by calendar year; the nine never finish in {bm['a'][2]} of (a) paths, P90 of the six {bm['a'][3]} and {bm['b'][3]} years), so the targets are what an effect has to buy against the base. "
      'Each is found on the grid of sizes (section 1) by linear interpolation between the two neighbouring sizes, pooled paths. "not reached in range" means no size on the grid reaches the target; nothing is extrapolated beyond the largest size. '
      '"at base" means the base already meets it. The range of each lever is its grid in section 1 (the module allows more). Every size is an assumption.', '',
      "### 2.1 The size that saves 5 and 10 years on the six's median, from the start year", '', '| lever | range | situation a: 5 years | situation a: 10 years | situation b: 5 years | situation b: 10 years |', '|---|---|---|---|---|---|']
for lv in GRID:
    L.append(f"| {NAMES[lv]} | {rng(lv)} | " + ' | '.join(cell_(sit, lv, nm, 'years') for sit in ('a', 'b') for nm in ('save5', 'save10')) + ' |')
L += ['', '### 2.2 The same by calendar year (the median calendar year in which the six are fully replaced, sooner by 5 and by 10)', '', '| lever | situation a: 5 | situation a: 10 | situation b: 5 | situation b: 10 |', '|---|---|---|---|---|']
for lv in GRID:
    L.append(f"| {NAMES[lv]} | " + ' | '.join(cell_(sit, lv, nm, 'calendar') for sit in ('a', 'b') for nm in ('save5', 'save10')) + ' |')
L += ['', f"### 2.3 The size at which the nine's never-finish share falls to 10% and to 5% (base: {bm['a'][2]} in (a), {bm['b'][2]} in (b))", '', '| lever | range | situation a: 10% | situation a: 5% | situation b: 10% | situation b: 5% |', '|---|---|---|---|---|---|']
for lv in GRID:
    L.append(f"| {NAMES[lv]} | {rng(lv)} | " + ' | '.join(cell_(sit, lv, nm, 'years') for sit in ('a', 'b') for nm in ('never10', 'never5')) + ' |')
L += ['', '### 2.4 The size at which the six are within 25 years in 90% of paths (P90 of the six at most 25)', '', '| lever | range | situation a | situation b |', '|---|---|---|---|']
for lv in GRID:
    L.append(f"| {NAMES[lv]} | {rng(lv)} | " + ' | '.join(cell_(sit, lv, 'p90_25', 'years') for sit in ('a', 'b')) + ' |')
L += ['', '## 3. Combinations at their break-evens (E4 with B1, E4 with T1)', '',
      'Each lever at its break-even for the target (the 5 and 10 years saved, from the start year, section 2.1); a lever whose break-even is not reached in range enters at its largest size and is marked **at maximum**; a combination whose levers are both at base is not run.', '',
      '| sit | combination | target | status of each break-even | six: median / P90 / never | nine: median / P90 / never | fund failure (diagnostic) | political failure (diagnostic) | bloc at year 30, six / nine (net pounds a household, six) |', '|---|---|---:|---|---|---|---:|---:|---|']
for k, rs in grp.items():
    if k[1] != 'combo':
        continue
    c, d = rs[0]['cell'], S[k]
    st = '; '.join(f"{lv}: {c['status'][lv]}{' (at maximum)' if c['at_max'][lv] else ''}" for lv in c['pair'])
    L.append(f"| {k[0]} | {k[2]} | {be.LABEL[c['target']]} | {st} | {d['six_med']} / {d['six_p90']} / {pct(d['six_never'])} | {d['nine_med']} / {d['nine_p90']} / {pct(d['nine_never'])} | {pct(d['fund'])} | {pct(d['pol'])} | {pct(d['bloc6'])} / {pct(d['bloc9'])} ({d['net6']:,.0f}) |")
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon."
L.insert(1, '')
L.insert(2, NO_AXES)
open(f'{OUT}/tables.md', 'w').write('\n'.join(L) + '\n')
keys = ['six_med', 'six_p90', 'six_never', 'nine_med', 'nine_p90', 'nine_never', 'six_cal_med', 'pol', 'fund', 'bloc6', 'bloc9', 'net6', 'net9']
with open(f'{OUT}/cells.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['sit', 'lever', 'size', 'paths'] + keys)
    for k, d in S.items():
        w.writerow([k[0], k[1], k[2], d['paths']] + [round(d[x], 4) if isinstance(d[x], float) else d[x] for x in keys])
with open(f'{OUT}/breakeven.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['sit', 'lever', 'target', 'basis', 'status', 'size', 'bracket_lo', 'bracket_hi'])
    for (sit, lv), d in BE.items():
        for nm, bb in d.items():
            for basis, b in bb.items():
                w.writerow([sit, lv, nm, basis, b['status'], '' if b['size'] is None else round(b['size'], 4), *(b['bracket'] or ('', ''))])
print('\n'.join(L))
