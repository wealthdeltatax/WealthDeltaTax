# 503c hand cases

Kernel runs (`hand.py`), GBP m. tau_0 4%, k_ln 1, threshold index 1. `end-point` reads the rate at the new wealth; `area` charges the area under the curve. Positive net = the state gets less.

## study (top 0.9, ratio 0.5)

| case | rule | donor refund assessed | recipients pay | net refund to the family |
|---|---|---|---|---|
| 100 gives 10 to each of 9 heirs | end-point | 61.2 | 61.2 | 0 |
| 100 gives 10 to each of 9 heirs | area | 75 | 44.1 | 30.9 |
| 100 gives 1 to a holder of 0.3 | end-point | 0.872 | 0.259 | 0.613 |
| 100 gives 1 to a holder of 0.3 | area | 0.872 | 0.175 | 0.697 |

| holder | end-point | area |
|---|---|---|
| 10 to 11, kept | 0.696 | 0.688 |
| 10 to 11, the gain spent in the year | 0 | 0 |
| 1 to 10 in one year | 6.12 | 4.79 |

## reviewer fit (top 0.7, ratio 1.0)

| case | rule | donor refund assessed | recipients pay | net refund to the family |
|---|---|---|---|---|
| 100 gives 10 to each of 9 heirs | end-point | 42.1 | 42.1 | 0 |
| 100 gives 10 to each of 9 heirs | area | 56.2 | 28.5 | 27.8 |
| 100 gives 1 to a holder of 0.3 | end-point | 0.667 | 0.146 | 0.521 |
| 100 gives 1 to a holder of 0.3 | area | 0.667 | 0.0959 | 0.571 |

| holder | end-point | area |
|---|---|---|
| 10 to 11, kept | 0.483 | 0.476 |
| 10 to 11, the gain spent in the year | 0 | 0 |
| 1 to 10 in one year | 4.21 | 3.11 |

## The refund is capped by what was paid (study schedule, shares; a gift of 1)

| donor | rule | paid before | refund assessed | refund received |
|---|---|---|---|---|
| held 100 at launch, nothing paid | end-point | 0 | 0.872 | 0 |
| held 100 at launch, nothing paid | area | 0 | 0.872 | 0 |
| rose from 10 to 100 and paid | end-point | 78.5 | 0.778 | 0.778 |
| rose from 10 to 100 and paid | area | 75 | 0.795 | 0.795 |
