# 541: Can a study cell be split across a runner's four cores?

- **Status:** done; retired unrun (author, 2026-12-28): a full run now takes about 4 to 5 hours, so splitting a cell is not worth it; S1 stays on `code/541-path-slices`, unmerged
- **Agent:** 3
- **Needs:** 508c
- **Length:** 2
- **Asks:** keep or change the 1.5 times bar under Acceptance
- **Author/date:** K. Ogata with the guru, 2026-12-28
- **Depends on:** 537c (PR 348) for the timings; 540c for its two-worker figures (S2)
- **Read:** `results/484c-pilot/engine.py` (`work`); `results/292c-headline/run.py` (`run_cell`); `model/model_v3/core/council_policy.py` (`see`); `results/539c-council-reads/reads.md` on `code/539-council-reads`; `results/508c-new-design/run.py` on `code/508-new-design`; `project/progress/540c.md` on `code/540-speedups`

## Goal
Know whether one cell-seed can run as path slices on all four cores with exactly today's numbers, and what that saves.

## Decisions (author, 2026-12-28)
Investigate and apply splitting each cell across the four cores (this brief and 542c).

## Known already (guru, 2026-12-28; a scratch test, not a study run)
- A cell-seed uses one core of the runner's four. A new-arm cell took a median of about 1,140 s in 508c's core (run 52176463481, without 537c).
- A path's record depends on the other paths because the council takes the median return and median GDP growth of the year over its own run (538c, 539c).
- On `code/508-new-design` at `2828ece3`: area arm, `fast-T2-band40-80`, scenarios `W0-a-r4.74-l1` and `X1-1929-y30-a`, seed 20261118, 12 paths, 120 years. Two slices of 6, each handed the whole run's `r` and `gdp` (a wrapper on `Policy.see`), matched the whole run in all 61 per-path (years x paths) arrays. Without the handover 36 differed.
- **Not shown:** that `r` and `gdp` can be worked out from the draws (the test took them from the whole run); household line arrays; rows and series; other arms; 300 years; 1,000 paths; any speed gain.

## Design
1. **List what crosses paths**, for the levers of 488c's and 508c's cells and then every other lever: (a) during the walk, (b) after it (each row and series statistic). Mark each: worked out from the draws beforehand, gathered from the slices and computed once, or the split refuses the cell. Start from 539c's four reads; check also `flow_switches` `gdp` draws, a return that depends on fund size, and the batched walk (`revenue._walk_batched`, up to 150 paths).
2. **Prototype** in the study folder, patched in memory: the whole run's `r` and `gdp` before any walk; the slices in separate processes; the per-path and household arrays gathered without sending the large line arrays through a pipe; rows and series computed once by the existing code.
3. **Prove** at 1,000 paths and 300 years, whole and split on one runner: area, end-point and control; a W4 window; an X1 and an X5 stress; a declaration cell; the coupled and quarter levy cells; the annual Route D cell.
4. **Measure** 1, 2 and 4 slices; one and two workers without slices (540c); two workers of two slices. Seconds, peak memory, the share of time that stays serial, and cell-seeds per runner-hour.
5. **Recommend** go or no-go. If go, name for 542c the files to change, whether `model/` needs an input that is off by default, and what the split refuses. Say also whether it lets a screen at fewer paths be added to later (538c, report section 1).

One brief: each part needs the one before.

## Touches
`results/541c-path-slices/`, `.github/workflows/541c-path-slices.yml`, `project/progress/541c.md`, `project/brief-suggestions.md`. No change under `model/` or to a merged driver.

## Stages and session budget
Branch `code/541-path-slices`. Stages are the order of work, not session limits.
- S1: points 1 and 2 at sizes that run locally in about 2 minutes. Push.
- S2: after 508c's runs and PR 348, merge `main`, then points 3 to 5 on Actions. Report, pull request.

## Inputs and early check
S1, before anything else: the `r` and `gdp` worked out from the draws equal, bit for bit, what `see` receives in a whole run, every year, for the central and one stress of each kind. If they cannot be had without walking the paths, stop and report.

## Acceptance criteria
The bar is written before measuring (guru's proposal).
- Every column of `rows.csv` and `series.csv` is identical between whole and split, except `seconds`, `block_seconds` and `peak_rss_gb`.
- **Go** only if new-arm cell-seeds per runner-hour are at least 1.5 times the better of one and two workers without slices.
- A cell that raises I1 is recorded as failed, not worked around.

## Checks to run
The driver's smallest case; `standard-checks` on the pull request.

## Out of scope
Changing the council's rule (539c); anything of 508c's; coarse-to-fine levels (538c); applying the split to the engine (542c).

## Open questions
None.
