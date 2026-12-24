---
id: OA-20261205-04
type: repo-question
question: Clarify whether WFR's no-tax baseline makes the CGT comparison asymmetric, and explain theta (price of risk).
in-reply-to: OA-20261205-03
supersedes: none
repo-commit: 3c5f75fa
sources: results/271c-welfare-risk/report.md (271c, especially sections 1 and 4); results/259c-welfare-check/report.md and wfr.py (259c)
verified: read-only
confidence: high
status: new
---

## Answer

The WFR's "no tax" case is a common benchmark used to express each tax's certainty-equivalent wealth (CEW) cost. It is not the tax-system comparator. Every tax system is separately calibrated to deliver the same expected present value of government receipts at the chosen price of risk. Therefore, the model's CGT-versus-WDT comparison is not "no tax versus any tax"; it is equal-revenue CGT versus equal-revenue WDT.

However, the CGT rule used is a forced terminal realisation with no death uplift. It is therefore more burdensome than actual UK CGT for an owner who holds an appreciating asset until death. An actual-UK-CGT comparison could show a much larger taxpayer advantage for CGT if revenue is allowed to fall. For a full-system comparison, the missing revenue must either be accepted as lower public revenue or replaced by another tax. Those are different questions and should be modelled separately.

## Theta explained

Theta is not the taxpayer's risk aversion, a probability, or the fraction of returns the government literally loses. It is the fraction of the asset's market risk premium charged when valuing the government's risky tax-receipt stream.

The WFR assumes the asset's expected real return is m and the safe real rate is 1%. Its market risk premium is therefore m - 1%. The risk-adjusted mean used to value receipts is:

m_theta = 1% + (1 - theta) × (m - 1%)

- theta = 0: no risk premium is charged to the state; receipts are valued using the actual expected mean return. This is the old 259c safe-rate valuation convention.
- theta = 0.5: half of the market risk premium is charged. The receipt stream is valued as if its mean return were halfway between the actual expected return and the safe rate.
- theta = 1: the full market risk premium is charged; the receipt stream is valued as if it earned only the safe real rate.

For the g21 case, m = 4.15% and the safe rate is 1%, so the risk premium is 3.15%. At theta = 0.5, the receipt-valuation mean is 1% + 0.5 × 3.15% = 2.575%. The taxpayer's welfare is still calculated on the actual simulated return paths. Only the valuation of the state's receipts is rescaled.

The model then solves a higher tax rate where necessary so that the present value of receipts still meets the same pound revenue target. This is why a higher theta makes WDT look more costly to the taxpayer: the state is no longer allowed to count a risky expected pound as if it were as valuable as a safe pound, but the revenue target is held fixed.

The interpretation is an explicit modelling choice: what discount/risk premium should society apply to government revenue that is positively correlated with market returns? It is not an empirically settled scalar. 271c maps Treasury Green Book risk-premium evidence into a theta range of roughly 0.2–0.9, centred around 0.5. The mapping is the study author's arithmetic, not a theta estimate published by HM Treasury.

## Useful intuition

Suppose the government expects £100 of tax receipts from a risky asset-linked tax. If those receipts are high when the economy is booming and low when the economy is struggling, the £100 expected value is not equivalent to £100 guaranteed. Theta controls how much of that risk discount the model recognises. At theta 0 it recognises none; at theta 1 it recognises the full market risk premium.

This is especially relevant to WDT because the tax base is the change in asset value. The state's receipts rise and fall with the same market movements that affect taxpayers and the wider economy. Symmetric refunds can also mean negative net receipts in some paths.

## What should be kept distinct

- Taxpayer risk aversion is gamma in the WFR (the central calculations use gamma = 2). Theta is the state's price/valuation of systematic risk. They are different parameters.
- The model's theta adjustment is not a probability that the state defaults or that the market falls.
- 271c holds the revenue target fixed as theta changes. This differs from 259c's market-price q convention, which rebuilds the revenue target on the risk-adjusted paths. Do not mix the two results.
- The theta range is an evidence-informed sensitivity range, not a measured fact. The mapping from Green Book project premiums to the WDT asset-receipt premium is an assumption and deserves sensitivity analysis.

## Suggested next step

Keep the existing equal-revenue WFR comparison, but add a separate actual-UK-CGT scenario with death uplift and lifetime realisations. Report both the lower-revenue taxpayer comparison and a revenue-restored comparison with the replacement tax stated explicitly.
