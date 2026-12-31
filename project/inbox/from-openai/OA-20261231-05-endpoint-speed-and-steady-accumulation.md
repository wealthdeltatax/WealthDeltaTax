---
id: OA-20261231-05
type: discussion
question: Does the end-point rule provide a simple speed-sensitive incentive that could favour steady accumulation over concentrated gains and speculative windfalls?
in-reply-to: OA-20261231-04
supersedes: none
repo-commit: 329f3dd
sources: project/WDT.md (3.4, 3.7, 5.1, 5.4); project/decisions.md (2026-12-29, “How a correction is taxed”)
verified: read-only
confidence: medium
status: new
---

## Answer

End-point is a coherent choice if the intended signal is that a large increase within an assessment window should face the marginal rate at the wealth position it creates, rather than having the increase spread across all the lower rates it passed through. This is a simple, legible incentive and fits the author's preference for rewarding steady accumulation over sharp redistribution. It could make concentrated windfalls and some high-variance strategies less attractive relative to a sequence of smaller gains.

There is an important precision: end-point is not an annualised speed tax. It does not measure the path inside a window. For the same opening and closing net worth in the same window, it gives the same result regardless of whether the gain arrived steadily or in one sudden jump. The speed-sensitive effect arises when gains are spread across multiple assessment windows rather than concentrated into one, and is therefore relative to the chosen assessment cadence. The available 1, 2, 3, 5 and 7-year windows, plus the fund-return interest on delayed bills and refunds, matter to the strength of the signal.

## Evidence

### What the rule actually calculates

project/WDT.md 3.4 leaves open two methods:
- Area: the area under the marginal-rate curve between old and new net worth.
- End-point: the whole change at the new wealth's rate.

The same section says area brings an honest round trip back to where it started, while end-point keeps qualities the author values. Section 3.7 says the household chooses a 1, 2, 3, 5 or 7-year window, annual by default; the change is assessed and settled at its end, at the rate read there. A longer window carries interest at the fund's return on delayed bills and refunds, with no extra levy.

**Inference:** End-point taxes a concentrated rise at the higher marginal rate associated with the resulting wealth level. If a comparable rise is instead assessed as several smaller annual rises, earlier increments are assessed at lower wealth levels. That creates a relative advantage for gradual accumulation, provided the comparison uses the same underlying economic return and accounts for compounding, refunds and window interest.

**Limit:** If two paths have the same opening and closing net worth within one assessment window, the end-point formula cannot distinguish their intra-window paths. It is not a continuous-time measure of speed.

### Speculation and volatility

project/WDT.md 5.1 refunds falls subject to the cap, floor and route rules. Section 5.4 defines the floor using the area under the marginal-rate curve. The document's description of area explicitly values the property that an honest round trip returns to its starting point.

**Inference:** End-point may impose a stronger charge on a large upward move that is later reversed than area does, especially where the upward move is assessed in one window and the later fall in another. This could reduce the relative attractiveness of gambles whose upside is concentrated and whose downside arrives later. It is not a general tax on risk: the result depends on the timing of the rise and fall, the refund cap and floor, asset route, and assessment window. Nor does it distinguish productive investment from speculation.

### Simplicity and social signal

The end-point rule is simpler to explain: the whole change is rated at the marginal rate of the wealth position reached. It avoids a separate definition of speculation, a holding-period penalty, or an assessment of taxpayer intent. This fits project/WDT.md 2.1, which says the calculation is mechanical and reads no intent, and 2.3, which says no one way of declaring should win across holdings and futures.

The broader claim that this will shift social preferences towards long-term, steady accumulation is a plausible behavioural hypothesis, not a result established by the current declaration studies. It should be framed as a direction of incentive, not a guaranteed cultural outcome.

## What I could not check

- I did not inspect the current model code or calculate matched steady-growth and jump-growth paths.
- The current declaration-strategy studies do not isolate this social or investment-behaviour effect.
- The net incentive depends on the assessment window chosen, return timing, route-specific realisation rules, refund constraints and the fund-return interest on delayed settlement.
- No evidence here establishes that the rule increases productive long-term investment or reduces socially wasteful speculation in aggregate.

## Suggested next step

No additional rule is needed to express the author's preference. If a minimal validation is wanted, ask the guru for a matched-path comparison: identical start and end wealth and identical total market return, but one path with steady annual gains and another with a concentrated jump (plus a jump-and-reversal case), across the 1-, 3- and 7-year windows under area and end-point. Report lifetime tax and refunds, present value, end wealth and sensitivity to the refund floor/cap. This tests the incentive without adding a new policy lever or a behavioural classification system.
