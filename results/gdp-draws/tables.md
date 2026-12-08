# 314c check: the history draw against the sample and against constant

Commit 24124b50. Sample (117 years 1896-2019): GDP growth mean 1.57%, SD 2.68 points, lag-1 0.28; return mean 4.74%; correlation of return and GDP growth 0.367 (se 0.087). The council's constant is 1.570% (the sample mean less 0.00 points: the re-anchoring). Draw constants: SD 2.68 points, lag-1 0.28, correlation 0.37.

| seed | paths | constant: equals np.full | history mean % (se) | vs 1.57 | SD pt | lag-1 | corr (se) | min growth % | share <0 |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 20261118 | 200 | True | 1.535 (0.019) | -0.036 | 2.66 | 0.26 | 0.374 (0.009) | -9.2 | 0.280 |
| 20261119 | 200 | True | 1.558 (0.043) | -0.012 | 2.67 | 0.28 | 0.368 (0.004) | -8.4 | 0.280 |
| 20261120 | 200 | True | 1.596 (0.036) | +0.025 | 2.68 | 0.28 | 0.377 (0.008) | -9.7 | 0.276 |
| 20261118 | 1000 | True | 1.561 (0.013) | -0.010 | 2.68 | 0.28 | 0.372 (0.002) | -9.5 | 0.280 |

# 314c study (i): the council base cell, constant against history

Seeds [20261118, 20261119, 20261120], 200 paths each, pooled; the same returns in both modes (GDP is the only change). Time = years from the start to 100% of the group (median over paths that get there); never = share of paths that do not.

| situation | GDP | x | six median | six never | nine median | nine never | fund fail | political fail | refund promise broken | severity median | severity max |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| a | constant | 18.6 | 46.0 | 2% | 93.0 | 94% | 33.8% | 26.8% | 33.8% | 0.00 | 6.36 |
| a | history | 18.6 | 45.0 | 1% | 93.0 | 93% | 30.8% | 22.8% | 30.8% | 0.00 | 22.40 |
| b | constant | 39.8 | 22.0 | 0% | 49.0 | 10% | 9.0% | 24.7% | 9.0% | 0.00 | 0.02 |
| b | history | 39.8 | 22.0 | 0% | 49.0 | 7% | 11.2% | 18.7% | 11.2% | 0.00 | 15.61 |

Severity is `refund_total` of out_revenue._severity (310c), over failing paths.
