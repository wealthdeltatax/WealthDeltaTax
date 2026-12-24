"""427c S3 item 5: the run 10 plan sized. Counts the grid of 415c's design (the author's text, my counting: each line says how) in cell-seeds (one seed, 1,000 paths, 300 years), prices it with the measured cost of a cell by kind (cost.json from cost.py,
the lien on), and sets it against four parts of 350 minutes on 4-core runners. The counts are assumptions for the guru to change: every row is `cells x seeds x paths / 1000`. Usage: python -I results/427c-pre-run-10/plan.py cost.json > plan.md"""
import sys, json

C = json.load(open(sys.argv[1]))
J = [j for j in C['jobs'] if j['lien'] and not j['err']]


def med(kind, key):
    v = sorted(j[key] for j in J if j['kind'].startswith(kind))
    return v[len(v) // 2], v[-1]


# kind priced by: the nearest measured kind (council lag 1 prices the gated, ring-fenced and corporate arms too: a gate or a floor adds a step to the year loop, not a new loop; 431c's own run is the check)
PACES = 10                                                                    # 5, 10, 20, 30, 40, 50, 70, 100, 125, 150: "to 100, with a few cells beyond (to about 150)"
ROWS = [  # (arm, cells, seeds, paths a cell-seed, priced as, how counted)
    ('grid cases: 2 situations x 10 paces x 4 levies, run 9 style (10,000 paths, 1 seed)', 2 * PACES * 4, 1, 10_000, 'point, unreactive', 'run 9: 56 cases at 11.7 weight'),
    ('unreactive pair on the pace axis (N1)', 2 * PACES, 3, 1000, 'point, unreactive', 'one a cell of the council arm below'),
    ('proactive council, lag 1, on the pace axis (N1): the reference arm', 2 * PACES, 3, 1000, 'council lag 1', ''),
    ('growth by return grid, the viable boundary (415c, 2026-12-17): wealth growth 0.5 to 6% in 12 steps x fund return 2.5 to 5.5% in 7, one pace (x 34)', 2 * 12 * 7, 3, 1000, 'council lag 1', 'a 2-D grid at one pace; the 6% end is the reverse hypothesis'),
    ('fund-free cells: r - g = 0 at each of the 12 growth values, one pace (a counterfactual)', 2 * 12, 3, 1000, 'council lag 1', ''),
    ('lien netting gross (433c), pace axis', 2 * PACES, 3, 1000, 'council lag 1', 'a labelled arm'),
    ('threshold index asset (424c), 5 paces', 2 * 5, 3, 1000, 'council lag 1', 'gdp_pc is the reference arm'),
    ('required-tax cut R 0, 5, 10, 25, 50, 75% (410c, 415c 2026-12-17), 5 paces', 2 * 5 * 6, 3, 1000, 'council lag 1', 'R 0 is the reference arm, counted again so the arm stands alone'),
    ('fund cap 3, 5, 10 x GDP, release replace (391c, 415c 2026-12-17), every pace of the grid', 2 * PACES * 3, 3, 1000, 'fund cap 2 x GDP (391c)', 'a labelled arm on every pace'),
    ('corporate burden coupling (411c), 5 paces, 2 settings', 2 * 5 * 2, 3, 1000, 'council lag 1', ''),
    ('size-dependent return z 0.2, 1, 5 (413c), 5 paces', 2 * 5 * 3, 3, 1000, 'council lag 1', ''),
    ('two-phase council sweep, coarse: p2_f 4 x switch year 5 x fast pace 4 = 80, 2 seeds, 500 paths', 2 * 80, 2, 500, 'council lag 1, two', 'then refined: +25%'),
    ('two-phase council, refine (+25% of the coarse cells at 3 seeds, 1,000 paths)', 2 * 20, 3, 1000, 'council lag 1, two', ''),
    ('the 431c gate: tolerance 3 x retention 3 x commitment 2 = 18 settings, 3 paces, one gated arm', 2 * 18 * 3, 3, 1000, 'council lag 1', 'A, B and C as one arm (431c found them nearly equal)'),
    ('426c rule as a reference cell, 5 paces', 2 * 5, 3, 1000, 'council lag 1', 'a reference, not an arm'),
]
RUN = 4 * 350 * 60                                                                # seconds of one runner in four parts, each at its limit
print('# Run 10: the plan sized (427c S3, item 5)\n')
print(f"Measured: one seed, {C['paths']} paths, 300 years, the lien on, {C['workers']} cells at a time on a {C['cpu_count']}-core runner (cost.json; the wall of a cell includes the sharing of the cores).\n")
print('| kind | wall of a cell-seed, median (max) s | peak memory of a worker, median (max) MB |\n|---|---|---|')
for k in sorted({j['kind'] for j in J}):
    w, wm = med(k, 'wall_s'); m, mm = med(k, 'peak_mb')
    print(f'| {k} | {w:.0f} ({wm:.0f}) | {m} ({mm}) |')
ref = med('council lag 1', 'wall_s')
base = med('point, unreactive', 'wall_s')
two = med('council lag 1, two', 'wall_s')
cost = {'council lag 1': ref[0], 'point, unreactive': base[0], 'council lag 1, two': two[0], 'fund cap 2 x GDP (391c)': med('fund cap', 'wall_s')[0]}
on = [j['wall_s'] for j in C['jobs'] if j['kind'] == 'council lag 1' and j['sit'] == 'a' and j['x'] == 10.0 and j['lien']]
off = [j['wall_s'] for j in C['jobs'] if j['kind'] == 'council lag 1' and j['sit'] == 'a' and j['x'] == 10.0 and not j['lien']]
print(f"\nThe lien overhead, the same cell (council lag 1, a, x 10), lien on {on} s, off {off} s.\n")
print('## The grid\n\n| arm | cells | seeds | paths | cell-seeds (1,000 paths) | priced as | s each | hours |\n|---|---|---|---|---|---|---|---|')
tot = hrs = 0
for arm, cells, seeds, paths, kind, how in ROWS:
    u = cells * seeds * paths / 1000
    s = cost[kind]
    h = u * s / 3600
    tot += u; hrs += h
    print(f'| {arm} | {cells} | {seeds} | {paths} | {u:.0f} | {kind} | {s:.0f} | {h:.1f} |')
print(f'| **total** | | | | **{tot:.0f}** | | | **{hrs:.1f}** |')
cap = 4 * 350 / 60
print(f'\nFour parts at the 350-minute limit hold {cap:.1f} runner-hours of wall; the cell walls above already share a 4-core runner {C["workers"]} at a time, so the load is {hrs:.1f} runner-hours of cell wall divided by {C["workers"]} concurrent cells = **{hrs / C["workers"]:.1f} hours of wall**, {hrs / C["workers"] / cap:.2f} of the four parts.')
thr = med('threshold as second', 'wall_s'); thm = med('threshold as second', 'peak_mb')
print(f"\n**Not in the count: a controlled threshold** (386c's second control) is 15 to 22 times slower and 2.4 times the memory: {thr[0]:.0f} s median ({thr[1]:.0f} s max) and {thm[0]} MB ({thm[1]} MB max) a cell-seed, so four at a time can exceed a 16 GB runner. 415c names the threshold indexation switch (424c), not the controlled threshold; if the guru adds controlled-threshold cells, run them in their own part, two at a time (about {thr[0] / 60:.0f} minutes a cell-seed).")
