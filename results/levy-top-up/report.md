# 412c: the levy top-up, report

Code agent, 2026-12-15. Run 49480785313 (success, read): 60 cells, 1,000 paths, seed 20261118, 300 years, x 10, end GBP 150k, situations a and b, holder settings central and attr0 (register rows; tau_h = 2 x tau_f = 30%), `levy_phase` with_retirement (411c) and fixed at the default only. Default top-up: step 0.22, ceiling 0.9, trigger 0, dwell 1, tau_f false. NO setting is chosen. Tables: `tables.md` in the run artifact.
Breach = a path with any year of replaced revenue not raised above 0.01% of GDP. "Loan alternative" = the baseline's own backstop borrowing (`gov_draw`), the cell with the top-up off.

## Answer to the brief

| Situation a, central, with_retirement | off | default top-up |
|---|---|---|
| breach, % of paths | 22.7 | 22.7 |
| severity of 20% of GDP or more, % of paths | 6.1 | 6.1 |
| borrowing, % of GDP summed over 300 years (mean path) | 0.028 | 0.022 (-20.6%) |
| paths that ever borrow, % | 3.9 | 3.0 |
| top-up receipt in a year the top-up is on, % of GDP | 0 | 0.82 |
| receipt in the year after a baseline shortfall / in all topped years | | 0.81 / 1.15 (ratio 0.70) |

- **Breach and severity do not move.** The breach share is identical to the decimal in all 8 settings and in every sweep cell (step 0.05 to 0.5, ceiling 0.5 to 0.9, trigger 0 to 5, dwell 0 to 10, tau_f on). Severity of 20% or more moves by 0.1 point at most (largest: +0.1 in a attr0, -0.1 in b central and a fixed). Situation b has almost no shortfalls (breach 0.6 to 0.8%) and no borrowing worth the name, so there is nothing to trim.
- **Borrowing falls, by a lot relatively and nothing absolutely.** In situation a the default top-up cuts the summed draw by 20.6% (central), 28.5% (attr0), 27.4% (central, fixed) and 42.6% (attr0, fixed), from baselines of 0.01 to 0.03% of GDP summed over 300 years. The fund at year 100 is unchanged to 0.01 points (2,707%).
- **The caveat holds.** Receipt in the years after a baseline shortfall is 0.35 to 0.70 of the receipt in all topped years (a central 0.70, attr0 0.68; b central 0.51, attr0 0.35; fixed 0.64 to 0.70), as the brief suspected: shortfalls cluster with weak years. The top-up is on in 5 to 9% of years in a and almost never in b.
- **Size.** Mean receipt in a topped year is 0.82% of GDP (central) and 1.6 (attr0), above the guru's 0.2% per average year because it is conditional on being topped; averaged over all years it is 0.07 (central) and 0.14 (attr0) in a, 0.0001 to 0.0002 in b.
- **Not caused by the top-up:** the 411c coupling's cost (breach 22.7% vs 17.9% fixed) is the same with or without it.

I did not test why breach is untouched. The reading consistent with the lever (the first short year is not protected, since the rise follows a shortfall, and a loss year pays nothing) is a reading, not a result.

## Predictions scored (`predictions.md`, written before the code)

- **P1 holds.** Breach moves by 0.0 points everywhere, including step 0.5 (under 2).
- **P2 holds.** Ratio 0.35 to 0.70 in all 8 paired cells (under 0.75). The ratio of 1.00 in the main table's "ratio" column is by construction (it uses each cell's own shortfall years); the paired table is the one that counts.
- **P3 wrong on size.** Borrowing falls by 20 to 43% in a (under 10% predicted), from a tiny base; in b no change.
- **P4 holds.** Severity at 20% or more moves by 0.1 point at most (under 0.5).
- **P5 half right.** The ceiling matters most (borrowing -8.5% at 0.5, -14.9% at 0.7, -20.6% at 0.9; receipt 0.28 to 0.82). The step matters little above 0.05 (-19.3, -20.2, -20.6, -21.3 for 0.05 to 0.5, receipt 0.76 to 0.83). Dwell (-17.2% at 0 to -22.0% at 3) and trigger (-20.6, -18.7, -15.9 at 0, 1, 5) matter about as much as the step. tau_f adds receipt (1.82 vs 0.82, central a, borrowing -30.6%); in attr0 it adds nothing because the attributed share is 0.

## Caveats
One seed; two holder settings; no holder or domicile response (the brief's out of scope); the loan alternative is the model's backstop, not a priced loan. Counts such as 0.1 point are within what 1,000 paths resolve only loosely.
