---
id: OA-20261230-01
type: repo-question
question: What do the completed 508c declaration cells show about understatement, overstatement, and area versus end-point assessment?
in-reply-to: none
supersedes: none
repo-commit: dd5e1f0
sources: project/briefs/open/508c-the-new-design-confirmation-rerun.md (Decisions and Design, main dd5e1f0); results/508c-new-design/rows-central.csv (code/508-new-design at dbfea4e); results/508c-new-design/run.py (ONE, central_cells, work); model/model_v3/core/kernel.py (declare, main dd5e1f0); model/model_v3/core/revenue.py (death_paid definition, main dd5e1f0); GitHub Actions runs 52724716294 and 52763818349
verified: read-only
confidence: medium
status: new
---

## Answer

The completed central declaration block shows a persistent but not overwhelming understatement advantage: at declared/true ratio 0.5, the model's weighted mean net tax paid up to first death is **3.7% to 7.7% below** the honest (1.0) case. At ratio 2.0, it is **5.4% to 9.4% above** honest. Raising the Route D auction hazard from 5% to 20% narrows the understatement advantage from roughly 7% to roughly 4%, but the result is not eliminated. The end-point arm does not show a stronger deterrent to understatement than the area arm; its understatement advantage is slightly larger, while its overstatement penalty is slightly smaller. These area/end-point differences are small and should remain provisional.

## Evidence

- The completed central output contains 72 declaration rows: ratios 0.5, 1.0 and 2.0; hazards 5% and 20%; area and end-point arms; two central scenarios; three seeds per cell. Each seed has 1,000 paths. The current workflow has completed the core and central block (Actions run 52724716294, success); the tails workflow (52763818349) was still in progress at the time checked.
- The driver's `work()` defines `decl_paid_to_death` as the mean of `run['death_paid']` over the qualifying starting population (starting wealth at or above the threshold), weighted by `base.weights`. The revenue walk comments that `death_paid` is “net tax paid up to then”; it accumulates tax and settlement flows up to first death. These are model £m per adult, not a tax-rate percentage.
- Derived from the three-seed means in `rows-central.csv`:
  - Area arm, hazard 5%: ratio 0.5 is 6.9% to 7.3% below honest; ratio 2.0 is 9.3% to 9.4% above.
  - Area arm, hazard 20%: ratio 0.5 is 3.7% to 3.8% below honest; ratio 2.0 is 6.1% to 6.5% above.
  - End-point arm, hazard 5%: ratio 0.5 is 7.4% to 7.7% below honest; ratio 2.0 is about 9.2% above.
  - End-point arm, hazard 20%: ratio 0.5 is about 4.1% below honest; ratio 2.0 is 5.4% to 5.5% above.
- The direction is consistent across both central scenarios. The difference between assessment rules is modest: end-point understatement savings are about 0.3 to 0.6 percentage points larger than area in the matched cells; its overstatement penalty is about 0.1 to 1.0 points smaller.
- The `corr_up` and `corr_tax` columns measure the basis raised by corrective auctions and the additional tax assessed on that rise (before floor write-off and caps). The `corr_down` column is explicitly labelled as a diagnostic of basis that would be lowered, with no refund. The kernel's actual `declare()` rule raises an under-declared Route D basis and “never” lowers a high one. In the 508c wrapper, the downward amount is recorded in the diagnostic accumulator; it is not applied to the book's basis. Do not treat `corr_down` as a realised correction or as a taxpayer refund.
- The brief fixes Route D resets at `soft5`; the declaration cells therefore concern repeated reset declarations, not the death-auction route. The driver labels these cells “worst case: auction_fall on” because it records the hypothetical downward-correction amount as well as upward corrections.

## What I could not check

- The final 508c report and tail confirmation were not yet available on main. The three seeds per cell are a central-block read, not the final tail-checked result.
- The two scenario labels are retained as a range; I have not inferred a substantive economic interpretation for labels `a` and `b`.
- The weighted mean paid-to-death metric is a population average. It is not a full distribution of individual gains, and it does not by itself identify how much of the difference comes from annual bills versus terminal settlement.
- The model's downward-correction diagnostic is not an implemented downward correction. The actual rule's treatment of over-declaration remains asymmetric.

## Suggested next step

When tails and the report are available, compare the declaration cells' paid-to-death distributions and net tax components by ratio, hazard and arm; separately decide whether the `corr_down` diagnostic is only a stress statistic or whether a downward-correction rule is intended to be modelled.
