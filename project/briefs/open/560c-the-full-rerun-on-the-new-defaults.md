# 560: 508c's full run again, on the new defaults

- **Status:** ready; S1 only (the I1 fix, then the driver); S2, the full run, waits for the author
- **Agent:** 5
- **Needs:** none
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
- 554c finds the settings behind the default switch's headline moves before it merges; carry its findings and do not repeat it.

## Added (guru, 2027-01-01): fix I1 first (author)
- **Ruled:** a bookkeeping correction never pays a lien; only a real refund reduces one.
- In S1, before any run: `reconcile` (`runner/arm.py`) must not net its correction against the pension lien. 554c's trial (net only where the family value is not 0) cleared two traced variants; check it gives the ruled result on a line with no units, and test the `min_mid` point in all five variants. This is the one model change this brief makes; `model/` is added to Touches for it.
- Put the fix in its own pull request and stop there until it is merged: 556c, 561c and 521c wait for it.
- The cause and the traces: `results/554c-lien-as-ruled/report.md`, follow-up 2. Full size is unchecked.

## Added (guru, 2027-01-01): read before reporting
- Carry `points_missing` into every headline range and the export; a range with a dropped point says so.
- 554c follow-up 1: of the revenue move 14.5 to 29.6% of GDP, 13.1 points are 559c's fault; burden with death and lifetime rate moved because of reset timing. Do not retrace.
- Keep the unit levers of 514c, `inflation_tax` and `declaration_check` off.

## Added (guru, 2027-01-01): hold the full run (author)
- Do not start S2. The author first checks that the applied briefs are in the intended spirit and that the declaration cells find out what is needed; those cells may change.

## Added (guru, 2027-01-01): declarations move to 562c
- 562c studies claim ratios. Proposed, not yet released by the author: run this brief without declaration cells.

## Added (guru, 2027-01-01): the control (author)
- Keep the control pinned to the old design. S2 still waits for the author.

## Added (guru, 2027-01-01): fix before S2 (561c)
- Since 554c switched the defaults, 508c's driver silently drops a one-lever cell that sets a lever back to its first value (`results/508c-new-design/run.py` `core`; `runner/switches.py` `settlement`), so cells such as `waiver-none`, `floor-off` and `d-annual` run as the default with no error. Fix it in this driver and assert each cell differs from the central where it should, before any full run.
- `death_gift_share` stays 0.

## Added (guru, 2027-01-01): two more checks before S2
- **Lien interest (ruling A3, `model-specs/route-moves.md`): part of the bill, left out of the change.** By reading, `core/kernel.py` `step_year` accrues `LB` and `LD` before `assess` and leaves `LBp`, `LDp`, so a year's interest counts as a fall and is partly refunded. With `lien_rate_fund` now on by default this is no longer nil. Check with a hand case; if confirmed, fix in its own pull request (`model/` added to Touches).
- `forced_reset_lien on` carries a death bill to the next death, against `WDT.md` 4.10 (552c): fix with it, or drop the cell and say so.
