# 421c: why the WDT receipts barely follow the asset index

Code agent, 2026-12-15. Model unchanged. The cells are 419c's: situation a, levy coupled to retirement (411c), holder settings central, x 10, end threshold GBP 150k, 1,000 paths, seed 20261118, years 91 to 100 (window mean over years and paths). Cells: `none`; `p10` (productivity 10%, capital share 0.4, asset pass 0.5); `p10_full_pass` (capital share 1, asset pass 1); `none_flat` and `p10_flat` (payment threshold held in pounds, a labelled test as in 419c). Productivity sizes are ASSUMED. Runs 49545422321, 49546275467, 49623428826 and 49625726686 (all success, all read; each added a split the earlier one showed was needed; the first three cells' numbers are the same in all four). Tables: `tables.md` in the run artifact (`421c-results`), `routes.csv` (the route record) is in the artifact and was not printed in the log; the allocation table in `tables.md` is built from it.

## Early check and exactness

419c's receipts ratios reproduce: p10 1.0328, p10_full_pass 1.0287, p10_flat over none_flat 0.9929 (x 1.033, 1.029, 0.993). The nine factors of the receipts multiply back to the fund's cash receipts to 4.4e-16 (brief: 1e-8); the burden Tap's line record equals run_lines' totals to 1.2e-15; the paid side of the route record equals run_lines' gross tax (231.78 bn a year in none).

## The mechanism

**The tax is assessed on the base, but the part of it that is charged to a route does not follow the base: the extra assessed tax falls on lines that hold no units on any route, and the kernel charges it to nothing.** The factor that carries it is "paid per assessed" (the share of the assessed gain tax that is paid in the year).

| factor, ratio to the base cell | p10 | p10_full_pass | p10_flat |
|---|---|---|---|
| payers | 0.9652 | 0.9695 | 1.0004 |
| wealth per payer (the base) | 1.0581 | 1.0980 | 1.0119 |
| rate at the new wealth | 0.9616 | 0.9962 | 1.0070 |
| gain per rate-weighted wealth | 1.0003 | 0.9991 | 0.9995 |
| **assessed per gain** | 1.0000 | 1.0000 | 1.0000 |
| **paid per assessed** | **1.0481** | **0.9791** | **0.9737** |
| net of refunds | 1.0025 | 1.0029 | 0.9997 |
| death share | 0.9957 | 0.9900 | 0.9998 |
| cash share (the pension lien) | 1.0050 | 0.9988 | 1.0013 |
| receipts | 1.0328 | 1.0287 | 0.9929 |

- **Nothing is damped at the assessment.** Assessed tax equals the rate times the pre-tax gain exactly (factor 1.0000 in every cell). The base and the rate do respond to the asset index: in the held-threshold pair wealth per payer rises 1.2%, the rate at the new wealth 0.7%, the payers do not move, so the tax the kernel assesses rises **1.9%** (1,278.2 to 1,302.4 bn a year). The taxed delta rises 1.3 to 1.4% in every band. Refunds do not move it either (net of refunds 0.9997).
- **The loss is between assessed and charged.** In none the kernel assesses 699.1 bn a year in life; **405.1 bn** is charged to a route (A 143.2, B 71.2, C 0.2, Cv 22.6, D 167.8); **294.0 bn (42%) is charged to no route**. With the threshold held (none_flat) 1,278.2 assessed, 467.7 charged, **810.5 (63%) charged to no route**. 100% of the uncharged tax is on lines that hold no units on any route (`UNALLOC_nounits` equals `ALL less routes` in every cell; lines with units: zero), and all of it on lines with a pension (D8-9 120.5 bn and D10 161.4 bn in none, 96% together; the other 12.1 bn is in the remaining bands, not split in `tables.md`). Those lines are 1.86 million adults in none and 5.59 million (11% of adults) in none_flat.
- **Why the held-threshold receipts fall.** Held threshold, p10 over none: assessed 1.0189, charged to a route 0.9993 (467.7 to 467.4), uncharged 1.0301 (810.5 to 834.9), paid in the year (routes A, B, C, Cv) 0.9921, receipts 0.9929. The whole rise in the assessed tax (+24.1 bn) is on lines with no units (assessed there 818.5 to 842.8, +24.2 bn); the assessed tax on lines with units does not move (459.7 to 459.6). So the receipts follow the charged tax, not the assessed one. In the identity of the table: paid per assessed 0.9737 = charged per assessed 0.9810 x paid per charged 0.9927 (211.6 to 209.9 bn paid of 467.7 to 467.4 charged). The same split holds in the other two cells: p10 1.0481 = 1.0444 x 1.0035; full pass 0.9791 = 0.9853 x 0.9937.
- **The rest of the gap to the assessment is ordinary.** Of the 405.1 bn charged in none, route D (167.8 bn) accrues and pays nothing in the year (settled at a death: 12.5 bn assessed at deaths in the window and the `death_share` factor of 1.70 on the in-life net); routes A, B, Cv pay 97.7 to 97.8% of what they are charged (the holding cap, 2.2 to 2.3%). These move with the base about proportionally (A 1.0307, B 1.0390 in p10) and do not explain the weak response.

## The traced line

One line, read inside `kernel.assess` on the driver's 20-path smoke case (a check of the cause, not part of the study): a D10 line, pension 8.51 (8.43 at the last assessment), units `f` = 0 on all five routes, so every route's declared value is 0 before and after. Delta = +0.0874 (the pension's growth), rate 0.4195, so `L` = 0.0367 is assessed. The routes' shares of the tax are `w[r] / tot` with every `w[r]` and `tot` 0, so `_route_tax` is never called and no route is charged. The fallback in `assess` for a pension-only move (`fb`) uses the route values `Wn`, which are also 0. The pension-lien path (`cap_cb`, 133c) is entered only from `_cap`, i.e. only when a route is charged and cannot pay, so it is not entered either; the lien accrued in the window is 5.5 bn a year (none), against 294 bn uncharged. The tax on that line's pension gain is in `assessed` and in the identity's gain, and in neither the receipts, the lien, nor the write-off.

## Fault or property

**A fault candidate, reported and not fixed.** The specs say the tax a route cannot pay is carried as a lien on the pension and settled at a death up to the pension (N18, `household-arm-paths.md`), and that a line with no units stays at 0 and "cannot carry any flow" (`household-arm-i1-floor.md`). Neither says that the tax on a pension gain of a unit-free line is not collected at all: here it is neither paid, nor carried as a lien, nor written off, and 42 to 64% of the assessed gain tax goes this way. If the intent is that the pension's gain is untaxed in life for such lines, it should be an explicit rule (the tax is then not "assessed" and `wgain`, `assessed` and M-lines would not count it); if the intent is limited recourse as for the lien, the tax should enter the lien. That is a model change and the guru's or author's call.

What follows from it for the fund: the receipts rise with a larger asset base only through the lines that still hold units; the share of adults on lines with no units is itself 3.0 times larger with the threshold held (5.59 against 1.86 million), because more of the base sits above the threshold in pounds. Part of 419c's finding (the fund falls when GDP rises) is therefore this allocation gap and not the threshold indexation alone. Whether charging that tax would move the fund, and by how much, is not measured here.

## Not done

One seed, one holder setting, situation a, x 10 only. The traced line is one line of the smoke case; why lines reach zero units (consumption sells units, the pension is never sold, 223c restart) is taken from the specs, not measured: the share of such lines by year, by band and by wealth is in `tables.md` only as the window mean and the by-year ratios. No model change was made, so the effect of charging the uncharged tax on the receipts, the fund and the breach is not tested; a follow-up brief could add a lever (off by default) that routes the pension-gain tax of a unit-free line into the lien, with a neutrality test.
