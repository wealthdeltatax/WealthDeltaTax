# 433c S4: the base restated with the pension-gain lien on by default

Run: 1000 paths, horizon 300, seeds [20261118, 20261125, 20261201], 72 cells and 6 neutral units; smoke: False; wall 1072.2 s. Failed jobs: 0. Settings: **off** = `pension_gain_lien` off (421c's world), **net** = on, `lien_netting` net (the default since 433c), **gross** = on, `lien_netting` gross (the lien is collected, accrued and settled as under net, the assessment reads the gross pension).

**Early check (lien off must reproduce 423c and the neutral counts):** met. Got {'a breach': 15.1, 'a neutral': [212, 2], 'b breach': 0.5, 'b neutral': [184, 0]}; wanted {'a breach': 15.1, 'a neutral': [212, 2], 'b breach': 0.5, 'b neutral': [184, 0]}.

## unreactive council

Billions of pounds a year, mean over paths, years 91 to 100, mean over the three seeds; breach is the share of paths with unmet over 1% of GDP in some year (range of the seeds beside it).

### situation a, x 10

| setting | breach % | fund y100 % GDP (p50) | WDT receipts | assessed | collected | lien y100 % GDP | lien new | lien written off | years to six (p50) | years to nine (p50) | breach range |
|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 14.8 | 1,675 | 278.9 | 657.1 | 230.9 | 1.4 | 5.5 | 0.00 | 96.3 | 226.3 | 14.1 to 15.2 |
| net | 14.8 | 1,675 | 368.0 | 600.3 | 230.9 | 28.7 | 195.0 | 0.00 | 96.3 | 233.3 | 14.1 to 15.2 |
| gross | 14.8 | 1,675 | 384.5 | 625.4 | 230.9 | 31.2 | 220.0 | 0.00 | 96.3 | 234.0 | 14.1 to 15.2 |
| net - off | 0.0 | 0 | 89.1 | -56.8 | 0.0 | 27.3 | 189.5 | 0.00 | 0.0 | 7.0 | |
| gross - net | -0.0 | 0 | 16.5 | 25.1 | 0.0 | 2.5 | 25.1 | 0.00 | 0.0 | 0.7 | |

### situation a, x 34

| setting | breach % | fund y100 % GDP (p50) | WDT receipts | assessed | collected | lien y100 % GDP | lien new | lien written off | years to six (p50) | years to nine (p50) | breach range |
|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 88.7 | 0 | 278.9 | 657.1 | 230.9 | 1.4 | 5.5 | 0.00 | 37.0 | 301.0 | 86.8 to 90.1 |
| net | 87.3 | 0 | 368.0 | 600.3 | 230.9 | 28.7 | 195.0 | 0.00 | 37.0 | 301.0 | 85.3 to 88.7 |
| gross | 87.2 | 0 | 384.5 | 625.4 | 230.9 | 31.2 | 220.0 | 0.00 | 37.0 | 301.0 | 85.0 to 88.7 |
| net - off | -1.4 | 0 | 89.1 | -56.8 | 0.0 | 27.3 | 189.5 | 0.00 | 0.0 | 0.0 | |
| gross - net | -0.1 | 0 | 16.5 | 25.1 | 0.0 | 2.5 | 25.1 | 0.00 | 0.0 | 0.0 | |

### situation b, x 10

| setting | breach % | fund y100 % GDP (p50) | WDT receipts | assessed | collected | lien y100 % GDP | lien new | lien written off | years to six (p50) | years to nine (p50) | breach range |
|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 0.6 | 2,888 | 1,064.8 | 1,790.9 | 654.2 | 3.1 | 15.0 | 0.00 | 78.7 | 194.2 | 0.4 to 0.9 |
| net | 0.6 | 2,888 | 1,227.0 | 1,654.0 | 654.2 | 61.6 | 439.0 | 0.00 | 78.7 | 199.3 | 0.4 to 0.9 |
| gross | 0.6 | 2,888 | 1,262.2 | 1,715.4 | 654.2 | 67.8 | 500.4 | 0.00 | 78.7 | 200.0 | 0.4 to 0.9 |
| net - off | 0.0 | 0 | 162.2 | -136.8 | 0.0 | 58.6 | 424.0 | 0.00 | 0.0 | 5.2 | |
| gross - net | 0.0 | 0 | 35.2 | 61.4 | 0.0 | 6.2 | 61.4 | 0.00 | 0.0 | 0.7 | |

### situation b, x 34

| setting | breach % | fund y100 % GDP (p50) | WDT receipts | assessed | collected | lien y100 % GDP | lien new | lien written off | years to six (p50) | years to nine (p50) | breach range |
|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 78.1 | 0 | 1,064.8 | 1,790.9 | 654.2 | 3.1 | 15.0 | 0.00 | 31.0 | 122.3 | 76.9 to 78.8 |
| net | 75.9 | 0 | 1,227.0 | 1,654.0 | 654.2 | 61.6 | 439.0 | 0.00 | 31.0 | 122.3 | 74.3 to 77.3 |
| gross | 75.9 | 0 | 1,262.2 | 1,715.4 | 654.2 | 67.8 | 500.4 | 0.00 | 31.0 | 122.3 | 74.2 to 77.3 |
| net - off | -2.2 | 0 | 162.2 | -136.8 | 0.0 | 58.6 | 424.0 | 0.00 | 0.0 | 0.0 | |
| gross - net | -0.0 | 0 | 35.2 | 61.4 | 0.0 | 6.2 | 61.4 | 0.00 | 0.0 | 0.0 | |

## proactive council (base control, lag 1)

Billions of pounds a year, mean over paths, years 91 to 100, mean over the three seeds; breach is the share of paths with unmet over 1% of GDP in some year (range of the seeds beside it).

### situation a, x 10

| setting | breach % | fund y100 % GDP (p50) | WDT receipts | assessed | collected | lien y100 % GDP | lien new | lien written off | years to six (p50) | years to nine (p50) | breach range |
|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 0.7 | 1,675 | 278.9 | 657.1 | 230.9 | 1.4 | 5.5 | 0.00 | 96.3 | 226.3 | 0.6 to 0.8 |
| net | 0.7 | 1,675 | 368.0 | 600.3 | 230.9 | 28.7 | 195.0 | 0.00 | 96.3 | 233.3 | 0.6 to 0.8 |
| gross | 0.7 | 1,675 | 384.5 | 625.4 | 230.9 | 31.2 | 220.0 | 0.00 | 96.3 | 234.3 | 0.6 to 0.8 |
| net - off | -0.0 | 0 | 89.1 | -56.8 | 0.0 | 27.3 | 189.5 | 0.00 | 0.0 | 7.0 | |
| gross - net | 0.0 | 0 | 16.5 | 25.1 | 0.0 | 2.5 | 25.1 | 0.00 | 0.0 | 1.0 | |

### situation a, x 34

| setting | breach % | fund y100 % GDP (p50) | WDT receipts | assessed | collected | lien y100 % GDP | lien new | lien written off | years to six (p50) | years to nine (p50) | breach range |
|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 0.0 | 197 | 278.9 | 657.1 | 230.9 | 1.4 | 5.5 | 0.00 | 37.0 | 281.2 | 0.0 to 0.1 |
| net | 0.1 | 197 | 368.0 | 600.3 | 230.9 | 28.7 | 195.0 | 0.00 | 37.0 | 224.3 | 0.0 to 0.2 |
| gross | 0.1 | 197 | 384.5 | 625.4 | 230.9 | 31.2 | 220.0 | 0.00 | 37.0 | 222.8 | 0.0 to 0.2 |
| net - off | 0.0 | 0 | 89.1 | -56.8 | 0.0 | 27.3 | 189.5 | 0.00 | 0.0 | -56.8 | |
| gross - net | 0.0 | 0 | 16.5 | 25.1 | 0.0 | 2.5 | 25.1 | 0.00 | 0.0 | -1.5 | |

### situation b, x 10

| setting | breach % | fund y100 % GDP (p50) | WDT receipts | assessed | collected | lien y100 % GDP | lien new | lien written off | years to six (p50) | years to nine (p50) | breach range |
|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 0.0 | 2,888 | 1,064.8 | 1,790.9 | 654.2 | 3.1 | 15.0 | 0.00 | 78.7 | 194.3 | 0.0 to 0.1 |
| net | 0.0 | 2,888 | 1,227.0 | 1,654.0 | 654.2 | 61.6 | 439.0 | 0.00 | 78.7 | 199.3 | 0.0 to 0.1 |
| gross | 0.0 | 2,888 | 1,262.2 | 1,715.4 | 654.2 | 67.8 | 500.4 | 0.00 | 78.7 | 200.0 | 0.0 to 0.1 |
| net - off | 0.0 | 0 | 162.2 | -136.8 | 0.0 | 58.6 | 424.0 | 0.00 | 0.0 | 5.0 | |
| gross - net | 0.0 | 0 | 35.2 | 61.4 | 0.0 | 6.2 | 61.4 | 0.00 | 0.0 | 0.7 | |

### situation b, x 34

| setting | breach % | fund y100 % GDP (p50) | WDT receipts | assessed | collected | lien y100 % GDP | lien new | lien written off | years to six (p50) | years to nine (p50) | breach range |
|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 0.0 | 325 | 1,064.8 | 1,790.9 | 654.2 | 3.1 | 15.0 | 0.00 | 31.0 | 109.0 | 0.0 to 0.0 |
| net | 0.0 | 325 | 1,227.0 | 1,654.0 | 654.2 | 61.6 | 439.0 | 0.00 | 31.0 | 109.0 | 0.0 to 0.1 |
| gross | 0.0 | 325 | 1,262.2 | 1,715.4 | 654.2 | 67.8 | 500.4 | 0.00 | 31.0 | 109.0 | 0.0 to 0.0 |
| net - off | 0.0 | 0 | 162.2 | -136.8 | 0.0 | 58.6 | 424.0 | 0.00 | 0.0 | 0.0 | |
| gross - net | -0.0 | 0 | 35.2 | 61.4 | 0.0 | 6.2 | 61.4 | 0.00 | 0.0 | 0.0 | |

## The 423c cell and the neutral counts (what moves with the default)

The 423c cell is the unreactive x 10 cell of seed 20261118 (breach share, % of 1,000 paths); the neutral counts are the horizon study's unit (1,000 paths, horizon 100, scenario none, the 268c pace): political failures and fund failures. Wanted at lien off: 15.1 and 0.5; 212 and 2 (a), 184 and 0 (b).

| cell | off | net | gross |
|---|---|---|---|
| 423c cell, situation a (breach %) | 15.1 | 15.1 | 15.0 |
| 423c cell, situation b (breach %) | 0.5 | 0.5 | 0.5 |
| neutral counts, situation a (political / fund failures) | 212 / 2 | 212 / 2 | 212 / 2 |
| neutral counts, situation b (political / fund failures) | 184 / 0 | 184 / 0 | 184 / 0 |

## Gross against net: how much more the gross reading collects, and whether the ordering survives

Receipts and the assessment, gross less net, mean over the cells (billions a year, years 91 to 100); the ordering is checked on the proactive against the unreactive council (breach share lower or equal in how many cells; the largest gap in the median years to six).

| setting | WDT receipts, gross - net (all cells) | assessed, gross - net | cells with proactive breach <= unreactive | cells | largest |six_p50 proactive - unreactive| (years) |
|---|---|---|---|---|---|
| off |  |  | 4 | 4 | 0.0 |
| net |  |  | 4 | 4 | 0.0 |
| gross | 25.8 | 43.2 | 4 | 4 | 0.0 |

No default change and no recommendation: `lien_netting` is a council decision (author, 2026-12-16); gross is an upper bound on receipts.

