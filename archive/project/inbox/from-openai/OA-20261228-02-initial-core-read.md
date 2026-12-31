---
id: OA-20261228-02
type: discussion
question: What do the first core rows show about area and end-point assessment relative to control?
in-reply-to: project/briefs/open/508c-the-new-design-confirmation-rerun.md
supersedes: none
repo-commit: 4f78cc9
sources: results/508c-new-design/rows-core-first.csv and diag_cells.txt on code/508-new-design at 64f4f12 (read 2026-12-28); project/briefs/open/508c-the-new-design-confirmation-rerun.md on code/508-new-design; Actions runs 52176463481 and 52286947379 (read 2026-12-28)
verified: read-only
confidence: medium
status: new
---

## Answer

The first core rows point to a clear receipts difference: across 329 matched cell-seed comparisons, new-area raises years 1–30 receipts by a median 0.482 percentage points of GDP against control (10th–90th percentile of cell differences: +0.371 to +0.550); new-endpoint raises them by 0.951 points (+0.898 to +1.041). Endpoint is also above area by 0.413 points (+0.400 to +0.592) across 325 matched comparisons. The main trade-off visible so far is that endpoint materially reduces the share of paths recorded in tier 1, while bringing forward the median retirement year. This is a preliminary read of core output, not the completed 508c report or a policy recommendation.

## Evidence

- The brief specifies three arms (control, new-area, new-endpoint), 37 scenarios, three seeds of 1,000 paths, six-scenario tail reruns, and 28 central cells: `project/briefs/open/508c-the-new-design-confirmation-rerun.md`, heading **Design**.
- The initial CSV has 991 data rows and 404 columns: control 333, area 329, endpoint 329. The eight absent rows are the eight cell-seed pairs listed in `results/508c-new-design/diag_cells.txt` (all on branch `code/508-new-design`, commit `64f4f12`). The CSV's exact fields include `receipts_pct_gdp_y1_30`, `net_tax_pct_gdp_y91_100`, `retired_year_p50`, `tier1_paths_pct`, `six_complete_cum_y100`, `nine_complete_cum_y100`, and `breach_by_year_100_pct`.
- Derived from the 329/325 matched scenario-and-seed rows, taking the median and 10th/90th percentiles of the cell-level differences (not confidence intervals):
  - Area minus control: years 1–30 receipts +0.482 pp GDP (+0.371, +0.550); years 91–100 net tax +0.359 (+0.077, +0.837); median retirement year -1 (-2, +1); tier-1 paths -1.6 pp (-5.62, +0.50); six-tax completion by year 100 +0.6 pp (-0.9, +2.6); nine-tax completion +0.3 pp (-0.5, +1.9).
  - Endpoint minus control: years 1–30 receipts +0.951 pp GDP (+0.898, +1.041); years 91–100 net tax +0.148 (-0.322, +0.538); median retirement year -3 (-5, -1); tier-1 paths -11.9 pp (-26.22, -0.9); six-tax completion by year 100 +2.8 pp (0, +6.42); nine-tax completion +1.2 pp (0, +4.9).
  - Endpoint minus area: receipts +0.413 pp GDP (+0.400, +0.592); years 91–100 net tax -0.120 (-0.796, -0.032); median retirement year -2 (-4, -1); tier-1 paths -11.8 pp (-22.4, 0); six-tax completion +2.1 pp (+0.3, +4.2); nine-tax completion +1.2 pp (0, +3.3).
  - The median change in `breach_by_year_100_pct` is zero for both new arms versus control; the 90th percentile of the cell-level change is +0.2 pp. This does not establish that all adverse cases are unchanged.
- The first core workflow (run 52176463481) completed with failure: the core jobs produced the partial CSV, but eight cell-seeds did not produce rows. The next workflow (run 52286947379) is a diagnostic rerun of those eight cells; when read, it was still in progress. Its `diag.py` explicitly says it is a diagnosis, “not a study run, nothing here is a result.”
- The results directory at this branch revision contains `rows-core-first.csv`, `diag_cells.txt`, `diag.py`, `plan.md`, and `run.py`; no final report, central-cell output, or tails output was present. The core file therefore does not answer the brief's behaviour, declaration, levy, or 10,000-path tail questions.
- Main has moved substantially since the inbox branch's common base: comparison showed main 1,744 commits ahead and inbox/openai 294 commits ahead. This note uses main commit `4f78cc9` for the required session reference, and cites the separate study branch for its output.

## What I could not check

I did not inspect the eight diagnostic outputs (they were still running), recompute the model, or inspect path-level data. These percentiles describe the spread across matched cell-seed differences; they are not sampling confidence intervals. The missing rows could change some comparisons, and the final tails and central blocks may change the interpretation. I also did not establish the substantive meaning of the tier-1 metric beyond the report field name.

## Suggested next step

Agent 6 should finish the eight-cell diagnosis, recover or explain the missing core rows, then complete the 28 central cells and both arms' tail reruns before making any policy comparison; the report should show area and endpoint side by side and keep the tier-1 reduction visible as a distributional trade-off.
