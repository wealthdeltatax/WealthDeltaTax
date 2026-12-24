# 419c: why an assumed productivity gain lowers the fund

Code agent, 2026-12-15. Runs 49534192442 (early check passed, then stopped on a too-strict absolute identity gate, 4.6e-8 % of GDP of float rounding on a stock of thousands of % of GDP; the gate is now year 100 and relative), 49534780871 (success, read) and 49535618712 (success, read; adds the flat-threshold pair, because the first run left the mechanism untested; its first three cells equal the earlier run's). 1,000 paths, seed 20261118, 300 years, situation a, levy coupled to retirement (411c), holder settings central, x 10, end threshold GBP 150k. Productivity sizes are ASSUMED, not estimated. Tables: `tables.md` in the run artifact.

## Early check

Breach shares reproduce 411c: none 22.7%, p10 25.7% (p10 = `effect_productivity_pct` 10, capital share 0.4, asset pass 0.5). Year-100 fund 2,706.7 and 2,409.3% of GDP.

## The mechanism

**The fund is built in pounds from the asset-gain base, and the gain raises GDP much more than it raises that base. Every ratio to GDP, and the payment threshold, scale with GDP.** In p10, years 91 to 100:

| line (pounds, ratio to none) | p10 | p10, full asset pass | p10, threshold held in pounds (against its own none) |
|---|---|---|---|
| GDP | 1.100 | 1.100 | 1.100 |
| fund stock | 0.980 | 1.057 | 1.014 |
| WDT receipts | 1.033 | 1.029 | 0.993 |
| replaced demand D | 1.068 | 1.094 | 1.054 |
| running cost (o x stock) | 0.980 | 1.058 | 1.015 |
| refund claims | 1.024 | 1.030 | 0.993 |

- **The year-100 fund as a share of GDP falls 11.0% (2,706.7 to 2,409.3) because the fund in pounds does not grow (x 0.980) while GDP, its denominator, grows 10%** (0.980 / 1.100 = 0.891, the observed ratio). Full asset pass: 1.057 / 1.100, a 3.9% fall (2,601.0). Threshold held in pounds: 1.014 / 1.100, a 7.8% fall (3,207.1 to 2,956.1).
- **Why the pounds do not grow:** WDT receipts rise 3.3% against GDP's 10% (as % of GDP, years 91 to 100: 2.856 to 2.679), while the replaced demand D, which the fund pays, rises 6.8%. The effect raises asset values by 0.5 x 0.4 x 10 = 2% (the share of the output gain that shows in asset values), so the base the fund lives on grows by a fifth of what the denominator does.
- **Which line moves most (the year-100 decomposition, % of year-100 GDP, p10 less none, total -297.3):** return -298.5, WDT receipts -17.3, running cost +12.4, replaced revenue +6.4, levy -0.5, planned draw +0.1. The return term is the compounding of the smaller stock, not an independent cause. Of the flows, **WDT receipts move most**, and the running cost (which is a share of the stock) and the replaced revenue paid (D is lower as a share of GDP) move in the fund's favour. The terms sum to the stored stock to 6.4e-11 % of GDP at year 100 across the five cells (6.2e-8 % of GDP at the worst year, 1.8e-14 relative to stock plus GDP).
- **The identity L/GDP = (D - take)/(r - g):** after the 20-year ramp the gain raises neither g nor r (GDP growth years 81 to 100: 1.570% in both; fund return 4.721% in both), so (r - g) does not move. Years 1 to 20 growth is 2.054% against 1.570% (a 10% level gain), and the fund return is 4.853% against 4.749%. Years 91 to 100, (D - take) in % of GDP is 3.904 (none) and 3.886 (p10), take being WDT plus the levy: the identity predicts a fall of 0.5%, not 11%, so it does not describe this fund. The fund is not near a steady state (2,707% of GDP, with the return earned on it far above D less take), so the fall is the pounds-over-GDP ratio above, not a larger g.
- **D and the pension accrual (refund claims):** D in pounds rises 6.8% (full pass 9.4%) against GDP's 10%, so D scales with GDP almost one for one; as a share of GDP it falls 2.9% (7.236 to 7.026), a slower retirement, not isolated further. The refund claims rise 2.4%.

## The breach

- **Breach is a late fund run-out, not a year-100 effect.** 216 paths breach in both cells, 11 only without the gain, 41 only with it (227 against 257). The median first breach year is 156 for the paths that breach in both and 201 for those that only breach with the gain; in those 41 paths the fund is 15% of GDP the year before the breach with the gain, against 2,288% without it (the table's `p10_only` row).
- **The payment threshold carries the breach.** Revenue.run_lines scales the threshold by the GDP index (`index='gdp_pc'`), so a 10% larger GDP lifts the threshold 10% while the asset values it is tested against rise 2%, and fewer holders pay. With the threshold held in pounds (a labelled test, not a setting; it changes the baseline too: none breaches 12.2%) the gain moves the breach share by +0.2 points (12.2 to 12.4), against +3.0 with the threshold indexed (22.7 to 25.7), and WDT receipts in pounds change by x 0.993 instead of x 1.033. So the threshold explains the breach but not the receipts: with the threshold held the receipts do not rise with a 2% larger asset base (x 0.993), and with full asset pass they rise only 2.9%. Why the receipts respond so weakly to the asset index I did not trace.
- Full asset pass (asset values up as much as GDP): breach 24.5% (+1.8), fund 2,601.0%.

## Is the sign a fault

No fault found, and the model is unchanged. It is a design property meeting an assumption: the payment threshold and the replaced demand are indexed to GDP, the fund income is not, and the effect lever sends only 20% of an output gain (asset pass x capital share) into asset values. The sign follows from those three things together. A "gain that makes the economy larger" raises GDP and what is indexed to it faster than the base the fund lives on. Whether the threshold should follow GDP or follow asset values is a design question for the author, not a fault.

## Not done

One seed; one holder setting; no test of the receipts' weak response to the asset index (a possible follow-up: read run_lines' wealth path with and without the effect); the `none_flat`/`p10_flat` pair changes the baseline, so only its difference is read.
