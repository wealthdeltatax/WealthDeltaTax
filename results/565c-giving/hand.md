# 565c S1: hand cases

Written by `hand.py`. Threshold GBP 0.15m. Positive: paid to the fund; negative: refunded.

## 1. Giver: does a high agreed figure help? (Route D item, basis 10, true value 10)

Netted: reset and gift in one assessment. Split: the reset is assessed first, the gift at the next.

### netted

| rule | other wealth | paid before | figure 5 | 10 | 14 | 30 |
|---|---|---|---|---|---|---|
| area | 0.05 | ample | -4.935 | -4.935 | -4.935 | -4.935 |
| area | 0.05 | floor binds | -4.935 | -4.935 | -4.935 | -4.935 |
| area | 0.05 | cap binds | -1.000 | -1.000 | -1.000 | -1.000 |
| area | 0.05 | nothing | 0.000 | 0.000 | 0.000 | 0.000 |
| area | 10 | ample | -7.366 | -7.366 | -7.366 | -7.366 |
| area | 10 | floor binds | 0.000 | 0.000 | 0.000 | 0.000 |
| area | 10 | cap binds | -1.000 | -1.000 | -1.000 | -1.000 |
| area | 10 | nothing | 0.000 | 0.000 | 0.000 | 0.000 |
| area | 1000 | ample | -1.029 | -1.029 | -1.029 | -1.029 |
| area | 1000 | floor binds | 0.000 | 0.000 | 0.000 | 0.000 |
| area | 1000 | cap binds | -0.103 | -0.103 | -0.103 | -0.103 |
| area | 1000 | nothing | 0.000 | 0.000 | 0.000 | 0.000 |
| end-point | 0.05 | ample | 0.000 | 0.000 | 0.000 | 0.000 |
| end-point | 0.05 | floor binds | 0.000 | 0.000 | 0.000 | 0.000 |
| end-point | 0.05 | cap binds | 0.000 | 0.000 | 0.000 | 0.000 |
| end-point | 0.05 | nothing | 0.000 | 0.000 | 0.000 | 0.000 |
| end-point | 10 | ample | -6.805 | -6.805 | -6.805 | -6.805 |
| end-point | 10 | floor binds | 0.000 | 0.000 | 0.000 | 0.000 |
| end-point | 10 | cap binds | -1.000 | -1.000 | -1.000 | -1.000 |
| end-point | 10 | nothing | 0.000 | 0.000 | 0.000 | 0.000 |
| end-point | 1000 | ample | -1.029 | -1.029 | -1.029 | -1.029 |
| end-point | 1000 | floor binds | 0.000 | 0.000 | 0.000 | 0.000 |
| end-point | 1000 | cap binds | -0.103 | -0.103 | -0.103 | -0.103 |
| end-point | 1000 | nothing | 0.000 | 0.000 | 0.000 | 0.000 |
| peak | 0.05 | ample | -6.814 | -6.814 | -6.814 | -6.814 |
| peak | 0.05 | floor binds | -3.255 | -3.255 | -3.255 | -3.255 |
| peak | 0.05 | cap binds | -1.000 | -1.000 | -1.000 | -1.000 |
| peak | 0.05 | nothing | 0.000 | 0.000 | 0.000 | 0.000 |
| peak | 10 | ample | -7.750 | -7.750 | -7.750 | -7.750 |
| peak | 10 | floor binds | 0.000 | 0.000 | 0.000 | 0.000 |
| peak | 10 | cap binds | -1.000 | -1.000 | -1.000 | -1.000 |
| peak | 10 | nothing | 0.000 | 0.000 | 0.000 | 0.000 |
| peak | 1000 | ample | -1.029 | -1.029 | -1.029 | -1.029 |
| peak | 1000 | floor binds | 0.000 | 0.000 | 0.000 | 0.000 |
| peak | 1000 | cap binds | -0.103 | -0.103 | -0.103 | -0.103 |
| peak | 1000 | nothing | 0.000 | 0.000 | 0.000 | 0.000 |

### split

| rule | other wealth | paid before | figure 5 | 10 | 14 | 30 |
|---|---|---|---|---|---|---|
| area | 0.05 | ample | -5.953 | -4.935 | -2.903 | 7.072 |
| area | 0.05 | floor binds | -3.911 | -4.935 | -2.903 | 7.072 |
| area | 0.05 | cap binds | -1.000 | -1.000 | -1.000 | 7.072 |
| area | 0.05 | nothing | 0.000 | 0.000 | 0.718 | 8.717 |
| area | 10 | ample | -7.549 | -7.366 | -6.935 | 0.948 |
| area | 10 | floor binds | 0.000 | 0.000 | 2.267 | 7.157 |
| area | 10 | cap binds | -1.000 | -1.000 | -1.000 | 0.948 |
| area | 10 | nothing | 0.000 | 0.000 | 3.139 | 9.363 |
| area | 1000 | ample | -1.029 | -1.029 | -1.029 | -1.029 |
| area | 1000 | floor binds | 0.000 | 0.000 | 3.589 | 17.943 |
| area | 1000 | cap binds | -0.103 | -0.103 | -0.103 | -0.103 |
| area | 1000 | nothing | 0.000 | 0.000 | 3.589 | 17.943 |
| end-point | 0.05 | ample | -4.836 | 0.000 | 2.928 | 16.255 |
| end-point | 0.05 | floor binds | 0.000 | 0.000 | 2.928 | 16.255 |
| end-point | 0.05 | cap binds | -1.000 | 0.000 | 2.928 | 16.255 |
| end-point | 0.05 | nothing | 0.000 | 0.000 | 2.928 | 16.255 |
| end-point | 10 | ample | -7.346 | -6.805 | -5.384 | 16.657 |
| end-point | 10 | floor binds | 0.000 | 0.000 | 3.174 | 16.657 |
| end-point | 10 | cap binds | -1.000 | -1.000 | -1.000 | 16.657 |
| end-point | 10 | nothing | 0.000 | 0.000 | 3.174 | 16.657 |
| end-point | 1000 | ample | -1.029 | -1.029 | -1.029 | -1.029 |
| end-point | 1000 | floor binds | 0.000 | 0.000 | 3.589 | 17.944 |
| end-point | 1000 | cap binds | -0.103 | -0.103 | -0.103 | -0.103 |
| end-point | 1000 | nothing | 0.000 | 0.000 | 3.589 | 17.944 |
| peak | 0.05 | ample | -6.664 | -6.814 | -4.832 | 6.193 |
| peak | 0.05 | floor binds | -2.746 | -3.255 | -0.796 | 10.925 |
| peak | 0.05 | cap binds | -1.000 | -1.000 | -1.000 | 6.193 |
| peak | 0.05 | nothing | 0.000 | 0.000 | 1.190 | 12.095 |
| peak | 10 | ample | -7.718 | -7.750 | -7.737 | -1.801 |
| peak | 10 | floor binds | 0.000 | 0.000 | 3.174 | 11.282 |
| peak | 10 | cap binds | -1.000 | -1.000 | -1.000 | -1.000 |
| peak | 10 | nothing | 0.000 | 0.000 | 3.174 | 12.447 |
| peak | 1000 | ample | -1.029 | -1.029 | -1.029 | -1.029 |
| peak | 1000 | floor binds | 0.000 | 0.000 | 3.589 | 17.944 |
| peak | 1000 | cap binds | -0.103 | -0.103 | -0.103 | -0.103 |
| peak | 1000 | nothing | 0.000 | 0.000 | 3.589 | 17.944 |

## 2. Giver and recipient together (recipient has nothing; later sale at the true value 10)

Giver with other wealth 10, split assessments. Total is the two people's net tax; lower is better for them.

| rule | giver paid before | figure | giver | recipient on receipt | recipient later | total |
|---|---|---|---|---|---|---|
| area | ample | 1 | -7.435 | 0.113 | 4.734 | -2.588 |
| area | ample | 5 | -7.549 | 1.780 | 2.833 | -2.936 |
| area | ample | 10 | -7.366 | 4.901 | 0.000 | -2.465 |
| area | ample | 14 | -6.935 | 7.734 | -2.012 | -1.212 |
| area | ample | 30 | 0.948 | 20.227 | -4.747 | 16.428 |
| area | floor binds | 1 | 0.000 | 0.113 | 4.734 | 4.847 |
| area | floor binds | 5 | 0.000 | 1.780 | 2.833 | 4.613 |
| area | floor binds | 10 | 0.000 | 4.901 | 0.000 | 4.901 |
| area | floor binds | 14 | 2.267 | 7.734 | -2.012 | 7.989 |
| area | floor binds | 30 | 7.157 | 20.227 | -4.747 | 22.638 |
| area | nothing | 1 | 0.000 | 0.113 | 4.734 | 4.847 |
| area | nothing | 5 | 0.000 | 1.780 | 2.833 | 4.613 |
| area | nothing | 10 | 0.000 | 4.901 | 0.000 | 4.901 |
| area | nothing | 14 | 3.139 | 7.734 | -2.012 | 8.861 |
| area | nothing | 30 | 9.363 | 20.227 | -4.747 | 24.843 |
| end-point | ample | 1 | -7.015 | 0.213 | 6.092 | -0.709 |
| end-point | ample | 5 | -7.346 | 2.736 | 3.116 | -1.494 |
| end-point | ample | 10 | -6.805 | 6.805 | 0.000 | 0.000 |
| end-point | ample | 14 | -5.384 | 10.241 | 0.000 | 4.857 |
| end-point | ample | 30 | 16.657 | 24.379 | 0.000 | 41.036 |
| end-point | floor binds | 1 | 0.000 | 0.213 | 6.092 | 6.305 |
| end-point | floor binds | 5 | 0.000 | 2.736 | 3.116 | 5.852 |
| end-point | floor binds | 10 | 0.000 | 6.805 | 0.000 | 6.805 |
| end-point | floor binds | 14 | 3.174 | 10.241 | 0.000 | 13.414 |
| end-point | floor binds | 30 | 16.657 | 24.379 | 0.000 | 41.036 |
| end-point | nothing | 1 | 0.000 | 0.213 | 6.092 | 6.305 |
| end-point | nothing | 5 | 0.000 | 2.736 | 3.116 | 5.852 |
| end-point | nothing | 10 | 0.000 | 6.805 | 0.000 | 6.805 |
| end-point | nothing | 14 | 3.174 | 10.241 | 0.000 | 13.414 |
| end-point | nothing | 30 | 16.657 | 24.379 | 0.000 | 41.036 |
| peak | ample | 1 | -7.738 | 0.213 | 6.092 | -1.433 |
| peak | ample | 5 | -7.718 | 2.736 | 3.116 | -1.866 |
| peak | ample | 10 | -7.750 | 6.805 | 0.000 | -0.945 |
| peak | ample | 14 | -7.737 | 10.241 | -1.821 | 0.683 |
| peak | ample | 30 | -1.801 | 24.379 | -3.214 | 19.363 |
| peak | floor binds | 1 | 0.000 | 0.213 | 6.092 | 6.305 |
| peak | floor binds | 5 | 0.000 | 2.736 | 3.116 | 5.852 |
| peak | floor binds | 10 | 0.000 | 6.805 | 0.000 | 6.805 |
| peak | floor binds | 14 | 3.174 | 10.241 | -1.821 | 11.594 |
| peak | floor binds | 30 | 11.282 | 24.379 | -3.214 | 32.446 |
| peak | nothing | 1 | 0.000 | 0.213 | 6.092 | 6.305 |
| peak | nothing | 5 | 0.000 | 2.736 | 3.116 | 5.852 |
| peak | nothing | 10 | 0.000 | 6.805 | 0.000 | 6.805 |
| peak | nothing | 14 | 3.174 | 10.241 | -1.821 | 11.594 |
| peak | nothing | 30 | 12.447 | 24.379 | -3.214 | 33.611 |

## 3. One gift split (giver holds 10, paid before: ample; gives 5 in cash, in one assessment)

Recipients are alike. "Rich" recipients already hold 100. Fund: giver plus all recipients. Top holder: the largest share of the money held by giver and recipients after the gift, before tax.

| rule | recipients | each holds before | each receives | giver | recipients' tax on receipt | net to fund | above threshold after, % | top holder, before / after % |
|---|---|---|---|---|---|---|---|---|
| area | 1 | 0 | 5 | -3.122 | 1.780 | -1.342 | 100 | 100.00 / 50.00 |
| area | 10 | 0 | 0.5 | -3.122 | 0.286 | -2.835 | 100 | 100.00 / 50.00 |
| area | 100 | 0 | 0.05 | -3.122 | 0.000 | -3.122 | 0 | 100.00 / 50.00 |
| area | 10000 | 0 | 0.0005 | -3.122 | 0.000 | -3.122 | 0 | 100.00 / 50.00 |
| area | 1 | 1 | 5 | -3.122 | 2.233 | -0.888 | 100 | 90.91 / 54.55 |
| area | 10 | 1 | 0.5 | -3.122 | 1.254 | -1.868 | 100 | 50.00 / 25.00 |
| area | 100 | 1 | 0.05 | -3.122 | 1.085 | -2.036 | 100 | 9.09 / 4.55 |
| area | 10000 | 1 | 0.0005 | -3.122 | 1.065 | -2.056 | 100 | 0.10 / 0.05 |
| area | 1 | 100 | 5 | -3.122 | 4.363 | 1.241 | 100 | 90.91 / 95.45 |
| area | 10 | 100 | 0.5 | -3.122 | 4.360 | 1.238 | 100 | 9.90 / 9.95 |
| area | 100 | 100 | 0.05 | -3.122 | 4.359 | 1.238 | 100 | 1.00 / 1.00 |
| area | 10000 | 100 | 0.0005 | -3.122 | 4.359 | 1.238 | 100 | 0.01 / 0.01 |
| end-point | 1 | 0 | 5 | -2.736 | 2.736 | 0.000 | 100 | 100.00 / 50.00 |
| end-point | 10 | 0 | 0.5 | -2.736 | 0.604 | -2.132 | 100 | 100.00 / 50.00 |
| end-point | 100 | 0 | 0.05 | -2.736 | 0.000 | -2.736 | 0 | 100.00 / 50.00 |
| end-point | 10000 | 0 | 0.0005 | -2.736 | 0.000 | -2.736 | 0 | 100.00 / 50.00 |
| end-point | 1 | 1 | 5 | -2.736 | 2.927 | 0.191 | 100 | 90.91 / 54.55 |
| end-point | 10 | 1 | 0.5 | -2.736 | 1.429 | -1.307 | 100 | 50.00 / 25.00 |
| end-point | 100 | 1 | 0.05 | -2.736 | 1.105 | -1.630 | 100 | 9.09 / 4.55 |
| end-point | 10000 | 1 | 0.0005 | -2.736 | 1.065 | -1.670 | 100 | 0.10 / 0.05 |
| end-point | 1 | 100 | 5 | -2.736 | 4.366 | 1.630 | 100 | 90.91 / 95.45 |
| end-point | 10 | 100 | 0.5 | -2.736 | 4.360 | 1.625 | 100 | 9.90 / 9.95 |
| end-point | 100 | 100 | 0.05 | -2.736 | 4.359 | 1.624 | 100 | 1.00 / 1.00 |
| end-point | 10000 | 100 | 0.0005 | -2.736 | 4.359 | 1.624 | 100 | 0.01 / 0.01 |
| peak | 1 | 0 | 5 | -3.403 | 2.736 | -0.667 | 100 | 100.00 / 50.00 |
| peak | 10 | 0 | 0.5 | -3.403 | 0.604 | -2.799 | 100 | 100.00 / 50.00 |
| peak | 100 | 0 | 0.05 | -3.403 | 0.000 | -3.403 | 0 | 100.00 / 50.00 |
| peak | 10000 | 0 | 0.0005 | -3.403 | 0.000 | -3.403 | 0 | 100.00 / 50.00 |
| peak | 1 | 1 | 5 | -3.403 | 2.927 | -0.476 | 100 | 90.91 / 54.55 |
| peak | 10 | 1 | 0.5 | -3.403 | 1.429 | -1.974 | 100 | 50.00 / 25.00 |
| peak | 100 | 1 | 0.05 | -3.403 | 1.105 | -2.297 | 100 | 9.09 / 4.55 |
| peak | 10000 | 1 | 0.0005 | -3.403 | 1.065 | -2.337 | 100 | 0.10 / 0.05 |
| peak | 1 | 100 | 5 | -3.403 | 4.366 | 0.963 | 100 | 90.91 / 95.45 |
| peak | 10 | 100 | 0.5 | -3.403 | 4.360 | 0.957 | 100 | 9.90 / 9.95 |
| peak | 100 | 100 | 0.05 | -3.403 | 4.359 | 0.957 | 100 | 1.00 / 1.00 |
| peak | 10000 | 100 | 0.0005 | -3.403 | 4.359 | 0.957 | 100 | 0.01 / 0.01 |
