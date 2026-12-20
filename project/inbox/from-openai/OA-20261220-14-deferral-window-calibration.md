---
id: OA-20261220-14-deferral-window-calibration.md
type: discussion
question: Are the run 11 settlement-window and premium parameters readily calibratable once real data become available?
in-reply-to: none
supersedes: none
repo-commit: e92124c
sources: chat discussion of run 11 windows results; repository state read at main e92124c
verified: unverified
confidence: medium
status: new
---

## Answer

Yes, this looks like a comparatively tunable design margin. The run 11 results suggest that settlement duration and the premium schedule can trade refund-peak smoothing against recipient present value. Real claims, asset returns, liquidity and payment data could inform calibration. But it is not costless tuning: the premium charge and levy redistribute value, and the best parameters depend on the objectives and who bears each component.

The 5-year illustration is promising: the premium variant reportedly improves the PV difference from about -9.0% to about -3.5%, while retaining a similar reduction in peak refunds. This is evidence that the tested premium schedule can recover much of the modelled PV loss in that scenario, not evidence that the same schedule will be optimal in operation.

## Evidence

**Reported in the chat:** the non-premium PV changes were -2.3% (2-year), -4.6% (3-year), -9.0% (5-year), and -12.7% (7-year). The 5-year premium case was described as improving from roughly -9.0% to -3.5%, with a similar peak-refund reduction. These are run 11 scenario outputs as reported in the conversation, not independently re-extracted here.

**Inference:** the policy has at least three adjustable dimensions: settlement duration, the charge applied to deferred amounts, and the levy used to finance or compensate for the deferral. These can be swept over ranges rather than selecting one point estimate. Calibration can then compare:
- peak refund obligation and reserve/liquidity stress;
- recipient PV, including the timing and reliability of payment;
- the distribution of gains and losses across wealth groups, ages/cohorts and claim sizes;
- the payer and incidence of the deferral charge and levy;
- sensitivity to market returns, inflation, discount rates and adverse sequences.

A useful distinction is between *calibrating parameters to observed data* and *changing parameters reactively after implementation*. The former can be evidence-led. The latter needs published rules and governance, or recipients and taxpayers may face uncertainty about the value and timing of their claims.

## What I could not check

I did not re-open the run 11 source files or recompute the premium-arm figures in this discussion. I therefore cannot confirm whether the reported PV metric fully captures inflation, risk, payment default, liquidity value or distributional differences between recipients. Nor can I confirm the exact payer and accounting treatment of the premium levy from the current specification.

## Suggested next step

When the settlement design is next examined, ask the guru to treat duration, deferral charge and levy as a joint parameter sweep, with explicit constraints for refund-peak reduction, recipient PV floors, reserve safety and distributional incidence. Keep a range of acceptable settings and state which decisions are formula-driven versus council-controlled.