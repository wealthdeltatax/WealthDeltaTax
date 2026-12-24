# Full-run records: which one is the baseline

**Baseline for current `main`: `2026-11-29-run2/outputs.json`** (run 46250340949). Provisional; no record here is the first official run.

| record | brief | run id | SHA | status |
|---|---|---|---|---|
| `results/181c-final-run/2026-11-29-run2/` | 203c | 46250340949 | `66b851b2` | **current** |
| `results/181c-final-run/2026-11-29-run3/` | 212c | 46291247976 | `7338ea5e` | reproduces the current record (same bytes); does not replace it |
| `results/181c-final-run/2026-12-02-run4/` | none (guru, author asked) | 46885921300 | `465687b` | market paths; 2 of 5 points fail I1 (briefed as 241c); **not a baseline** |
| `results/181c-final-run/2026-12-03-run5/` | none (guru, author asked) | 47048793126 | 241c fix on `main` | market paths; all 5 points present; 0 of 5 met target; **not a baseline** |
| `results/181c-final-run/2026-12-05-run6/` | 268c | 47515711843 | `e7954f31` | council scenario (a), 1.1% growth; study run, no outputs.json; **not a baseline** |
| `results/181c-final-run/2026-12-05-run7/` | 268c | 47515711843 | `e7954f31` | council scenario (b), 2.1% growth; study run, no outputs.json; **not a baseline** |
| `results/181c-final-run/2026-12-11-run8/` | 288c | 48854526971 | `26d53309` | headline baseline run, chunk 1000 only (the identity pair not obtained); provisional; **not a model `outputs.json` baseline** |
| `results/181c-final-run/2026-12-12-selected-bracket/` | 342c | 48978048272 | `046f515` | the selected-effects bracket (upside and the adverse mirror) beside the zero-effects point; the author's judgement, not a forecast; two points only (fans, no grid) |
| `results/181c-final-run/` (the three files `outputs.json`, `run-record.md`, `validation.md`) | 181c | 46155421750 | `2646dab` | superseded |
| `results/194c-final-run/` | 194c | 46193582590 | `40203d6` | superseded |
| `results/194c-final-run/base-main-6fbce5a/` (same-code base under the old S_central rule) | 194c | 46197454313 | `6fbce5a` | superseded |

## Latest comparison (212c, 2026-11-30)
Run 46291247976 reproduces run 46250340949: the merged files are byte for byte the same (sha256 `3ccd3955303d83210f7cc83c5f3858810e127a27a1e6c040cc79cce8c411e7c5`, 377,676 bytes). No leaf differs in `outputs` (12,640), `run` (56) or `schema`; `inputs_sha256`, `levers_sha256` and `pack_sha256` are equal; no `run` key differs. Details, and what the comparison covers: `2026-11-29-run3/run-record.md`.

Checked against `main` at `99af4e39`. 207c (merged later) added seven register rows, so `inputs_sha256` on `main` now differs from the baseline's. A `rough` household run at `median_mid` before and after the merge differs in that hash only (9,304 leaves; guru, 2026-11-30); this was not tested at final size. For a later `main`, first run

    git diff --stat 7338ea5e HEAD -- model data model-specs/outputs.yml .github results/cell-baseline/inputs_used.json

and, if a listed change can move an output, treat this baseline as not speaking for that `main`. Replacing the baseline is the author's call. How to start, read and record a run: `how-to-run.md`.
