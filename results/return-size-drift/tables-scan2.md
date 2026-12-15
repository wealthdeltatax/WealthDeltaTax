<!-- 423c scan 2, run 49631470742, commit d7de625, from the job log (tables.md of the artifact). summary-scan2.json is the printed summary.json. Read by code, 2026-12-15. -->
# 423c: the fixed-return cell by commit

Unreactive council, x 10, levy N1, 300 years, seed 20261118. Breach is the share of paths in breach (382c rule). Variant 401 is 401c's `off` cell, 413 is 413c's. `flips` are the paths that entered / left the breach set against the previous row (401, situation a). Oldest first.

| commit | date | subject | a breach % (401) | b breach % (401) | a breach % (413) | a fund P50 yr 100 (% GDP) | flips a |
|---|---|---|---|---|---|---|---|
| 180d1f0b | 2026-12-13 | code(401c): start the S2 study, four jobs [run] | 15.8 | 0.6 | 15.8 | 1,810 | - |
| e2b23746 | 2026-12-13 | code(388c): the printers and the dashboard on the three fail | 15.8 | 0.6 | 15.8 | 1,810 | +0 / -0 |
| c6087791 | 2026-12-13 | code(386c): the threshold as a second control for the proact | 15.8 | 0.6 | 15.8 | 1,810 | +0 / -0 |
| f4e920d3 | 2026-12-13 | code(397c): S1 knot curve form, schedule driver, grid for ap | 15.8 | 0.6 | 15.8 | 1,810 | +0 / -0 |
| 5100f443 | 2026-12-13 | code(389c): S1 rebase the pack to the real income-tax series | 15.1 | 0.5 | 15.1 | 1,820 | +0 / -7 |
| 404f99fa | 2026-12-13 | 391c: a fund-size cap as a council rule (the GDP form, the c | 15.1 | 0.5 | 15.1 | 1,820 | +0 / -0 |
| 8a6abaab | 2026-12-13 | code(401c): the return_size_effect lever and its study (reba | 15.1 | 0.5 | 15.1 | 1,820 | +0 / -0 |

**Cells that failed:** none

**Patches skipped (target absent in that tree):** none

## First commit where the breach set moves from the base row

First row whose breach set differs from 180d1f0b: **5100f443** (parent in the list: f4e920d3).

Situation a (401), the three failure axes, shares of all paths (severity and persistence among breaching paths):

| axis | bucket | 180d1f0b | f4e920d3 | 5100f443 |
|---|---|---|---|---|
| breach | paths with breach | 15.8 | 15.8 | 15.1 |
| severity | under 5 | 0.0 | 0.0 | 0.1 |
| severity | 5 to 10 | 2.1 | 2.1 | 2.1 |
| severity | 10 to 20 | 7.0 | 7.0 | 6.6 |
| severity | 20 or more | 6.7 | 6.7 | 6.3 |
| persistence | 1 to 9 | 0.2 | 0.2 | 0.2 |
| persistence | 10 to 49 | 1.3 | 1.3 | 1.4 |
| persistence | 50 to 99 | 5.3 | 5.3 | 5.4 |
| persistence | 100 or more | 9.0 | 9.0 | 8.1 |
| runway | 30 or more | 82.1 | 82.1 | 82.9 |
| runway | 20 to 30 | 1.5 | 1.5 | 1.4 |
| runway | 10 to 20 | 0.6 | 0.6 | 0.5 |
| runway | 5 to 10 | 0.0 | 0.0 | 0.1 |
| runway | under 5 | 15.8 | 15.8 | 15.1 |
