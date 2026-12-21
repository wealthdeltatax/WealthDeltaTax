# 464c S1: the 3D explorer, a design note

Nothing is chosen for the author. This note says what the data can carry, what three candidate axis sets show on real run 11 cells (`mock.html`, built by `mock.py`), what the check of the scenario job found, and what is left to rule. S1 stops here.

Data: `results/442c-run11/export/` (provisional, run 11; 2,884 cell-seeds, 460 cells with seeds pooled). Situations a and b are never pooled. The mock draws arm C only (reference context: proactive council lag 1, tranche levy N1, lien default), because it is the one arm whose lever columns are all in the cell table (finding 1).

## Before the build: the scenario job against the export (guru, 2026-12-21)

The check is `results/464c-3d-explorer/check_x30.py`, run by `.github/workflows/464c-scenario-check.yml`: it runs the 463c scenario job for the x 30 reference cell (arm C, R 4.74, N1, ten death phases, situations a and b, the export's three seeds) and compares every series row (p10, p50, p90, n_paths, every quantity and year) with the export's `nph=0|stage=base` cell. The job names its cell `nph=10|stage=scenario` and the export's base cell leaves the fund return out (4.74 is the default) and carries `nph=0`; the check maps one onto the other by arm, situation, pace, levy and the fixed flags. Both pool seeds by the same `measures.pool_sketches`, so with the same paths the numbers should be equal.

**Result: started, not read.** Run 50795406221 (workflow "464c scenario check") was still running when this note was written. Manual mode: nobody waits for it. If it shows any difference in a series quantity, the brief says stop and report before S2; the explorer reads both.

## Findings from the export

1. **The cell table does not carry every lever.** Rule 4 of the brief (and R2 of 442c: "every axis as a typed column") assumes the export's columns are the axes. `manifest.json` lists nine (`stage`, `arm`, `sit`, `pace_x`, `fund_return`, `levy`, `death_phases`, `seed`, `window_arm`). Arms G, W, R, K, Z, P1 and P2 vary levers that are only in the series `cell_id` (`W`, `z`, `req`, `coupled`, `rows`, `p2_f`, `p2_year`, and for G a lever that is not named in the table): their cell-seeds repeat under one key, 2 to 20 rows each (930 keys are unique, 154 repeat). A point must equal one table row (the brief's test), so for those arms a point cannot be told from its neighbours. Arm C (120 cells) has no repeats. Run 12's export adds `R` and `nph` to the cell ids (461c); the brief says the axis list stays data-driven. S2 therefore starts by asking the export to carry every lever of the cell id as a typed column (or the explorer reads the series `cell_id` for the keys). Which of the two is the author's or the guru's call: it changes `export.py`, not the explorer.
2. **The council lag is not a lever of run 11.** `ctl_lag` is 1.0 in every cell. The brief lists "council lag" as a candidate axis; it is not available until a run varies it.
3. **The 442c report does not name a primary band.** Rule 2 says the page opens with the band the report calls its primary and says so; the report states headlines (breach any year and by year 100, the never-six and never-nine shares, the fund size) with none named as primary (searched for "primary"). The mock opens on none and the panel title names the outcome.
4. **The outcomes live on very different scales.** In arm C, breach any year is 0 to 8.1% of paths and breach by year 100 is 0 to 0.7%; the never-nine share is 0 to 100% (100% at x 5); the unpaid-refund share is 0 in every cell; the fund (p50, % of GDP) spans orders of magnitude (the 442c report: 63% to 4,898% at year 100, a 5th to 95th range at one cell). A linear z axis hides the small breach shares and a linear fund axis hides everything below the top. The 463c grammar has the answer (`y.mode`: `symlog` default, marked in the label, or `clip`), which the explorer reuses for any axis.
5. **Not every lever combination is a grid.** Fund return (3.5, 4.74, 5.5) and the 10 or 15 phase calendar are crossed with all 10 paces and both situations in arm C only (120 cells). The levy (N1, N2, N3, constant) is crossed with pace in arm G (the unreactive household arm) only; the windows arm has 3 paces (10, 34, 70) and 3 fund returns at 15 phases. A 3D chart cannot mix arms: the arm is a selector, and the axes offered are the levers that arm varies (the explorer's own rule from 374c: a selector offers only values some remaining cell carries).
6. **The pair rule has no axis in the cell table.** The burden by wealth line (R1, `r1.csv.gz`: net wealth, net income and the gross, life and refund wealth statistics by line, stage and seed) is per line, not per cell. A per-wealth or per-income switch on a burden axis needs R1 as a second source whose points are lines, not cells. See question 6.

## What the mock shows (`mock.html`)

`python3 -I results/464c-3d-explorer/mock.py` writes it (stdlib only; the same input gives the same bytes). It is one page, light and dark, readable at 390 px (checked in headless Chromium, no console errors). Each panel is a fixed-angle 3D projection of the cells, a flat 2D slice of the same cells (one line per value of the third axis) and the table of every cell drawn with each seed's number and the mean. Circle is situation a, square is situation b, so the colour is free. Hover gives the cell.

| set | x | y | z | colour | cells | what it shows | what it hides |
|---|---|---|---|---|---|---|---|
| A | pace x (log) | fund return R | breach, any year (% of paths) | situation | 60 (arm C, 10 phases) | the breach peaks at x 15 to 20 in both situations and falls to near 0 above x 50; it is highest at R 3.5 and about 0 to 1% at 4.74 and 5.5 | the nine and the fund size; the breach by year 100 (0 to 0.7%) is only in the table |
| B | pace x (log) | fund return R | never nine (% of paths) | breach any year, five stated bins | 60 | one cell's two outcomes together: at x 5 the nine never finish (100%) and the never-nine share falls to 4 to 60% from x 10 | the bins are a display choice; no tier is privileged, the bin edges are in the legend and the table has the numbers |
| C | pace x (log) | death phases (10, 15) | breach, any year | situation | 40 (arm C, R 3.5) | what the 15-phase calendar does to the breach at the low return (it lowers it at x 15 to 30; 442c report) | a two-valued axis is a poor 3D axis; the flat slice reads it better, which is the point of the swap test |

Reading the mock: A is the plain "where does it fail" map; B shows the design's reach (the nine) with the failure in the colour; C is a sensitivity as an axis. The 3D view is hard to read exactly (points hide each other at x 5 to 20); the slice beside it is where a value is read.

## Candidate axis sets (from the export's columns)

Levers present as typed columns: pace x, fund return, tranche levy, death phases (10, 15), situation, assessment-window arm (`window_arm`; 11 arms at x 10, 34, 70). Not columns (finding 1): W, z, req, coupled, rows, p2 settings. Not varied in run 11: council lag. Outcomes present: `breach_any_year_pct`, `breach_by_year_100_pct`, `never_six_pct`, `never_nine_pct`, `unpaid_refund_paths_pct` (0 everywhere in arm C), `fund_pct_gdp_p50_y100/y300`, the fund as a multiple of F* (`r3_mult_p50_y100`, `r3_gt_1xFstar_pct_y100` and the others), the median six and nine completion times, `L_y100`, the beneficiary block share (the series, one cell at a time, not the cell table), the shortfall (the gap, the series).

| level | candidates |
|---|---|
| x, y, z, colour (levers) | pace x; fund return; levy (arm G only); death phases; situation (shape); window arm; arm itself as a selector |
| z, colour (outcomes) | breach any year; breach by year 100; never six; never nine; fund p50 at year 100 and 300; fund as a multiple of F*; time to six and nine (p50); L at year 100; the block share; the shortfall |
| selectors, never defaults | the breach level (the 0.01% of GDP line is stored; no other is computed), the year (100 or 300 where the table has both), the failure band |

## Rules of the brief, as the mock keeps them

1. Only computed cells are drawn. No surface is drawn. The boundary surface option (between computed neighbours only, "between computed cells", off by default) is not in the mock; where it would go is one question (4).
2. No tier or level is privileged: the mock's colour bins are stated in the legend and the choice of outcome is the panel title; no bin opens selected.
3. Light and dark (both checked), phone width (390 px checked), a table under each panel, a flat 2D slice beside the 3D view. Keyboard controls for rotate and swap are S2.
4. Axes from the manifest: the manifest types the lever columns (`ordered`, `category`, `id`) and names the outcome columns, but not their kind or unit; S2 would read `outcome_columns` and `axes`, and finding 1 says the lever list is incomplete.

## What S2 would build, once the author rules

The page (one file, vanilla JS and SVG, no network, the dashboard's tokens), axis selectors for x, y, z and colour with a swap button; the 2D slice with the third axis as a selector; the cell table; the boundary option if ruled in; tests: every drawn point equals a table row (cell key and values), swapping axes changes only the projection (the same point set and values), the same input gives the same bytes. The axis list is read from the manifest, so run 12's columns appear with no code change.

## Open questions for the author

1. **One point per cell, or one per cell-seed?** The mock draws a cell as the mean of its three seeds' stored shares (exact as a pooled share, since each seed ran the same number of paths; arms P1 and P2 ran 500) and lists each seed in the table. 463c's small multiples draw one dot per cell-seed and average nothing. Per cell-seed shows the seed spread and is 3 times as many points; per cell is cleaner and the spread stays in the readout.
2. **Which axis set opens the page**, or whether the page opens on A, B or none until chosen (the mock offers all three).
3. **Finding 1:** extend the export to carry every lever as a column (a change to `export.py`, owned by 442c's author or run 12), or let the explorer read the series `cell_id`? Until then the page can draw arm C (and the windows arm, whose levers are all columns) and says which arms it cannot draw.
4. **The boundary surface.** Off by default and between computed neighbours only: which outcome and which level cuts it (the breach crossing a stated level), and is the level a selector with no default? On this grid the breach is under 1% for most cells, so a surface at 1 to 8% would cut a thin band at x 10 to 20.
5. **Rule 2's primary band:** the 442c report names none (finding 3). Open on none, or the guru names one.
6. **The pair rule and R1:** add the R1 lines as a second source (points are wealth lines, per wealth or per income switch), or leave the burden to the 2D figures of 463c (`burden-by-line`)?
7. **The assessment windows arm** (x 10, 34, 70 only; 11 labelled arms) and the **phase-two settings** (P1, P2): draw them in the same chart as arms the viewer selects, or keep the chart to the reference context?

## Not done in S1

No page, no boundary surface, no rotation or keyboard control, no tests (S2). The mock is static; its 3D projection is a fixed angle (azimuth -55 degrees, elevation 27 degrees).
