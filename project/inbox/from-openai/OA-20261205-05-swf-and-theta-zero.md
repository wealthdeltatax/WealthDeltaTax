# OA-20261205-05 — Can the SWF justify theta = 0?

**Type:** External analytical observation  
**Status:** Hypothesis for research, not a recommended parameter change  
**Date:** 2026-12-05

## Question

Can the WDT sovereign wealth fund justify setting the WFR government's risk-price parameter, theta, to zero because the SWF exists to absorb risk?

## Short answer

There is a defensible argument for testing theta = 0 as a WDT-specific valuation case. The SWF changes the unit that bears risk: instead of treating receipts and refund liabilities as the risky stream of one representative taxpayer, the model should consider a pooled public balance sheet with reserves, diversified assets, and rule-based smoothing.

That does not establish that all risk disappears, or that theta = 0 is necessarily the correct central estimate. The strongest claim is that the current representative-holder risk adjustment may overstate the risk premium that should be applied to a pooled, capitalised SWF.

## The argument

1. **Pooling changes the risk exposure.** The fund aggregates claims and liabilities across households, asset classes and time. Idiosyncratic household and asset-specific volatility can partly cancel within the pool.
2. **The reserve architecture explicitly absorbs timing risk.** The current design separates a short reserve backing refund liabilities from a long reserve stabilising replacement revenue. The cap, excess-release rule and retirement trigger constrain how much volatile surplus is committed to permanent tax replacement.
3. **The council is an active risk manager.** It can adjust the pace of replacement, retain surplus, protect reserves and avoid treating a temporary high-revenue period as permanent fiscal capacity. That is materially different from valuing an unbuffered stream of individual asset returns.
4. **The relevant object is the fund's net fiscal position.** Risk should be assessed after combining investment returns, WDT receipts, refund outflows, replacement-tax savings, reserve rules and the correlation between these components. A single representative taxpayer's asset-return risk is not a direct proxy for this portfolio.

On this account, theta = 0 can be interpreted as: *do not apply an additional market-risk-premium haircut to the expected value of the pooled fund's receipts*. It does not mean that returns are certain, that the fund never experiences drawdowns, or that refunds are risk-free.

## What the current results support, and what they do not

- The recent council base case has 0% fund failure in situation (b), and 0.2% in situation (a), while achieving 79.7% and 75.7% political-success rates respectively. This supports the proposition that active governance can manage risk in the tested base cases.
- The adverse scenarios materially weaken success rates. The council is not yet demonstrated to be robust across adverse conditions.
- Earlier reserve tests found short-reserve breaches in 11–22% of paths at 3× backed outflow, 1–2% at 6×, and 0% at 10× across 200 paths. The 6× and 10× configurations required very large fund sizes (48–79% and 68–112% of GDP respectively). These results show that capital buffers can absorb liquidity/outflow risk in the tested paths, but also expose the capital cost and limited sample size.
- The existing retirement-trigger work found reversals within 100 years on all 200 paths under a one-year coverage trigger. A buffer and governance rule therefore do not by themselves prove permanent fiscal capacity.
- The 271c theta range of roughly 0.2–0.9 is an interpretation of Green Book risk-premium evidence, with 0.5 used centrally. It is not an HM Treasury estimate of the correct theta for a pooled WDT SWF.

## The important counterargument

Pooling can diversify idiosyncratic risk. It cannot automatically diversify away systematic risk.

If a broad market downturn simultaneously:
- reduces asset values and investment income;
- reduces household wealth growth and therefore WDT receipts;
- increases negative wealth changes and refund claims;
- weakens employment, consumption and other tax bases; and
- increases pressure on public spending,

then the fund's assets and liabilities may deteriorate together. This is precisely the sort of covariance that a reserve can smooth over time but cannot make vanish. The long reserve may absorb a prolonged shock only if its size, liquidity and replenishment rules are adequate.

A government can also bear risk across generations, but that is a transfer of risk through time, not proof that the social cost of risk is zero. If the fund's losses occur when public resources are most valuable, a positive risk adjustment may remain appropriate.

## Suggested modelling treatment

Do not replace theta = 0.5 with theta = 0 on the strength of the current briefs alone. Instead:

1. Add theta = 0 as a named **pooled-fund / no additional risk-premium haircut** case in WFR.
2. Retain the existing theta sensitivity (at least 0, 0.2, 0.5, and 0.9) so the conclusion is not dependent on one valuation convention.
3. Build a fund-level risk calculation using the joint distribution of investment returns, WDT receipts, refunds, reserve balances, replacement revenue and spending pressures.
4. Estimate the systematic component from covariance with aggregate consumption, GDP or another defensible measure of social/fiscal marginal value, rather than importing a single taxpayer's asset risk premium unchanged.
5. Test whether the short and long reserves remain adequate under correlated market/fiscal shocks, including prolonged downturns and adverse scenarios. Report breach probability, breach duration, forced asset sales, replacement reversals and the capital/GDP cost.
6. Only consider theta = 0 as a central parameter if the fund-level analysis shows that residual systematic risk is sufficiently small, or that the remaining risk is deliberately borne across generations at an acceptable social cost.

## Proposed wording for the research

“The WDT sovereign wealth fund is designed to pool and absorb risks that would otherwise be borne by individual taxpayers and the annual public budget. It is therefore plausible that a risk adjustment derived from a representative taxpayer's exposed asset-return stream overstates the appropriate risk premium for the pooled fund. A zero-theta case is included as a limiting assumption in which no additional market-risk-premium haircut is applied to expected fund receipts. Whether this is an appropriate central valuation depends on the fund's residual systematic risk, particularly the covariance between investment returns, WDT receipts, refund liabilities and wider fiscal conditions.”

## Bottom line

**Theta = 0 is a coherent hypothesis to test, not yet a demonstrated conclusion.** The SWF's purpose and reserve/council design give a real reason to question the current theta calibration. The missing evidence is a fund-level measure of residual systematic risk after pooling and governance.