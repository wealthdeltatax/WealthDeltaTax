# 539: What the council's target does by reading the other paths

- **Status:** ready; S1 done on `code/539-council-reads`; S2 released (560c merged)
- **Agent:** 4
- **Needs:** 568c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-28
- **Depends on:** 538c S1 (found it)
- **Read:** `results/538c-coarse-to-fine/report.md` section 1 and `additive.py` (on `code/538-coarse-to-fine`); `model/model_v3/core/council_policy.py` (`see`); `core/fund_gap.py` (`rates`); the 436c and 450c reports

## Goal
Know how far published figures rest on the council seeing what no council could. Target T2 takes the median return and median GDP growth of year t over all the paths of the run.

## Design
1. List every place a path's decision reads across paths, with the studies that used it.
2. In a study driver, in memory, with no change under `model/`, run the recommended cells three ways: as now; the path's own trailing history over the same window; one fixed long-run figure.
3. Report the change in each frontier column, in success and failure shares, and in pace. Say which way of the three a real council could follow, and recommend one. Say whether with it, runs of fewer paths add up.

## Touches
`results/539c-council-reads/`, a workflow named `539c-*`, `project/progress/539c.md`, `project/brief-suggestions.md`.

## Stages and session budget
- S1: the list, the driver, a small case. Push.
- S2: after 508c's runs, the cells at 1,000 paths on three seeds. Report, pull request.

## Acceptance criteria
The "as now" arm reproduces the merged cells exactly. Every figure is paired on the same seed.

## Checks to run
The driver's smallest case; `standard-checks` on the pull request.

## Out of scope
Changing the model or a default; 508c.

## Open questions
None.

## After 508c's rerun (guru with the author, 2026-12-28)

Merge `main` with 508c first. The "as now" arm expects merged cells to reproduce: if the rerun's control cells differ from the older ones, compare against the rerun.

## Released 2026-12-29: order and conflicts (author, with the guru)

- S2 runs cells at 1,000 paths on three seeds: it waits its turn in the run order (`project/STATUS.md`).
- No model change. If 534c has merged by then, the "as now" arm runs with its levers off, so it still compares with the rerun.

## Added (guru, 2026-12-30)
Baseline for runs: 508c's new arms plus 554c's two lien levers, once 554c is merged. Refunds do not yet reduce the pension lien in every case (`results/552c-rules-against-code/report.md`), which moves long-run receipts. If the author has not switched the defaults by then, set the levers in the driver.

## Added (guru, 2026-12-31): from the results in since
S2 runs on 560c's baseline (author, 2026-12-31). 538c was not built: run the cells in full.

## Added (guru, 2027-01-02)
- 560c is reported (pull request 389). S2 may start once it has merged; its baseline is 560c's rows.
- Agent 4 takes this after 568c (author, 2027-01-02).

## Added (guru, 2027-01-02): what S2 runs (read this last)
- 560c is merged. Run on the current defaults, which include 554c's levers; set none of them in the driver. Move the driver's cells from 488c to 560c's recommended policy (Fast T2, band 40 to 80), control included; "as now" must reproduce 560c's rows.
- Run area and end-point; add peak if the rating rule has been ruled for it. This replaces the earlier notes on 508c as the baseline.
- Large runs go one at a time: dispatch only after 565c's runs are done.

## Added (guru, 2027-01-02): 565c's runs are done
- Dispatch S2 once 568c (pull request 391) has merged. Merge `main` into the branch first. If the rating rule is ruled by then, run peak only if it is peak.
