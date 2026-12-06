# 287c: what the replaced revenue is made of, and the pounds per year

Study run **47547597082** (brief 287c, commit `512f3dc1`, 2026-12-05), read by run 47550110043. Artifact `replaced-revenue-results` (id 15945561083, zip `sha256:bcf0ec763f9d5a61265e5eafa880c11a04cc2a6aa70273fa4435c2527abffd84`). **Every figure below is from that run (287c, `512f3dc1`)** unless it says otherwise. Full tables in `tables.md`, `lines.csv`, `person.csv`. Analysis only: nothing under `model/` changed.

268c's council case was rerun (its `run.py`, x 23.7 and 49.4, scenarios none and A1 to A4, seed 20261118) because the final-run 6 and 7 `council.json` do not hold the lines. All 10,000 paths were run, not the brief's 1,000, so that the rows reconcile: **7,972 stored 268c numbers, none differs** (`tables.md` section 7).

## Read this first
- **"Revenue replaced" (M1d) is not a receipt.** It is the receipts of the taxes already cut, as a share of GDP.
- Pounds are share of GDP × **£2,211.48bn**, the model's base-year GDP: the pack's `wealth_distribution` row `gdp`, dated 2020-22, which the model uses unadjusted as its base. It is not a current nominal GDP figure (year 1 in the model is £2,246.2bn). All pound figures scale with it.
- Real GDP grows **1.5704% a year, the same on every path and in both situations**. "1.1%" and "2.1%" are wealth-growth settings.
- Cells are **P10 / median / mean / P90** over paths. Only means add across lines.
- (a) is 1.1%, net financial and pension; (b) is 2.1%, all four classes. Both lean on the held 2.82% levy.

## 1. The lines, base scenario, £bn a year at base-year GDP (decade means)
| | years 21-30 | years 41-50 | years 91-100 |
|---|---|---|---|
| (a) M1a net WDT | 64 / 115 / 140 / 245 | 31 / 94 / 136 / 306 | 42 / 222 / 291 / 617 |
| (a) M1b levy | 62 | 62 | 62 |
| (a) M1c fund, net of retention | -236 / -130 / -149 / -85 | -100 / 17 / 12 / 130 | -7 / 354 / 311 / 571 |
| (a) R = M1a+M1b+M1c | 21 / 56 / 53 / 77 | 85 / 217 / 211 / 320 | 153 / 714 / 664 / 991 |
| (a) M1d revenue replaced | 14 / 44 / 40 / 55 | 72 / 192 / 181 / 271 | 406 / 672 / 604 / 696 |
| (b) M1a | 203 / 290 / 325 / 492 | 222 / 376 / 428 / 718 | 555 / 1,061 / 1,168 / 1,860 |
| (b) M1b | 62 | 62 | 62 |
| (b) M1c | -354 / -177 / -206 / -95 | -72 / 196 / 164 / 356 | -1,065 / -291 / -365 / 241 |
| (b) R | 146 / 189 / 181 / 209 | 542 / 670 / 654 / 733 | 699 / 779 / 865 / 1,133 |
| (b) M1d | 136 / 177 / 162 / 177 | 534 / 638 / 616 / 654 | 696 / 696 / 692 / 696 |

All decades, years 10, 20, 30, 50, 75 and 100, percent of GDP and the fund balance: `tables.md` sections 1a and 1b. Single years are much noisier than decade means (median net WDT in (a): 9.9% of GDP in year 30, against 1.9% in year 20, 2.0% in year 50 and 5.2% for the mean of years 21-30).

### How the lines add to "revenue replaced"
M1a + M1b + M1c = R holds on every path and year (largest gap 0.0002% of GDP, stored precision). R is what leaves the fund, **including its running cost**; M1d includes cuts the fund **failed to pay for**. So M1d = R − running cost + unmet replacement (release, extra cut, refund timing and unpaid planned cuts are zero to rounding). Largest gap 0.00001% of GDP.

| means, % of GDP, years 91-100 | R | − running cost | + unmet | = M1d |
|---|--:|--:|--:|--:|
| (a) | 30.04 | 5.28 | 2.54 | 27.30 |
| (b) | 39.12 | 8.08 | 0.24 | 31.28 |

The running cost is 20 basis points of a very large fund. By decade: `tables.md` 2a, 2b.

### The "two thirds" premise
It holds for **(a)** at years 91-100 on medians (M1a about £222bn against M1d £672bn, a third); on means M1a is 48% of M1d. It does **not** hold for **(b)**, where mean M1a (52.8% of GDP) exceeds M1d (31.3%).

## 2. Three meanings of "what the WDT raises" (no recommendation)
Means, years 91-100 (and 41-50), % of GDP:

| definition | (a) | (b) | what a paper claim using it would need |
|---|---|---|---|
| M1a: net WDT | 13.18 (6.15) | 52.81 (19.34) | only the wealth tax's cash, net of refunds. It is negative on some paths and years |
| M1a + M1b | 16.00 (8.97) | 55.63 (22.16) | that the levy is part of the WDT. **As modelled it is not paper 6's collection device**: a constant 2.82% of GDP, never credited, paid in loss years too, with no incidence (270c; guru finding 2026-12-05; 284c) |
| R = M1a + M1b + M1c | 30.04 (9.53) | 39.12 (29.59) | calling it "relief paid by the WDT system", not tax raised; the fund, its returns, its retention rule and the levy; and netting off the running cost inside it |

**What the fund contributes.**
- Early on it takes rather than gives. Mean M1c is -6.8% (a) and -9.3% (b) of GDP in years 21-30: receipts and levy are being kept.
- Later it supplies part of R: in (a) 6% in years 41-50, 62% in 81-90, 47% in 91-100; in (b) 25% in 41-50 and 13% in 81-90, then negative (-42%) in 91-100 as it retains again.
- It is very large. Fund balance, % of GDP, P10 / median / mean / P90 at years 91-100: (a) 18 / 981 / 2,628 / 6,820; (b) 244 / 1,907 / 4,056 / 9,890.
- What drives the size: net receipts and the levy retained with no cap on L (case E0), compounding at a mean real return of about 4.7 to 4.8% a year (the same return series in both situations) against GDP growth of 1.57%. Single-year returns run from about -6% (P10) to +15% (P90). The split between levy and WDT in the balance was not isolated here; 268c's side run (47515711843, 1,000 paths) found that without the levy (a) fails the fund on 59.7% of paths.
- A fund of 10 to 40 times GDP is 90 years of compounding with no rate trim, not a forecast (268c's caution).

## 3. The pound series
**Today (pack receipts, year 1).** Six: 8.11% of GDP = £179.4bn (£3,443 per adult). Three: 23.35% = £516.4bn (£9,913). **Nine: 31.46% = £695.7bn (£13,356 per adult)**; 52.09m adults.

**Replaced amount (M1d), base scenario, the single year, £bn at base-year GDP; per adult is the median over 52.09m adults:**

| year | (a) | (a) per adult | (b) | (b) per adult |
|--:|---|--:|---|--:|
| 30 | 21 / 65 / 58 / 84 | £1,240 | 230 / 281 / 262 / 281 | £5,400 |
| 50 | 94 / 241 / 223 / 326 | £4,620 | 587 / 696 / 668 / 696 | £13,360 |
| 100 | 412 / 696 / 615 / 696 | £13,360 | 696 / 696 / 693 / 696 | £13,360 |

£696bn is the ceiling: all nine at base-year GDP. In that year's real GDP the medians are £103bn, £524bn, £3,305bn (a) and £449bn, £1,516bn, £3,305bn (b). M1d includes any unmet part.

**Paths with all nine wholly retired, % (six in brackets):**

| scenario | (a) y30 | (a) y50 | (a) y75 | (a) y100 | (b) y30 | (b) y50 | (b) y75 | (b) y100 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| none | 0 (0) | 0 (72) | 0 (99) | 54 (100) | 0 (98) | 75 (100) | 88 (100) | 96 (100) |
| A1 | 0 (0) | 0 (25) | 0 (88) | 10 (99) | 0 (98) | 0 (100) | 23 (100) | 40 (100) |
| A2 | 0 (0) | 0 (62) | 0 (98) | 39 (99) | 0 (98) | 49 (100) | 63 (100) | 78 (100) |
| A3 | 0 (0) | 0 (0) | 0 (41) | 0 (98) | 0 (89) | 0 (89) | 0 (98) | 15 (99) |
| A4 | 0 (0) | 0 (61) | 0 (97) | 35 (99) | 0 (98) | 52 (100) | 68 (100) | 77 (100) |

No path in either situation has all nine retired by year 30. Years 10 and 20, shares replaced and pounds by scenario: `tables.md` 4a, 4b.

## 4. The average person
**Limit that governs this section: the model's non-payer saving (M4a to M4c) covers only the six.** `runner.core_run` cuts the retirement years to the six and the incidence matrix has six rows. Income tax, NICs and VAT (£516bn, three quarters of the nine) have **no incidence by decile in the model**, so "the saving from all nine" cannot be given by decile or for the median worker. Inheritance tax and CGT are treated as payers' taxes (zero to non-payers). A tax counts only once wholly retired. Figures are **per household** (equivalised-income deciles, ONS), not per adult (the register's 1.93 adults per household, I-D4h, is not applied). Decile membership is by income; the non-payers in a decile are assumed to be like the decile.

**Median worker (decile 5), saving from the six, base:**

| | (a) y30 | (a) y50 | (a) y100 | (b) y30, y50, y100 (median) |
|---|---|---|---|---|
| £ a month | 35 / 35 / 67 / 110 | 110 / 397 / 330 / 397 | 397 / 397 / 397 / 397 | 397 |
| % of income (M4b) | 0.8 / 0.8 / 1.5 / 2.5 | 2.5 / 9.0 / 7.5 / 9.0 | 9.0 | 9.0 |
| % of tax bill (M4a) | 2.6 / 2.6 / 5.0 / 8.1 | 8.1 / 29.3 / 24.4 / 29.3 | 29.3 | 29.3 |

With the six fully gone, by decile (£ a month; % of income; % of tax bill): D1 256; 17.1; 36.2 · D2 301; 12.4; 41.2 · D3 331; 10.9; 33.3 · D4 360; 9.8; 33.7 · D5 397; 9.0; 29.3 · D6 460; 8.9; 29.9 · D7 504; 8.3; 27.3 · D8 559; 7.7; 23.6 · D9 620; 7.3; 22.5 · D10 1,039; 6.7; 17.6. All years and percentiles: `tables.md` 5a, 5b.

**Net WDT of those who pay** (in life, adult-years with positive net WDT in the ten years ending at the year; £ a year at base-year GDP; base):

| | y30 | y50 | y100 |
|---|---|---|---|
| (a) median payer | 403 / 886 / 1,096 / 2,052 | 470 / 1,207 / 1,551 / 3,131 | 601 / 1,777 / 2,292 / 4,654 |
| (a) mean payer | 1,154 / 2,532 / 3,075 / 5,684 | 1,027 / 2,953 / 3,688 / 7,581 | 1,185 / 3,439 / 3,822 / 6,905 |
| (a) adults paying, % (median path) | 42 | 48 | 52 |
| (b) median payer | 1,176 / 2,164 / 2,450 / 4,060 | 2,005 / 3,459 / 4,074 / 7,008 | 294 / 4,852 / 5,394 / 12,035 |
| (b) mean payer | 2,786 / 4,826 / 5,439 / 8,991 | 3,730 / 6,638 / 7,587 / 12,877 | 466 / 7,574 / 7,984 / 16,352 |
| (b) adults paying, % (median path) | 64 | 75 | 55 |

Here "payer" is anyone with positive net WDT that year. **Payers still pay the WDT.** "Taxes cut to zero" can only be said of non-payers, and only once all nine are retired; the shares of paths for that are the table in section 3.

## What the numbers support
| sentence | verdict |
|---|---|
| "The WDT raises £x bn a year by year N" | Only with the definition, situation, scenario, window, median and range named, and as real pounds on a £2,211bn base. Example supported: "in (a), base, net WDT in years 41-50 has a median of £94bn a year (P10 31, P90 306)". A single unqualified £x is **not** supported |
| The same with R or M1d as "what the WDT raises" | **Not supported.** R includes the fund and the levy; M1d is revenue cut, partly unmet |
| "The WDT replaces £696bn (all nine)" by year N | Not by year 30 on any path. By year 50: (a) no path; (b) 75% of paths base, none under A1 or A3. By year 100: (a) 54% base, 0 to 39% in A1 to A4 |
| "The average person's taxes are cut to zero" | **Not supported.** Payers pay the WDT; the model has no per-person incidence of the three largest taxes; and the nine are gone only on the shares of paths above |
| "A median non-payer saves £397 a month" | Supported only as: the median worker's household, the six only, once wholly retired, ONS incidence, no price or wage effects. (a): median £35 at year 30, £397 at year 50 |

## Not shown
The credited levy (284c; rerun in 288c); incidence of income tax, NICs and VAT; the levy's own share of the fund balance; parameter uncertainty (ranges are path sampling only).
