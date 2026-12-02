# 233: Save the reserve targets, L draws and first-event years in the screening sweep (household arm)

- **Status:** done; retired 2026-12-02 (guru review: criteria met; 0 differences; found the 217c `S_pct_gdp` and 231c cover mislabelled, corrected in the page)
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02 (from OpenAI's dashboard review, OA-20261202-01b)
- **Depends on:** 231c (retired; `results/screening/sweep_series2.py`), 230c (the page that reads these)
- **Read:** `results/screening/report_series2.md` and `sweep_series2.py`; `model/model_v3/core/waterfall.py` (the run already returns `S_target`, `L_target`, L draws by use, `*_year`, `*_n`, `*_flag`); `research/notes/OA-20261202-01b-dashboard-v2-visualisation-review.md` (sections 3 and 4); `model-specs/metrics.md` (P7b, P10, P11, P13)

## Goal
The fund view must show S and L against their own targets and the first year each event happens, not only balances. The waterfall already computes these; the sweep does not save them. Rerun the household sweep saving them. No model change.

## Design
Same points, schedule, seed and 200 paths as 217c and 231c. New files `household_series3.npz` (and the family files, same pattern); no existing file changed. Per point, `q/<point>/<name>` as (3, 100) p10, median, p90, and `full/<point>/<name>` for the same five points:
- `S_target_pct_gdp`, `L_target_pct_gdp` (S* and L*, percent of GDP).
- `S_below_flag`, `L_below_flag`: share of paths in which that reserve is below its target that year (one series each, 0 to 1; save as the share, not quantiles, and say so).
- `S_empty_flag`: share of paths with S at zero that year.
- `L_draw_refunds`, `L_draw_S`, `L_draw_replacement` (pounds billions, real), the waterfall's L draws by use.
- Per point, scalar summaries over paths (p10, median, p90; "never" counted as its own share, not as a year): first S-empty year, first L-below-target year, first unpaid refund year (`insolvent_year`), first political shortfall year (`unmet_year`); minimum S over S*, minimum L over L*; longest run of years below target for S and for L.
If a series is not kept per year by the run, save what is, say what is missing, and stop at that series.

## Touches
`results/screening/` (new driver `sweep_series3.py`, new `.npz`, `report_series3.md`; no existing file edited), `results/speedup/ledger.md`, `project/brief-suggestions.md` (append only). Nothing under `model/`.

## Acceptance criteria
- All 448 household points rerun; every old measure and series (217c and 231c) equals the saved value (a count of differences, expected 0).
- Every series above exists for every point, or the stop is reported.
- Spot-check on the base point: the sum of the L draws by use equals the saved total L backstop draw; minimum S/S* from the scalar equals the minimum over the yearly series.
- Report: for the base point, the share of paths below target for S and for L at years 10, 25, 50, 100; the first-event years; what the median reserve hides that the minimum shows. Exploratory-labelled.
- New file size stated; keep the screening folder's growth under 10 MB (thin and say how).

## Checks to run
`tests/project`; the equality check. No model tests.

## Out of scope
The legacy arm; any model change; new register measures; the dashboard (230c).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** `sweep_series3.py`; all 448 household points rerun, 0 differences from 217c and 231c; every series above saved (targets, flag shares, L draws by use, scalars with never-shares), spot-checks pass, `report_series3.md`; new files 7.6 MB.
- **Next:** guru review; 230c must read `cover_S_fix`, `cover_SL_fix`, `S_short_pct_gdp` (231c's `cover_S`/`cover_SL` and 217c's `S_pct_gdp` are mislabelled; found and reported here).
- **Decisions:** `L_draw_plan` added; first-event years also given after each reserve's fill (the model's flags include the fill period); a correction notice was added at the top of `report_series2.md` (the only existing file touched).
- **Gotchas:** `fund['S']` in the run record is the whole stock, `S_short` is S; NaNs in the coverage series compare equal.
- **Resume:** (branch `brief/233-series3`)
- **Not run:** legacy arm (out of scope); no model tests (no model change).
- **State:** done, merged
<!-- progress:end -->
