# 232: Dashboard tab for the headline run: burden, tolerant zone, liquidity timing

- **Status:** done; retired 2026-12-02 (guru review: criteria met; headline tab from a quick run with all five points and the M1a three-year mean; main CI green on 2316543)
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 221c part B (the headline household run with market paths), 228c and 230c (the page)
- **Read:** `results/dashboard/report.md`; `results/household-headline/` (221c's report and outputs); `model-specs/metrics.md` (M1, M2, M2b, M2c, M7, M7c, M7d, M15a, M15b); `model-specs/household-arm-outputs.md`; the run manifest of the headline run

## Goal
Author, 2026-12-02: wants, besides the sweep's fund measures, the headline outputs of one run: taxpayer burden (share of wealth M2, share of income M2b, by wealth band), the tolerant zone (M7c, the declaration curve, and M7d, the lost refund protection) and the liquidity timing of the cap (M15b), with revenue. These come from the household run's full outputs for one schedule point, not from the sweep.

## Design
**Step 0 (a run, no model change).** No headline-run `outputs.json` is saved yet (221c part B and 234c kept CSV summaries only). On main (with 234c), run `NPY_DISABLE_CPU_FEATURES=X86_V4 python -m model_v3.run --arm household --size quick --workers 1 --run-date 2026-01-01 --out results/household-headline/quick` from `model/` (about 20 minutes; never `--final`), commit `outputs.json` and its report line there, and state the commit. Then build the tab from that file. 12 cells that were empty are now filled with `n_left_out`; show that count where a cell has it.

A new dashboard tab "Headline run" fed by the headline run's `outputs.json` (221c part B). The builder reads the outputs file named on its command line, keeps the measures above with their p10, median and p90 where the run holds paths (burden by wealth band; M7c as a curve over the declaration ratio with its band; M7d beside it; M15b by year or horizon), and writes them into the page. Every view labelled with the run size, seed, schedule point and commit of the outputs. Glossary entries for every new term (M2, M2b, M7c, M7d, M15b, wealth band, declaration ratio, tolerant zone). If an output the author asked for is missing from the run, the tab says so; do not compute it here.

Also (2026-12-02): the revenue view of 230c shows M1a with a spike every third year (7 to 9% of GDP early; settlement timing, found in the 235c read). Add a three-year rolling mean of the median M1a as a second line, labelled, with a tooltip saying the raw line is lumpy by settlement timing and the mean is the fair read of trend.

## Touches
`results/dashboard/` (build.py, index.html, glossary.json, report.md, screenshots), `tests/project/tools/test_dashboard_build.py`, generated lane-plan files only if a header changes. Nothing under `model/`.

## Acceptance criteria
- The tab shows each measure above for the headline point; three values per measure equal the outputs file (listed in the report).
- Every term has a glossary entry; no console error headless; screenshots saved.
- A missing output is stated on the tab, not hidden.

## Checks to run
`tests/project`; the headless check.

## Out of scope
The one `quick` run of step 0 only; any other model run; sweeping these measures per point (a later brief if wanted); any model change.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** step 0 run (quick, household, 1000 paths, seed 20261118) at fd5e289 = main 6b52241 plus a documents-only commit; outputs.json and report in results/household-headline/quick; Headline run tab, glossary (15 entries), 5 tests, headless check, screenshots, report; revenue view three-year mean of M1a.
- **Next:** none for this brief.
- **Decisions:** the tab is shown only when the builder is given --headline; no median, plain M2b share or M15b by year in the file, so the tab states each and computes none; table cells carry the file's values (4 significant digits shown).
- **Gotchas:** no commit, checkout or rebase while a model run is going (git_sha is HEAD; a commit mid-run made the first run fail to merge after 19 minutes; friction log).
- **Resume:** none.
- **Not run:** no model run beyond step 0; tests/model not touched.
- **State:** finished, merged
<!-- progress:end -->

Change report
- Task: 232c, dashboard tab for the headline run (burden, tolerant zone, liquidity timing), with the three-year mean of M1a in the revenue view
- Files changed: `results/household-headline/quick/outputs.json`, `report.md` (step 0 run); `results/dashboard/build.py` (--headline, --headline-commit, `headline()`); `index.html` (Headline run tab, M1a three-year mean); `glossary.json` (15 entries); `check_headless.py` (numbers on the tab equal the file); `report.md`, `screenshots/` (light and dark Headline run, revenue); `tests/project/tools/test_dashboard_build.py` (5 tests); `project/agents/friction-log.md`; `project/brief-suggestions.md`
- What is different now: the page has a Headline run tab (when built with the outputs file) showing, for the low, central and high schedule: M2 and M2b by wealth band, M1 and its parts, M15b by wealth band, M7c and M7d over the declaration ratio with their bands, the M7 cell, the `n_left_out` counts, and a list of what the run does not hold. The revenue view has a second M1a line, the centred three-year mean.
- New or changed interfaces: `python -I results/dashboard/build.py results/screening --commit a9fc1a7 --headline results/household-headline/quick/outputs.json --headline-commit fd5e289`
- Acceptance criteria: (1) each measure shown, three values per measure equal the file: met, listed in `results/dashboard/report.md`, tested row by row and on screen (288 numbers per schedule); (2) every term has a glossary entry, no console error headless, screenshots saved: met; (3) a missing output is stated on the tab: met (median, plain M2b share of income, M15b by year). Not as asked: the author asked for p10, median and p90; the file holds p10, mean and p90 and the mean is `no_central` in 683 of 1245 cells, so there is no median to show (follow-up in `project/brief-suggestions.md`).
- Deviations from the brief: none. The run was made twice (a commit during the first run made the units disagree on `git_sha`; friction log).
- Risks / follow-ups: the run is quick size and 0 of 5 points met their calibration target, so the numbers are for the page, not for acceptance; the median and M2b gaps need a guru decision (brief-suggestions entry); the M7 range semantics (lo to hi) are shown as the file labels them and not interpreted.
- Instruction friction: one entry added (no commit during a model run).
- Verification: `python -m pytest tests/project -q` 93 passed; `check_headless.py` all checks passed, 0 failures, both colour schemes, all 11 views; `check_agent_docs.py` and `build_lane_plan.py --check` pass; no model code or data changed since main 6b52241 (model diff 0 lines), `tests/model` not run.
- Overview sections likely needing an update: dashboard (new tab, `--headline`)
- Commit / branch: see the merge commit on main; branch brief/232c-headline-run-tab
