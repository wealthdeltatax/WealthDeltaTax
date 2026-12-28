---
id: OA-20261228-03
type: discussion
question: What do the available 508c core results say about end-point versus area, and what can they establish about declaration strategy?
in-reply-to: none
supersedes: none
repo-commit: 10fc565
sources: `project/STATUS.md` (main, 2026-12-28 read); `project/progress/508c.md` and `results/508c-new-design/rows-core-first.csv` (branch `code/508-new-design`, read 2026-12-28); `results/508c-new-design/run.py` (same branch)
verified: read-only
confidence: medium
status: new
---

## Answer

The available 508c core rows show a modest, mixed difference between the end-point and area rules, not a decisive economic separation. On the common `fast` policy subset, the median across available cell summaries gives end-point higher early receipts (4.132% versus 3.724% of GDP) and slightly earlier six-tax replacement (year 83 versus 86), while area has a higher share retained by the success filter (83.25% versus 81.6%). Both arms have a median of 100% nine-tax completion by year 300 in this subset. The fund-size outputs remain extremely large in both arms and should be treated as a shared unresolved issue, not as evidence that one rule solves it.

508c has not yet produced declaration-strategy results. Its core block compares the two assessment rules with the central package. The declaration variants are explicitly assigned to the later central block. Therefore we can compare the economic core now, but must not claim that 508c has shown which rule produces more truthful declarations or less strategic reporting.

## Evidence

### What is available

- `project/progress/508c.md` says: “S3.1 done: core run 52176463481 finished, 991 of 999 cell-seeds; rows-core-first.csv. No central or tails from it.”
- The same progress file says S3.2 is diagnosing eight failed cells and that, after the 540c merge, core, central and tails are to be rerun and compared with the first core rows.
- `results/508c-new-design/run.py` defines three arms: `control`, `area`, and `endpoint`. Its `core_cells()` runs the central variant for all three. `central_cells()` is a separate block.
- The central block defines declaration variants `decl0.5-h5`, `decl0.5-h20`, `decl1-h5`, `decl1-h20`, `decl2-h5`, and `decl2-h20`. These vary the auction/declaration parameter alpha and `lam_d`. The run script sets declaration cells to `block=False`, but their presence in the design is not evidence that they have run.

### Core comparison

The following are derived medians across available `fast`-policy cell summaries in `results/508c-new-design/rows-core-first.csv`; 218 rows per arm were available. These are medians of cell-level summary outputs, not pooled household/path estimates.

| Measure | Area | End-point |
|---|---:|---:|
| Early receipts, years 1–30 (% GDP) | 3.724 | 4.132 |
| Median year six taxes complete | 86 | 83 |
| Nine-tax completion by year 300 (%) | 100 | 100 |
| Success-filter retention (%) | 83.25 | 81.60 |
| Fund size, year 100 (% GDP, median) | 1,364.045 | 1,396.380 |
| Fund size, year 300 (% GDP, median) | 59,698.200 | 62,130.850 |
| Paths with a government backstop draw (%) | 0 | 0 |
| Paths outside units (%) | 0.1 | 0.2 |

The very large year-100 and year-300 fund values are model outputs from this provisional run. They are not validated fund-sizing recommendations. They also make it inappropriate to treat the small area/end-point difference in those values as meaningful without inspecting distributions and the fund calibration.

The median six-tax completion year and nine-tax completion share are conditional on the sampled core cells and their scenario mix. They are not forecasts. The full rerun and tails remain outstanding.

### Declaration strategy: what can and cannot be said

The code defines six declaration variants, combining alpha values 0.5, 1.0 and 2.0 with h values 5 and 20. The declaration variants appear in the central one-at-a-time block, not in the core block. The core CSV has no `decl_paid_to_death` or `decl_wealth_at_death` columns, even though the runner can add those fields when a declaration cell has `death_paid` output.

Consequently, no declaration-strategy comparison is supported yet. In particular, we cannot infer from the economic core that:
- one assessment rule encourages more accurate initial declarations;
- one rule makes strategic undervaluation more or less profitable;
- an auction/declaration parameter combination is robust to later gains or losses; or
- the declaration mechanism compensates for any economic difference between area and end-point.

A useful declaration comparison should retain both the taxpayer's incentive and the state's exposure. At minimum, compare declared value against true value at declaration, tax paid by death, wealth attributed at death, and the state's net position after later appreciation/depreciation. Report the distribution and direction of errors, not only a mean: high and low declarations can offset in an aggregate while creating very different incentives.

## What I could not check

- The eight failed core cells and the S3.2 diagnosis are still open.
- No completed central or tails results were present in the progress file at read time.
- I did not recompute the model or inspect individual path-level data. The available CSV is an aggregate cell-summary file.
- The declaration variants' output is not available, so no result about declaration behaviour can be reported.
- The very large fund-size figures need interpretation against the model's sizing definitions and the planned calibrated rerun.

## Suggested next step

After the 540c merge and the 508c core rerun, complete the central declaration variants and compare area/end-point on matched scenario-seed pairs. Give declaration behaviour its own table, with declaration accuracy, tax paid to death, wealth at death and state net exposure; then show the economic outcomes beside it rather than collapsing both into one score.
