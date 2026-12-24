# 424c: the payment threshold indexed to GDP, to asset values or held in pounds

Code agent, 2026-12-15. Run 49623871801 (success, read): 6 cells, 1,000 paths, seed 20261118, 300 years, situation a, levy coupled to retirement (411c), holder settings central, x 10, end threshold GBP 150k; productivity none and 10% (419c's p10: capital share 0.4, asset pass 0.5, ASSUMED sizes). **Each index is a scenario, not a recommendation: the model offers all three and picks none; which is right is the council's decision.** Tables: `tables.md` in the run artifact.

## What was added

Lever `threshold_path` `index`: `gdp_pc` (default; W_min moves with GDP per head; every default run is as before, byte for byte: a 20-path rough run on main and on this branch differs only in `levers_sha256`), `asset`, or `none` (W_min and the income allowance held in pounds, the existing `index='none'`). Household arm only; works under `fixed`, `descending`, `triggered` and `controlled` (rough runs of each ran; the smoke files cover controlled and descending) and under the council controls (the study runs the council).

**Definition chosen (one):** the lines' aggregate wealth per adult, not the pack's asset-price index: W_min(t) = end threshold x a(t) / a(1), where a(t) is the walk's mean wealth per adult at the start of year t (the base's weights; wealth after the earlier years' returns, consumption and tax), read before year t's tax, so no circularity with the year's own tax. It needs no new input. Year 1 has factor 1 (GDP per head's year-1 factor is 1 plus that year's growth). The income allowance keeps GDP per head. The factor follows the walk's wealth net of WDT paid, so a heavier tax slows the threshold; the pack's price index would not. Not tested against that alternative.

## The three side by side (year 100, means of paths)

| productivity | index | breach % | severity 20%+ % | fund % of GDP | payers (thousands) | WDT % of GDP (yrs 91-100) |
|---|---|---|---|---|---|---|
| none | gdp_pc | 22.7 | 6.1 | 2,706.7 | 29,632 | 2.856 |
| none | asset | 18.3 | 6.3 | 2,580.3 | 29,129 | 2.895 |
| none | none | 12.2 | 4.5 | 3,207.1 | 41,937 | 2.779 |
| p10 | gdp_pc | 25.7 | 6.5 | 2,409.3 | 28,630 | 2.679 |
| p10 | asset | 19.2 | 5.7 | 2,377.1 | 29,091 | 2.646 |
| p10 | none | 12.4 | 3.8 | 2,956.1 | 41,952 | 2.508 |

Payers in year 1 are 26,046 thousand in all six.

## What the productivity gain does under each index (p10 against none)

| index | breach, points | fund at year 100 | payers at year 100 | fund in pounds | GDP |
|---|---|---|---|---|---|
| gdp_pc | +3.0 (22.7 to 25.7) | -11.0% | x 0.966 | x 0.979 | x 1.095 |
| asset | +0.9 (18.3 to 19.2) | -7.9% | x 0.999 | x 1.013 | x 1.095 |
| none | +0.2 (12.2 to 12.4) | -7.8% | x 1.000 | x 1.014 | x 1.095 |

- **Early check:** with `gdp_pc` the breach shares are 22.7 and 25.7, 419c's; none and p10 with the threshold in pounds are 12.2 and 12.4, 419c's flat cells.
- **As 419c found, the GDP index carries the productivity effect on breach and payers.** Under `asset` the gain leaves payers at year 100 unchanged (x 0.999) and moves breach 0.9 points, a quarter of the GDP-indexed 3.0.
- **The fund as a share of GDP still falls 7.9% under `asset` and 7.8% under `none`**, where the fund in pounds is up 1.3 to 1.4% and GDP up 9.5%: that part is the larger denominator, which no choice of threshold index changes (419c).
- **The brief's expectation did not hold:** with productivity 0 and `asset` the breach is 18.3%, not near 22.7. The three levels differ even with no gain: `asset` lies between GDP-indexed (22.7) and pounds (12.2), with 29.7 million payers in year 50 against 28.4 (gdp_pc) and 36.7 (none). So the asset factor rises more slowly than GDP per head in the base run, and the base cell is not the same under the two indexes (a threshold that follows the base's growth changes more than how the growth enters). I did not measure the factor itself; the payers and the breach are what the run shows.
- Severity (20% of GDP or more) and the median year the six are replaced (96 to 101) move little across the cells.

## Not done

One seed, one holder setting, situation a only; the pack's price index as the other definition; the receipts' weak response to the asset index (421c, out of scope); which index to use.
