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

## Next in this agent's plan (guru, 2026-12-12 night)
The author is away; the guru merges only when the author asks, so do not wait for a merge. When this brief is finished (its PR open, its checks read, its progress block set to review), start the next brief on the list at once and keep going down the list:
1. 390c wealth gap (`project/briefs/open/390*`)
2. 398c funding decomposition (`project/briefs/open/398*`)
3. 401c size-dependent return (`project/briefs/open/401*`)
Rules for the run of work: (1) If the next brief's Needs are not merged yet, stack: branch from your own open PR's branch, and say so in the PR; if the Need is another agent's, do the part of the next brief that does not need it (its S1 design note or reading), push it, and go to the one after. (2) Stop at any stage that says it stops for the author or the guru (a design note to be accepted, a grid to be approved, a ruling): push it, set the progress block to say what waits and for whom, and move to the next brief. (3) Poll your own runs to the end and read them (the author lifted the no-polling rule for this session for each agent). (4) Update every brief's progress block as you go; if all remaining briefs are blocked, write what blocks each in your last progress block and stop.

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
