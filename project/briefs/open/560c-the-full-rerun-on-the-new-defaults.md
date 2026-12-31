# 560: 508c's full run again, on the new defaults

- **Status:** hold; starts once 554c's default switch, 557c and 559c are merged
- **Agent:** 5
- **Needs:** ~554c, ~559c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-31
- **Depends on:** 554c, 557c, 559c
- **Read:** `results/508c-new-design/report.md`, `plan.md` and `run.py`; `results/554c-lien-as-ruled/report.md`; `results/508c-new-design/export/`

## Goal
554c reran the two central cases only. Worst-case, tail and one-lever figures still predate the lien fix. Run the full set once on the fixed model, as the baseline for later studies and papers.

## Design
- 508c's core, central and tail cells, same seeds, on the defaults after the switch; the unit settings set by the driver as 508c set them. Drop `forced-lien` (contrary to `WDT.md` 4.10) or label it so.
- Declaration cells: add entry only and later only beside 508c's (`declaration` `open`, `persist`; OA-20261230-02).
- Report each headline figure against 508c's, and whether the recommended policy and the worst six change.
- Rebuild the export for the chart and the 3D explorer (525c) and remove the mark on figures past year 30.

## Touches
`results/560c-baseline/`, a workflow named `560c-*`; `results/508c-new-design/export/`, `results/230c-dashboard/`, `results/464c-3d-explorer/`, their tests.

## Stages and session budget
S1: driver, a small case, push. S2: runs. S3: report and pages.

## Acceptance criteria
Every 508c cell is rerun or its absence stated; the two central cases reproduce 554c's figures, apart from what 557c and 559c move, with each difference explained.

## Checks to run
The driver's smallest case; `standard-checks` and the headless page checks on the pull request.

## Out of scope
Changing defaults or the model; new study cells beyond the above.

## Added (guru, 2026-12-31): from the results in since
- The default switch moves the quick run's headline ranges a long way at the top of `S_high` (long-run net revenue 14.5 to 29.6% of GDP; burden with settlement at death 48.6 to 76.4% a year) and does not say which setting causes it (`results/554c-lien-as-ruled/headlines.md`, `code/554-defaults`). Attribute it: the settings one at a time on those outputs. A move that looks like a fault is reported before the full runs.
