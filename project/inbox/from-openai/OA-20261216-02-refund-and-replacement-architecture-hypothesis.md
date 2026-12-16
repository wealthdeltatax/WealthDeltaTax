---
id: OA-20261216-02
type: hypothesis
question: What fund architecture can guarantee WDT refunds and stabilise replacement expenditure without requiring an implausibly large fund?
in-reply-to: OA-20261216-01
supersedes: none
repo-commit: 9a589b0
sources: repo: project/briefs/done/313c-the-refund-promise-for-the-whole-life-of-the-system.md (Design; Implementation notes); project/briefs/done/339c-promise-regimes-backstop-early-cap-and-the-qualified-promise.md (Goal; Design); project/briefs/done/340c-fund-targets-how-s-and-l-are-sized-and-why-they-grow.md (Goal; Implementation notes); project/briefs/done/361c-fix-the-fund-cap-replace-rule.md (Goal; Change report); project/briefs/done/396c-a-flow-limited-fund-rule-spending-out-of-the-fund-swept.md (Goal; Implementation notes); model-specs/swf-redesign.md (sections 3, 9, 11); model-specs/reserve-targets.md (What each reserve covers); model-specs/promise-regimes.md (sections 1-3); model-specs/fund-cap.md (replace_safe); project/inbox/from-openai/OA-20261214-11-actuarial-fund-sizing-frameworks.md; project/inbox/from-openai/OA-20261214-13-sovereign-balance-sheet-lens.md; project/inbox/from-openai/OA-20261216-01-426c-failure-reading.md
verified: read-only
confidence: medium
status: new
---

## Answer

The most plausible way to meet both goals without a fund worth thousands of GDP is to stop treating the SWF as the sole balance sheet behind both promises.

**Hypothesis: make the refund guarantee a state-backed insurance promise, and make tax replacement a recurring-budget sustainability rule with the fund acting as a bounded stabiliser, not as the permanent source of a structural revenue shortfall.** The fund should carry a defined first-loss reserve and adverse-market capital for refunds. A legally explicit Treasury backstop should carry the tail risk that exceeds those resources. Separately, the council should only retire taxes at a pace that can be supported by continuing WDT receipts, the corporate levy, and a prudent, bounded draw from the fund. Replacement should pause, slow, or reverse when that sustainable funding envelope is insufficient. It should not be made to look successful by capitalising an indefinitely growing gap into an ever-larger fund.

This is not a conclusion that the fund must be small, or that government borrowing is free. It is a hypothesis about assigning each risk to the balance sheet best able to carry it, then measuring the sovereign exposure explicitly. It preserves the two objectives while rejecting the implicit third objective that the fund itself must independently finance every refund and every retired tax forever.

### 1. The two promises have different financial characters

**Refunds are contingent insurance liabilities.** They arise from adverse wealth movements, can be correlated across taxpayers, and may be unusually large in market-wide falls. The relevant questions are the value of claims already accrued under the refund rules, the liquidity needed to pay claims when due, and capital against adverse deviations. It is not self-evident that every possible future refund must be pre-funded in cash today.

**Replacement is a continuing fiscal commitment.** Once a tax is retired, the state has taken on a recurring revenue gap. Unlike a refund shock, this is not a temporary claim that disappears after a bad year. Its scale follows the replaced tax base and the extent of retirement. If recurring receipts do not cover it, the difference must come from a sustainable endowment draw, borrowing, another tax, spending cuts, or eventual reversal of the retirement. Calling the difference a reserve requirement does not remove that arithmetic.

The current S/L architecture recognises different purposes, but then allows L to serve both as the second line for refunds and as the reserve for replacing retired taxes. That shared pool creates a competition between two promises whose risks and time profiles differ. A replacement draw can weaken the fund's capacity to back S precisely when the economy is under stress.

### 2. Refund guarantee: reserve plus an explicit sovereign tail-risk layer

A possible hierarchy:

1. **S: payment liquidity / first-loss reserve.** Size against the timing and distribution of near-term refund payments, not an arbitrary number of years of average refunds. Keep it liquid enough to meet claims without forced asset sales.
2. **Fund capital: adverse-loss buffer.** Hold a risk-based buffer against joint refund shocks, investment losses, counterparty/liquidity risk and operating costs. Report a chosen stress probability and severity, with multi-year stress tests as well as a one-year insurance-style calibration. Do not equate this buffer with the present value of every possible future claim.
3. **Treasury guarantee: tail risk.** If the fund cannot pay a valid refund, the state pays it. The fund then owes the Treasury under a transparent recovery rule, or the loss is explicitly recognised as a fiscal cost if repayment is not credible. This is the only one of the tested regimes that preserves the unconditional full-payment promise in the model, but it transfers risk to the public balance sheet rather than eliminating it.

The government guarantee must be real, not a rhetorical assumption. It needs a statutory payment obligation, a funding route, a disclosed limit or an explicit statement that the limit is sovereign fiscal capacity, and transparent reporting of peak outstanding claims, cumulative claims, repayment, interest and the effect on public debt. If the state is unwilling to stand behind the promise, the promise is not unconditional: it is a capped, deferred or qualified refund regime and should be described as such.

This also suggests that S should not be repeatedly topped up from L without recording the transfer as an insurance cost. If L is the replacement stabiliser, its use to meet refund shocks is a draw on the replacement buffer. That trade-off should be visible rather than hidden in a common fund total.

### 3. Replacement: make the sustainable funding envelope determine the pace

The replacement commitment should be tested as a flow, not only as a stock.

For each year, define a prudent replacement envelope from:
- recurring net WDT receipts after refund costs and administration;
- recurring corporate-levy receipts, net of their own economic and behavioural risks;
- a sustainable fund distribution that preserves a chosen real or GDP-relative capital base over the long run;
- any explicit, separately voted temporary fiscal support.

Then compare the envelope with the annual cost of taxes already retired plus the proposed next tranche. The council may proceed only when the post-step commitment fits the envelope under the chosen stress and confidence standard. If it does not, it pauses. If a persistent shortfall emerges, it slows or reverses the retirement schedule rather than assuming the fund can absorb a permanent deficit.

The key is to distinguish **a temporary smoothing draw** from **a permanent subsidy**. A fund can rationally bridge a cyclical fall in WDT receipts or a temporary mismatch between receipts and replacement costs. It cannot safely bridge a permanent structural gap unless it is large enough to endow that gap, in which case the size is a consequence of the promise, not a calibration error.

A simple endowment identity explains the danger. If the replacement bill grows with GDP at rate g, and the fund earns net return r after costs and risk allowances, a fund whose value relative to GDP is to remain stable can distribute only roughly (r - g) times its assets, before allowing for additional uncertainty and capital retention. The capital required to finance a persistent annual gap D - recurring receipts is therefore of the order (D - recurring receipts)/(r - g). When r - g is small, the required stock becomes enormous. That is not solved by inventing a better multiple. The choices are to raise recurring receipts, lower or slow the replacement commitment, accept a lower reliability standard, or explicitly place some of the obligation on the sovereign budget.

### 4. What the completed work says

- **313c:** no tested coverage multiple from 0.5 to 2 held the refund promise in the difficult cells. The residual failures were multi-year falls draining the reserve, not simply one shock larger than the reserve. A gate that only stops new replacement steps cannot refill a fund during an extended adverse period.
- **339c:** the three promise regimes make the trade-off explicit. The fund-only rule can fail; an unlimited government backstop preserves full payment but creates a government claim; a capped regime qualifies the household promise. This is evidence that the guarantee needs a named bearer of tail risk.
- **340c:** S and L are not interchangeable. S is meant to protect refunds; L supports replacement and can also back S. L's target and stock grew to extreme GDP multiples under the tested wealth-growth paths. The report also found frequent L-to-S support in situation (a), showing that the two reserves are operationally linked even if their purposes differ.
- **361c:** making each release safe against the next year's larger L target did not solve the problem. A one-year stock invariant cannot neutralise a permanent flow of new replacement commitments.
- **396c:** tested flow ceilings did not turn a failing council into a non-failing one. This does not prove that every flow rule is futile; it shows that limiting withdrawals without changing the council's commitment rule is insufficient.
- **426c:** the new sizing rule's reported near-universal breach is replacement shortfall, not proof of refund insolvency. Its release rule recognises only the current replacement commitment at launch, then releases capital before future commitments have accumulated. This is a timing/recognition flaw in that tested rule, not evidence that actuarial refund capital is impossible.

Together, these results point away from another isolated S multiple, L multiple, GDP cap or withdrawal percentage. The missing design decision is which institution ultimately bears each risk, and what the council is permitted to promise against each source of funding.

### 5. The critical design test

I would judge candidate architectures against four independent outcomes, not a single “fund failure” headline:

| Objective | What must be measured |
|---|---|
| Refund payment | Valid claims paid on time; unpaid/deferred claims; Treasury draws; peak and cumulative public claim |
| Refund solvency | Accrued refund provision, liquid assets, stress capital, recovery after stress |
| Replacement stability | Annual replacement gap, duration, cumulative gap, pauses/reversals, volatility of government receipts |
| Fund scale | Fund/GDP and fund/underlying asset base, peak and terminal values, net return after costs, draw rate, and the reason for any growth |

The fund should have a bounded target range tied to the refund risk and a separately justified stabilisation capacity. A target should not be declared successful merely because the fund remains above a floor while the government accumulates an unreported contingent liability, or because replacement proceeds while the fund is depleted.

### 6. What would falsify this hypothesis?

The hypothesis is weakened if a realistic, evidence-supported combination of recurring WDT and levy receipts can sustainably finance the whole replacement bill, while a risk-based fund-only reserve can meet the refund guarantee across severe multi-year stresses, without an extreme fund/GDP ratio. In that case the two jobs may be jointly financeable within one fund, although separate accounting would still be useful.

It is also weakened if the sovereign backstop proves politically or fiscally non-credible, or if its likely peak and cumulative claims are so large that the supposed guarantee is merely moving the implausibility from the fund to government debt.

Conversely, it is strengthened if a modest, risk-based refund reserve plus a transparent Treasury backstop protects refunds, while a paced replacement rule keeps the annual replacement bill inside recurring receipts plus a bounded sustainable distribution.

## Evidence and limits

The repository's own specifications distinguish fund failure from political failure (model-specs/swf-redesign.md, sections 3, 9 and 11). The completed briefs and result reports above are read-only evidence. This note does not rerun the model, inspect raw path-level artifacts, or establish the numerical size of a credible Treasury backstop. The actuarial frameworks in OA-20261214-11 and the consolidated sovereign-balance-sheet lens in OA-20261214-13 support the separation of accrued liabilities, stress capital, liquidity and external support; they do not supply a WDT-specific reserve target.

## Suggested next step

Ask the full agent to write a design brief, not another sizing sweep. It should compare three coherent architectures on the same path set: (A) fund-only refund guarantee plus paced replacement; (B) fund reserve plus capped/repayable Treasury backstop plus paced replacement; (C) pooled fund with a strict priority waterfall and the same replacement sustainability gate. For each, report the four outcome groups above, including the government's peak and unrepaid claim. Make the replacement gate depend on the full prospective commitment created by the proposed schedule, not merely D already retired. Keep all architectures labelled and do not select a default until the author has seen the trade-offs.
