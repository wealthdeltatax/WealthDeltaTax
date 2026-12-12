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
- **Done (S1, for review):** (1) `results/headline/dry_tables.py`: a case without `axes` prints "No axes for ..." (run 8 broke it with a KeyError, now fixed) and never reads an old flag in its place; it reads `paths.csv` for the reference point when present (re-derives the bands and says whether they equal the run's `axes`); the section numbering is fixed (the severity tiers are 2c); every old flag is a labelled numerical diagnostic. (2) `results/headline/tables.py` (the headline page generator): "never" is "not by the horizon", the political failure and fund failure rows are labelled numerical diagnostics, and a stub row names the three axes (needs a run that writes them); `layout.md` and the committed `dry-run/` pages regenerated from the stored 268c files (labels only: 43 lines a page). (3) Dashboard: a ninth view, **Failure axes** (severity, persistence, lowest runway; reads `axes` of the headline file, says so when a case has none), `build.py` `axes_cells`, glossary entries (breach, severity, persistence, lowest runway) and the flag terms reworded as diagnostics, the flag columns and the cap verdict ("the cap fails") relabelled, `check_headless.py` (nine views, `axes` source), `report.md`. (4) Tests: `test_headline_path_axes.py` (printer reads `paths.csv` to the run's shares; no fallback to the flag) and `test_dashboard_build.py` (axes loader, no old verdict, nine views).
- **Dry run:** on the run 8 data files (288c, `results/288c-48854526971-chunk-1000`, 32 cases): runs through; all 32 cases print "no axes", because run 8 predates the axes (342c) and holds none. On the newest dry-run files (run 49003587075, 8 cases, 30-year horizon): all 8 cases print the three axes; paths.csv was absent there. The reader of `paths.csv` was checked on synthetic rows only. Both runs of the printer were local, over stored files (no model).
- **Touches changed:** none beyond the brief's list, except the generated pages in `results/headline/dry-run/`, `layout.md`, and the dashboard's `glossary.json`, `check_headless.py` and `report.md`, all part of the page generator and the dashboard.
- **Next:** the author reads the change report; run 9 (392c) writes `axes` and `paths.csv`, and the Failure axes view and the printers then fill; the 14 older study printers are a brief suggestion.
- **Decisions:** where a case has no axes the view and the printer say so (the brief's design 2); the 359c map and the 361c cap rows keep their flag as a labelled diagnostic because those studies hold no axes; the verdict "the cap fails" is no longer printed on the page.
- **Gotchas:** I wrote my first `test_headline_paths.py` over an existing 221c file by mistake in 370c and restored it; this brief's tests are in `test_headline_path_axes.py`.
- **Resume:** none.
- **Checks read:** `standard-checks` on PR 176 (run 49031486008): success. The dashboard workflow, dispatched on the branch (run 49033194680): the committed page equals `build.py`'s output, `test_dashboard_build.py` and the headless check (nine views, desktop and phone, light and dark, both situations) all passed. **Not run:** no model run; the paths.csv reader on real data (none exists until run 9).
- **State:** S1 done, for review
<!-- progress:end -->

## Change report
- **What changed:** the three headline printers and the dashboard report failure on the three axes and carry the old flags only as labelled numerical diagnostics. Dry printer: no-axes message, `paths.csv` reader, numbering. Page generator: labels and a stub for the axes. Dashboard: a Failure axes view and relabelled columns.
- **What the dry run showed:** run 8 holds no axes (the printer broke on it before this change); the printer now says so for each case. On run 49003587075 the three axes print for all 8 cases.
- **Not done:** the 14 older study printers and the metric rows P10 and P11 (brief suggestion, outside Touches); a Failure axes view with numbers waits for run 9 (392c).
- **Risks:** the Failure axes view has been tested by hand conditions and `node --check`, not in a browser; `check_headless.py` on Actions is its first real test. The flag still appears (labelled) in the Map and in the Cap rows, because those studies have no axes.
- **Verdict:** READY TO MERGE on the criteria (checks green and read; diff inside Touches); the author may still want to rule on the 359c and 361c views keeping a labelled flag, and the Failure axes view shows only "no axes" until run 9 (392c).
