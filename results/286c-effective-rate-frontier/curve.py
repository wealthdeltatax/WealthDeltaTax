"""286c S3: the curve (brief step 3) and the reading line (step 4) from stage 2. Reads DIR/cells2.csv; writes DIR/curve2.csv and DIR/reading.md.
Run: python -I results/286c-effective-rate-frontier/curve.py results/286c-effective-rate-frontier/stage2-run47653560751
Passing = pooled success (three seeds, 1,000 paths each) >= 0.75. Nine-completion speed two ways: the median years among the paths that complete (years_nine_median; read with the never share), and the 75th percentile over ALL paths (years_nine_p75_all: within Y years 75% of all paths finish the nine; blank where it is not finite).
Only the cells nearest each boundary were run in stage 2, so the curve is the best of those cells, not of the whole grid: a faster passing x between grid points is not seen."""
import sys, csv
D = sys.argv[1]
R = [{k: (float(v) if v not in ('', None) and k not in ('sit', 'levy', 'p2', 'success_by_seed') else v) for k, v in r.items()} for r in csv.DictReader(open(f'{D}/cells2.csv'))]
LINE = 0.75
passing = [r for r in R if r['success'] >= LINE]
fl = lambda v: '' if v in ('', None) else f'{v:.3g}'
rows = []
for sit in 'ab':
    for levy in ('credited', 'constant'):
        for m2 in (1.0, 1.5):
            cell = [r for r in R if r['sit'] == sit and r['levy'] == levy and r['target_M2'] == m2]
            if not cell:
                continue
            ok = [r for r in cell if r['success'] >= LINE]
            best_s = max(cell, key=lambda r: r['success'])
            with_med = [r for r in ok if r['years_nine_median'] != '']
            with_p75 = [r for r in ok if r['years_nine_p75_all'] != '']
            bm = min(with_med, key=lambda r: r['years_nine_median']) if with_med else None
            bp = min(with_p75, key=lambda r: r['years_nine_p75_all']) if with_p75 else None
            rows.append(dict(sit=sit, levy=levy, M2=m2, passing_cells=len(ok), cells=len(cell), best_success=best_s['success'],
                             fastest_median_years=bm and bm['years_nine_median'], fm_ratio=bm and bm['ratio'], fm_p2=bm and bm['p2'], fm_x=bm and bm['x'], fm_success=bm and bm['success'], fm_nine_never=bm and bm['nine_never'],
                             p75_years=bp and bp['years_nine_p75_all'], p75_ratio=bp and bp['ratio'], p75_p2=bp and bp['p2'], p75_x=bp and bp['x'], p75_success=bp and bp['success'],
                             payer=(bm or bp or best_s)['median_payer_p50'], D10=(bm or bp or best_s)['M2_D10'], D8_9=(bm or bp or best_s)['M2_D8_9']))
K = list(rows[0])
open(f'{D}/curve2.csv', 'w').write(','.join(K) + '\n' + '\n'.join(','.join('' if r[k] is None else str(r[k]) for k in K) for r in rows) + '\n')
L = ['# 286c curve and reading line (stage 2)', '', 'Best passing cell (success >= 75%, pooled 3 seeds x 1,000 paths) per situation, levy and rate, over ratio, pace and the x run. "none": no run cell passes (best success shown).', '',
     '| sit | levy | M2 | passing / run cells | fastest nine, median of completers (yr) | where (ratio, pace, x) | success | never-share | 75% of all paths within (yr) | where | median payer net % | M2 D8-9 / D10 |', '|---|---|---:|---:|---:|---|---:|---:|---:|---|---:|---|']
for r in rows:
    if r['passing_cells'] == 0:
        L.append(f"| {r['sit']} | {r['levy']} | {r['M2']} | 0 / {r['cells']} | none | best success {r['best_success']:.3f} | | | none | | {fl(r['payer'])} | {fl(r['D8_9'])} / {fl(r['D10'])} |")
        continue
    a = f"{r['fm_ratio']:g}, {r['fm_p2']}, {r['fm_x']:g}" if r['fastest_median_years'] is not None else ''
    b = f"{r['p75_ratio']:g}, {r['p75_p2']}, {r['p75_x']:g}" if r['p75_years'] is not None else ''
    L.append(f"| {r['sit']} | {r['levy']} | {r['M2']} | {r['passing_cells']} / {r['cells']} | {fl(r['fastest_median_years']) or 'none'} | {a} | {fl(r['fm_success'])} | {fl(r['fm_nine_never'])} | {fl(r['p75_years']) or 'none'} | {b} | {fl(r['payer'])} | {fl(r['D8_9'])} / {fl(r['D10'])} |")
L += ['', '## Reading line: the first rate at which 75% of all paths finish the nine within Y years, at success >= 75%', '', '| sit | levy | Y = 50 | Y = 75 | Y = 100 |', '|---|---|---|---|---|']
for sit in 'ab':
    for levy in ('credited', 'constant'):
        out = []
        for Y in (50, 75, 100):
            hit = None
            for m2 in (1.0, 1.5):
                c = [r for r in R if r['sit'] == sit and r['levy'] == levy and r['target_M2'] == m2 and r['success'] >= LINE and r['years_nine_p75_all'] != '' and r['years_nine_p75_all'] <= Y]
                if c:
                    r = min(c, key=lambda r: r['years_nine_p75_all'])
                    hit = f"M2 {m2}: ratio {r['ratio']:g}, {r['p2']}, x {r['x']:g}; p75 {r['years_nine_p75_all']:.0f} yr; payer {r['median_payer_p50']:.2f}%, D10 {r['M2_D10']:.2f}%"
                    break
            out.append(hit or 'none on the run cells (rates above M2 1.5 unbuildable)')
        L.append(f"| {sit} | {levy} | " + ' | '.join(out) + ' |')
open(f'{D}/reading.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
