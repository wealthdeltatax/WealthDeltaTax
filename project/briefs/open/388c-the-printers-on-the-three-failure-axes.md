# 388: The headline printers and pages on the three failure axes

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 370c (done); 382c (the axes)
- **Read:** `project/briefs/done/370c-*.md` (change report and suggestions); `results/headline/dry_tables.py`, `results/headline/run.py`; `results/dashboard/build.py`; `project/brief-suggestions.md` (the three 370c suggestions)

## Goal
370c made the headline run write the three failure axes (severity, persistence, lowest runway from year 50; breach 0.01% of GDP; censored at 300 years) but left the printers unrun and the legacy printers still printing the old flags. Every page and table that reports failure reports the three axes; the old flags stay only as labelled diagnostics in the csv.

## Design
(1) Move every printer that prints a failure share to the axes (`dry_tables.py`, the headline page, the cube and ribbons readers, the dashboard views that read them), with the author's bands: severity <5, 5 to 10, 10 to 20, 20% of GDP and over; persistence 1 to 9, 10 to 49, 50 to 99, 100 years and over; runway 30 and over, 20 to 30, 10 to 20, 5 to 10, under 5 years. (2) A printer reads `paths.csv` for the reference point and the `axes` of `headline.json` for every other grid case; where a case has no axes it says so and does not fall back to the old flag. (3) Run the printers on the 288c run 8 data files (the data branch) as a dry run, to give them their first real test before run 9; fix what breaks. (4) The three 370c suggestions (printers, metric definitions) done or answered.

## Touches
`results/headline/dry_tables.py`, the headline page generator, `results/dashboard/build.py` and its test, `tests/model/model_v3/test_headline_path_axes.py`; no model change.

## Stages
- S1: the printers and the dry run on the run 8 files. Checkpoint: pushed; check: the dry run prints with no old flag in a headline table

## Acceptance criteria
- No report, headline page or dashboard view prints the old political-failure flag, the 1e-9 flag or "never finish" as a verdict; each is only a labelled diagnostic column.
- The dry run on run 8 files prints all three axes for every case that has them.

## Checks to run
The new and changed tests; the headless dashboard check.

## Out of scope
Rewriting earlier records; any model change; the run itself (392c).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** S1.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** not started
<!-- progress:end -->
