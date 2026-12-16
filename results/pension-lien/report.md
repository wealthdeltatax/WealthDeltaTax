# 425c: the pension-gain tax of a unit-free line, collected as a lien

Code agent (taken over from agent 3 after S1 and S2), 2026-12-15/16. Study run 49650933469 (success, read from its log). 12 cells: the 419c cells (situation a, levy coupled to retirement, holder settings central, x 10, end threshold GBP 150k, 1,000 paths, seed 20261118, 300 years), productivity none and p10 (10%, capital share 0.4, asset pass 0.5, ASSUMED sizes) x the threshold index `gdp_pc`, `asset`, `none`, with the switch `pension_gain_lien` off and on. Figures are means of years 91 to 100 and of paths, billions of pounds a year, unless said. **The switch is off by default; the author rules on the default after reading this.** Mechanism (S1, S2): `kernel.assess` left the gain tax of a line with no units on any route unrouted; with the switch on it goes to the existing lien callback, so it accrues at the lien's rate, is ledgered, and is settled at death up to the pension (138c). Tables: `tables.md` in the run artifact.

## Early check (421c) and the criterion

- **Off reproduces 421c:** gain tax assessed 699.1, charged to no route 294.0 (none, `gdp_pc`); breach 22.7% and 25.7% (419c).
- **On, charged to no route is 0:** the largest share of the assessed tax charged to nothing over the six on-cells is 1.1e-16 (criterion: under 1e-8). Off, the lien path carries exactly 0.0 in all six.

## The cells, switch off beside on

| productivity | index | switch | assessed | to a route | to the lien (unit-free) | to nothing | receipts | lien stock y100, % GDP | fund y100, % GDP | breach % | severity, % GDP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| none | gdp_pc | off | 699.1 | 405.1 | 0.0 | 294.0 | 280.6 | 1.5 | 2,706.7 | 22.7 | 16.0 |
| none | gdp_pc | on | 625.1 | 405.2 | 219.9 | 0.0 | 397.5 | 34.5 | 2,735.6 | 22.6 | 15.9 |
| none | asset | off | 406.1 | 374.7 | 0.0 | 31.5 | 284.5 | 0.4 | 2,580.3 | 18.3 | 17.1 |
| none | asset | on | 404.6 | 375.1 | 29.5 | 0.0 | 294.5 | 4.3 | 2,581.5 | 18.3 | 17.0 |
| none | none | off | 1,278.2 | 467.7 | 0.0 | 810.5 | 272.8 | 3.0 | 3,207.1 | 12.2 | 17.1 |
| none | none | on | 1,012.7 | 468.8 | 544.0 | 0.0 | 631.8 | 86.0 | 3,306.7 | 11.6 | 16.3 |
| p10 | gdp_pc | off | 686.7 | 415.6 | 0.0 | 271.1 | 289.8 | 1.4 | 2,409.3 | 25.7 | 15.6 |
| p10 | gdp_pc | on | 622.3 | 415.7 | 206.6 | 0.0 | 390.5 | 29.5 | 2,431.7 | 25.4 | 15.4 |
| p10 | asset | off | 411.3 | 378.7 | 0.0 | 32.6 | 286.0 | 0.4 | 2,377.1 | 19.2 | 16.6 |
| p10 | asset | on | 409.8 | 379.2 | 30.6 | 0.0 | 296.4 | 4.1 | 2,378.2 | 19.0 | 16.4 |
| p10 | none | off | 1,302.4 | 467.4 | 0.0 | 834.9 | 270.9 | 2.7 | 2,956.1 | 12.4 | 16.1 |
| p10 | none | on | 1,026.6 | 468.5 | 558.1 | 0.0 | 643.1 | 80.2 | 3,051.1 | 12.0 | 15.9 |

Payers (% of adults) do not move with the switch: 56.9 (gdp_pc), 56.1 to 56.2 (asset), 79.8 (none) for none; 54.9, 56.0, 79.8 for p10. "Receipts" is the mean WDT receipt of the 421c chain, which includes the lien's settlements.

## What the lien does

- **The unit-free lines' tax is large against the receipts and small against the fund.** On: receipts rise 1.42 times (280.6 to 397.5, none, `gdp_pc`; 2.86% to 4.05% of GDP), 1.03 times with the asset index and 2.32 times with the threshold in pounds, where the unit-free share was 63% of the assessed tax. The fund at year 100 rises only 1.1% (gdp_pc), 0.05% (asset) and 3.1% (none), because the lien is paid late in a line's life and the fund is 27 to 33 times GDP.
- **Settled at deaths against written off:** none, `gdp_pc`: 225.3 new, 121.7 settled, written off 0.0 (the limited-recourse write-off of 138c does not bind in these cells; `none`, `none`: 0.01). The rest is the stock: 34.5% of GDP at year 100 (29.3 mean of years 91 to 100), still rising; 86.0% with the threshold in pounds. The stock has not reached a steady state at year 100, so the settled flow rises after it.
- **The assessed tax also falls** with the switch on (699.1 to 625.1 in the first cell, 1,278.2 to 1,012.7 with the threshold in pounds); I did not trace why (a line's wealth, hence its later gains, changes once its tax is carried as a lien rather than dropped).
- **Not asked, observed:** the gain tax of unit-free lines is 7.1% of GDP assessed (`gdp_pc`) and 13.0% with the threshold in pounds, so the allocation gap was the single largest line of WDT in those cells.

## Do 419c's results survive

| | switch | `gdp_pc` | `asset` | `none` |
|---|---|---|---|---|
| fund y100, p10 over none | off | 0.890 | 0.921 | 0.922 |
| | on | 0.889 | 0.921 | 0.923 |
| breach, none cell (%) | off | 22.7 | 18.3 | 12.2 |
| | on | 22.6 | 18.3 | 11.6 |
| breach, p10 cell (%) | off | 25.7 | 19.2 | 12.4 |
| | on | 25.4 | 19.0 | 12.0 |

- **The fund fall with a productivity gain survives:** -11.0% off, -11.1% on (`gdp_pc`); -7.9% and -7.9% with `asset`, -7.8% and -7.7% with `none`. It is the denominator effect of 419c.
- **The threshold index's breach spread survives:** 22.7, 18.3, 12.2% off; 22.6, 18.3, 11.6% on. The order is the same; only the pounds-held cell moves (-0.6 points).
- Breach moves by -0.6 to 0.0 points and severity by 0.1 to 0.8 points of GDP in every cell: the lien's receipts arrive late and are small next to a 2,400% to 3,300% fund.

## Not done

One seed; situation a only; the lien's settlement rule, interest and recourse are the existing ones (no new rule); spouse transfers and defined benefit schemes (out of scope); the default. The balance at year 100 is not a steady state.
