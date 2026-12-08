# 315c: decile-specific incidence of income tax, NICs and VAT, and the visible majority

Study run **47998589103** (brief 315c, commit `a037bd3c`, 2026-12-08, 200 paths, seed 20261118, horizon 200 years, 20 cells, none failed); smoke run 47998453009 (two cells, 20 paths) checked the driver first. Artifact `decile-incidence-results` (id 16138829869, `sha256:b8c68e198118705204ebe14297caf6a92720724701cf4c4b3232607631ee18c9`). `tables.md` has every table; `run-47998589103/meta.json` the run record (the per-cell arrays are in the artifact). Rows I-H9a to I-H11j, lever `incidence`, metric M16b.

## What changed in the model
Income tax, NICs and VAT were spread over the income deciles in proportion to gross income. With `incidence: etb` they take the ONS Effects of Taxes and Benefits FYE 2024 shares (Table 2b central; Tables 2c and 13 give the low and high of each row). All three taxes are in the ETB, so no tax keeps the fallback. Employer NICs follow wages and salaries (borne by the employee as lower pay), added to the employee line. The default stays `proportional`; each tax's total over the deciles is unchanged (largest difference 1.5e-11 pounds a household a year, all cells).

Where it moves the incidence (pounds a household a year, the nine at the limit): decile 2 saves 9,612 under the ETB against 11,680 before; decile 10 saves 77,277 against 63,853; decile 1 about the same (8,720 against 8,059). Deciles 2 to 7 save 119 to 133% of their old tax bill under gross-income incidence and 107 to 112% under the ETB; decile 10 rises from 90% to 109%. VAT is the reason: the ETB has VAT regressive, gross-income incidence has it proportional. **The six taxes of phase 1 do not move at all**: none of income tax, NICs and VAT is among them, so every six-tax cell is identical under both incidences.

## Do the five households change verdict? (305c's question)
At the base cell (150,000 an adult end threshold, fixed) almost never. Of 1,600 household x cell x year x set x mode comparisons, **13 verdicts change** (list in `tables.md`), all with the nine retired and all in situation b:
- **ii, minimum wage and owns a home**, turns worse off: situation b, fixed, 150,000, run's share, year 60 (+1,203 to -606), and at 300,000, year 60 (+292 to -817); on the 5m descent at 300,000 and the 1m descent at 150,000 (years 30 and 60, +66 to -84, +138 to -1,416).
- **iv, median earner**, turns worse off at the 600,000 end threshold at year 100 (fixed: +80 to -2,079; 5m descent: +72 to -2,087) and on the 5m descent at 300,000 (+1,815 to -344).
- **v, high earner**, turns better off in year 30 or 100 (e.g. -811 to +12,612, situation b, 5m descent, 600,000).
In situation a and at the 150,000 base cell the five households keep their verdicts under both incidences, though the amounts move: i, ii and iv lose about 2,000 to 2,100 a year at the limit, v gains about 13,400, iii gains about 660.

## The bloc and the burden (M16, M17)
- The bloc moves by 0 to 2 points: situation b fixed, nine, year 60: 78% to 76%, year 100: 82% to 81%; situation a, 90% unchanged at year 100. Its first year above 50% is unchanged (6 in a, 14.5 in b, fixed).
- The transition burden (the share in burden) is unchanged within a point. Where it moves is who bears it: the nine's mean peak burden of decile 10 in situation b falls from 56,914 to 48,897 pounds, deciles 1 and 5 move a few hundred; the rebate-sized figure rises 82.4 to 83.0% of GDP (a, fixed: 40.9 to 41.5). These are 300c's definitions unchanged; the absolute levels are the model's and are not read here.
- The six taxes: identical.

## The visible majority, `maj50` (M16b), and the three readings
**`maj50` equals the stored M16 `half` array for array** (difference 0 over every cell, year, path and method): the code has always compared a payer's position net of its WDT with half the old bill, although the M16 text said "saving". The reading that ignores the WDT is shown as `gross`. Households only; the pack has no adults by decile.

Nine taxes, fixed threshold, mean share of households (proportional / etb):

| reading | situation a, year 60 | a, year 100 | situation b, year 60 | b, year 100 |
|---|---|---|---|---|
| bloc (position above zero) | 83% / 83% | 90% / 90% | 78% / 76% | 82% / 81% |
| `gross` (saving alone at least half the old bill) | 22% / 17% | 88% / 87% | 99% / 98% | 100% / 100% |
| `maj50` (net of WDT, at least half) | 16% / 14% | 66% / 64% | 64% / 62% | 73% / 72% |

- **The first year `maj50` passes 50% of households** (median, nine taxes): 62 (a, fixed), 37 (b, fixed), 60 and 40 (a, b on the 5m descent), 81 and 66 on the 10m, 100-year descent; 1 to 2% of paths in a never get there, none in b. **It does not hold:** in 96 to 98% of the paths that pass it, it later falls back below 50% (the WDT paid by the payer half, loss-year refunds); 0 to 1% hold to the horizon. The `gross` reading holds (88 to 100% of paths) and passes at 33 to 35 in b but 63 to 97 in a.
- **The six taxes alone:** `maj50` first passes at year 76 to 92 in a and 52 to 76 in b, and 2 to 4% of paths never do.
- **The effect of the ETB incidence on `maj50` is small:** 0 to 2 points at any decade, a first year 0 to 2 years later.
- **Ordering.** `maj50` implies the bloc (largest excess 0); the bloc is passed 20 to 60 years earlier than `maj50`; `gross` is above `maj50` except in refund years (largest excess of `maj50` over `gross` 1 pound, a refund year).

## What this does not say
It does not say the ETB shares are the true incidence: they are the ONS's allocation by equivalised disposable income, deciles of individuals, FYE 2024, and Table 2b is flagged by the ONS as under review; low and high of each row are the other two published rankings. Employer NICs by wages is the brief's assumption; the ONS allocates them by consumption. Wealth and income stay independent (the pack has no joint table), so a payer's decile is not known and every decile holds the same payers. The corporate tax, business rates, council tax and the asset taxes keep their earlier splits; the lever moves three taxes. Nothing is designed here, and no tax or WDT rule changes.
