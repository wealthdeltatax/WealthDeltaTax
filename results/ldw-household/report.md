**Provisional:** receipts peak at 11 to 13% of GDP (a) and 14 to 16% (b) on this arm; the block is 79 to 99% in every cell and no 50% block exists; all of this is provisional until the receipts and fund-return mix is calibrated (run 10 and 432c).

# 434c: the majority block on the household arm

Brief 434c, branch `code/434c-ldw-household`. Study run **50137441615** (`434c ldw household`, commit `ae10d1ff`, `[run]`; 200 paths by 3 seeds 20261118, 20261125, 20261201; 402 cells, 0 errors). Artifact `ldw-household-results` sha256 `1393e9b9f18f88684ac9448caf57ec01a5bf1943d5a4363221374f1eceb8b36a`; `tables.md` `290e3ae7ece30aaf9efda386f7e686ae50f60655d5c817b2c33c9f8ec48a3c00`, `results.json` `542abc5b344cbb84b7dde05152dbc045e5e42053257bef6c8e8b4fbd49bad44f` (read by run 50144647686). A first run, 50135602933, failed on import (no scipy on the runner) and produced nothing. The tables below are in `report_tables.md` (made from `results.json` by `tables.py`) and `tables.md`. Definition: `definition.md`; predictions: `predictions.md`. Block = households whose WDT bill is below their share of the nine retired taxes; bill = cash the state receives over years 1 to 30 (in life net of refunds, at deaths with the heir's tax, the lien settled; a convention, G1). Money in base-year pounds. Median over paths.

## 1. The answer

**On the household arm the WDT cannot raise what 430c's targets ask.** Receipts peak at **11.3 to 13.4% of GDP in situation a and 14.2 to 15.8% in b** (table 1), whatever the shape or cap: the nine are 31.13%. So the targets 20, 25 and 31.13 are not reached in any cell, 15.4 only in b with the proportional and low shapes, and the council shape at its peak (11.3 to 12.3% a, 14.2 to 14.6% b) does not reach 12 in a. The reason is the base: the gains the bills fall on shrink as the rate rises (10.1 to 16% of GDP in a, 15 to 26% in b, section 7), well under the legacy 17 to 20% in a at every target of 8 or more.

**The block never falls near a half.** Its lowest value in the main grid and the tau_0 x k table is **78.8%** of households (b, proportional, at the peak), 81.7% in a. At 8% of GDP it is 92 to 95%, at 5% 97 to 99%, at 3% 99%. **The 50% block does not exist on this arm**, and no target gives a floor below those.

The block is a step function of the wealth lines (each decile is 10% of households), so it moves in steps of about 1 and 10 points: it is the bottom five lines (they pay almost nothing) plus a falling part of D6 to D10a; the complement is D9 to D10a (20 to 40% of them at 8%) and every household of D10b and the Rich List (1% of households).

## 2. The block, main grid (cap 1.0; full grid and caps 0.9, 2, 5 in `report_tables.md`)

| Target (% GDP) | a, proportional | a, council | b, proportional | b, council |
|---|---|---|---|---|
| 3 | 99.1 | 99.0 | 99.1 | 99.0 |
| 8 | 93.4 | 93.4 | 92.4 | 94.3 |
| 12 | 82.7 | peak 11.6: 82.7 | 83.6 | 85.7 |
| 15.4 | peak 12.7: 82.7 | peak 11.6: 82.7 | 78.8 | peak 14.6: 79.8 |

Members save £20,000 to £22,000 a household a year (proportional) or £21,000 (council at 8%); the others pay £21,000 (proportional) or £42,000 to £54,000 (council) more at 8%. Cap above 1.0 changes the peak by -0.3 to +0.7 points of GDP (a: +0.7 at cap 5 for the proportional shape; b: none), the block by at most one step (81.7 against 82.7).

## 3. Against 430c (cap 0.9, 430c's legacy arm: one year, no death settlement; table 4)

At the same receipts the household arm's block is **within 1.7 points of 430c's at 8% or less** and **2.5 to 7 points lower at 12% and above**, where 430c's targets are met only by the legacy arm's larger base. 430c's council cell at 7.68%: block 94.5, others pay £52,750; here at 7.68% with the council shape at tau_m 0.9: **93.4 (a) and 95.3 (b), others pay £44,209 and £62,719**; at tau_m 0.7 (430c's own value): 93.4 and 94.3, £43,847 and £52,614 (b matches 430c's 94.5 and £52,750). So 430c's figures at 8% carry over to the household arm; its figures at 12 to 15% do not (82 to 86 here, 85 to 90 there). The council shape's tau_m at 0.9 against 0.7 matters only to the complement's size in b (+£10,000). Proportional and low shapes differ from the council by £1,000 to £22,000 in the others' extra tax and 0 to 2 points in the block.

## 4. By wealth line and income decile (council shape, 8%, a; `report_tables.md` section 6 and 7)

The lines D1 to D5 pay at most 6% of their year's gain; D6 to D10a pay 21 to 57% of it (0.5 to 1.4% of their wealth a year); **D10b and the Rich List pay 195 to 287% of the year's gain** (3.4 to 3.7% of wealth), because the 100% rate on the year's change and the settlement at death (68 to 75% of their bill is collected at deaths) take more than the average year's gain. **At the largest target each council schedule reaches, at least four lines have implied rates above 100%** (P12; the flag is per line in the run's `lines`): the top lines pay more than the year's average gain because the death settlement takes the whole estate at the cap, not because of an error. The saving by income decile is £7,800 (D1) to £72,800 (D10); the D1 and D2 households are 80% in the block, D5 and above 99%: the low-income deciles hold the D10b and Rich List lines (wealth and income independent). The extra tax of a D10b household is £150,000 to £214,000 a year; of Rich List households £70m to £2.3bn.

## 5. Wealth and income linked (table 9)

Rank correlation raises the block, more at higher targets and correlation: at 12% (a, proportional) 82.7 independent, 87.1 at 0.3, 90.5 at 0.5, 92.5 at 0.6, 98.6 at 0.9. **The ONS 15140 table (rank correlation about 0.49) gives 90.5, the same as 0.5 (within 0.5 point everywhere).** The copula is symmetric and cannot match both ONS tails (top|top 49%, bottom|bottom 40%): the ONS arm uses the table itself. At the 8% targets the gain is 3 to 5 points (93.4 to 97.5). The independence figure is the lowest of the arms. The `proportional` incidence moves the block by -0.1 to +3.9 points.

## 6. Along the council's path (table 11; x 10 and x 34, cap 1.0)

Line flows do not depend on x (checked bit-identical), so one walk serves both. **In years 1 to 30 the block is 10 to 29% at x 10 and 21 to 47% at x 34**, in years 31 to 60 39 to 77% and 67 to 95%, in years 71 to 100 68 to 97% and 83 to 98% (31 reached cells at cap 1.0), against 79 to 99% in the steady state: **the transition is the answer for decades**. The block in years 71 to 100 exceeds that in years 1 to 30 by 38 to 91 points in all 250 readings. In the steady state the saving is the nine's; on the path members' saving is the window's share of it.

## 7. The gains base

Receipts x (change in wealth over bill): a 16.0% of GDP at 1.5% receipts, 13.1 at 8, 10.4 to 10.7 at the peak; b 26.4, 22.5, 15.1 to 15.5. Legacy 17 to 20%: only b at low targets exceeds it. The base falls as the rate rises: that is the ceiling in section 1.

## 8. tau_0 and k (table 8)

At 8% the block is 90.5 to 95.3 across the 12 pairs of the council shape (range 2.9 in a, 4.8 in b), 92.4 to 93.4 for the low shape. Receipts peak the same in every pair (11.6, 14.6). A steeper curve (k 3, tau_0 0.3) lowers the block by up to 3 points and the same peak.

## 9. Both caps lifted (G3)

a at 8%: receipts 8.29 against 7.98, block 93.4 both, others pay £49,725 against £46,220; b at 12%: 12.34 against 11.97, block 85.7 both, £33,350 against £31,240. Lifting the heir's cap adds 3 to 4% to the receipts at the same scale and moves no household across the line. The 100% cap on the heir holds the bill at the estate; above it the state would take more than the estate (a counterfactual, not a design).

## 10. Predictions (`predictions.md`; scores in `report_tables.md` section 13)

| | Result |
|---|---|
| P1 | Held: none of 20 or more reached; a never reaches 15.4. |
| P2 | Held: -0.33 to +0.70 points. |
| P3 | Held: lowest 78.8%. |
| P4 | Held: no rise. |
| P5 | Held in b (85.7 against 83.6, others pay £30,497 against £18,976); a: the council shape does not reach 12 (peak 11.56). |
| P6 | **Partly wrong**: the rise is 0 to 8 points, not 1 to 12; it is 0 where the council shape's block is 99.0 (1% of households are the complement whatever the correlation, until 0.9) and 0.1 to 0.5 at 1.5%. The ONS table is within 0.5 point of 0.5: held. |
| P7 | Held: smallest +0.1. |
| P8 | Held: largest 3.9 points. |
| P9 | Held: 0.0 in both cells. |
| P10 | Held: largest range 4.8 points. |
| P11 | Held: 38 to 91 points. |
| P12 | Held (see section 4). |

## 11. Limits

- **The block is a step function** (decile lines): sizes in points are line sizes, and the p10 to p90 spread (3 to 13 points) is paths, not sampling error of the step.
- **Peak receipts are the largest found on a grid of 17 scales on seed 1**, two more around the best; a narrower peak between grid points would be missed (at most a few tenths of a point of GDP, from the interpolation around the peak).
- **Wealth and income independence** is the main arm and the lowest block; the symmetric copula and the ONS table bound it from above (91 to 99% at the peak).
- **The bill is a 30-year mean per household** (G1); the annual reading would put the top lines in the complement every year.
- **The nine are rescaled** to the household tax bill by decile (430c's incidence, `etb`; `proportional` beside).
- **Lien** on (`pension_gain_lien`, G6): changes receipts by under 0.001 points in the cell tried; off in the early checks.
- **Death wealth** copies 428c's capture (not on main), equal to `measure.csv` to 6 decimals; replace by 428c's version when it merges.
- **The path reading** keeps the line bills of the steady-state walk (flows do not depend on x) and the walk's own share of each tax; 200 paths.
- Targets above the peak are reported as the peak.
