# 262c: does settling the pension-secured lien in cash each year move the boundary?

Study run 47403846737 (read by workflow run 47408218258; artifact `settlement-results`, `tables.md` sha256 prefix 2a2078a7 as downloaded). Every number is in `tables.md` and the csv files beside it. Cases: the 255c corrected reinvestment, net financial and pension, 1.1% (s 68.64) and 2.1% (s 98.17), and the reference with no extra gain; the s held fixed. Stage A: 200 paths, seed 1. Stage B: 1,000 paths, three seeds (pooled 3,000), the 251c x grid (1 to 10, 13 points).

## Verdict: the hypothesis is false at the boundary

Settling the whole lien in the year it arises (f = 1, drawn from the pension) does not move the boundary beyond its interval, so the 251c and 255c boundaries are not an artefact of the deferral:

| case | f = 0 (today) | f = 1 (settled in the year) |
|---|---|---|
| net financial and pension, 1.1% | 3.272 (95% 3.167 to 3.384) | 3.272 (3.167 to 3.388) |
| net financial and pension, 2.1% | 5.338 (5.126 to 5.549) | 5.356 (5.129 to 5.576) |

The 1.1% boundary is the same to three decimals; the 2.1% boundary moves by +0.018 with an interval of about 0.4. At x 3, 4, 5, 6 the success shares at f = 1 equal those at f = 0 in every cell at 1.1% (for example 78.7, 66.1, 56.5, 46.6%), and differ by at most 0.2 points at 2.1% (77.4% against 77.4% at x 5; 70.2% against 70.0% at x 6). The realised growth at x 5 is 1.076% against 1.076% (1.1% case) and 2.069% against 2.074% (2.1% case). The driver's gate (the f = 1 interval wholly above the f = 0 interval at a case) stayed closed, so stage C (the share curve, the accrual and the capped designs) did not run, as the brief says. Nothing was changed in the headline.

**Off equals today:** f = 0 against `results/255c-headline-corrected/by_s_x.csv`: 12 cells (success and fund failure at x 3, 4, 5, 6, cases 0, 1, 2), 0 differences. At 20 paths the override at f = 0 also equalled the unmodified run (0 differences).

## The lien measured (stage A, % of GDP, mean over paths)

The lien is late and small until the last decades, then it is large as a stock (`tables.md` section 1, `lien_decade.csv`). Over 100 years the new lien is 8.8% of the cash WDT at 1.1% and 22.3% at 2.1%; its accrual at the deferral rate adds 2.2% and 5.6%; nothing is written off. The ledger does not depend on x (x 3 and 5 are identical).

| decade | 1 to 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|--:|--:|--:|--:|--:|--:|--:|
| 1.1%: new lien | 0 | 0.05 | 0.13 | 0.30 | 0.53 | 0.99 | 2.07 |
| 1.1%: settled today | 0 | 0 | 0 | 0.01 | 0.08 | 0.24 | 3.94 |
| 1.1%: balance at the close | 0 | 0.24 | 1.11 | 3.42 | 7.46 | 13.95 | 23.92 |
| 2.1%: new lien | 0 to 0.03 | 0.33 | 0.72 | 1.56 | 2.44 | 4.25 | 9.55 |
| 2.1%: settled today | 0 | 0 | 0 | 0.10 | 0.44 | 1.28 | 18.05 |
| 2.1%: balance at the close | 0 to 0.1 | 1.74 | 7.33 | 19.09 | 37.23 | 65.41 | 107.36 |

- **Assessed, paid in cash, carried.** Assessed = cash + new lien - settled. By class, the cash receipts are net financial, property and physical (`lien_decade.csv`, `receipts_*`); the lien itself is secured on the pension, so the class that carries it is the pension. By line (decade 5): at 1.1% the new lien falls on D10a (59%), D9 (27%), D10b (8%) and D8 (5%); at 2.1% on D10a (49%), D9 (31%), D10b (10%) and D8 (7%).
- **Who carries it.** The share of the weighted population with a new lien in the year is 0.05% (1.1%) or 0.3% (2.1%) in decade 5 and 1.4% or 3.1% in decade 10 (stage A).
- **The horizon.** Today the balance is settled at the death or at the horizon: the year-100 settlement is a mean 35.8% of GDP (median 2.5, p90 61.7) at 1.1% and 164.3% (median 62.9, p90 292.1) at 2.1%. It is why the mean M1a of decade 10 is 12.5% (1.1%) and 29.6% (2.1%) of GDP today and 10.6% and 20.9% at f = 1.

## What settling in cash changes (stage A)

Cash receipts rise in decades 5 to 9 by 0.05 to 0.7 points of GDP at 1.1% and by 0.3 to 2.9 points at 2.1% (for example decade 9: 7.55 to 8.27 and 11.45 to 14.34), and the last decade falls (12.47 to 10.62; 29.59 to 20.91), because the year-100 spike is gone and the accrual (2.2% and 5.6% of the cash WDT) is not earned.

**Why the boundary does not move (observed, not the full cause).** The first year in which committed replacement goes unmet is a median 54 to 68 years at the 1.1% boundary and 54 at the 2.1% one (`results/255c-headline-corrected/by_s_x.csv`, P14d), before the lien has reached a size that matters. A local diagnostic (not committed; seed 1, 200 paths, 2.1%, x 5) found the fund's receipts R differ between f = 0 and f = 1 by up to 376 billion pounds in a year and the political flag differs in some path-years, but the first unmet year is the same in all 200 paths. I did not test the cause further.

## Liquidity stress at f = 1 (stage B, mean of the three seeds, x 5)

The draw is small per household and falls on few: in decade 5, 0.09% (1.1%) and 0.40% (2.1%) of the weighted population draw; in decade 10, 1.6% and 3.4%. Among those who draw, the draw over the pension before it is a median 1.0% a year in decade 5 and 0.9% to 1.2% in decade 10 (p90 3.6% to 4.5%); the mean draw per drawing adult is 81 (1.1%) and 92 thousand pounds (2.1%) in decade 5 and 213 and 467 thousand in decade 10. No line is short of pension (the share unsettled is 0 in every decade shown), so the limited-recourse case did not arise. This is the stress the full settlement would add; it does not change success, so it is not a cost the boundary pays for.

## Caveats
- The settlement is a driver-level override of the household hook, not a model change: a share f of each year's new lien is drawn from the pension and paid at once, with `settle`'s arithmetic on the part drawn. The pension of those lines is lower from then on, and the effect on growth is in the realised figures above. The lien's accrual at the deferral rate is not earned at f = 1, which is part of the fall in the last decade.
- Success is the 255c measure (no committed replacement left unmet over 100 years). A bounded liquidity cost (the draw statistics) or a different test would answer a different question.
- Stage C (the middle designs) is built and was smoke-tested at 20 paths but did not run on the real grid.
- The 1.1% and 2.1% cases are the net financial and pension reading; the all-classes readings were not run.

## Files
`tables.md`, `lien_decade.csv`, `boundary.csv`, `designs.csv`, `stress.csv`, `equality.json`, `gate.json`, `run.py`, `tables.py`. `settle_points.json` and `settle_paths.npz` stay in the artifact.
