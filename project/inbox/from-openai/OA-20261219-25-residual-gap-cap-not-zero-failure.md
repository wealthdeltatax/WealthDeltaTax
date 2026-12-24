---
id: OA-20261219-25
type: discussion
question: Should the residual replacement-gap investigation define the fund cap without requiring the fund to survive every simulated path?
in-reply-to: none
supersedes: none
repo-commit: f205860
sources: model-specs/fund-size-rule.md (The target; The commitment base); model-specs/fund-cap.md (Rule; The GDP form and the council); results/436c-fund-rules/report.md (sections 5, 6 and 10), all read 2026-12-19
verified: read-only
confidence: high
status: new
---

## Answer

Yes. The investigation's purpose is to establish a defensible upper cap for the fund from the residual tax-replacement gap, not to find a fund size that prevents failure in every simulation. The WDT and fund may still fail on some paths. That is an outcome to measure and disclose, not a reason to keep raising the cap until the failure rate reaches zero.

The cap should represent the amount of capital reasonably justified by the replacement obligation that WDT receipts do not already meet, plus a stated safety margin. Once the fund reaches that cap, excess accumulation can be made available to the council's permitted release mechanism, subject to the existing refund and reserve protections. This is a cap on accumulation, not a guarantee of success.

## Evidence

The author's clarification in chat (2026-12-19): the investigation is intended to define the cap; the fund and WDT can still fail in simulations, and that is not itself a problem.

The existing 436c report defines the combined-funding identity as:

`T + pF >= D`

where T is M1a + M1b less cost paid, D is receipts of taxes already retired, and p is the sustainable distribution rate. It reports the break-even fund as:

`F* = max(D - T, 0) / p`

The report explicitly says this is a map, not a selected rule. It also distinguishes p = r - g from p = r, with materially different coverage results. Source: `results/436c-fund-rules/report.md`, section 5 (read-only, main commit `f205860`).

The current actuarial sizing specification's replacement-commitment term is `max(D - take, 0) / max(r - g, 0.01)`; the full target also includes accrued refund provisions, liquidity and joint-stress capital. Its tested rule failed the replacement promise on nearly all paths at some commitment bases, but that is evidence against that particular rule and commitment base, not proof that the fund must be enlarged until all paths pass. Source: `model-specs/fund-size-rule.md` and the 436c history in `project/STATUS.md` (read-only, main commit `f205860`).

The fund-cap specification already treats a cap as a limit on excess L, with S and the promise-cover floor protected. The GDP-form cap can operate with council control; excess release is an additional source of replacement, and reversal years skip release. Source: `model-specs/fund-cap.md`, sections “Rule” and “The GDP form and the council” (read-only, main commit `f205860`).

## What I could not check

I have not checked a new simulation or a proposed numerical cap. The current 436c map has no shock scenario and holds the asset base constant; its report itself lists these as limitations. The sustainable distribution rate, treatment of costs, safety margin and exact boundary between protected reserves and releasable capital remain design choices to investigate.

## Suggested next step

Extend 436c as a cap-calibration study, not as another zero-failure sizing exercise. For each path and year, calculate the residual replacement gap `max(D - T, 0)`, convert it to required replacement capital under a range of sustainable distribution assumptions, and test a range of explicit safety margins. Define the total cap transparently as protected refund/liquidity/stress reserves plus the capped replacement-capital allowance, unless the waterfall demonstrates that some components can safely overlap.

Report fund/GDP, cap binding, replacement progress, refund failures, replacement failures and the distribution of failure paths. Do not select a central margin before the sensitivity and joint-stress results. Do not increase the cap solely to eliminate all simulated failures. The output should identify a defensible cap range and show the residual risk accepted at each point.
