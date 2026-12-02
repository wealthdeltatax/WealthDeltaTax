# Provisional results dashboard (228c)

`index.html` is one self-contained page (HTML, CSS, JS, inline SVG; no network, no library). `python -I results/dashboard/build.py FOLDER [--commit C]` writes its data between the `DATA` markers; same input gives the same bytes. Built here from `results/screening/`: 896 points (448 per arm), commit `a9fc1a7`, seed 20261118, 200 paths. Page size 9.5 MB (the thinned series and per-path fill years are most of it).

## Views
Boundary, replacement time, fund health, fill year, effect of a setting, point table. Every view carries "exploratory, 200 paths", arms, schedule, seed, data commit and "per adult, stationary population (227c pending)" in the header. A selected-point panel under every view shows p10, median and p90 for the T and fill measures, per-path percentiles of the other outputs, per-path fill-year dots, and the yearly fans (S, L, M1, refunds unpaid, D against relief, refunds due, paid and unpaid, GDP index, market return); the five full-path points (x5 E0, E1, E3, x1 E0, x10 E0, n3 p0.75 o20) add 25 thin spaghetti paths under the band. Selecting: click a boundary point or a table row. Nothing reruns the model. Light and dark follow the system, with a theme button; arms differ by colour and by line style (solid, dashed), and the bars are hatched.

## Spot-checks against `tables.md` (stage 1, n=3)
| Point | Page | tables.md |
|---|---|---|
| legacy x1 E1 | T six 0.5/0.9/1.0 = 7, 8, 8; never 0, 9, 10.5%; fund fail 2%; political fail 100% | 7 (0%), 8 (9%), 8 (10%); 2.0; 100.0 |
| legacy x5 E0 | 15, 23, 25; never 0, 8.5, 14%; fund fail 0%; political fail 70% | 15 (0%), 23 (8%), 25 (14%); 0.0; 70.0 |
| household x10 E3 | 7, 9, 10; never 0, 9.5, 15.5%; fund fail 5%; political fail 100% | 7 (0%), 9 (10%), 10 (16%); 5.0; 100.0 |

The page values are the json values; the table rounds to whole percents.

## Decisions and limits
- Page id is arm, stage plus family, and key, because a key repeats between stage 1 and a stage 2 family.
- Political success has no p10 to p90 band: the data holds only the share over the 200 paths. The view says so.
- Total tax over GDP is a labelled placeholder: it needs the pack baseline plus M1 and the builder does not read the pack baseline.
- Series are thinned to years 2, 4, ..., 100 and to 3 significant digits; GDP index and market return are kept once per arm (same on every point).
- Effect of a setting: the brief expects n and p to move nothing. The data does not say that for every outcome: at x=5, E0, household fund failure falls from 1% to 0.5% at n=5 (political success, T and fill year do not move). p and o are read from the printed numbers on the view, not asserted here. The view prints the largest change per outcome instead of asserting no effect.
- Stage 1 only (a copy with the two json files, no npz) builds and opens with no console error; views without series show "not saved for this point".
- Nothing timed, so no ledger entry.
