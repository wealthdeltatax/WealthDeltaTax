# 284c size report: the credited corporate levy

Run 47642065675 (commit 6dc4d8e7, started, read by read run 47642407794): seed 20261118, first 1,000 of the 10,000 council-study paths, 100 years, tau_0 = 4%, % of GDP. Register: I-D7e market cap over GDP 84.1, I-D7f s_in 30.0, I-D7a 2.82, I-D7b 3.37. No tau was tuned.

## Result

| figure | value |
|---|---:|
| net levy, mean over paths and years | 0.144% GDP (p10 / median / p90 of the 100-year mean: 0.121 / 0.143 / 0.170) |
| gross levy, mean | 0.206% GDP (0.174 / 0.204 / 0.243) |
| net as a share of the constant 2.82% (I-D7a) | 5.1% |
| net as a share of corporation tax (3.37%) | 4.3% |
| gross over operating surplus (20.4%) | 1.01% |
| guru magnitude check (gross at tau 4%) | 0.34% |
| ratio of model gross to guru | 0.606 (stop test: 0.17 to 0.68; passed) |
| years with a loss: levy exactly 0 | yes; 27.9% of path-years are loss years |

Decade means of the net levy sit between 0.140 and 0.147 (anchored): no trend, as the anchored rule implies. Per-path decade means are wide (p10 0.07, p90 0.22) because the real capital return is volatile and loss years pay nothing.

## Anchored against compound

Under `compound` the market cap grows with the gain it is levied on and reaches 29.9 times its starting ratio to GDP by year 100. The net decade mean is 19.5% above anchored in decade 1 and 2,419% above in decade 10 (net mean 3.58% of GDP; 100-year mean 1.25%). That is not credible as a long-run corporate base, so `anchored` is the default and `compound` is for the size study only (spec `model-specs/corporate-levy.md`).

## Register grid (anchored, 100-year mean, net / gross)

| s_in % | market cap % GDP | net | gross |
|---:|---:|---:|---:|
| 11.6 | 63.6 | 0.138 | 0.156 |
| 11.6 | 84.1 | 0.182 | 0.206 |
| 11.6 | 175.3 | 0.380 | 0.429 |
| 30.0 | 63.6 | 0.109 | 0.156 |
| 30.0 | 84.1 | 0.144 | 0.206 |
| 30.0 | 175.3 | 0.301 | 0.429 |
| 41.2 | 63.6 | 0.092 | 0.156 |
| 41.2 | 84.1 | 0.121 | 0.206 |
| 41.2 | 175.3 | 0.252 | 0.429 |

Net ranges 0.09 to 0.38% of GDP over the grid; no point is near 2.82%.

## What it means

The constant 2.82% in M1b (I-D7a) is v2's calibration artefact: v2 solved tau_0 to 56 to 69% to hit corporation tax. A levy at the 4% rate paper 6 states, credited as paper 6 describes, raises about 5% of that. The default stays `constant`; whether it changes is the author's call after 285c reads. Limits: the driver applies `levy.lines` to the study's return paths; it does not rerun the household walk (the wiring is test L6). The gain base is the pack's real capital return, not an equity price return.
