# The results dashboard (brief 373c)

`index.html` is one static page (about 110 KB) built by `build.py` from committed files: no model, no network, the same input gives the same bytes. It replaces the household-arm screening page (448 points, 26 study tabs, 12 MB) of 228c to 282c; the old reports stay in git history and each study's finding is in `project/decisions.md`.

## Views (a situation toggle on all; N and x selectors; the reference point x 10, N 1 is outlined)

1. **Map**: the political failure flag (a numerical diagnostic at 1e-9, not a verdict; the 359c study has no failure axes) by pace x and net levy N; a cell opens the six and nine completion years, shares not complete by the horizon, the fund failure flag, government draw and peak claim (`pace_map_tranche.csv`, 359c).
2. **Completion**: share of paths with the six and the nine replaced, drawn through the percentiles and the final share of the chosen cell (not the run's own curve); at the reference point the measured shares by calendar year (`sizes.json`, 366c).
3. **Shortfall**: first breach, largest gap, expected shortfall. Needs 288c (`shortfall_fan.csv`).
4. **Fund and borrowing**: the fund-failure flag beside the government draw and peak claim; L as % of GDP at years 25, 100 and the last (log scale) for the fund check cells (`fund_check_tranche.csv`, N 1 and 2). Yearly S and L series need 288c.
5. **Cap and levers**: the `fund_cap` rows of 360c and 361c (`fund_cap_fix.csv`), each use labelled from its own rows ("the political failure flag (a numerical diagnostic) is 100% at every setting tested"; the flag is no longer read as "the cap fails"). Lever ribbons need 288c.
6. **Threshold** (385c): the fixed exemption threshold beside descents of 20 to 200 years, by end threshold, for the chosen x and situation, from `results/385c-threshold-grid/cells.csv` (six measures, then the other net levies); no threshold is chosen.
7. **Failure axes** (388c): the three axes of 382c (severity, persistence, lowest runway from year 50; a breach above 0.01% of GDP; censored at the horizon), each a share of paths in the ruled bands, for the chosen case, read from the `axes` of the headline file (`headline.json`). The committed run 8 was made before the axes (342c), so the view says so for every case and does not fall back to an old flag; run 9 (392c) fills it. The old flags are labelled numerical diagnostics wherever they remain (Map, Fund and borrowing, Cap and levers, the Assumptions differences).
8. **Assumptions**: the 33 ledger rows with their size as the ledger words it, and the measured differences (switched off minus default) of `sizes.json`; no direction beyond a measured difference.

## What it does not show yet (S3, after 288c)
View 3, the exact completion curves at the 32 cases (`completion.csv`), the lever ribbons, the predictions held or failed beside the map, and the 288c numbers in view 6. The per-year S and L series of view 4 also wait for `fan.csv`: no committed file holds them for the tranche cells.

## Checks
`build.py` rebuilds the committed page (the workflow diffs it); `tests/project/tools/test_dashboard_build.py` (rows equal the csv cells, every ledger row present, no old view name, under 1 MB, glossary check); `check_headless.py` (nine views at desktop and phone width, light and dark, both situations: no console error, every term defined, every number equal to its source cell, no sideways scroll). Screenshots are the workflow artifact `dashboard-shots-373c`.
