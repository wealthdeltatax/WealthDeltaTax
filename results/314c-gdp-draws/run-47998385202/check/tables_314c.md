# 314c check: the history draw against the sample and against constant

Commit 24124b50. Sample (117 years 1896-2019): GDP growth mean 1.57%, SD 2.68 points, lag-1 0.28; return mean 4.74%; correlation of return and GDP growth 0.367 (se 0.087). The council's constant is 1.570% (the sample mean less 0.00 points: the re-anchoring). Draw constants: SD 2.68 points, lag-1 0.28, correlation 0.37.

| seed | paths | constant: equals np.full | history mean % (se) | vs 1.57 | SD pt | lag-1 | corr (se) | min growth % | share <0 |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 20261118 | 200 | True | 1.535 (0.019) | -0.036 | 2.66 | 0.26 | 0.374 (0.009) | -9.2 | 0.280 |
| 20261119 | 200 | True | 1.558 (0.043) | -0.012 | 2.67 | 0.28 | 0.368 (0.004) | -8.4 | 0.280 |
| 20261120 | 200 | True | 1.596 (0.036) | +0.025 | 2.68 | 0.28 | 0.377 (0.008) | -9.7 | 0.276 |
| 20261118 | 1000 | True | 1.561 (0.013) | -0.010 | 2.68 | 0.28 | 0.372 (0.002) | -9.5 | 0.280 |
