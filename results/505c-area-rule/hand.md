# 505c hand cases

Kernel runs (`hand.py`), one line, GBP m. W_min 0.1500; tau_0 0.04, tau_m 0.7, k_ln 1; threshold index 1. A tax is +, a refund -. `assessed` is what the rule computes; a refund is paid only up to the kernel caps (in shares, only the units handed over come back), so read the settled result in the last two columns. End holding is net of any unpaid lien; paid from outside is the net cash of the income mode.

## Rise 5 to 8

| paid in | rule | assessed by year | assessed, net | end holding less lien | paid from outside |
|---|---|---|---|---|---|
| cash | end-point | 1.604 | 1.604 | 8 | 1.604 |
| cash | area | 1.515 | 1.515 | 8 | 1.515 |
| shares | end-point | 1.604 | 1.604 | 6.396 | 0 |
| shares | area | 1.515 | 1.515 | 6.485 | 0 |
| deferred | end-point | 1.604 | 1.604 | 6.396 | 0 |
| deferred | area | 1.515 | 1.515 | 6.485 | 0 |

## Round trip 10, 100, 10

| paid in | rule | assessed by year | assessed, net | end holding less lien | paid from outside |
|---|---|---|---|---|---|
| cash | end-point | 61.48, -50.5 | 10.98 | 10 | 10.98 |
| cash | area | 59.35, -59.35 | 0 | 10 | 0 |
| shares | end-point | 61.48, -14.78 | 46.7 | 10 | 0 |
| shares | area | 59.35, -22.34 | 37.01 | 10 | 0 |
| deferred | end-point | 61.48, 0 | 61.48 | -51.48 | 0 |
| deferred | area | 59.35, -23.5 | 35.85 | -25.85 | 0 |

## Heir from zero

| received | end-point | area | end-point share | area share |
|---|---|---|---|---|
| 1 | 0.2014 | 0.109 | 20.1% | 10.9% |
| 10 | 5.611 | 4.195 | 56.1% | 41.9% |
| 100 | 68.31 | 63.55 | 68.3% | 63.5% |
| 1000 | 698.3 | 689.6 | 69.8% | 69% |

## One jump against the same growth over five years (paid in cash)

| growth | rule | one year | five years | jump less steps |
|---|---|---|---|---|
| 5 to 8 | end-point | 1.604 | 1.535 | 0.0691 |
| 5 to 8 | area | 1.515 | 1.515 | 0 |
| 10 to 100 | end-point | 61.48 | 60.02 | 1.455 |
| 10 to 100 | area | 59.35 | 59.35 | 0 |
