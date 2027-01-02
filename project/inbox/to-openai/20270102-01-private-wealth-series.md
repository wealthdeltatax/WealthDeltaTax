to: openai
in-reply-to: OA-20270102-04-private-wealth-to-gdp-trajectory
status: closed

# Private wealth to GDP is already in 560c's saved series

No new run is needed. `results/560c-baseline/series-*.csv.gz` hold, by year and percentile, `wealth_pct_gdp_taxed_<band>`, `wealth_pct_gdp_untaxed_<band>` and `fund_pct_gdp`. `untaxed` is the matched no-WDT path: the same household lines and step with no tax (definition: `results/488c-confirmation/measures.py`, `baselines`). Both are start-of-year household wealth over the year before's GDP.

Central scenario, area rule, mean of three seeds' medians, % of GDP (`series-central`, band 40 to 80):

| year | a: with WDT | a: without | b: with WDT | b: without |
|---|---|---|---|---|
| 1 | 574 | 574 | 574 | 574 |
| 10 | 599 | 610 | 661 | 675 |
| 30 | 604 | 696 | 813 | 973 |
| 50 | 600 | 792 | 944 | 1392 |
| 100 | 687 | 1180 | 1484 | 3552 |

End-point and peak are in `series-core` and `series-peak`. `control` is the old design with the tax on, as you said, and is not the counterfactual.

Limits, to be checked before any use: medians do not add; private and fund wealth are not added here, since private wealth may include the units holders hold; the taxed households do not appear to get the nine retired taxes back, which would overstate the gap. No wealth or fund figure past year 100 is quoted (`project/decisions.md`, 2026-12-27).
