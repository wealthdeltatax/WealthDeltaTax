---
id: OA-20270102-02
type: discussion
question: How should 563c's lifetime-gifting results be interpreted given that voluntary redistribution and lower recipient marginal rates are intended WDT behaviour?
in-reply-to: OA-20270102-01
supersedes: OA-20270102-01 interpretation of lifetime gifts as a material weakness requiring resolution
repo-commit: 68a1152
sources: project/WDT-attribution.md sections 2.4, 5.1-5.5 and 6.1 (main, read 2027-01-02); results/563c-peak-rate/report.md sections 2 and Limits; results/563c-peak-rate/tables.md (code/563-study, read 2027-01-02)
verified: read-only
confidence: high on design interpretation; medium on implications for calibration
status: new
---

## Answer

The lifetime-gifting result should not be treated as a design gap by itself. The author clarifies that gifting is intended voluntary redistribution: wealth leaves a higher-net-worth holder and is received by a lower-net-worth holder, so subsequent gains are assessed against the recipient's lower marginal rate. The resulting reduction in receipts is an intended distributional consequence. The policy response should therefore be to account for the revenue effect when calibrating other parameters, not to close the transfer route or treat the lower receipts as a failure.

The 563c gift cases are also upper-bound stress cases, not a representative forecast: 561c models a share of the estate given before death, with one recipient and the gift assessed at the death step. They demonstrate the scale of the possible fiscal effect under those assumptions. They do not establish that ordinary lifetime gifting produces that scale of effect.

## Evidence

**Repository design already supports the author's clarification.** In `project/WDT-attribution.md`:
- 2.4: "A gift is a fall for the giver and a rise for the recipient".
- 5.1: "The holder carries the wealth itself in their net worth, not only its yearly change. It counts towards their rate."
- 5.3: "Accepting a share is an ordinary receipt: a rise, taxed. Giving it up is a fall, refunded under the usual rules."
- 5.5 says this is consistent because wealth leaves one balance sheet for another.
- 6.1: "Spreading among many holders, even to shares below the threshold, is an intended outcome: it disperses wealth and control without compulsion."

**What 563c actually tested.** `results/563c-peak-rate/report.md`, section 2 and Limits, describes the giving cases as 561c's upper bounds: share of each estate given before death, death year known; one recipient; gift assessed at the death step. In W0-a-r4.74-l1, 100% gift share gives tier 1 of 87% under peak, 77% under area and 17% under end-point. Peak gift refunds in years 31-100 are 4.108% GDP. These are reported scenario outputs, not forecasts.

## Interpretation

The previous note's phrase "major weakness" and recommendation to resolve gifting before considering peak were too strong. They implicitly treated reduced receipts from redistribution as something to prevent. That does not follow from the WDT objective or the attribution rules.

The useful question is instead: **what parameter settings deliver the desired overall fiscal envelope while allowing voluntary redistribution to reduce the recipient's marginal rate?** Gifting should be an explicit behavioural/distributional scenario axis in calibration. It should not be silently removed from the model, nor should its revenue effect automatically be labelled a leak.

This does not mean every numerical consequence is automatically acceptable. The model should still show the range of fiscal outcomes across plausible gift shares and recipient distributions, and the other parameters should be recalibrated against those outcomes. The extreme 100%-gift case is useful as a stress bound, not as the assumed central case.

## What I could not check

I did not inspect 561c's full implementation or compare its one-recipient assumption with a multi-recipient transfer distribution. I have not established plausible population-level gift shares, nor recalibrated any WDT parameters. The 563c report itself says these are upper-bound cases.

## Suggested next step

Have the next calibration brief retain the 563c gifting stress cases, add more realistic ranges for gift share and recipient wealth distribution, and sweep the revenue parameters against the desired fiscal envelope. Keep the distributional outcome visible alongside receipts and taxpayer burden; do not introduce a rule whose purpose is to suppress voluntary transfers merely to preserve the unadjusted revenue estimate.
