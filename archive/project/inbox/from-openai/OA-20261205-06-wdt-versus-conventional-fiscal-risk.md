---
id: OA-20261205-06
type: hypothesis
question: Can WDT's exposure to market downturns reasonably be treated as identical to the conventional government's tax-revenue exposure?
in-reply-to: none
supersedes: none
repo-commit: 3c5f75f
sources: project/agents/openai-session-start.md; project/agents/agent-openai.md; project/STATUS.md (main, 2026-12-05)
verified: read-only
confidence: medium
status: new
---

## Answer

**The defensible claim is that WDT and conventional taxation both carry substantial macroeconomic and market-cycle risk, not that their exposure is identical.** Conventional receipts are not a risk-free benchmark: employment, wages, profits, consumption, asset values and transactions all weaken in downturns. It would be inconsistent to apply a market-risk premium to WDT receipts while implicitly assigning zero risk to the conventional tax receipts they replace.

However, WDT's risk may have a different composition, timing and sensitivity. Mark-to-market assessment can make WDT respond more directly to changes in asset values; symmetric refunds may make the fiscal effect of negative wealth changes more immediate; and conventional revenue is diversified across several tax bases. The right comparison is therefore the risk of the *whole revenue portfolio* before and after replacement, not a claim that the two systems have identical beta.

## Evidence and reasoning

### What is common

- Income tax and NIC receipts depend on employment, hours, wages, bonuses and self-employment income.
- Corporation tax depends on business profits.
- VAT depends on consumption.
- CGT, stamp duties and property transaction taxes depend directly on asset gains or transactions.
- A broad recession can weaken several of these bases together, while increasing demands on public spending.

These are general economic mechanisms, not quantified results from the WDT repository. They establish that conventional tax receipts also have cyclical and systematic risk.

### What may differ

- WDT assesses changes in net wealth, so its receipts can be directly sensitive to financial and property-market valuations even where assets are not sold.
- If negative wealth changes generate refunds, WDT may create a more immediate countercyclical outflow than some conventional taxes, whose liabilities may fall without creating an equivalent cash refund.
- A conventional tax system combines bases with different cyclical sensitivities. WDT may also diversify across wealth classes and asset types, but its aggregate covariance needs to be measured rather than assumed.
- WDT's SWF can smooth timing and pool risk, but it does not erase correlated losses in the fund's assets, tax base and refund obligations.

### Implication for theta

The existing WFR theta exercise prices the risk of a representative asset-linked receipt stream. It should not be read as proof that conventional government revenue has no comparable risk. A fair system comparison would estimate the covariance and downside distribution of:
1. the conventional tax portfolio being replaced;
2. WDT receipts and refund liabilities before SWF smoothing; and
3. the net fiscal cash flow after the SWF's reserve and council rules.

If the WDT/SWF combination has no greater systematic fiscal exposure than the conventional revenue portfolio it replaces, then a positive theta penalty applied only to WDT would be asymmetric. That would strengthen the case for theta = 0 *as an incremental risk adjustment relative to the existing tax system*. It would not prove that the absolute social price of risk is zero.

## What I could not check

I did not find or calculate a like-for-like historical or modelled comparison of WDT revenue volatility against the combined UK tax portfolio. The current council results in `project/STATUS.md` establish conditional base-case success and material adverse-scenario weakness, but do not by themselves identify comparative revenue beta. Nor do they quantify the covariance between fund returns, WDT receipts, refunds and the conventional taxes retired.

## Suggested next step

Ask the research agent to define a matched comparison over common macroeconomic paths: conventional tax receipts versus WDT net receipts after refunds and SWF smoothing, reporting volatility, downside shortfall, correlation with GDP/consumption and covariance with public spending needs. Use the same horizon, information set and risk-pricing convention for both systems. Then report theta as an *incremental WDT risk premium relative to the replaced tax portfolio*, alongside the absolute-risk sensitivity.
