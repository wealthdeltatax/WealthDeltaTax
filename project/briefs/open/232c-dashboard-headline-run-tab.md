# 232: Dashboard tab for the headline run: burden, tolerant zone, liquidity timing

- **Status:** ready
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
- **Done:** branch brief/232c-headline-run-tab from main 6b52241; step 0 run started (quick, household, workers 1, run-date 2026-01-01) in the session.
- **Next:** when the run ends, commit outputs.json + report line under results/household-headline/quick; then build the tab (build.py, index.html, glossary.json, tests, headless, screenshots, report).
- **Decisions:**
- **Gotchas:** NPY_DISABLE_CPU_FEATURES=X86_V4 must be set before numpy imports; 2 cores, 7 GB.
- **Resume:** if results/household-headline/quick/outputs.json is missing, rerun the step-0 command from model/ (about 20 minutes).
- **Not run:** everything after step 0.
- **State:** in progress
<!-- progress:end -->
