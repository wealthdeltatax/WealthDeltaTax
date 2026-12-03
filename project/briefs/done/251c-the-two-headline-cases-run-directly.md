# 251: The two headline cases (50% and 85% of the yield reinvested), run directly at 1,000 paths

- **Status:** done; retired 2026-12-03 (headline cases run at 1,000 paths and three seeds on the 247c route: growth 1.1 percent gives boundary 3.28, 2.1 percent gives 5.59; 247c s 50 and 85 stand for about 0.4 to 0.5 and 1.5 to 1.6 percent after 254c; corrected s about 71 and 100 not run, see 255c; merged PR 43)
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

<!-- progress:start -->
- **Done:** driver, tables, workflows; study run 47181318012 (green, 11 min 38 s) **read** (artifact decoded from the read job 47192470109, sha256 of every decoded file checked); `report.md` and the small csv and json committed (the npz stay in the artifact); the two-row table by growth.
- **Run ids:** 47181318012 read (study); 47192470109 read (read job). A duplicate study run 47192470130 started by the rebase push was cancelled. `standard-checks` on the pull request: started, not read (id below).
- **Next:** the restarted agent or the guru merges when `standard-checks` is green on the head commit.
- **Decisions:** (1) targets 1.1% and 2.1%. (2) The run is 247c's route, unchanged; per 254c s is labelled by the growth reached, not as 50% and 85% of the yield. (3) Corrected s (about 71 and 100) is quoted from 254c (200 paths), not run: suggestion added to `project/brief-suggestions.md`. (4) npz not committed.
- **Resume:** `git checkout brief/251-headline-cases`.
- **Not run:** corrected cases at 1,000 paths; no tests locally (Tests rule 2).
- **State:** done, awaiting `standard-checks`
<!-- progress:end -->

```
Change report
- Task: 251c the two headline cases run directly at 1,000 paths and three seeds (study, no model change)
- Files changed: results/headline-cases/ (run.py, tables.py, report.md, tables.md, by_s_x.csv, boundary.csv, growth.csv, series_by_decade.csv, headline_factors.csv, comparison_247c.csv, equality.json, solve.json, quotable.csv); .github/workflows/headline-cases.yml and headline-cases-read.yml; project/brief-suggestions.md (one entry); this brief.
- What is different now: the two cases are quotable with intervals, by growth reached. About 1.1% a year (247c route s 50, growth 1.08%): boundary 3.28 (3.18 to 3.39), 30 years to replace a tax, success at x 5% 55.1%. About 2.1% (s 85, growth 2.14%): boundary 5.59 (5.39 to 5.76), 18 years, success at x 5% 79.2%. The s that hits 1.1% and 2.1% in 247c's sense is 50.2 and 83.3. Per 254c 247c's 50% and 85% stand for about 0.5% and 1.6%; the corrected s for 1.1% and 2.1% is about 71 and 100 (254c, 200 paths; not run here). Boundary range to quote: 3.2 (net financial and pension; s 71 is this end) to 5.0 (all classes) at 1.1%; 4.7 to 5.1 (net financial and pension, corrected) up to beyond 10 (all classes) at 2.1%. 200 paths did not mislead on measured points (18 of 18 agree); the interpolated s 85 was about 0.3 x low.
- New or changed interfaces: none (run.py and tables.py as in the report; a study workflow).
- Acceptance criteria: both cases at 1,000 paths and three seeds, boundary with interval each: met (for 247c's route). Realised growth against 1.1 and 2.1 stated, s that hits each: met (50.23 and 83.30; no extra case needed, misses -0.02 and +0.04). Two-row table and 200 against 1,000 comparison: met. s 0 equals the 239c 1,000-path series: met, 0 differences (24 points, 600 arrays, 624 series). Not covered: the corrected s of 254c at 1,000 paths (said above, not started: a follow-up).
- Deviations from the brief: cases are labelled by growth, as the merged 254c requires.
- Risks / follow-ups: the corrected cases at 1,000 paths (brief-suggestions entry); the 85 row in 247c's route overstates the boundary against 254c's rerun.
- Instruction friction: none
- Verification: study run 47181318012 read (sha256 checked); every figure in report.md taken from tables.md and the csv files; the two document checks run clean; no local tests (Tests rule 2); `standard-checks` started by itself on the pull request, not read.
- Overview sections likely needing an update: the headline cases (1.1% and 2.1% boundaries and the s labels).
- Merge: not yet; the agent that is restarted merges when `standard-checks` is green
- Commit / branch: brief/251-headline-cases
```
