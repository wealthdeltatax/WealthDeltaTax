---
id: OA-20261218-10
type: hypothesis
question: Can taxpayer-elected assessment windows materially reduce WDT refund-liquidity stress and SWF reserve requirements?
in-reply-to: none
supersedes: none
repo-commit: 91c9780
sources: papers/legacy/5_Valuing_Wealth.md (VAL §3.1–3.2 and §4.4); papers/legacy/1_Wealth_Delta_Tax_Whitepaper.md (glossary: Delta base; current main commit 91c9780, read 2026-12-18); papers/legacy/7_Constitutional_Governance.md (GOV glossary: SWF Refund Reserve, SWF Custodian, Governing Council; current main commit 91c9780, read 2026-12-18)
verified: read-only
confidence: medium
status: new
---

## Answer

Assessment windows are a plausible additional shock absorber for the WDT, and their possible effect on refund liquidity and reserve sizing deserves an explicit model study. They do more than move a single annual payment date: a multi-year window measures the net wealth change across the elected interval, so intermediate gains and losses can offset before formal assessment. Different window lengths and staggered assessment cycles may also spread settlement events across the population. However, the mechanism's net effect on SWF solvency is not established. Longer windows defer tax receipts as well as refunds, and a reduction in near-term refund payments can be a timing effect rather than a reduction in the ultimate economic liability.

## Evidence

### What the papers specify

- VAL §3.1 separates mandatory annual reporting from formal assessment and settlement at the end of the elected window. Annual reports cover ownership, estimated current values, material value changes, acquisitions and disposals, financing events, and beneficial-ownership changes. The paper describes annual reporting as the primary fraud-detection and ownership-tracking instrument.
- VAL §3.2 offers windows of **1, 2, 3, 5, or 7 years**. The election applies to the taxpayer's whole portfolio, is fixed for an election period, and can be changed at the end of a cycle subject to a minimum holding period. The paper says multi-year intervals stagger assessment events across the population and reduce synchronised demand on valuation capacity and distortions in illiquid-asset markets. It also says the state prefers annual assessment; longer windows are offered, not promoted.
- VAL §3.2 explicitly excludes Route D from the ordinary window operation: Route D assets do not accrue periodic liabilities during the holding period, although annual reporting continues. The elected window governs formal assessment and settlement for the other assets.
- The White Paper glossary defines the **Delta base** as the change measured across the taxpayer-elected assessment window, rather than a single year's raw change. It also describes the assessment-window premium as compensating for timing and flexibility. VAL §3.1 states that, if the premium compensates for timing, the total economic outcome is equivalent to annual formal assessment.
- GOV's glossary describes the SWF Refund Reserve (SRR) as ring-fenced for refund liabilities and records a working capitalisation ratio of 2.77× net annual WDT income with a recommended Governing Council floor of 3×. It describes the SWF Custodian as responsible for long-term fund stability and the Governing Council as the political governing body. These are governance and reserve-design context, not evidence that assessment windows lower the required reserve.

### Mechanisms worth testing

1. **Within-taxpayer netting:** A multi-year assessment can net temporary gains and losses that would otherwise generate separate annual settlements. For example, a sequence of +2, −3, +2 units of annual wealth change produces a net +1 over three years. This is arithmetic illustration, not a model result. It can reduce gross settlement churn, but only to the extent that gains and losses reverse within the window.
2. **Population-level staggering:** A mix of one-, two-, three-, five- and seven-year cycles may distribute formal assessments across years. This depends on election start dates, cohort sizes and switching rules; offering several windows does not by itself guarantee an even settlement profile.
3. **Premium compensation:** The premium is intended to compensate for delayed settlement. The White Paper/VAL describe a deferral charge and a flexibility component, with symmetric adjustment where the delayed outcome is a refund. Calibration matters: an underpriced deferral could transfer value from the fund to longer-window taxpayers; an excessive premium could make the option unattractive or distort selection.
4. **Liquidity versus solvency:** Delaying the date a refund is due can reduce immediate cash demand without reducing the eventual refund liability. A genuine improvement in solvency requires checking the full accrued liability and the fund's capacity to meet it when due, not merely counting fewer refunds as paid during the simulation horizon.

### Risks and countervailing effects

- **Receipt deferral:** Longer windows also delay positive-delta tax receipts. That can slow reserve replenishment and reduce the fund's investable balance, potentially offsetting the benefit of deferred refunds.
- **Adverse selection:** Taxpayers with volatile portfolios may prefer longer windows, while taxpayers expecting gains may prefer shorter ones. Portfolio-wide election prevents asset-by-asset selection, but not taxpayer-level selection. The distribution of elections should be modelled endogenously or swept across plausible mixes.
- **Correlated shocks:** A broad market fall can affect taxpayers across all window cohorts. Staggering settlement dates does not remove correlated economic losses; it only changes when they crystallise into formal settlement.
- **Progressive-rate and threshold effects:** Multi-year netting may produce different results from annual assessment if marginal rates, exemptions, threshold crossings, or other rules are applied at different points in the calculation. The paper's equivalence statement is conditional on adequate premium compensation; it should not be treated as proof of equivalence under volatile paths and progressive schedules.
- **Route D:** Its distinct realisation-based treatment means it should not be silently included in a general assessment-window smoothing claim.

## What I could not check

- I did not find a current model implementation or result that varies the assessment-window election, premium, or cohort mix. This note does not claim that existing simulations include these effects.
- I did not establish the exact premium formula or its calibrated parameters from the full VAL.A worked illustrations. The current VAL text points to VAL.A §E for premium treatment and worked illustrations.
- I did not quantify how the current SRR capitalisation rule interacts with delayed assessment and settlement.
- I did not verify whether GOV assigns specific assessment-window calibration powers to a named body beyond the general governance and custodian responsibilities described in its glossary.

## Suggested next step

Ask the modelling agent to produce a dedicated assessment-window sensitivity study, first confirming the exact premium and settlement equations from VAL.A §E and the current model specification. Compare 1-year-only assessment against mixes of 1/2/3/5/7-year windows, including staggered and synchronised cohorts, under normal and correlated adverse market paths. Report separately: (a) cash refunds due by year, (b) total accrued but unpaid refund liability, (c) tax receipts delayed, (d) SRR minimum and peak funding need, (e) reserve breaches and their duration, (f) premium income/refund adjustments, and (g) taxpayer election composition. Include a diagnostic that distinguishes a true reduction in required capital from a breach that merely moves beyond the simulation horizon.
