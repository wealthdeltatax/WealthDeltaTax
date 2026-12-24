"""306c tables: from OUT/cells.jsonl (three seeds of 200 paths per cell, pooled) and OUT/neutral.json, meta.json. Writes OUT/tables.md, OUT/cells.csv (one row per cell), OUT/split.csv (cause split per cell).
Run: python -I results/306c-pace-of-replacement/tables.py OUT
Definitions. Years to replace: from the start year (the fill year counts 1) and as a calendar year; never = not complete within the horizon (300 years); P90 over all paths with never = infinity.
Cause of a never-finishing path (exclusive, in this order): (A) the relief never reaches the revenue to replace: the best decade mean of R = M1a + M1b + M1c is under the target (six or nine) as a share of GDP;
(B) the fund is drawn down: not A, and the path has a political failure year or an unpaid refund or cost; (C) the pace rule slows to zero: not A or B, and the cuts are paused or held (256c) in half or more of the years since the start (pause plus hold years, an upper bound);
(D) other: still climbing at the horizon end."""
import sys, os, json, csv, collections
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
M = json.load(open(f'{OUT}/meta.json')) if os.path.exists(f'{OUT}/meta.json') else {}
NEU = json.load(open(f'{OUT}/neutral.json')) if os.path.exists(f'{OUT}/neutral.json') else {}
recs = [json.loads(l) for l in open(f'{OUT}/cells.jsonl')]
bad = [r for r in recs if 'error' in r]
grp = collections.OrderedDict()
for r in recs:
    if 'error' in r:
        continue
    c = r['cell']
    k = (c['sit'], c['lever'], str(c['val']))
    grp.setdefault(k, []).append(r)
A = lambda rs, key: np.array([np.nan if v is None else v for r in rs for v in r[key]], float)
FIN = lambda v: np.isfinite(v)
pct = lambda v: f'{100 * v:.1f}%'


def q(v, p):
    v = np.where(np.isfinite(v), v, np.inf)
    z = np.percentile(v, p, method='higher')
    return 'never' if not np.isfinite(z) else f'{z:.0f}'


def stats(rs):
    y6, y9, c6, c9 = A(rs, 'y6'), A(rs, 'y9'), A(rs, 'c6'), A(rs, 'c9')
    pol, ins = A(rs, 'pol_years') > 0, np.nan_to_num(A(rs, 'insolvent')) > 0
    d = dict(paths=len(y6), six_never=1 - FIN(y6).mean(), nine_never=1 - FIN(y9).mean(), six_med=q(y6, 50), six_p90=q(y6, 90), nine_med=q(y9, 50), nine_p90=q(y9, 90),
             six_cal_med=q(c6, 50), pol=pol.mean(), fund=ins.mean(),
             six25=(FIN(y6) & (np.nan_to_num(y6, nan=1e9) <= 25)).mean(), six25cal=(FIN(c6) & (np.nan_to_num(c6, nan=1e9) <= 25)).mean(),
             nine25=(FIN(y9) & (np.nan_to_num(y9, nan=1e9) <= 25)).mean(), nine25cal=(FIN(c9) & (np.nan_to_num(c9, nan=1e9) <= 25)).mean())
    for Y in (25, 30, 40, 50, 100, 200, 300):
        d[f'six_by{Y}'] = (FIN(c6) & (np.nan_to_num(c6, nan=1e9) <= Y)).mean()
        d[f'nine_by{Y}'] = (FIN(c9) & (np.nan_to_num(c9, nan=1e9) <= Y)).mean()
    return d


def split(rs, which):
    """Cause counts for the never-finishing paths, and the time stats of the finishing ones by history."""
    y = A(rs, 'y6' if which == 6 else 'y9')
    rel = A(rs, f'relief_max{which}')
    pol, ins = A(rs, 'pol_years') > 0, np.nan_to_num(A(rs, 'insolvent')) > 0
    paused, start = np.nan_to_num(A(rs, 'paused')) + np.nan_to_num(A(rs, 'held')), A(rs, 'start')                    # paused (L under p L*) plus held (stall hold) years; a year can be both, so it is an upper bound of the slowed years
    rows = rs[0]['rows']
    never = ~FIN(y)
    a = never & (rel < 1.0)
    b = never & ~a & (pol | ins)
    span = np.where(start > 0, rows - start + 1, np.nan)
    c = never & ~a & ~b & (np.nan_to_num(paused) >= 0.5 * np.nan_to_num(span, nan=1e9))
    d = never & ~a & ~b & ~c
    fin = FIN(y)
    h_clean = fin & ~pol & ~ins & (np.nan_to_num(paused) < 0.1 * np.nan_to_num(span, nan=1e9))
    h_fail = fin & (pol | ins)
    h_pause = fin & ~pol & ~ins & ~h_clean
    out = dict(n=len(y), never=int(never.sum()), A=int(a.sum()), B=int(b.sum()), C=int(c.sum()), D=int(d.sum()))
    for nm, m in (('clean', h_clean), ('failure', h_fail), ('paused', h_pause)):
        out[f'fin_{nm}'] = int(m.sum())
        out[f'fin_{nm}_med'] = float(np.median(y[m])) if m.any() else None
        out[f'fin_{nm}_p90'] = float(np.percentile(y[m], 90, method='higher')) if m.any() else None
    return out


S = {k: stats(v) for k, v in grp.items()}
L = ['# 306c tables', '', f"Commit {M.get('commit', '?')}, seeds {M.get('seeds', '?')}, {M.get('paths', '?')} paths each (pooled: {3 * 200 if M.get('paths') == 200 else '?'} per cell), horizon {M.get('horizon', '?')} years, {len(recs)} runs ({len(bad)} errors). x_used {M.get('x_used', '')}.",
     f"Neutral check (base cell, 100 years, first 1,000 paths against 268c's stored counts): {json.dumps(NEU)}", '',
     'Years are from the start year (the fill year is year 1 of the schedule) unless "calendar". never = not complete within the horizon. P90 includes the never paths.', '']
if bad:
    L += ['## Errors', ''] + [f"- {r['cell']['sit']} {r['cell']['lever']} {r['cell']['val']} seed {r['seed']}: {r['error']}" for r in bad] + ['']
cols = ('six_med', 'six_p90', 'six_never', 'nine_med', 'nine_p90', 'nine_never', 'pol', 'fund')
hdr = '| sit | lever | setting | six: median / P90 / never | nine: median / P90 / never | political failure (diagnostic) | fund failure (diagnostic) | six within 25 y | six by calendar year 25 |'
sep = '|---|---|---|---|---|---:|---:|---:|---:|'


def row(k, d):
    return f"| {k[0]} | {k[1]} | {k[2] if k[2] != 'None' else 'base'} | {d['six_med']} / {d['six_p90']} / {pct(d['six_never'])} | {d['nine_med']} / {d['nine_p90']} / {pct(d['nine_never'])} | {pct(d['pol'])} | {pct(d['fund'])} | {pct(d['six25'])} | {pct(d['six25cal'])} |"


L += ['## 1. The base cell and its finished-by shares (calendar year; six / nine)', '', '| sit | by 25 | by 30 | by 40 | by 50 | by 100 | by 200 | by 300 | never in 300 |', '|---|---|---|---|---|---|---|---|---|']
for k, d in S.items():
    if k[1] == 'base':
        L.append(f"| {k[0]} | " + ' | '.join(f"{pct(d[f'six_by{Y}'])} / {pct(d[f'nine_by{Y}'])}" for Y in (25, 30, 40, 50, 100, 200, 300)) + f" | {pct(d['six_never'])} / {pct(d['nine_never'])} |")
L += ['', '## 2. Cause split of the paths that never finish, and the time of those that do, by history', '',
      'Never-finishing paths by cause: A the relief never reaches the revenue to replace; B the fund is drawn down (political failure or unpaid refund or cost); C the pace rule is paused or the council holds (256c) in half the years or more (pause years plus hold years, so an upper bound); D other (still climbing). Finishing paths: clean (no failure, paused under 10% of the years), failure (a political or fund failure on the path), paused (paused 10% or more).', '',
      '| sit | cell | target | paths | never | A | B | C | D | finish clean: n, median / P90 | finish with failure: n, median / P90 | finish paused: n, median / P90 |', '|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|']
SPL = {}
for k, rs in grp.items():
    for w in (6, 9):
        SPL[k + (w,)] = sp = split(rs, w)
        if k[1] in ('base',) or (k[1] == 'x' and k[2] == '10') or (k[1] == 'levy' and k[2] == '0'):
            f_ = lambda nm: f"{sp[f'fin_{nm}']}, {'' if sp[f'fin_{nm}_med'] is None else f'{sp[f'fin_{nm}_med']:.0f} / {sp[f'fin_{nm}_p90']:.0f}'}"
            L.append(f"| {k[0]} | {k[1]} {k[2] if k[2] != 'None' else ''} | {'six' if w == 6 else 'nine'} | {sp['n']} | {sp['never']} | {sp['A']} | {sp['B']} | {sp['C']} | {sp['D']} | {f_('clean')} | {f_('failure')} | {f_('paused')} |")
L += ['', '## 3. The completion condition against the draws (base cell and every cell, pooled by situation)', '',
      'Condition tested: a target (six or nine) can be replaced only if the relief R = M1a + M1b + M1c, as a decade mean, reaches the revenue to replace (the target taxes as a share of GDP). Paths with the best decade mean under the target that nevertheless finish would break it.', '',
      '| sit | target | paths with best decade R at or over the target | of them finish | paths with it under the target | of them finish | mean payer wealth over GDP growth, % a year: finish / never | GDP growth, % a year |', '|---|---|---:|---:|---:|---:|---|---|']
for sit in ('a', 'b'):
    rs = [r for k, v in grp.items() if k[0] == sit for r in v]
    for w in (6, 9):
        y, rel, g = A(rs, 'y6' if w == 6 else 'y9'), A(rs, f'relief_max{w}'), A(rs, 'wf_growth_pct')
        hi, lo = rel >= 1.0, rel < 1.0
        gf = g[FIN(y) & np.isfinite(g)]
        gn = g[~FIN(y) & np.isfinite(g)]
        L.append(f"| {sit} | {'six' if w == 6 else 'nine'} | {hi.sum()} | {FIN(y)[hi].sum()} | {lo.sum()} | {FIN(y)[lo].sum()} | {np.mean(gf):.2f} / {('' if not len(gn) else f'{np.mean(gn):.2f}')} | {np.mean([r['gdp_growth_pct'] for r in rs]):.2f} |")
FL = ['', '## 3b. The pace floor: six taxes one at a time at x percent of a tax a year need 6 x ceil(100 / x) years from the start (ascending order, no pause, no hold)', '',
      '| sit | cell | x | floor (years) | six finished | share finishing at the floor | median excess over the floor | median excess, clean paths only |', '|---|---|---:|---:|---:|---:|---:|---:|']
import math
for k, rs in grp.items():
    if k[1] in ('base', 'x', 'levy') and (k[1] == 'base' or k[1] == 'x' or k[2] in ('0', '3.0', '3')):
        x = rs[0]['cell']['x']
        fl = 6 * math.ceil(100.0 / x - 1e-9)
        y = A(rs, 'y6')
        pol, ins = A(rs, 'pol_years') > 0, np.nan_to_num(A(rs, 'insolvent')) > 0
        fin = FIN(y)
        clean = fin & ~pol & ~ins & (np.nan_to_num(A(rs, 'paused')) + np.nan_to_num(A(rs, 'held')) == 0)
        FL.append(f"| {k[0]} | {k[1]} {k[2] if k[2] != 'None' else ''} | {x:g} | {fl} | {pct(fin.mean())} | {pct(((y == fl) & fin).sum() / max(1, fin.sum()))} | {np.median(y[fin] - fl):.0f} | {'' if not clean.any() else f'{np.median(y[clean] - fl):.0f}'} |")
L += FL
L += ['', '## 4. The levers, one at a time (six and nine replaced; both situations; 300 years)', '', hdr, sep]
order = ('base', 'x', 'levy', 'ceil', 'thr', 'ret', 'cost')
for sit in ('a', 'b'):
    for lv in order:
        for k, d in S.items():
            if k[0] == sit and k[1] == lv:
                L.append(row(k, d))
L += ['', '## 5. Years saved of the median six against the base, strongest setting of each lever, per unit', '', '| sit | lever | strongest setting | six median | years saved | unit and years saved per unit |', '|---|---|---|---|---:|---|']
UNIT = {'x': ('per +10 points of pace', lambda k, base: (float(k[2]) - float(XU(k[0]))) / 10.0), 'levy': ('per +1% of GDP net levy (base: constant 2.82)', lambda k, base: (float(k[2]) - 2.82)),
        'ret': ('per +1 point of return', lambda k, base: float(k[2])), 'cost': ('per -10 bp of running cost', lambda k, base: -(float(k[2]) - 20.0) / 10.0)}
XU = lambda sit: M.get('x_used', {}).get(sit, 23.7)
for sit in ('a', 'b'):
    base = S.get((sit, 'base', 'None'))
    if not base or not base['six_med'].isdigit():
        continue
    b0 = float(base['six_med'])
    for lv in ('x', 'levy', 'ceil', 'thr', 'ret', 'cost'):
        best = None
        for k, d in S.items():
            if k[0] == sit and k[1] == lv and d['six_med'].isdigit():
                v = float(d['six_med'])
                if best is None or v < best[1]:
                    best = (k, v)
        if best is None:
            continue
        k, v = best
        per = ''
        if lv in UNIT and abs(UNIT[lv][1](k, base)) > 1e-9:
            per = f"{UNIT[lv][0]}: {(b0 - v) / UNIT[lv][1](k, base):.1f}"
        L.append(f"| {sit} | {lv} | {k[2]} | {v:.0f} | {b0 - v:.0f} | {per} |")
L += ['', '## 6. The question: all six replaced in under 25 years in 90% of paths', '',
      'Share of paths that finish the six within 25 years of the start year, and by calendar year 25, in every cell; the nine likewise; cells at 90% or more are marked. The closest cells first.', '',
      '| sit | cell | six within 25 y | six by calendar 25 | nine within 25 y | political failure (diagnostic) | fund failure (diagnostic) | six median / P90 |', '|---|---|---:|---:|---:|---:|---:|---|']
for sit in ('a', 'b'):
    cells_ = sorted(((k, d) for k, d in S.items() if k[0] == sit), key=lambda kd: -kd[1]['six25'])[:12]
    for k, d in cells_:
        L.append(f"| {sit} | {k[1]} {k[2] if k[2] != 'None' else ''} | {pct(d['six25'])}{' **' if d['six25'] >= 0.9 else ''} | {pct(d['six25cal'])}{' **' if d['six25cal'] >= 0.9 else ''} | {pct(d['nine25'])} | {pct(d['pol'])} | {pct(d['fund'])} | {d['six_med']} / {d['six_p90']} |")
L += ['', '## 7. The combination grid (x x schedule x levy)', '', hdr, sep]
for sit in ('a', 'b'):
    for k, d in S.items():
        if k[0] == sit and k[1] == 'combo':
            L.append(row(k, d))
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon."
L.insert(1, '')
L.insert(2, NO_AXES)
open(f'{OUT}/tables.md', 'w').write('\n'.join(L) + '\n')
keys = ['six_med', 'six_p90', 'six_never', 'nine_med', 'nine_p90', 'nine_never', 'pol', 'fund', 'six25', 'six25cal', 'nine25', 'nine25cal'] + [f'six_by{Y}' for Y in (25, 30, 40, 50, 100, 200, 300)] + [f'nine_by{Y}' for Y in (25, 30, 40, 50, 100, 200, 300)]
with open(f'{OUT}/cells.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['sit', 'lever', 'setting', 'paths'] + keys)
    for k, d in S.items():
        w.writerow([k[0], k[1], k[2], d['paths']] + [round(d[x], 4) if isinstance(d[x], float) else d[x] for x in keys])
with open(f'{OUT}/split.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    cols = ['sit', 'lever', 'setting', 'target', 'n', 'never', 'A', 'B', 'C', 'D', 'fin_clean', 'fin_clean_med', 'fin_clean_p90', 'fin_failure', 'fin_failure_med', 'fin_failure_p90', 'fin_paused', 'fin_paused_med', 'fin_paused_p90']
    w.writerow(cols)
    for k, sp in SPL.items():
        w.writerow([k[0], k[1], k[2], 'six' if k[3] == 6 else 'nine'] + [sp.get(c) for c in cols[4:]])
print('\n'.join(L))
