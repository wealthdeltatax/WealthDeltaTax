---
id: OA-20261214-12
type: bug-suggestion
question: Does the Run 9 result pipeline preserve every rerun arm row, and does replacement configuration validation reject malformed phase splits?
in-reply-to: none
supersedes: none
repo-commit: b12f88a
sources: https://github.com/wealthdeltatax/WealthDeltaTax/blob/main/results/292c-headline/run9-report.md (2026-12-14); https://github.com/wealthdeltatax/WealthDeltaTax/blob/main/results/292c-headline/run.py (2026-12-14, lines 696-700, 804-815, 890-905); https://github.com/wealthdeltatax/WealthDeltaTax/blob/main/model/model_v3/core/replacement.py (2026-12-14, lines 38-72); https://github.com/wealthdeltatax/WealthDeltaTax/blob/main/tests/model/model_v3/test_replacement.py (2026-12-14, lines 40-48); https://github.com/wealthdeltatax/WealthDeltaTax/blob/main/project/briefs/done/392c-run-9-the-full-suite-with-the-new-levers.md (2026-12-14); https://github.com/wealthdeltatax/WealthDeltaTax/tree/results/288c-49184342133-chunk-1000/results-out/headline-results-1000; https://github.com/wealthdeltatax/WealthDeltaTax/tree/results/288c-49251464422-chunk-1000/results-out/headline-part-0-chunk-1000
verified: read-only
confidence: high
status: new
---

## Answer

Two issues are worth handing to a full code agent. First, the canonical Run 9 `arms.csv` is incomplete: it contains 450 data rows, while the separate rerun artifact contains the six rows for the two failed cells. The report's 456/456 completion statement is therefore not true of the merged dataset. Second, `replacement.check()` silently coerces and does not range-check `n_one`; malformed phase splits can be accepted or fail later with an unrelated error. The first is a confirmed output-integrity gap; the second is a validation defect, not evidence that Run 9's chosen defaults are wrong.

## Evidence

### 1. Run 9 arm rows are not consolidated

The Run 9 report says: “450 of 456 in the run, 456 of 456 after the rerun” and then explicitly says “The rerun is not part of run 49184342133's merged `arms.csv` (the merged files are untouched)” (`results/292c-headline/run9-report.md`, Run section).

Read-only inspection of the two published result branches confirms:
- The canonical merged `arms.csv` on `results/288c-49184342133-chunk-1000` has **450 data rows**.
- The rerun `arm_rows.json` on `results/288c-49251464422-chunk-1000` has **6 rows**, covering `schedule_397:b:x10:flat_0.1_end_300k` and `schedule_397:b:x20:flat_0.1_end_300k`, three seeds each.
- Neither rerun cell is present in the canonical CSV.

The code explains the separation. `results/292c-headline/run.py` selects the named jobs for `--arm-cells` at lines 696-700, writes their rows to `arm_rows.json` at line 804, then returns at lines 813-815. The ordinary `finalize()` merger appends arm rows from part artifacts at lines 890-905, but the rerun path deliberately does not call it. The workflow's rerun is a one-part, no-merge operation.

**Impact:** a downstream reader of the canonical Run 9 `arms.csv` sees 450/456, not 456/456. The report records the two rerun results in prose, but the row-level dataset is incomplete. In particular, 408c's cell-by-cell second reading cannot rely on that CSV as a complete 456-row source.

**Check for a full agent:** join the six rerun rows to the canonical rows using the full arm/situation/x/setting/seed key; assert 456 rows and 456 unique keys; regenerate or publish a corrected canonical `arms.csv` (or an explicitly named complete overlay) and make the run record point to it. Do not overwrite the original run artifact without preserving its provenance.

### 2. Replacement phase split is not validated

In `model/model_v3/core/replacement.py`, `check()` sets `s['n_one'] = int(s['n_one'])` (line 63), but does not check that the original value is an integer or that the resulting value is between 1 and `len(names)`. Thus `n_one=1.5` is silently changed to 1, and `n_one=len(names)+1` is accepted even though the phase-two set is empty. `n_one=0` reaches `_open()`, where the phase-one weighted average is formed from an empty slice; `rsum()` indexes `a[0]` and raises an `IndexError` rather than a configuration `ValueError` (lines 38-44 and 100-110).

The current `test_spec_is_checked_and_the_vector_filled` tests invalid x, p, theta, phase, extra and multiplier cases, but not `n_one` ( `tests/model/model_v3/test_replacement.py`, lines 40-48).

**Impact:** malformed configuration can silently change which taxes are phase one, or fail later with a low-level indexing error. The shipped/default value is 6, so this is not evidence of a wrong Run 9 calculation.

**Check for a full agent:** add parameterised tests requiring `ValueError` for `n_one=0`, `n_one>len(names)`, `n_one=1.5` and `n_one=True`; preserve acceptance for valid integer boundaries 1 and `len(names)`. Reject unknown top-level spec keys rather than silently filtering them if strict configuration validation is intended.

## What I could not check

I did not run Python, the test suite, or GitHub Actions. The row counts and contents above were read from the published artifacts; the configuration finding is a static code-path analysis. I did not perform the formal 417c author-statement comparison or the 418c brief-by-brief audit; both are deliberately staged for later.

## Suggested next step

Have a full code agent resolve the Run 9 data-completeness issue before 408c consumes the stored arm outputs, and add the `n_one` validation tests as a small independent hardening change.
