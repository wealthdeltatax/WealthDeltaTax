# 505c hand cases

Kernel runs (`hand.py`), one line, GBP m. W_min 0.1500; tau_0 0.04, tau_m 0.9, k_ln 1; threshold index 1. A tax is +, a refund -. `assessed` is what the rule computes; a refund is paid only up to the kernel caps (in shares, only the units handed over come back), so read the settled result in the last two columns. End holding is net of any unpaid lien; paid from outside is the net cash of the income mode.

## Rise 5 to 8

| paid in | rule | assessed by year | assessed, net | end holding less lien | paid from outside |
|---|---|---|---|---|---|
| cash | end-point | 1.924 | 1.924 | 8 | 1.924 |
| cash | area | 1.797 | 1.797 | 8 | 1.797 |
| shares | end-point | 1.924 | 1.924 | 6.076 | 0 |
| shares | area | 1.797 | 1.797 | 6.203 | 0 |
| deferred | end-point | 1.924 | 1.924 | 6.076 | 0 |
| deferred | area | 1.797 | 1.797 | 6.203 | 0 |

## Round trip 10, 100, 10

| paid in | rule | assessed by year | assessed, net | end holding less lien | paid from outside |
|---|---|---|---|---|---|
| cash | end-point | 78.47, -61.25 | 17.22 | 10 | 17.22 |
| cash | area | 75.04, -75.04 | 0 | 10 | 0 |
| shares | end-point | 78.47, -6.982 | 71.49 | 9.135 | 0 |
| shares | area | 75.04, -15.59 | 59.44 | 10 | 0 |
| deferred | end-point | 78.47, 0 | 78.47 | -68.47 | 0 |
| deferred | area | 75.04, -16.17 | 58.86 | -48.86 | 0 |

## Heir from zero

| received | end-point | area | end-point share | area share |
|---|---|---|---|---|
| 1 | 0.213 | 0.113 | 21.3% | 11.3% |
| 10 | 6.805 | 4.901 | 68.1% | 49% |
| 100 | 87.19 | 79.94 | 87.2% | 79.9% |
| 1000 | 897.1 | 883.3 | 89.7% | 88.3% |

## One jump against the same growth over five years (paid in cash)

| growth | rule | one year | five years | jump less steps |
|---|---|---|---|---|
| 5 to 8 | end-point | 1.924 | 1.825 | 0.09931 |
| 5 to 8 | area | 1.797 | 1.797 | 0 |
| 10 to 100 | end-point | 78.47 | 76.11 | 2.356 |
| 10 to 100 | area | 75.04 | 75.04 | 0 |
