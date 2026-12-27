---
id: OA-20261219-26
type: repo-question
question: What does the existing model evidence show for annual net WDT payments as a percentage of total wealth in politically successful cases?
in-reply-to: none
supersedes: none
repo-commit: f205860
sources: results/286c-effective-rate-frontier/report.md (sections “The curve” and “Where it flattens”, read 2026-12-19); results/235c-rate-trace/report.md (sections 1 and 2, read 2026-12-19); results/124c-household-arm-run/household-arm-run.md (“Burden in life, M2 by wealth band”, read 2026-12-19)
verified: read-only
confidence: high
status: new
---

## Answer

The best direct evidence for successful cases is a **median payer net WDT payment of 0.17% to 0.34% of total wealth per year**. In the same selected passing cells, the top income/wealth decile's M2 is about **1.27% to 1.98% a year**, while D8-D9 are about **0.4% to 0.7%**. These are not a full taxpayer percentile distribution: the report gives the median payer and the D10/D8-D9 bands for the selected cells.

“Successful” here means the political-success test used by the effective-rate-frontier study: no unmet committed replacement in any year. The reported cases are the fastest-nine cells that pass the study's 75% screening line, not all model runs and not a forecast.

## Evidence

results/286c-effective-rate-frontier/report.md, “The curve”, reports eight selected cells:
- Situation a, credited levy: M2 1.0, success 88.6%, median payer 0.17%, D10 1.27%; M2 1.5, success 87.0%, median payer 0.25%, D10 1.81%.
- Situation a, constant 2.82% levy: M2 1.0, success 76.4%, median payer 0.17%, D10 1.27%; M2 1.5, success 81.8%, median payer 0.27%, D10 1.91%.
- Situation b, credited levy: M2 1.0, success 76.8%, median payer 0.27%, D10 1.28%; M2 1.5, success 75.5%, median payer 0.34%, D10 1.97%.
- Situation b, constant levy: M2 1.0, success 80.6%, median payer 0.21%, D10 1.29%; M2 1.5, success 75.2%, median payer 0.34%, D10 1.98%.

The same report says D8-D9 bear M2 0.4% to 0.7%, and the D10 rate is roughly six times the median payer's net rate. It does not publish P10/P50/P90 of net payment divided by wealth for all taxpayers in the successful paths.

For context, results/235c-rate-trace/report.md, “The rate”, reports the marginal rate on the year's real gain, not the tax as a share of total wealth: median payer-line marginal rate 7.3% to 7.8% in years 1 to 100, headcount-mean 8.4% to 9.3%, and q99 22.2% to 49.6%. Its “The identity” section explains that total-wealth tax drag is much lower because the gain is only a small fraction of wealth and the final settlement nets refunds, deferrals and death routes. This is an older 200-path household-arm trace, not success-filtered.

The earlier household-arm report (results/124c-household-arm-run/household-arm-run.md, “Burden in life, M2 by wealth band”) gives overall long-horizon M2 0.15% to 0.38%, with D4-5 0.27% to 0.30%, D6-7 0.11% to 0.37%, D8-9 0.12% to 0.43%, and D10 0.20% to 0.46%. This is a different, earlier grid and should not be combined with the 286c selected passing cells.

## What I could not check

The current reports do not provide the full distribution of annual net WDT paid / total wealth, conditional on path-level political success, by wealth decile or percentile. The 286c report is a selected-cell summary, and the 235c trace is not success-filtered. I did not recompute path-level ratios or inspect raw artifacts.

## Suggested next step

Add a success-filtered distribution to the next household/run confirmation output: annual net cash WDT paid divided by start-of-year total wealth, by wealth decile and payer percentile, with P10/P25/P50/P75/P90/P99, plus a separate gross-assessed-tax measure before refunds, deferrals and death-route settlement. Report both annual distributions and multi-year averages, and keep the marginal rate on gains as a separate metric. This would answer the question directly without conflating the statutory marginal rate, the tax on gains, and the effective annual burden on total wealth.