# 565c S2: recipients, charity and the refund (one-holder cases)

Written by `cases.py`. A giver holding 10 (paid before: ample) gives 5. Positive: paid to the fund; negative: refunded. Threshold 0.15.

## 1. Mixed recipients (half to rich holders of 100, half to holders of nothing)

| rule | rich | nothing | giver | rich, tax on receipt | poor, tax on receipt | net to fund |
|---|---|---|---|---|---|---|
| area | 0 | 1 | -3.122 | 0.000 | 1.780 | -1.342 |
| area | 1 | 0 | -3.122 | 4.363 | 0.000 | 1.241 |
| area | 1 | 1 | -3.122 | 2.181 | 0.581 | -0.360 |
| area | 1 | 100 | -3.122 | 2.181 | 0.000 | -0.941 |
| area | 10 | 10000 | -3.122 | 2.180 | 0.000 | -0.942 |
| end-point | 0 | 1 | -2.736 | 0.000 | 2.736 | 0.000 |
| end-point | 1 | 0 | -2.736 | 4.366 | 0.000 | 1.630 |
| end-point | 1 | 1 | -2.736 | 2.181 | 0.983 | 0.428 |
| end-point | 1 | 100 | -2.736 | 2.181 | 0.000 | -0.554 |
| end-point | 10 | 10000 | -2.736 | 2.180 | 0.000 | -0.556 |
| peak | 0 | 1 | -3.403 | 0.000 | 2.736 | -0.667 |
| peak | 1 | 0 | -3.403 | 4.366 | 0.000 | 0.963 |
| peak | 1 | 1 | -3.403 | 2.181 | 0.983 | -0.239 |
| peak | 1 | 100 | -3.403 | 2.181 | 0.000 | -1.221 |
| peak | 10 | 10000 | -3.403 | 2.180 | 0.000 | -1.223 |

## 2. Charity: one gift, four things the recipient does

One unrelated controller. "Top rate": no one accepts the share, so the largest rate of the schedule applies to the rise and nothing is refunded, whatever is done with it.

| rule | controller holds | what happens | giver | recipient, on receipt | recipient, later | net to fund |
|---|---|---|---|---|---|---|
| area | 0 | spends within the year | -3.122 | 0.000 | 0.000 | -3.122 |
| area | 0 | accumulates | -3.122 | 1.780 | 0.000 | -1.342 |
| area | 0 | accumulates, then spends down | -3.122 | 1.780 | -0.886 | -2.228 |
| area | 0 | no one accepts: top rate | -3.122 | 4.500 | 0.000 | 1.378 |
| area | 10 | spends within the year | -3.122 | 0.000 | 0.000 | -3.122 |
| area | 10 | accumulates | -3.122 | 3.569 | 0.000 | 0.448 |
| area | 10 | accumulates, then spends down | -3.122 | 3.569 | -0.073 | 0.374 |
| area | 10 | no one accepts: top rate | -3.122 | 4.500 | 0.000 | 1.378 |
| end-point | 0 | spends within the year | -2.736 | 0.000 | 0.000 | -2.736 |
| end-point | 0 | accumulates | -2.736 | 2.736 | 0.000 | 0.000 |
| end-point | 0 | accumulates, then spends down | -2.736 | 2.736 | 0.000 | 0.000 |
| end-point | 0 | no one accepts: top rate | -2.736 | 4.500 | 0.000 | 1.764 |
| end-point | 10 | spends within the year | -2.736 | 0.000 | 0.000 | -2.736 |
| end-point | 10 | accumulates | -2.736 | 3.704 | 0.000 | 0.968 |
| end-point | 10 | accumulates, then spends down | -2.736 | 3.704 | 0.000 | 0.968 |
| end-point | 10 | no one accepts: top rate | -2.736 | 4.500 | 0.000 | 1.764 |
| peak | 0 | spends within the year | -3.403 | 0.000 | 0.000 | -3.403 |
| peak | 0 | accumulates | -3.403 | 2.736 | 0.000 | -0.667 |
| peak | 0 | accumulates, then spends down | -3.403 | 2.736 | -0.841 | -1.508 |
| peak | 0 | no one accepts: top rate | -3.403 | 4.500 | 0.000 | 1.097 |
| peak | 10 | spends within the year | -3.403 | 0.000 | 0.000 | -3.403 |
| peak | 10 | accumulates | -3.403 | 3.704 | 0.000 | 0.301 |
| peak | 10 | accumulates, then spends down | -3.403 | 3.704 | 0.000 | 0.301 |
| peak | 10 | no one accepts: top rate | -3.403 | 4.500 | 0.000 | 1.097 |

## 3. The refund: kept, spent or given on

After the gift (to a holder of nothing) the giver does one of three things with the refund, then dies; the heir holds nothing. Spending and giving are falls of the giver's record (the refund itself is left out of the change), so each can be refunded again.

| rule | refund | what is done with it | gift: giver + recipient | giver, second assessment | second recipient | heir at death | net to fund | giver net worth at death |
|---|---|---|---|---|---|---|---|---|
| area | 3.122 | kept | -1.342 | 0 | 0.000 | 3.655 | 2.313 | 8.122 |
| area | 3.122 | spent | -1.342 | -1.876 | 0.000 | 2.871 | -0.346 | 6.876 |
| area | 3.122 | given on | -1.342 | -1.876 | 0.841 | 2.871 | 0.495 | 6.876 |
| end-point | 2.736 | kept | 0.000 | 0 | 0.000 | 4.914 | 4.914 | 7.736 |
| end-point | 2.736 | spent | 0.000 | -1.497 | 0.000 | 3.907 | 2.411 | 6.497 |
| end-point | 2.736 | given on | 0.000 | -1.497 | 1.130 | 3.907 | 3.541 | 6.497 |
| peak | 3.403 | kept | -0.667 | 0 | 0.000 | 5.465 | 4.798 | 8.403 |
| peak | 3.403 | spent | -0.667 | -2.213 | 0.000 | 4.486 | 1.606 | 7.213 |
| peak | 3.403 | given on | -0.667 | -2.213 | 1.572 | 4.486 | 3.178 | 7.213 |
