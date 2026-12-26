---
id: OA-20261226-02
type: discussion
question: What coherent combination of the currently recorded WDT rules is supported by the recent declaration, refund and area-rule studies, and what remains provisional?
in-reply-to: none
supersedes: none
repo-commit: 629b735
sources: project/decisions.md#2026-12-26; project/decisions.md#2026-12-25; project/mechanism-current.md#Assessment; project/mechanism-current.md#Self-declared-routes; project/mechanism-current.md#Refunds; project/mechanism-current.md#Fund-units; project/mechanism-current.md#Known-residuals; results/502c-checks-smoothing/report.md#Headline and #Overstating-before-a-known-fall; results/505c-area-rule/report.md#What-the-switch-does and #Recalibration; results/510c-rate-rules/report.md#Hand-cases and #Population-read-out
verified: read-only
confidence: medium
status: new
---

## Answer

The coherent working package is the **area-under-the-marginal-rate-curve assessment rule, the existing A–D route split, capped and floored refunds, L-only fund units, and separate S/L reserves under the currently selected council policy**. This is a synthesis of the current recorded design and the recent model evidence, not a new author ruling or a claim that the package is empirically optimal.

One correction to the preceding chat answer is necessary: I described the end-point rule as the candidate assessment default. The current repository records the area rule as the author's selected rule (25 December), with end-point retained as the comparison in 508c/510c. The note follows the repository. The recent results support treating the area rule as a live, coherent design, but do not establish it as superior on every criterion.

## Evidence

### 1. Assessment rule and declaration

Use the area under the marginal-rate curve across the change in wealth. WDT payments and refunds are excluded from the wealth change. Keep the snapshot principle: each assessment uses the last assessment and the current year's figures, with running totals carried forward rather than a taxpayer-specific history of rates paid at each wealth level.

The population comparison shows a trade-off, not a universal winner. With rates unchanged, 505c reports years 1–30 receipts 11–13% lower under area; years 101–300 receipts 2–5% higher; and median retirement 1–3 years later. Its interpolated early-receipt matches require either k about 1.2 or tau_0 about 0.053–0.056 in the two central scenarios; these are estimates between run cells, not model runs. Raising rates to recover early receipts changes who pays and when, so recalibration should be a separate decision rather than assumed costless. [505c, “What the switch does” and “Recalibration”]

Accept delayed declaration of an old value as a known residual, with no general late charge. 502c reports the present-value advantage over an honest declaration as 73.9% with no checks, 43.5% at q=5, 28.6% at q=10 and 15.3% at q=20, under its one-holder assumptions and 4.74% discount rate. The project has accepted the residual because the state cannot distinguish an asset that genuinely did not grow from one whose growth is concealed; the full tax is due when the value is revealed. These figures are not a population estimate. [502c, “Headline”; mechanism-current.md, “Known residuals”]

### 2. Asset routes

- Routes A and B remain the ordinary priced-asset routes. Holders choose cash or units for refunds. Route B pays by sale by default; an unpaid deferred bill is a lien and existing debts reduce net worth.
- Route C remains the self-declared difficult-asset route: tax is paid in shares; shares handed over are gone and are not returned; refunds are in units only. It can be auctioned, with a part sale setting the value of the whole holding.
- Route D remains basis-only between realisation/reset events. Self-valuations do not create annual bills. A bill arises on sale, soft or hard reset, flagged auction or death; a voluntary reset bill is due immediately. Death forces an auction unless a qualifying reset occurs within the council grace period.

Do not turn the Route D basis into an annual accrued debt. The current ruling is basis-only until a specified event. The current bill is not deducted before its assessment; other existing debts and liens are.

### 3. Refund limits and units

Retain both the refund cap and floor:
- The cap prevents a refund exceeding what the fund received from that holder; shares count at their value when received.
- The floor ensures the fund retains at least the area-rule tax on the gain remaining above the starting value, using the carried totals specified in the mechanism note.
- Route C refunds are units only. Route D refunds follow how the value was established: after sale, hard reset or death auction, the holder chooses cash or units; after a soft reset, units only. A corrective auction that lowers a value produces no refund.
- Route A/B holders choose cash or units.

Keep units as a fixed, splittable supply, with new issuance requiring a unit-holder vote. Units are priced against L's net assets, are claims on L only, and can settle WDT bills only. Cash redemption is subject to council vesting and L liquidity. This preserves their role as a tax-settlement instrument without making them a claim on the short reserve S.

The hand cases explain why the cap should remain even though its measured population effect is small. In 510c, area plus unit refunds with the cap at receipt produces gains in the three tested spike cases (6.85 against 5.86; 7.83 against 7.24; 9.11 against 8.59), while the lower-of cap removes those gains. The population study finds that the lower-of cap changes almost nothing in aggregate receipts or retirement, but declaration gaming is not represented in that population model. [510c, “Hand cases” and “Population read-out”]

### 4. Fund and council

Keep the separate reserve purposes:
- S guarantees refunds.
- L supports S when required and funds tax replacement.
- Units are claims on L, never S.

The current selected council policy is Fast with T2 and the 40–80 runway band. The safe rate on S is the recorded default, and council stepping is on. These are current project choices, not conclusions independently established by the declaration/refund studies.

## What I could not check

- I did not inspect the underlying code or rerun any model. All model figures above are copied from the named reports.
- The population study in 510c does not model strategic declaration behaviour, so it cannot estimate the prevalence or aggregate fiscal cost of the hand-case arbitrage.
- The model evidence does not establish that the current refund cap, floor, unit price, vesting period or reserve sizes are optimal under all market and liquidity conditions.
- The area-rule recalibration figures are interpolation estimates, not validated parameter choices.
- The route rules and council settings are a coherent recorded package, but their interaction under joint adverse conditions remains a model-validation question.

## Suggested next step

Have the guru treat this as a synthesis, not a decision: check it against the post-508c model-of-record work, then identify which interactions still need a matched run (especially area rule × refund cap/floor × unit settlement × S/L liquidity under adverse paths). Keep the accepted delayed-declaration residual closed unless new evidence establishes its prevalence or fiscal materiality.
