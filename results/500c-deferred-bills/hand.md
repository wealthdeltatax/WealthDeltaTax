# 500c S1 hand cases

Written by `hand.py`. GBP m, one line holding one asset, W_min 0.150, the 505c study schedule. + is tax, - refund. `area` is the recommended rule; `end-point` is today's default.

## 1. Route D today (kernel)

The bill accrues in `A_D` at each assessment and is not netted from net worth. A refund cancels it first.

### No reset: 10, 100, 10, area

| step | assessed | owed (A_D) | holding | holding less owed |
|---|---|---|---|---|
| year 1: value 100.00 | 75.04 | 75.04 | 100.00 | 24.96 |
| year 2: value 10.00 | -75.04 | 0.00 | 10.00 | 10.00 |
| horizon settlement | - | 0.00 | 10.00 | 10.00 |

Unpaid (bill above the holding): 0.00. Refund held back by the caps: 0.00.

### No reset: 10, 100, 10, end-point

| step | assessed | owed (A_D) | holding | holding less owed |
|---|---|---|---|---|
| year 1: value 100.00 | 78.47 | 78.47 | 100.00 | 21.53 |
| year 2: value 10.00 | -61.25 | 17.22 | 10.00 | -7.22 |
| horizon settlement | - | 0.00 | 0.00 | 0.00 |

Unpaid (bill above the holding): 7.22. Refund held back by the caps: 0.00.

### Soft reset at the top, area

| step | assessed | owed (A_D) | holding | holding less owed |
|---|---|---|---|---|
| year 1: value 100.00 | 75.04 | 0.00 | 24.96 | 24.96 |
| year 2: value 10.00 | -15.59 | 0.00 | 10.00 | 10.00 |
| horizon settlement | - | 0.00 | 10.00 | 10.00 |

Unpaid (bill above the holding): 0.00. Refund held back by the caps: 8.09.

### Soft reset at the top, end-point

| step | assessed | owed (A_D) | holding | holding less owed |
|---|---|---|---|---|
| year 1: value 100.00 | 78.47 | 0.00 | 21.53 | 21.53 |
| year 2: value 10.00 | -6.98 | 0.00 | 9.13 | 9.13 |
| horizon settlement | - | 0.00 | 9.13 | 9.13 |

Unpaid (bill above the holding): 0.00. Refund held back by the caps: 0.00.

### Death: the heir's tax (value 10, unchanged)

| rule | heir's tax | owed after the death (A_D) | heir's holding |
|---|---|---|---|
| area | 4.90 | 4.90 | 10.00 |
| end-point | 6.81 | 6.81 | 10.00 |

## 2. Route D under the decisions (worked by hand, not the kernel)

The basis moves only at a reset, sale or death. A reset bill is due at once. "Outside cash": the bill and refund do not touch the asset. "Sells part": the owner sells a share of the asset to pay.

### area

| case | bill at 100 | second event | end net worth | net tax |
|---|---|---|---|---|
| no reset | 0.00 | 0.00 at any later reset at 10 | 10.00 | 0.00 |
| soft reset at 100, outside cash, later reset at 10 | 75.04 | -75.04 | 10.00 | 0.00 |
| soft reset at 100, sells part, later reset at 10 | 75.04 | -15.59 | 18.09 | 59.44 |
| sold at 100, holds the cash | 75.04 | none | 24.96 | 75.04 |
| sold at 100, puts the cash in an asset that then falls 90% | 75.04 | -15.59 when that loss is assessed | 18.09 | 59.44 |

### end-point

| case | bill at 100 | second event | end net worth | net tax |
|---|---|---|---|---|
| no reset | 0.00 | 0.00 at any later reset at 10 | 10.00 | 0.00 |
| soft reset at 100, outside cash, later reset at 10 | 78.47 | -61.25 | 10.00 | 17.22 |
| soft reset at 100, sells part, later reset at 10 | 78.47 | -6.98 | 9.13 | 71.49 |
| sold at 100, holds the cash | 78.47 | none | 21.53 | 78.47 |
| sold at 100, puts the cash in an asset that then falls 90% | 78.47 | -6.98 when that loss is assessed | 9.13 | 71.49 |

Today the model has no sale event; "sold at the top" is the reset bill with the proceeds held as cash. These rows apply no refund cap. The kernel caps a refund at the tax paid and at the current value of the units the state took; under that second cap the "sells part" rows end at the kernel's soft-reset figures in section 1 (10.00 area, 9.13 end-point).

## 3. Route B: immediate payment (sale of units) against the lien (kernel)

`net` is holding less lien. `lien` mode is in the kernel but no run uses it (finding B1).

### Constant after one rise, lien rate 0, area

| year | asset value | payer: bill | payer: net | deferrer: bill | deferrer: net | lien |
|---|---|---|---|---|---|---|
| 1 | 100 | 75.04 | 24.96 | 75.04 | 24.96 | 75.04 |
| 2 | 100 | 0.00 | 24.96 | 0.00 | 24.96 | 75.04 |
| 3 | 100 | 0.00 | 24.96 | 0.00 | 24.96 | 75.04 |
| horizon | 100 | - | 24.96 | - | 24.96 | 0.00 |

Deferrer unpaid at the horizon: 0.00.

### Constant after one rise, lien rate 0, end-point

| year | asset value | payer: bill | payer: net | deferrer: bill | deferrer: net | lien |
|---|---|---|---|---|---|---|
| 1 | 100 | 78.47 | 21.53 | 78.47 | 21.53 | 78.47 |
| 2 | 100 | 0.00 | 21.53 | 0.00 | 21.53 | 78.47 |
| 3 | 100 | 0.00 | 21.53 | 0.00 | 21.53 | 78.47 |
| horizon | 100 | - | 21.53 | - | 21.53 | 0.00 |

Deferrer unpaid at the horizon: 0.00.

### Constant after one rise, lien rate 2%, area

| year | asset value | payer: bill | payer: net | deferrer: bill | deferrer: net | lien |
|---|---|---|---|---|---|---|
| 1 | 100 | 75.04 | 24.96 | 75.04 | 24.96 | 75.04 |
| 2 | 100 | 0.00 | 24.96 | -1.19 | 24.66 | 75.34 |
| 3 | 100 | 0.00 | 24.96 | -1.19 | 24.34 | 75.66 |
| horizon | 100 | - | 24.96 | - | 24.34 | 0.00 |

Deferrer unpaid at the horizon: 0.00.

### Constant after one rise, lien rate 2%, end-point

| year | asset value | payer: bill | payer: net | deferrer: bill | deferrer: net | lien |
|---|---|---|---|---|---|---|
| 1 | 100 | 78.47 | 21.53 | 78.47 | 21.53 | 78.47 |
| 2 | 100 | 0.00 | 21.53 | -1.22 | 21.18 | 78.82 |
| 3 | 100 | 0.00 | 21.53 | -1.22 | 20.82 | 79.18 |
| horizon | 100 | - | 21.53 | - | 20.82 | 0.00 |

Deferrer unpaid at the horizon: 0.00.

### Falls back: 10, 100, 10, area

| year | asset value | payer: bill | payer: net | deferrer: bill | deferrer: net | lien |
|---|---|---|---|---|---|---|
| 1 | 100 | 75.04 | 24.96 | 75.04 | 24.96 | 75.04 |
| 2 | 10 | -15.59 | 10.00 | -16.17 | -48.86 | 58.86 |
| horizon | 10 | - | 10.00 | - | 0.00 | 0.00 |

Deferrer unpaid at the horizon: 48.86.

### Falls back: 10, 100, 10, end-point

| year | asset value | payer: bill | payer: net | deferrer: bill | deferrer: net | lien |
|---|---|---|---|---|---|---|
| 1 | 100 | 78.47 | 21.53 | 78.47 | 21.53 | 78.47 |
| 2 | 10 | -6.98 | 9.13 | 0.00 | -68.47 | 78.47 |
| horizon | 10 | - | 9.13 | - | 0.00 | 0.00 |

Deferrer unpaid at the horizon: 68.47.

### Rises again: 10, 100, 200, area

| year | asset value | payer: bill | payer: net | deferrer: bill | deferrer: net | lien |
|---|---|---|---|---|---|---|
| 1 | 100 | 75.04 | 24.96 | 75.04 | 24.96 | 75.04 |
| 2 | 200 | 20.63 | 29.30 | 85.60 | 39.36 | 160.64 |
| horizon | 200 | - | 29.30 | - | 39.36 | 0.00 |

Deferrer unpaid at the horizon: 0.00.

### Rises again: 10, 100, 200, end-point

| year | asset value | payer: bill | payer: net | deferrer: bill | deferrer: net | lien |
|---|---|---|---|---|---|---|
| 1 | 100 | 78.47 | 21.53 | 78.47 | 21.53 | 78.47 |
| 2 | 200 | 18.03 | 25.03 | 87.67 | 33.86 | 166.14 |
| horizon | 200 | - | 25.03 | - | 33.86 | 0.00 |

Deferrer unpaid at the horizon: 0.00.

### Small rise, then constant, lien rate 0, area

| year | asset value | payer: bill | payer: net | deferrer: bill | deferrer: net | lien |
|---|---|---|---|---|---|---|
| 1 | 12 | 1.39 | 10.61 | 1.39 | 10.61 | 1.39 |
| 2 | 12 | 0.00 | 10.61 | 0.00 | 10.61 | 1.39 |
| horizon | 12 | - | 10.61 | - | 10.61 | 0.00 |

Deferrer unpaid at the horizon: 0.00.

### Small rise, then constant, lien rate 0, end-point

| year | asset value | payer: bill | payer: net | deferrer: bill | deferrer: net | lien |
|---|---|---|---|---|---|---|
| 1 | 12 | 1.42 | 10.58 | 1.42 | 10.58 | 1.42 |
| 2 | 12 | 0.00 | 10.58 | 0.00 | 10.58 | 1.42 |
| horizon | 12 | - | 10.58 | - | 10.58 | 0.00 |

Deferrer unpaid at the horizon: 0.00.

### Small rise and fall: 10, 12, 10, area

| year | asset value | payer: bill | payer: net | deferrer: bill | deferrer: net | lien |
|---|---|---|---|---|---|---|
| 1 | 12 | 1.39 | 10.61 | 1.39 | 10.61 | 1.39 |
| 2 | 10 | -1.19 | 10.00 | -1.35 | 9.96 | 0.04 |
| horizon | 10 | - | 10.00 | - | 9.96 | 0.00 |

Deferrer unpaid at the horizon: 0.00.

### Small rise and fall: 10, 12, 10, end-point

| year | asset value | payer: bill | payer: net | deferrer: bill | deferrer: net | lien |
|---|---|---|---|---|---|---|
| 1 | 12 | 1.42 | 10.58 | 1.42 | 10.58 | 1.42 |
| 2 | 10 | -1.16 | 9.98 | -1.31 | 9.89 | 0.11 |
| horizon | 10 | - | 9.98 | - | 9.89 | 0.00 |

Deferrer unpaid at the horizon: 0.00.
