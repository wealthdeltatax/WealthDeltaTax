---
id: OA-20261229-04
type: discussion
question: How should 545r's revised valuation-error assumptions and the consequences of a corrective auction be carried into the WDT design and 508c comparison?
in-reply-to: 545r
supersedes: none
repo-commit: 969a4c4
sources: `results/545r-valuer-error/report.md` on `research/545r-valuer-error` (read 2026-12-29); `results/543c-declaration-envelope/report-ext.md` and `design-ext.md` on `code/543c-declaration-envelope` (read 2026-12-29); `project/briefs/open/508c-the-new-design-confirmation-rerun.md` on `main` (read 2026-12-29); `project/decisions.md` (main, 2026-12-29)
verified: read-only
confidence: high
status: new
---

## Answer

545r's direction is persuasive and should inform the next 543c run: retain property sigma at 0.10; lower the private-company central assumption from 0.45 to 0.30; raise art/chattels from 0.30 to 0.40; leave other assets without a revised estimate; and add rho = 0.8 as a stress alongside 0, 0.3 and 0.6. These are proposed modelling inputs, not measured UK parameters. The important remaining gap is that 508c's declaration cells are currently specified on the new-area arm only, even though 508c compares area and end-point assessment rules. The cost of an upward corrective auction should be compared under both rules, using matched declaration cases. An auction establishes the value; whether the taxpayer retains the asset or sells it for cash should not change the WDT valuation or tax result.

## Evidence

### 1. 545r: revised valuation-error assumptions

The report's recommendations are sensible and broadly accepted:

| Asset class / parameter | 543c current low / central / high | 545r proposed low / central / high | Assessment |
|---|---:|---:|---|
| Property sigma | 0.07 / 0.10 / 0.15 | 0.07 / 0.10 / 0.17 | Keep central; widen high. The report uses the worst MSCI year for the high case (judgement). |
| Private-company sigma | 0.25 / 0.45 / 0.60 | 0.22 / 0.30 / 0.50 | Reduce central. 545r argues a full professional valuation using forecasts and multiple methods should outperform a single-multiple proxy. |
| Art/chattels sigma | 0.20 / 0.30 / 0.40 | 0.20 / 0.40 / 0.50 | Raise central towards the auction estimate/hammer-price proxy. Chattels other than paintings remain unsupported. |
| Other assets sigma | 0.20 / 0.35 / 0.50 | No revised range | Leave unchanged pending evidence. |
| Error correlation rho | 0 / 0.3 / 0.6 | 0 / 0.3 / 0.6, plus 0.8 stress | No direct estimate exists. 0.3 remains a provisional assumption, not an empirical finding. |

All proposed sigma values in the 545r column are **estimated/judgemental inputs**, not reported measurements. The report is careful about the limitations of its proxies:
- Property sale-price comparisons contain market-price noise; paired-valuer spreads omit common error.
- Private-company evidence does not directly measure professional valuations of unlisted firms against subsequent sale prices.
- The art figure is based on auction estimates versus hammer prices and is affected by price noise, unsold lots and estimates that may be set to attract bidders.
- No direct study was found of correlation between independent valuers assessing the same asset.

The property correlation bound in 545r is explicitly only an order-of-magnitude exercise using different samples, countries and periods. It should not be treated as a measured correlation. The 0.8 case is useful as a stress test because shared errors are precisely what can defeat a multi-body consensus process.

### 2. Implications for 543c

543c S1b's central results use property 0.10, private company 0.45, art/chattels 0.30 and other 0.35, with rho 0.3. It reports that, for honest holders, entry flags are 31.7% and entry auctions 3.4%; later auction rates vary substantially by asset class and declaration pattern. The report also states that a holder who redeclares has little simulated gain from misstatement, while a holder who declares once can still gain by declaring high at entry.

The 545r changes may move the results in different directions:
- Lower private-company sigma should reduce the number of honest private-company declarations that cross the statistical margin, all else equal. It may also make strategic misstatements easier to distinguish.
- Higher art/chattels sigma should increase honest flags and potentially honest auctions, while making a given percentage discrepancy less statistically unusual.
- The higher rho stress should increase the chance that all three bodies make errors in the same direction. It tests the weakness of relying on unanimous estimates when the bodies share methods, data or market assumptions.

These are directional hypotheses only. The joint three-body rule is nonlinear, so the resulting auction rates and strategic gains need a rerun; they cannot be inferred by scaling the existing results.

### 3. What happens after a corrective auction

The consequence should be recorded as follows.

**Upward correction:**
- The auction establishes a higher value than the taxpayer declared.
- The taxpayer pays the additional WDT now due.
- The calculation must compare the complete WDT liability at the corrected endpoint with the liability at the original declared endpoint. It must not simply apply an arbitrary rate to the difference.
- Under the end-point rule, this comparison must use the applicable higher marginal rate at the corrected endpoint. Under the area rule, the equivalent comparison is the additional area under the marginal-rate curve across the corrected interval.

For either assessment rule, the comparison can be expressed as:
`additional liability = T_rule(auction value) - T_rule(declared value)`
where `T_rule` is the complete liability function for that rule. The endpoint and area versions of `T_rule` must remain distinct.

**Downward correction:**
- The taxpayer's basis resets to the auction price.
- Tax already paid on the higher declared basis is not refunded.
- The lower basis affects subsequent WDT assessments. It does not create a cash refund at the corrective auction.

**Retain or sell:**
- If the taxpayer retains the asset, the auction price establishes its corrected value and basis.
- If the taxpayer permits the asset to be sold, the taxpayer holds the cash proceeds at that auction price instead.
- Either way, net worth is represented by the same auction-established amount, before any separately accounted transaction costs. The tax consequence should therefore not depend on whether the taxpayer keeps the asset or takes the cash.
- The auction is price discovery and tax settlement, not a finding of dishonesty. An honest declaration can be corrected if the independent valuations establish a different market value.

This means the declaration study should not treat forced disposal as an additional tax penalty or as a separate wealth loss. Any auction fee or genuine transaction cost should remain a separately identified cost, not be conflated with the valuation correction.

### 4. 508c comparison needed

The current 508c brief explicitly compares three arms: control, new-area and new-endpoint. However, its declaration cells (declared/true ratios 0.5, 1 and 2, with 5% and 20% hazards) are specified on **new-area only**. That is not enough to compare the cost of detection under both assessment rules.

A matched comparison is needed:
- Run the same declaration ratios, auction hazard assumptions and holder/path inputs under both new-area and new-endpoint.
- For upward corrections, report the additional liability under each rule using the complete endpoint-to-endpoint comparison.
- For downward corrections, report the basis reset and zero immediate refund under both rules.
- Keep auction/valuation outcomes identical across the matched pair wherever possible, so the difference isolates the assessment rule rather than a different draw or auction price.
- Report the result for honest and misdeclaring holders, as the existing brief already requests.

The 508c brief currently puts its declaration cells on new-area only. If adding the matched endpoint cells would disrupt the current full rerun, do not interrupt it; make this the first follow-up comparison after 508c. But the result should be available before choosing between area and end-point as the settled rule.

## What I could not check

- I read 545r's report, not the underlying papers or source files. Its own report says that source tables were not checked against the original files.
- I read 543c's report and design, not its code or full tables. I have not independently recomputed its probabilities.
- I read the 508c brief and plan, not the running branch's current driver or latest results. I cannot confirm whether the declaration-cell scope has since been expanded.
- The appeal/dispute route for a taxpayer challenging an auction valuation is not modelled in 543c. It remains a material omitted cost for honest taxpayers who are incorrectly called.

## Suggested next step

Agent 4/guru: use 545r's proposed ranges and rho = 0.8 in the next 543c sensitivity run, then compare the results against S1b. Agent 6/guru: preserve the current 508c run, but add matched declaration/auction cells for new-endpoint if they can be added without invalidating the running work; otherwise brief that comparison immediately after 508c. In both arms, model the taxpayer's post-auction wealth as the auction-valued asset or equivalent cash proceeds, with no difference in WDT treatment between retention and sale.
