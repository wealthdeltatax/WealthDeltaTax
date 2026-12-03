# 251: The two headline cases (50% and 85% of the yield reinvested), run directly at 1,000 paths

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-03
- **Depends on:** 247c (retired; the reinvest driver), 239c (the 1,000-path boundary method), 241c
- **Read:** `results/reinvest/` (run.py, report.md, summary.csv, boundary.csv); `results/boundary/` (239c: boundary.py, tables.md); `research/notes/OA-20261203-01` on the `inbox/openai` branch (`project/inbox/from-openai/OA-20261203-01-two-reinvestment-headlines-and-proactive-council.md`); `research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md`

## Goal
The author's two headline economic cases are 50% and 85% of the yield reinvested, standing for about 1.1% and 2.1% a year of wealth growth over GDP (the OBR forward case and the OBR 1980 to 2020 history). 247c measured s of 0, 10, ..., 100 at 200 paths and one seed; the 50% case is a measured point, the 85% case is only interpolated (boundary about 5.3, success at x 5% about 77%). Run both directly, properly, so the two cases can be quoted.

## Design
Reuse the 247c override and the 239c method (1,000 paths, three seeds: the 217c seed 20261118 and two others, to separate seed noise from path noise). Household arm, `median_mid`, the 217c schedule, n 3, p 0.75, o 20 bp, E0. s of 50 and 85 (and 0 as the reference). x at 1, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 7, 8, 10, enough to bracket the 75% line for both cases with an interval. Report for each case: realised growth of payer wealth over GDP (median and mean over paths) against the 1.06 and 2.12 targets; the boundary x with a 95% interval and years to replace a tax at the boundary (100 / x); political success and fund failure with intervals at every x; P14a to P14d; L over GDP and L over L* by decade (p10, median, p90, share at zero); first-fill year; M1a, D and net M1 by decade; the rate trace. Compare with the 247c 200-path numbers (and the interpolation for 85%) and say if 200 paths misled. Say what the realised growth at s of 50 and 85 is if it misses 1.1 and 2.1 by more than 0.1 and give the s that hits each target at 1,000 paths.
Produce one two-row table (50% and 85%) with the quotable numbers, ready for the register and the dashboard.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-rule.yml` (and `council-rule-read.yml` to print the artifact in a log), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green. Nothing under `model/` changes.

## Touches
`results/headline-cases/` (driver, workflow if needed under `.github/workflows/`, report, csv). Nothing under `model/`.

## Acceptance criteria
- Both cases run directly at 1,000 paths and three seeds; boundary with interval for each.
- Realised growth against 1.1 and 2.1 stated; the s that hits each, if different.
- The two-row quotable table; 200-path against 1,000-path comparison.
- s of 0 equals the 239c 1,000-path series (count of differences, expected 0).

## Out of scope
Council rules (253c); the 237c gap (252c); double counting (254c); changing the register default.

## Report back
Change report as in `AGENTS.md`.
