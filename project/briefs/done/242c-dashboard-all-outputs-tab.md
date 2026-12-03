# 242: Dashboard: an all-outputs tab for a full run (every output id, drill-down)

- **Status:** done; retired 2026-12-03 (dashboard All outputs tab, acceptance criteria met)
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 232c (the headline-run tab and its loader), 230c
- **Read:** `results/dashboard/build.py` and `report.md`; `results/final-run/2026-12-02-run4/outputs.json` (47 output ids, 385 kB) and `model-specs/outputs.yml` (titles, dimensions, summaries); the 232c tab; `results/dashboard/glossary.json`

## Goal
The headline tab (232c) shows five outputs. A full run holds 47 (O1 to OW3, OP1 to OP13, DH1a to DH1c, CK1, and more). The author wants the dashboard to be able to display a whole run, not only the headline outputs, so a full run can be read without opening JSON.

## Design
A tab "All outputs" built from one `outputs.json` named on the command line (as 232c). A left list of every output id with its title (from `outputs.yml`) and a one-line meaning (glossary-style, plain words; add missing terms to the glossary; the builder already fails on a missing entry). Selecting an id shows: a table of its cells with the dimension columns as filters (schedule, horizon, line, year, band, reform and so on, whatever the cell carries), each cell as p10, mean, p90 or point and range as its summary form says; a chart where the output is naturally a series or a set of bars (by year, by band, by schedule) using one chart style, and the table alone where not; cells that are text (`reform_not_defined`, `no_central`) shown in words. Show run metadata at the top: size, paths, run date, status, **the failed points and "met x of y" (the run record's `failed` and `met` fields) in a visible banner** so a reader sees that a file covers fewer points than planned, and the sha256. Also load run 3 (fixed gains) for a side-by-side toggle for the same output (market paths against fixed gains; only where both files carry the cell). Units from the manifest; hover notes as elsewhere; no model run.

## Touches
`results/dashboard/` (builder, page, report, test in `tests/project/tools/test_dashboard_build.py`); `results/dashboard/glossary.json`. Nothing under `model/`.

## Acceptance criteria
- Every output id of run 4 is listed and opens; the cell count shown equals the file's (47 ids, listed in the report with their cell counts).
- Filters narrow a table correctly (three spot checks against the file).
- The failed-points banner shows for run 4 and not for run 3.
- The run 3 against run 4 toggle shows the same cell in both for three outputs.
- The page stays a single file; size stated; the glossary check passes.

## Checks to run
`tests/project`; open the page in a browser and screenshot two outputs.

## Out of scope
Any model change; new measures; editing `outputs.yml`.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** the All outputs tab (47 ids, 1,914 cells in run 4), builder flags `--all-outputs` etc., 54 glossary entries, headless and pytest checks, report section, screenshots.
- **Next:** none for the brief.
- **Decisions:** one chart style (dot and whisker); a chart only when exactly one dimension is free; run 3 shown only where the cell key matches (all 38 ids with cells match).
- **Gotchas:** OP8 to OP13, OW1, OF1, CK1 have no cells in run 4 (listed, reason shown). O7 manifest unit says pp but cells are ratios (brief suggestion).
- **Resume:** n/a
- **Not run:** `rough` (no model code touched). CI `fast`: started with the PR, not read.
- **State:** review
<!-- progress:end -->

Change report
- Task: brief 242c, dashboard All outputs tab
- Files changed: `results/dashboard/build.py` (loader and flags for the all-outputs file and the comparison file); `results/dashboard/index.html` (tab, CSS, rebuilt data, 10.4 MB); `results/dashboard/glossary.json` (+54 entries); `results/dashboard/check_headless.py` (tab checks); `results/dashboard/report.md` (242c section, id list with cell counts); `results/dashboard/screenshots/all-outputs-*.png`; `tests/project/tools/test_dashboard_build.py` (7 tests); `project/brief-suggestions.md` (O7 unit); this brief.
- What is different now: the dashboard has an All outputs tab that shows every output of run 4, with filters, one chart style, a failed-points banner and a run 3 against run 4 toggle.
- New or changed interfaces: build flags `--all-outputs`, `--all-commit`, `--all-compare`, `--all-compare-commit`, `--all-compare-gains`.
- Acceptance criteria: all 47 ids listed and open with the file's cell counts (met, tests and report); three filter spot checks (met); banner for run 4 and not run 3 (met); toggle shows the same cell in both for O1, O2, O3 (met); single file, 10,432,868 bytes, glossary check passes (met).
- Deviations from the brief: none.
- Risks / follow-ups: O7 manifest unit mismatch (brief suggestion); 9 ids have no cells in run 4.
- Instruction friction: none new for 242c.
- Verification: `pytest tests/project` and `check_headless.py` (see commit); `rough` not needed (no model code). CI `fast` started, not read.
- Overview sections likely needing an update: dashboard tabs list.
- Commit / branch: brief/242-dashboard
