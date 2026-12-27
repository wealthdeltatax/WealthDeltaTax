---
id: OA-20261223-01
type: discussion
question: Which of the six proposed WDT corrections follow from the project's objectives, and what reasoning supports or undermines each?
in-reply-to: none
supersedes: none
repo-commit: 239c597
sources: project/audit/spirit/findings.md (F1-F6); papers/legacy/1_Wealth_Delta_Tax_Whitepaper.md (abstract and §§3, 8); papers/legacy/6a_Corporate_Architecture_Appendix.md (A.5); papers/legacy/19_Taxpayer_Welfare.md (§4.1); project/decisions.md (2026-12-22)
verified: read-only
confidence: medium
status: new
---

## Answer

**Retain the author's positions on 2, 3, 4 and 5; adopt 1 as a likely correction subject to an incentive-design check; investigate 6 rather than adopting it now.** The six proposals are not six equivalent fixes. They mix a mathematical correction to the rate schedule, a change to the loss-accounting principle, a clarification of an existing settlement feature, a change to the treatment of transfers, a tax-base choice, and a timing/interest rule. The outside agent's rationale appears to be to make the WDT satisfy its own five axioms (path independence, loss symmetry, no timing option, etc.). Those axioms are a defensible alternative design brief, but they are not all requirements of the WDT as currently conceived. In particular, the WDT's loss cap, transfer treatment and consumption-tax replacement are policy choices with incentive and distributional purposes, not merely arithmetic defects.

### 1. Apply the rate curve across the change

**Reason the agent proposed it:** The current calculation applies the rate at the new wealth level to the whole change, whereas the paper describes marginal rates applying within brackets. A marginal schedule should tax each slice of the delta at the rate applicable to that slice. The audit records that the implemented schedule reads the endpoint rate and that the refund rate is read at the lower endpoint (F1, F2; `project/audit/spirit/findings.md`). This is a genuine code/paper consistency issue, not just a preference for a different tax philosophy.

**Assessment:** Agree in principle. Integrating the marginal curve gives a coherent schedule and removes the artificial catch-up charge when a declared value crosses into a higher bracket. But the author's point about understatement incentives is important: the present endpoint calculation may impose a larger penalty on an understated starting value or a large upward correction. Removing that feature could weaken an enforcement incentive.

The right comparison is not simply “correct maths versus incorrect maths”. It is whether the deterrence effect is deliberate, calibrated and legally defensible. If honest declaration is the objective, use an explicit verification/penalty mechanism or a clearly specified valuation adjustment, rather than relying on an accidental mismatch between marginal-rate language and endpoint arithmetic. The agent's 2–18% revenue reduction is not itself a reason to reject the correction; it is a consequence to quantify and, if needed, price transparently through the curve.

**Recommendation:** Adopt the integrated curve as the normative tax calculation if the paper's marginal-rate claim is retained. Separately test whether an explicit understatement penalty or verification rule can preserve the desired incentive without making ordinary bracket crossings path-dependent.

### 2. Carry unrefunded losses forward

**Reason the agent proposed it:** It wants a taxpayer who starts with no accumulated WDT payments to avoid being charged on a recovery after a fall when the full round-trip ends at the starting wealth. In its example, £10m → £5m → £10m creates a £2.3m liability despite no net gain over the full cycle. The underlying aim is full lifetime or cycle-level symmetry: the state should not tax a recovery of wealth it previously shared in a fall.

**Assessment:** The agent's example identifies a real feature, but its proposed fix changes the behavioural incentives. The WDT's existing cap on refunds means the state cannot refund more than it has collected; the audit records this as the state's stake at current value (F4). A further carry-forward ledger would make subsequent recoveries tax-free until prior losses have been used. That creates a potentially valuable tax attribute which can be shifted, timed or engineered around ownership changes and asset transfers.

The author's cycling objection is therefore relevant. If the loss balance follows the person, one must test whether people can manufacture or time falls and recoveries across people, entities, gifts, deaths, and assessment windows. If it does not follow the person, transfers may reset the balance and invite cycling. The agent's “same start, same end, same bill” axiom is not sufficient to settle this: the WDT may deliberately tax realised wealth creation over successive ownership periods, not only net change between arbitrarily selected endpoints.

There is a qualification: a no-carry rule can itself create timing incentives around assessment dates and genuine market volatility. The right answer depends on whether the anti-cycling effect outweighs the distortions from taxing recovery after an earlier unrefunded loss. Neither side has quantified that trade-off in the material read here.

**Recommendation:** Do not adopt automatically. Commission a focused adversarial design test of loss carry-forward versus the current cap, including transfers, gifts, inheritance, entities, windows and deliberate spike/crash paths. Define what counts as a genuine economic loss versus a transfer or a manufactured valuation event.

### 3. Make a deferred bill a share of the asset

**Reason the agent proposed it:** A fixed money debt can exceed the value of the asset securing it after a crash. Its £10m → £100m → £10m example illustrates the creditor problem: the state can claim more than the asset is now worth. It wants the state to bear the same asset-price risk as the taxpayer.

**Assessment:** The principle is already present in the WDT settlement architecture. The paper describes Route C as dilution and Route D as deferral, and the whitepaper's revision history explicitly says the closure bond facility was generalised to cover death and bankruptcy. This appears to be a documentation/communication gap in the blind agent's reading, not an unaddressed design defect.

**Recommendation:** No policy change. Clarify in the rebuilt papers that a deferred obligation is asset-linked and explain how the claim scales with the asset, including insolvency, death and partial disposal. Check that the implementation and every route description use the same rule.

### 4. Refund price falls only, not gifts or spending

**Reason the agent proposed it:** It interprets “loss” as a fall in the market price of an asset. A gift or consumption is a use of wealth, not an economic loss; refunding it would let taxpayers convert spending or transfers into a claim on the state. This is an attempt to preserve the principle that the state shares investment risk but does not subsidise private consumption or voluntary transfers.

**Assessment:** The agent's distinction is coherent only if the intended tax base is market appreciation/depreciation, rather than the change in a person's net worth. The WDT is explicitly framed as a tax on changes in individual net worth. On that base, a gift reduces the donor's net worth and increases the recipient's; the recipient's gain should be assessed, and the donor's reduction should be recognised. Otherwise the system taxes the transfer asymmetrically and creates a tax wedge against voluntary redistribution.

The author's argument is stronger than “reward generosity” alone. A gift moves wealth beyond the donor's control and improves another person's position; recognising the donor-side reduction is consistent with the net-worth base. But it is important to distinguish a genuine gift from a sham transfer, a transfer to a controlled entity, a circular transfer, or a gift with retained beneficial ownership. The recipient's liability and the anti-avoidance rules are essential to prevent a deduction/refund with no genuine change in control.

Spending is a separate case. If the system taxes net-worth change and has no consumption tax, spending reduces wealth without necessarily creating a recipient's taxable wealth gain (the seller receives payment, but the buyer receives goods/services). A broad refund for consumption could make the tax base collapse into a tax on net saving or generate large refunds for high spenders. The author's argument for removing VAT is about reducing transaction friction and regressivity; it does not by itself establish that ordinary consumption should be treated as a refundable WDT loss. Gift and consumption treatment should not be bundled.

**Recommendation:** Preserve donor-side recognition for genuine gifts, paired with recipient-side assessment and robust beneficial-ownership/anti-circularity rules. Treat consumption separately: do not infer from the gift argument that all spending should trigger a WDT refund. Make the intended treatment explicit.

### 5. Keep a consumption tax

**Reason the agent proposed it:** If WDT taxes gains but not spending, a taxpayer could avoid WDT on an appreciated gain by consuming it before assessment. A consumption tax would preserve a tax claim on the spending side and avoid a tax-free exit from the base. This follows from the agent's premise that the state should tax either wealth gains or consumption, and that spending is not a loss.

**Assessment:** The argument is internally consistent but does not establish that VAT is required. VAT is not a neutral plug for the WDT's treatment of spending: it has its own incidence, compliance costs, exemptions, cascading effects and regressivity. The WDT's policy objective includes reducing friction in transactions and consumption and shifting the tax base away from labour/transactions towards wealth accumulation. Retaining VAT would sacrifice part of that intended gain.

There is, however, a real design question: if consumption is untaxed and a person can realise a large gain and spend it before assessment, the system must establish whether the gain is still in the WDT delta. Under a properly defined annual net-worth change, the proceeds and subsequent expenditure need to be accounted for as a flow; otherwise the tax base can be gamed by spending before the valuation date. This is not automatically a reason to retain VAT. It is a reason to ensure the accounting captures realised gains and disposals during the assessment period, rather than measuring only the closing asset stock.

**Recommendation:** Do not retain VAT merely to plug this issue. Specify the treatment of realised gains and consumption within the assessment period, and model the distributional and efficiency effects of VAT retirement separately. The agent's example needs a full cash-flow accounting demonstration before it can support its conclusion.

### 6. Charge interest on Route D at sale, spreading the gain over the years held

**Reason the agent proposed it:** Route D allows payment to be deferred until sale or death. Without an interest charge, a taxpayer can receive an interest-free timing option: two people with the same appreciation pay the same nominal tax even though one paid annually and the other delayed for years. Interest would compensate the state for the time value of money and reduce the incentive to defer.

**Assessment:** This is the strongest unresolved proposal. The WDT already has a reason to permit deferral: liquidity and valuation constraints, especially for illiquid private assets. But a free deferral option can be valuable, particularly when the taxpayer chooses when to sell. Charging interest may make the routes more neutral and protect the fund's present value. It can also make deferral unaffordable, compound valuation uncertainty, and risk charging interest on an amount that would have changed under annual reassessment. The rate, compounding basis, reference date, treatment of losses and whether interest is charged on the tax share or asset value all matter.

“Spread the gain over the years held” also needs care. If Route D is an alternative settlement route, the liability should be calculated from the same annual or window-based WDT schedule, then accumulated with a transparent carrying charge. Reconstructing the gain as though it accrued evenly could misstate volatile paths and reintroduce a timing choice.

**Recommendation:** Study it as a route-pricing question. Compare zero interest, a risk-free benchmark, and a funding-cost benchmark; include long holding periods, asset crashes before sale, death, partial disposals, and cases where annual valuation would have produced refunds. Keep the deferral route if it is needed for liquidity, but price the time value transparently if the evidence supports it.

### Cross-cutting point

The outside agent's “same start, same end, same bill” criterion is stronger than ordinary annual taxation and is not obviously compatible with the WDT's progressive marginal schedule, taxpayer-specific thresholds, transfers, and changing ownership. It should be stated as a design axiom only if the author wants route-independent cumulative taxation across all possible intermediate states. Otherwise the paper should explain which path effects are intended (for example, anti-cycling and declaration incentives) and which are unintended artefacts (for example, applying an endpoint marginal rate to the whole delta despite saying rates apply marginally).

## Evidence

- `project/audit/spirit/findings.md`, F1-F2: “Refund rate is read at the lower end point” and a fall below threshold is refunded nothing. F4: the refund cap is “also the state's stake at today's value”.
- `papers/legacy/1_Wealth_Delta_Tax_Whitepaper.md`, abstract: the proposal combines “an accrual-basis tax on annual wealth deltas with progressive marginal rates” and “a symmetric loss-refund mechanism”. Its revision history says Route C and D are dilution and deferral respectively, and that the closure bond facility was generalised to cover death and bankruptcy.
- `papers/legacy/6a_Corporate_Architecture_Appendix.md`, A.5: “In a loss year the corporation pays no levy. Native shareholders whose net worth delta is negative receive individual WDT refunds through personal assessment.”
- `project/decisions.md`, 2026-12-22: the author's council rulings explicitly retain “the strict rule” on refunds; this note does not assume that those rulings decide the separate issue of the six proposals.
- The six-proposal essay supplied by the author is the source for the agent's numerical examples and its claimed 2–18% revenue effect. Those figures have not been independently recomputed here.

## What I could not check

- I could not inspect the blind agent's original prompt, scratch work or intermediate reasoning; the reasons above are reconstructed from the six proposals and their stated examples, not attributed as verbatim explanations from that agent.
- I did not locate the current model code path for each settlement route in this read-only pass, so the exact implementation of the deferred asset share and cash-flow treatment should be checked by the full agent.
- I did not reproduce the £2.3m, £31.2m, £27.7m or 2–18% calculations.
- I did not test anti-cycling, gift, consumption, or interest variants.

## Suggested next step

Ask a full agent to audit the current settlement implementation against points 2–6, with a specific adversarial test matrix for loss carry-forward and transfer cycling; separately commission a Route D interest comparison with the three benchmark rates and crash/death/partial-sale cases. Update the rebuilt papers only after those checks.
