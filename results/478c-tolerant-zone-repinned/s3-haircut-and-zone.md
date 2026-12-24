# 478c S3: the declaration haircut and the tolerant zone on the recommended policy

Run 51540295412 (commit 967477a6, 54 of 54 jobs), driver `s3.py`; tables `tables-s3.md` (`tables_s3.py`), rows `rows-s3.csv`, `zone-s3.csv`, `series-s3.csv.gz`; figures `figures/central`, `figures/worst` (`chart_build.py` with the specs in `charts/`). Policy: Fast T2, council runway band 40 to 80 (author, 2026-12-24). The 0% haircut is 488c's run 51456549465. Model results under named scenarios, not forecasts.

**Checks.** The 0% rows of the driver equal 488c's on all 362 shared columns (two central cells, 1,000 paths). Every haircut row is stepped and none unsettled. Declaration runs cannot be stepped, so the zone walks in passes (at most 10, none unsettled); on one central cell (200 paths, honest) the passes walk and the stepped walk give identical receipt, fund and shortfall arrays.

## The haircut: 0 to 20% off every wealth tax receipt, 37 scenarios

1. **The breach stays inside 1% in all 37 scenarios at every haircut** (paths short over 0.5% of GDP, and tier 2). The worst short share goes from 0.37% to 0.13% (a) and 0.10% to 0.03% (b). It does not rise with the haircut; a likely reason is that the council retires taxes later, so it commits less (not tested). The counts are a few paths in 3,000.
2. **The nine still complete where they did, later.** Unfinished is at most 1% in 12 of 21 scenarios of a and 16 of 16 of b at every haircut. The worst unfinished share in a rises from 6.2% to 7.5%. The median year of the nine moves 89 to 96 (central a), 68 to 74 (central b), 163 to 173 (worst a), 113 to 119 (worst b).
3. **The wealth tax falls one for one, the fund less.** Central a, years 1 to 30: 2.81 to 2.25% of GDP (b: 4.68 to 3.75). The smallest fund at year 100 falls from 573 to 508% of GDP (a) and 826 to 719 (b).
4. **The author's expectation** (minimal sensitivity of timing and breach): holds for the breach, not fully for timing, which moves by 5 to 11 years at the median.
5. **For scale**, the HMRC tax gap 428c cites is 6.4% (2024-25; `results/428c-declaration-thorough/report_head.md`): between the 5% and 10% columns. It is non-compliance, not lawful avoidance. Not refreshed here.

## The tolerant zone (rich lines; alpha is declared over true)

| | ε 1% | ε 2% | ε 5% |
|---|---|---|---|
| grandfathered | 0.98–0.99 to 1.02 | 0.96–0.97 to 1.03–1.05 | 0.90–0.93 to 1.08–1.15 |
| honest opening | 0.93–0.98 to 1.05–1.97 | 0.90–0.96 to 1.11–2.11 | 0.82–0.91 to 1.44 to over 5 |

Each entry is the span of the lower and of the upper bound over 6 scenarios, both mixes and verification 0 to 20%.

1. **The grandfathered zone is narrow and stable** across scenarios, fund return, mix and verification rate. It is S2b's zone (business, a, ε 2%: 0.97 to 1.03).
2. **The honest-opening upper bound depends on the verification rate**, and not smoothly: a bound is the first alpha at which the ratio leaves ε, interpolated on a short grid.
3. **The deciles have no bound on the grid** (ratio 0.993 to 1.002 everywhere). S2b had finite upper bounds with an honest opening. The likely reason is this policy's threshold, which starts at 67 times its end value (not tested).
4. **Revenue.** At verification above 0 the 300-year present value at the safe rate is within 0.975 to 1.014 of honest over every alpha from 0.1 to 5; over 30 years 0.95 to 1.09. With no verification it falls to 0.81 (situation b, business mix, alpha 5).
5. **The safe rate on S (495c).** S3 runs at 1.46% on S; S2b's zone predates it. The grandfathered rich zone is the same, so it was not rerun. Policy and rate differ together, so their effects cannot be told apart.

## Limits

- Pace x is not an axis: the policy sets the pace. The viable area is over 488c's scenarios and the haircut.
- The zone is on 6 scenarios, 200 paths, one seed, S2b's short alpha grid, no burden pair, no full_self mix.
- The haircut scales the fund's and the government's receipts, not the taxpayers' line flows: the burden, equity and payer columns of `rows-s3.csv` are not cut.
- The figures show completion, wealth tax and fund for two scenario sets at 0 and 20% (first seed, years up to 275). The breach shares are in the tables only; the generator has no source that draws a map over the haircut, and no chart code was added.
- Nobody responds in the model: the haircut and alpha are fixed.
