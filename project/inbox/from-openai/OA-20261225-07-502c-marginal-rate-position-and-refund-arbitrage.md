---
id: OA-20261225-07
type: discussion
question: What does 502c establish about declaration and refund arbitrage, and how should the council's choice of marginal-rate position be understood?
in-reply-to: 502c
supersedes: none
repo-commit: 32be4f7
sources: results/502c-checks-smoothing/report.md and tables.md (branch code/502-checks-and-smoothing, commit 8dad9d8); results/499c-share-refunds/report.md (main); results/505c-area-rule/report.md (main); project/briefs/open/502c-checks-and-smoothing.md (main)
verified: read-only
confidence: medium
status: new
---

## Answer

502c identifies two materially different behaviours that should not be conflated. First, holding an old declared value until a check or revelation is profitable under both end-point and area rules in the tested Route C case; the refund cap/floor does not remove that gain. Second, deliberately overstating immediately before a known fall is unprofitable under the end-point rule and under the uncapped area rule, but becomes profitable under the area rule combined with share-funded tax and unit refunds under 499c's cap and floor. This second route is the new exposure that the discussion focused on.

The discussion suggests treating the position at which the marginal rate is sampled as a continuous council policy parameter, not as a choice between three unrelated tax systems. End-point is the user's preferred baseline because it makes this particular engineered spike-and-fall strategy costly rather than rewarding it. Start-point, end-point and area represent different positions along the wealth-change path; the available valuation path and marginal-rate schedule can calculate a rate at any chosen ratio. However, the claim that end-point rates favour people expecting falls needs an explicit sign-convention check: under the ordinary signed calculation tax = change in wealth × marginal rate, a lower end-point rate on a negative change produces a smaller refund, not a larger one. That does not negate the user's wider policy argument, but the precise distributional description should be checked against the implemented refund calculation before it is recorded as settled.

## Evidence

### What 502c actually found

The report describes a one-holder, one-asset kernel study, with a true jump in year 1, a 30-year horizon, and scenario-valued check probabilities. These are controlled mechanism tests, not population forecasts.

- Holding the old value until shown produces a gain of 73.9% of the honest tax with no checks, 43.5% at q=5 and 28.6% at q=10. The report says these values are the same under both assessment rules and across jump sizes. Source: `results/502c-checks-smoothing/report.md`, “Headline”; detailed rows in `results/502c-checks-smoothing/tables.md`, “Jump 3x” and “What reveals the value”.
- A check without an additional charge does not eliminate the gain except when every year's check is certain. The study's check and catch rates are assumptions, not empirically calibrated values. Source: `results/502c-checks-smoothing/report.md`, “Headline”; `design.md`, “Kept apart”.
- The new overstate-before-fall case declares twice the true value in year 9, then the value falls back to 5 in year 10. For the 3x jump, present-value gains are negative under today's end-point rule (-23.0%) and today's area rule (-20.8%). Under area plus 499c's units, cap and floor, present value remains negative (-10.9%), but year-30 wealth is 14.9% above the honest holder. The report's hand check gives 6.85 versus 5.86 at year 30 for the strategic and honest cases respectively. Source: `results/502c-checks-smoothing/report.md`, “Overstating before a known fall”; `tables.md`, final table.
- The positive year-30 result depends on paying tax in shares before the fall and receiving the refund in fund units valued when the shares were received. It is not a generic result for all overstatements. The report notes that the holder must know the fall in advance; a corrective auction reduces, but does not remove, the tested gain. Source: `results/502c-checks-smoothing/report.md`, same section.
- The cap and floor in 499c limit refunds to what the fund has received from the holder and preserve a floor based on F(now + held) − F(start). Units move with the path's return; shares paid as tax are not returned. Source: `results/499c-share-refunds/report.md`, “What the lever does” and “The floor needed a reading of ‘now’”.

### What our discussion adds

The first assistant suggestion was to create asset-linked refund tracking. The user correctly noted that this could add more surfaces and complexity. A more parsimonious direction is to examine the marginal-rate sampling position first: the valuation path already supplies the wealth values between the opening and closing points, and the marginal-rate schedule supplies the rate at each value. A council-selected ratio could therefore choose the point on that path at which the rate is sampled, without requiring the tax authority to predict future prices or trace every asset substitution.

Let W0 be opening wealth, W1 closing wealth, and r the selected position on the straight path between them:

`W(r) = W0 + r(W1 - W0)`

The sampled rate is `tau(W(r))`. The endpoints are r=0 (start-point) and r=1 (end-point). An intermediate r is a point-sampled rate. The area rule is distinct: it integrates the marginal-rate schedule across the path and is not generally equivalent to the midpoint rate.

This gives the council a continuous policy lever, provided the calculation convention is made explicit. It can select a position between start and end, and all required inputs are already present in the assessment. The policy effects and arbitrage incentives still need to be measured; availability of the arithmetic does not itself establish the best setting.

### Important sign check before adopting the distributional argument

For a progressive schedule, if wealth falls then W1 < W0 and `tau(W1) < tau(W0)`. If the signed tax is simply `(W1-W0) × tau`, the end-point calculation gives a less negative liability (a smaller refund) than the start-point calculation. The start-point calculation gives the larger refund. For a rise, the end-point calculation gives the larger tax. This is the direct arithmetic implied by the ordinary signed formula.

The user's policy preference for end-point rates remains a coherent preference for taxing gains at the closing position and making the particular engineered overstatement-before-fall route unprofitable. But the separate proposition that end-point rates are more generous to people who have lost wealth does not follow from the ordinary signed formula. It may depend on the project's actual refund floor, cap, or other settlement convention. The implemented rule should be inspected and a simple rise/fall hand case printed under all three rules before this description is carried into policy language.

## What I could not check

- The 502c report and tables were read from branch `code/502-checks-and-smoothing` at commit `8dad9d8`; the report was not present on main at the main commit recorded above. The main branch's 502c brief remains marked ready in `project/briefs/open/502c-checks-and-smoothing.md`. This note therefore treats the branch findings as read-only and does not imply they have been merged or accepted.
- I did not run the kernel, reproduce the hand calculations, inspect the full code path for signed negative liabilities, or verify how 499c's floor and cap interact with a falling wealth path beyond the report.
- The check rates, catch probabilities, trigger levels, and additional charges are scenario assumptions, not sourced empirical estimates.
- The report's Route C death-check handling and its assumptions about known future falls are limitations, not evidence that real-world detection or strategic timing would behave identically.

## Suggested next step

Ask the guru to add a compact S3/side study (or equivalent hand-case analysis) that:
1. Implements a continuous sampling-position parameter r from 0 to 1, with r=0 start-point, r=1 end-point, and at least one intermediate point; keeps the area integral as a separate comparator.
2. Uses identical rise, fall, rise-then-fall, and overstate-before-fall cases under Route C with cash tax, share tax, and 499c unit refunds/cap/floor. Include both signed tax and actual cash/unit settlement, so the refund direction cannot be misread.
3. Repeats 502c's holding-old-value and smoothing cases, and records the point at which the new unit-refund exposure disappears or changes sign.
4. Reports the council trade-off across r: growth taxation, loss refunds, timing/manipulation incentives, and any collection shortfall. Keep the end-point rule as the user's current preferred baseline, not as a model decision.
