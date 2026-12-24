"""415c: the refinement cells of the two-phase sweep (P2), by the rule fixed in design.md before any run: from the coarse sweep P1 (rows.csv of the parts), rank every P1 cell by two distances to the single-phase council (arm C) at the same situation and fast pace, on the same two seeds: |breach share difference| and |six median difference|; the rank sum picks the 40 cells with the largest, ties by the cell's order in the sweep. A cell is not chosen for being attractive.
Run:  python -I results/415c-run10/select_p2.py DIR [DIR ...]     (each folder has rows.csv; writes results/415c-run10/p2_cells.json and prints the table)"""
import csv, json, sys
from pathlib import Path
rows = [r for d in sys.argv[1:] for r in csv.DictReader(open(Path(d) / 'rows.csv'))]
SEEDS = {'20261118', '20261125'}
mean = lambda v: sum(v) / len(v)
single = {}
for r in rows:
    if r['arm'] == 'C' and r['seed'] in SEEDS:
        single.setdefault((r['sit'], float(r['x'])), []).append(r)
cells = {}
for r in rows:
    if r['arm'] == 'P1':
        cells.setdefault((r['sit'], float(r['x']), float(r['p2_f']), int(float(r['p2_year']))), []).append(r)
order = sorted(cells)
dist = {}
for k, rs in cells.items():
    s = single[(k[0], k[1])]
    dist[k] = (abs(mean([float(r['fail_pct']) for r in rs]) - mean([float(r['fail_pct']) for r in s])), abs(mean([float(r['six_p50']) for r in rs]) - mean([float(r['six_p50']) for r in s])))
rank = lambda i: {k: n for n, k in enumerate(sorted(order, key=lambda k: (-dist[k][i], order.index(k))))}
r0, r1 = rank(0), rank(1)
pick = sorted(order, key=lambda k: (r0[k] + r1[k], order.index(k)))[:40]
json.dump([dict(sit=k[0], x=k[1], p2_f=k[2], p2_year=k[3]) for k in sorted(pick, key=order.index)], open('results/415c-run10/p2_cells.json', 'w'), indent=1)
print('| sit | x | p2_f | year | d breach (pp) | d six median (y) | rank sum | chosen |\n|---|---|---|---|---|---|---|---|')
for k in order:
    print(f'| {k[0]} | {k[1]:g} | {k[2]:g} | {k[3]} | {dist[k][0]:.2f} | {dist[k][1]:.1f} | {r0[k] + r1[k]} | {"yes" if k in pick else ""} |')
