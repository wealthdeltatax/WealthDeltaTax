# 560: 508c's full run again, on the new defaults

- **Status:** underway; S2 main and peak runs finished 2027-01-02 on `code/560-run`; tails-new and peak-tails-new next
- **Agent:** 6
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
- No declaration cells, 508c's included: declarations are studied apart in 562c (author, 1 January).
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
- 562c studies claim ratios. Released by the author (1 January): run this brief without declaration cells.

## Added (guru, 2027-01-01): the control (author)
- Keep the control pinned to the old design. S2 still waits for the author.

## Added (guru, 2027-01-01): what S2 waits for
- The dropped one-lever fault (561c) is fixed in the S1 driver on `code/560-driver`. S1 still needs a pull request and a merge.
- The two lien fixes are now 563c S0.
- The author's ruling on `WDT.md` 3.4 after 563c's study. If peak rate is taken, the driver needs it.
- `death_gift_share` stays 0.

## Added (guru, 2027-01-02): S2 released, and what 563c found (read this last; it overrides the holds above)
- **Released (author, 2 January).** Start S2 once pull request 387 is merged. `WDT.md` 3.4 is still not ruled.
- **Peak is a third arm (guru's choice, so the ruling can be made on the full set).** Run `peak` wherever area and end-point run (core, tails), under the same settlement settings, and state in the report whether the refund floor of `WDT.md` 5.4 applies in them. Run peak in its own blocks, after area and end-point are in, so it can be stopped without loss. Assert that every peak cell ran `peak`. Edit the driver and workflow only.
- **563c** (`results/563c-peak-rate/report.md`), first central case, no gifts: receipts years 1 to 30 end-point and peak 4.14% of GDP, area 3.74; tier 1 16.5, 18.2, 30.4% of paths. A double and fall back at GBP 1m returns 89% of the bill under peak, 44% under end-point, 86% under area. With whole estates given in life, tier 1 is 87% under peak, 77% area, 17% end-point. Climb slowly and drop once takes back earlier tax only without the refund floor.
- `death_gift_share` stays 0: say in the report that the peak arm leaves out giving in life, its main weakness.
- **Lien fixes (563c S0) change default results,** mostly at long horizons. The two central cases are not expected to reproduce 554c there; state that difference with 557c's and 559c's.
- **Reporting:** the `fund_low` columns show only the fund's first filling; take the low point after year 50 from the yearly series. Crash-year refunds are cash only; say so.

## Running S2 (guru, 2027-01-02)
- Branch `code/560-run` from current `main`. One block at a time (core, then central, then tails, then peak), so that at most 19 runners are in use: core `[r560c]`; commit its `rows-core.csv`; then `[r560m]`, then `[r560l]`.
- Record each run id in `project/progress/560c.md` and push it before waiting.
- Check about every 30 minutes for failed jobs. A lost runner or a timeout: rerun only those groups. Memory: if runners are lost with `--workers 2`, use 1 and split into more groups so a job stays under its 240 minutes. A code fault: stop, report, change nothing in `model/`.
- A block is complete only when every group is in: never report from a partial block without saying which cells are missing.
