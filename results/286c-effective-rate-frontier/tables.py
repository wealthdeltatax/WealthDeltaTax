"""286c tables: reads checks.json, calib.json, cells.jsonl and grid.json of run.py from OUT; writes OUT/tables.md, OUT/cells.csv, OUT/curve.csv, OUT/boundaries.csv and OUT/stage2_cells.json.
Run: python -I results/286c-effective-rate-frontier/tables.py OUT
Success = no political failure over the horizon; the 75% line. Intervals: Wilson 95%. Stage 1 is 200 paths of one seed: the boundaries are provisional and stage 2 (1,000 paths by three seeds) settles them.
The boundary x is the first x of the grid at which success falls under the line, interpolated linearly between grid points (as 268c); 'above grid' where every x passes, 'below grid' where the smallest fails.
The curve (brief step 3): per (situation, ratio, levy, phase-two pace, rate) the cell with the fastest median nine-completion among the cells with success >= 75%; 'none' where no cell passes, with the best success.
The reading line (step 4): the lowest rate at which a cell has success >= 75% and 75% of all paths complete the nine within Y years (a path that never completes counts as slower than Y), for Y 50, 75, 100."""
import sys, os, json
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
LINE, Z = 0.75, 1.959963984540054
SITS = {'a': '1.1% growth, net financial and pension', 'b': '2.1% growth, all four classes'}
YEARS = (50, 75, 100)
rd = lambda f: json.load(open(f'{OUT}/{f}')) if os.path.exists(f'{OUT}/{f}') else {}
CHK, CAL, GRD = rd('checks.json'), rd('calib.json'), rd('grid.json')
CELLS = [json.loads(l) for l in open(f'{OUT}/cells.jsonl')] if os.path.exists(f'{OUT}/cells.jsonl') else []
OK = [c for c in CELLS if not c.get('error')]
ERR = [c for c in CELLS if c.get('error')]


def wilson(p, n):
    d = 1 + Z * Z / n
    c, h = (p + Z * Z / (2 * n)) / d, Z * np.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return c - h, c + h


def f(v, d=2):
    return '' if v is None or (isinstance(v, float) and not np.isfinite(v)) else f'{v:.{d}f}'


def crossing(xs, ss):
    """The x at which success first falls under the line (linear between grid points); None if the smallest x fails, inf if none fails."""
    if ss[0] < LINE:
        return None
    for i in range(1, len(xs)):
        if ss[i] < LINE:
            return xs[i - 1] + (ss[i - 1] - LINE) / (ss[i - 1] - ss[i]) * (xs[i] - xs[i - 1])
    return float('inf')


def key(c):
    return (c['sit'], c['ratio'], c['levy'], c['p2'], c['target_M2'])


groups = {}
for c in OK:
    groups.setdefault(key(c), []).append(c)
for k in groups:
    groups[k].sort(key=lambda c: c['x'])

L = ['# 286c tables (stage 1: 200 paths, one seed; provisional)', '']
L += [f"Run record: commit {GRD.get('commit', '?')}, seed {GRD.get('seed', '?')}, paths {GRD.get('paths', '?')}, {len(CELLS)} cells ({len(ERR)} with an error), wall {GRD.get('wall_s', '?')} s. Brief 286c; the run id is in the job summary.", '']

L += ['## 1. The neutral check and the credited-levy check', '']
if CHK:
    L += ['| check | x | stored (268c / 284c) | this run | passed |', '|---|---:|---|---|---|']
    for s in ('a', 'b'):
        c = CHK.get(f'neutral_{s}')
        if c:
            L.append(f"| neutral, situation {s}: political failure; fund failure | {c['x']} | {c['stored_political_failure']}; {c['stored_fund_failure']} | {f(c['political_failure'], 4)}; {f(c['fund_failure'], 4)} | {c['ok']} |")
    c = CHK.get('credited_a')
    if c:
        L.append(f"| credited levy, situation a: net mean, % of GDP | {c['x']} | {c['stored_284c']} | {f(c['levy_net_mean_pct_gdp'], 4)} | {c['ok']} |")
    L += ['', f"Paths {CHK.get('paths')}, commit {CHK.get('commit')}; checks that missed: {CHK.get('stop') or 'none'}.", '']

L += ['## 2. The rate: the multiplier lam of the schedule that gives each mean M2 (short window), per situation and ratio', '', '| situation | ratio | target M2 | lam | achieved M2 | iterations | status |', '|---|---:|---:|---:|---:|---:|---|']
for k in sorted(CAL, key=lambda k: (k.split('|')[0], float(k.split('|')[1]), float(k.split('|')[2]))):
    c = CAL[k]
    L.append(f"| {c['sit']} | {c['ratio']} | {c['target']} | {f(c['lam'], 4)} | {f(c['M2'], 3)} | {c['iterations']} | {c['status']}{' (' + c['error'][:60] + ')' if c.get('error') else ''} |")
L.append('')

# ---- success by x and the boundaries ------------------------------------------------------------------------------------------------------------------------------------------------------------
XS = sorted({c['x'] for c in OK})
BND, ROWS = [], []
L += ['## 3. Success (share of paths with no political failure) by x, and the 75% boundary', '', 'Each row: one situation, ratio, levy, phase-two pace and rate. Columns: x, % of a tax\'s receipts a year.', '']
for sit in SITS:
    for ratio, levy in ((0.5, 'credited'), (0.5, 'constant'), (0.25, 'credited'), (1.0, 'credited')):
        sub = {k: v for k, v in groups.items() if k[0] == sit and k[1] == ratio and k[2] == levy}
        if not sub:
            continue
        L += [f'### Situation {sit} ({SITS[sit]}), ratio {ratio}, {levy} levy', '', '| phase two | target M2 | ' + ' | '.join(f'{x:g}' for x in XS) + ' | boundary x* |', '|---|---:|' + '---:|' * len(XS) + '---:|']
        for k in sorted(sub, key=lambda k: (k[3], k[4])):
            cs_ = sub[k]
            by = {c['x']: c for c in cs_}
            ss = [by[x]['success'] if x in by else None for x in XS]
            xs_ok = [x for x in XS if x in by]
            cr = crossing(xs_ok, [by[x]['success'] for x in xs_ok]) if xs_ok else None
            lab = 'below grid' if cr is None else ('above grid' if not np.isfinite(cr) else f'{cr:.1f}')
            L.append(f'| {k[3]} | {k[4]} | ' + ' | '.join(f(s, 3) for s in ss) + f' | {lab} |')
            BND.append(dict(sit=sit, ratio=ratio, levy=levy, p2=k[3], target_M2=k[4], boundary=lab, x_star=None if cr is None or not np.isfinite(cr) else cr))
        L.append('')

# ---- the curve ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
CURVE = []
for k, cs_ in groups.items():
    sit, ratio, levy, p2, target = k
    n = cs_[0]['n_paths']
    passing = [c for c in cs_ if c['success'] >= LINE]
    row = dict(sit=sit, ratio=ratio, levy=levy, p2=p2, target_M2=target, lam=cs_[0]['lam'], best_success=max(c['success'] for c in cs_))
    fin = [c for c in passing if c.get('years_nine_median') is not None]
    if fin:
        b = min(fin, key=lambda c: (c['years_nine_median'], c['nine_never']))
        row.update(status='fastest', x=b['x'], success=b['success'], success_lo=wilson(b['success'], n)[0], years_nine_median=b['years_nine_median'], nine_never=b['nine_never'], years_six_median=b['years_six_median'],
                   six_never=b['six_never'], fund_failure=b['fund_failure'], political_failure=b['political_failure'], six_done_nine_never=b['six_done_nine_never'], M2_short=b['M2_short'], M2_D8_9=b['M2_D8_9'],
                   M2_D10=b['M2_D10'], M2b_short=b['M2b_short'], median_payer_p50=b['median_payer_p50'])
    else:
        row.update(status='none' if not passing else 'passes_no_completion')
    CURVE.append(row)
CURVE.sort(key=lambda r: (r['sit'], r['ratio'], r['levy'], r['p2'], r['target_M2']))

L += ['## 4. The curve: the fastest completion of the nine among cells with success at least 75% (provisional)', '',
      'Years are from the first year of phase one. Never-share = share of all paths that never complete the nine in the 100 years. "none": no x of the grid reaches 75% (best success shown).', '']
for sit in SITS:
    for ratio, levy in ((0.5, 'credited'), (0.5, 'constant'), (0.25, 'credited'), (1.0, 'credited')):
        rows = [r for r in CURVE if r['sit'] == sit and r['ratio'] == ratio and r['levy'] == levy]
        if not rows:
            continue
        L += [f'### Situation {sit}, ratio {ratio}, {levy} levy', '', '| phase two | target M2 | lam | x | success (lo) | nine, median years | nine never | six, median years | six never | political | fund | phase two binds | M2 D8-9 | M2 D10 | M2b | median payer |',
              '|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
        for r in rows:
            if r['status'] == 'fastest':
                L.append(f"| {r['p2']} | {r['target_M2']} | {f(r['lam'], 3)} | {r['x']:g} | {f(r['success'], 3)} ({f(r['success_lo'], 3)}) | {f(r['years_nine_median'], 0)} | {f(r['nine_never'], 3)} | {f(r['years_six_median'], 0)} | {f(r['six_never'], 3)} | "
                         f"{f(r['political_failure'], 3)} | {f(r['fund_failure'], 3)} | {f(r['six_done_nine_never'], 3)} | {f(r['M2_D8_9'], 2)} | {f(r['M2_D10'], 2)} | {f(r['M2b_short'], 1)} | {f(r['median_payer_p50'], 2)} |")
            else:
                L.append(f"| {r['p2']} | {r['target_M2']} | {f(r['lam'], 3)} | none | best {f(r['best_success'], 3)} ({r['status']}) |  |  |  |  |  |  |  |  |  |  |  |")
        L.append('')

# ---- the reading line ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------
L += ['## 5. The reading line: the lowest rate at which the nine complete within 50, 75 and 100 years in 75% of paths, with success at least 75% (provisional)', '',
      '| situation | ratio | levy | phase two | ' + ' | '.join(f'within {y}' for y in YEARS) + ' |', '|---|---:|---|---|' + '---|' * len(YEARS)]
READ = []
for sit in SITS:
    for ratio, levy in ((0.5, 'credited'), (0.5, 'constant'), (0.25, 'credited'), (1.0, 'credited')):
        for p2 in ('par', 'm0.5', 'm1.0'):
            cells = {t: [c for c in v if c['success'] >= LINE] for (s, r, lv, pp, t), v in groups.items() if (s, r, lv, pp) == (sit, ratio, levy, p2)}
            if not cells:
                continue
            out = []
            for y in YEARS:
                hit = sorted(t for t, v in cells.items() if any(c.get('years_nine_p75_all') is not None and c['years_nine_p75_all'] <= y for c in v))
                if hit:
                    t = hit[0]
                    b = min((c for c in cells[t] if c.get('years_nine_p75_all') is not None and c['years_nine_p75_all'] <= y), key=lambda c: c['years_nine_p75_all'])
                    out.append(f"M2 {t} (x {b['x']:g}; D8-9 {f(b['M2_D8_9'], 1)}, D10 {f(b['M2_D10'], 1)}, median payer {f(b['median_payer_p50'], 2)})")
                    READ.append(dict(sit=sit, ratio=ratio, levy=levy, p2=p2, within=y, target_M2=t, x=b['x']))
                else:
                    out.append('none on the grid')
            L.append(f'| {sit} | {ratio} | {levy} | {p2} | ' + ' | '.join(out) + ' |')
L.append('')

if ERR:
    L += ['## 6. Cells that raised an error', '', '| situation | ratio | levy | target M2 | phase two | x | error |', '|---|---:|---|---:|---|---:|---|']
    for c in ERR[:60]:
        L.append(f"| {c['sit']} | {c['ratio']} | {c['levy']} | {c['target_M2']} | {c['p2']} | {c['x']:g} | {c['error'][:90]} |")
    L += ['', f'{len(ERR)} cells in all.' if len(ERR) > 60 else '', '']
if GRD.get('skipped_unbuildable'):
    L += [f"Rate points with no buildable schedule (not run): {', '.join(GRD['skipped_unbuildable'])}.", '']

# ---- stage 2: the three x nearest each boundary -----------------------------------------------------------------------------------------------------------------------------------------------
S2 = []
for k, cs_ in sorted(groups.items()):
    xs_ok = [c['x'] for c in cs_]
    ss = [c['success'] for c in cs_]
    cr = crossing(xs_ok, ss)
    if cr is None:
        near = xs_ok[:3]
    elif not np.isfinite(cr):
        near = xs_ok[-3:]
    else:
        near = sorted(sorted(xs_ok, key=lambda x: (abs(x - cr), x))[:3])
    S2.append(dict(sit=k[0], ratio=k[1], levy=k[2], p2=k[3], target_M2=k[4], lam=cs_[0]['lam'], x_star=None if cr is None or not np.isfinite(cr) else float(cr), status='below_grid' if cr is None else ('above_grid' if not np.isfinite(cr) else 'crossing'), x=near))
json.dump(S2, open(f'{OUT}/stage2_cells.json', 'w'), indent=1)
open(f'{OUT}/tables.md', 'w').write('\n'.join(L) + '\n')
FIELDS = sorted({k for c in CELLS for k in c})
open(f'{OUT}/cells.csv', 'w').write(','.join(FIELDS) + '\n' + '\n'.join(','.join('' if c.get(k) is None else str(c.get(k)) for k in FIELDS) for c in sorted(CELLS, key=lambda c: (c['sit'], c['ratio'], c['levy'], c['p2'], c['target_M2'], c['x']))) + '\n')
CF = sorted({k for r in CURVE for k in r})
open(f'{OUT}/curve.csv', 'w').write(','.join(CF) + '\n' + '\n'.join(','.join('' if r.get(k) is None else str(r.get(k)) for k in CF) for r in CURVE) + '\n')
BF = ('sit', 'ratio', 'levy', 'p2', 'target_M2', 'boundary', 'x_star')
open(f'{OUT}/boundaries.csv', 'w').write(','.join(BF) + '\n' + '\n'.join(','.join('' if b.get(k) is None else str(b.get(k)) for k in BF) for b in BND) + '\n')
print(f'tables: {len(CELLS)} cells, {len(CURVE)} curve rows, {len(S2)} stage-2 cell sets, {len(ERR)} errors')
