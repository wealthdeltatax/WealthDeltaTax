# 428c S2: final wealth and government receipts against the declaration ratio

Tree: branch `code/428c-declaration-thorough`. Local run, **no Actions run**. 200 paths, one seed (20261118), 300 years, the headline point cell of `results/292c-headline/run.py` (household arm, unreactive council, x 10, N1). `measure.py` writes `measure.csv` (324 rows); `report.py` writes this file. Not the population run (S3) and not a result for a paper.

## What is measured

- **Death time:** S1's question: the model carries one. Each line is run in ten death phases (first death at years 3 to 30), so the headline is final wealth at the first death, after its settlement.
- **Current system:** the same account and paths with a zero WDT rate, then inheritance tax at death: 40% above £500,000 ([nil-rate and residence bands](https://www.gov.uk/government/publications/inheritance-tax-nil-rate-band-and-residence-nil-rate-bands-from-6-april-2028/inheritance-tax-nil-rate-band-residence-nil-rate-band-from-6-april-2028.)), [pensions included from April 2027](https://www.thegazette.co.uk/all-notices/content/inheritance-tax-changes-pensions-april-2027), constant in real terms, no other relief. In the WDT world the same tax is scaled by the share not yet retired at that year. No other retired tax is handed back.
- **Rates:** safe 2.40% real ([BoE 20-year real spot, 15 December 2026, as shown by Cbonds](https://cbonds.com/indexes/79917/)); fund 4.74% (model parameter); social 3.0% to year 30, 2.5% to 75, 2.25% after ([Green Book discounting, October 2026](https://assets.publishing.service.gov.uk/media/698f30a4492ea446ea7f43d3/Green_Book_supplementary_guidance_-_discounting.pdf); it gives no rate after year 125, 2.25% is held here). The brief's 3.5% is out of date.
- **Route mix:** headline UK with business wealth, register take-up (28/40/5/27). Anchors as in `sweep.md`. Only C and D can be misdeclared.
- **Leakage today:** [HMRC's tax gap, 6.4% or £59.2bn in 2024-25](https://hm-revenue-customs-hmrc.mynewsdesk.com/pressreleases/tax-gap-2024-25-estimated-at-6-dot-4-percent-3455752). It is non-compliance: [avoidance is about 1% of it and legal interpretation 12%](https://www.icaew.com/technical/economy/election-explainers/the-tax-gap-explained). Lawful tax planning is not in it, so it is **not** a measure of legal avoidance.

## Verdicts (provisional: one cell, one seed)

| Claim | Verdict | Numbers (UK mix unless said; final wealth to first death, against honest) |
|---|---|---|
| (a) extreme misdeclaration is self-defeating | **Holds for understating by the richest. Fails for overstating** when the opening value is grandfathered | rich: α 0.1 keeps 0.42 to 0.46, α 0.5 0.68 to 0.71. Rich at α 5 grandfathered end 1.32 (a) to 1.54 (b) |
| (b) inside the zone, little effect on wealth and revenue | **Holds, with a narrow zone for the richest** | rich within 5%: α about 0.92 to 1.08 (grandfathered); deciles within 1%: the whole grid grandfathered, up to about α 3 with the opening value honest. Receipts over 30 years within about 1.5% across α 0.9 to 1.1 |
| (i) revenue close to honest at any declaration | **Holds for long-run present value, not for timing** | safe rate, 300 years: 0.96 to 1.012. First 30 years: 0.94 to 1.20. Everything self-declared: 30 years 0.49 to 2.13 |
| (ii) loss grows with the misdeclaration | **Holds for understating** | rich: about −3% at α 0.95, −13% at 0.8, −32% at 0.5, −57% at 0.1 (grandfathered) |
| (iii) no taxpayer gains by understating, on average | **Holds for taxpayers as a whole, with one exception by household type** | averaged over all paying households, 155 of 156 understating cells are below honest and one is 0.001% above. Line by line (`claim3.csv`, every generation at α), the decile just above the £150,000 threshold (D6) ends up to 0.24% ahead on the UK mix and 0.85% with everything self-declared; the Rich List always loses |
| (iii) where overstating is not penalised, the state is better off | **Not robust** | safe rate, 300 years, grandfathered: 1.000 to 1.012. Over 30 years and at the fund rate the state gets less |
| (iv) a 10% error costs little | **Deciles yes; the rich, no more than in proportion** | deciles within 0.1%; rich 0.935 (α 0.9) and 1.061 (α 1.1), grandfathered |
| (v) no enforcement needed | **A logical conclusion from the incentive, not a simulated outcome**, and the incentive supports it for understating only | nobody responds in the model; α is a fixed strategy |

## Author's rulings, 2026-12-16

- The gain from an overstated opening value is accepted: a political matter, bounded by the first generation.
- Claim (iii) may read "on average" if the evidence backs it clearly (see its row for the exception).
- What leakage is acceptable is for the governing council; the study maps it and takes no view.

## Is overstating's gain an artefact?

Largely, of the grandfathered opening value. An overstated opening value is an untaxed basis, and the true price at death then shows a loss, which is refunded. With the opening value honest, the rich gain at α 1.25 falls from +13% to +1.4% (a). A smaller gain remains, and about 10% for the rich at α 1.5 to 2 when everything is self-declared; this run does not isolate its source.

## Against the current system (honest declaration, UK mix)

Households in the paying deciles end with 0.96 of current-system final wealth; the Rich List lines with 0.32 (a) and 0.28 (b). This comparator omits every other returned tax, so it understates WDT-world wealth a little.

## Haircut and persistence

- A haircut of up to 20% on all receipts lowers their present value one for one (by construction) and leaves the median year the nine are retired unchanged. In situation a the share of paths not there by year 300 rises from 14% to 18%. No refunds go unpaid. A 6.4% haircut would read 0.936.
- Persistent and one-shot differ only for the government, and by little at the safe rate (table D).

## What this cannot show

- One strategy for life; no response, detection or penalty.
- At 2.40% the 300-year present value is weighted to far years, when wealth grows faster than the rate: it is mechanical extrapolation. The 30 and 100 year columns are beside it.
- One seed, 200 paths, unreactive council; pension lien off (433c would turn it on).
- The state's holding is read only as the fund's stock.


## A. Final wealth against honest declaration (headline), UK mix with business wealth

Mean ratio over paths and lines, weighted by adults. "Deciles" are the household deciles that pay; "rich" the three Rich List lines. "Gain" is the share of cases (line, path, death year) that end richer than by declaring honestly.

### Situation a, grandfathered

| α | deciles | rich | deciles: gain | rich: gain | against current: deciles | against current: rich | year 30 | CE γ=4 | tax paid to death |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.993 | 0.428 | 17% | 0% | 0.958 | 0.138 | 0.994 | 0.992 | 1.129 |
| 0.25 | 0.994 | 0.520 | 15% | 0% | 0.959 | 0.168 | 0.995 | 0.993 | 1.110 |
| 0.5 | 0.996 | 0.676 | 8% | 0% | 0.961 | 0.218 | 0.996 | 0.995 | 1.076 |
| 0.6 | 0.996 | 0.739 | 6% | 0% | 0.961 | 0.239 | 0.997 | 0.996 | 1.062 |
| 0.75 | 0.998 | 0.836 | 4% | 0% | 0.962 | 0.270 | 0.998 | 0.997 | 1.039 |
| 0.8 | 0.998 | 0.869 | 4% | 0% | 0.963 | 0.281 | 0.998 | 0.998 | 1.032 |
| 0.9 | 0.999 | 0.935 | 3% | 0% | 0.964 | 0.302 | 0.999 | 0.999 | 1.016 |
| 0.95 | 1.000 | 0.968 | 4% | 0% | 0.964 | 0.313 | 0.999 | 0.999 | 1.008 |
| 1 | 1.000 | 1.000 | 0% | 0% | 0.965 | 0.323 | 1.000 | 1.000 | 1.000 |
| 1.05 | 1.000 | 1.032 | 59% | 99% | 0.965 | 0.334 | 1.000 | 1.000 | 0.993 |
| 1.1 | 1.000 | 1.061 | 64% | 99% | 0.965 | 0.343 | 1.000 | 1.000 | 0.987 |
| 1.25 | 1.002 | 1.131 | 76% | 99% | 0.966 | 0.365 | 1.001 | 1.001 | 0.969 |
| 1.5 | 1.002 | 1.204 | 74% | 99% | 0.967 | 0.389 | 1.001 | 1.001 | 0.950 |
| 2 | 1.002 | 1.270 | 63% | 99% | 0.967 | 0.408 | 1.000 | 1.001 | 0.931 |
| 3 | 1.002 | 1.306 | 48% | 99% | 0.966 | 0.419 | 0.998 | 0.999 | 0.921 |
| 5 | 1.001 | 1.317 | 44% | 98% | 0.966 | 0.422 | 0.996 | 0.999 | 0.923 |

### Situation a, honest open

| α | deciles | rich | deciles: gain | rich: gain | against current: deciles | against current: rich | year 30 | CE γ=4 | tax paid to death |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.994 | 0.458 | 19% | 0% | 0.959 | 0.148 | 0.996 | 0.993 | 1.119 |
| 0.25 | 0.995 | 0.546 | 20% | 0% | 0.960 | 0.177 | 0.997 | 0.994 | 1.100 |
| 0.5 | 0.997 | 0.698 | 25% | 0% | 0.962 | 0.225 | 0.998 | 0.996 | 1.067 |
| 0.6 | 0.997 | 0.759 | 30% | 0% | 0.962 | 0.245 | 0.999 | 0.997 | 1.053 |
| 0.75 | 0.998 | 0.853 | 40% | 0% | 0.963 | 0.276 | 1.000 | 0.998 | 1.031 |
| 0.8 | 0.999 | 0.885 | 45% | 0% | 0.964 | 0.286 | 1.000 | 0.999 | 1.024 |
| 0.9 | 1.000 | 0.950 | 56% | 0% | 0.964 | 0.307 | 1.000 | 1.000 | 1.010 |
| 0.95 | 1.000 | 0.982 | 56% | 12% | 0.964 | 0.318 | 1.000 | 1.000 | 1.003 |
| 1 | 1.000 | 1.000 | 0% | 0% | 0.965 | 0.323 | 1.000 | 1.000 | 1.000 |
| 1.05 | 1.000 | 1.006 | 17% | 30% | 0.964 | 0.326 | 0.999 | 1.000 | 1.000 |
| 1.1 | 1.000 | 1.010 | 15% | 30% | 0.964 | 0.327 | 0.999 | 1.000 | 1.000 |
| 1.25 | 0.999 | 1.014 | 15% | 32% | 0.964 | 0.328 | 0.998 | 0.999 | 1.001 |
| 1.5 | 0.999 | 1.011 | 11% | 33% | 0.963 | 0.327 | 0.997 | 0.999 | 1.004 |
| 2 | 0.997 | 1.001 | 8% | 34% | 0.962 | 0.324 | 0.993 | 0.997 | 1.018 |
| 3 | 0.991 | 0.964 | 5% | 19% | 0.956 | 0.311 | 0.984 | 0.990 | 1.062 |
| 5 | 0.973 | 0.890 | 1% | 6% | 0.939 | 0.287 | 0.962 | 0.970 | 1.194 |

### Situation b, grandfathered

| α | deciles | rich | deciles: gain | rich: gain | against current: deciles | against current: rich | year 30 | CE γ=4 | tax paid to death |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.994 | 0.423 | 18% | 0% | 0.957 | 0.118 | 0.995 | 0.992 | 1.094 |
| 0.25 | 0.995 | 0.519 | 16% | 0% | 0.958 | 0.144 | 0.996 | 0.993 | 1.079 |
| 0.5 | 0.996 | 0.678 | 8% | 0% | 0.960 | 0.189 | 0.997 | 0.995 | 1.054 |
| 0.6 | 0.997 | 0.742 | 4% | 0% | 0.960 | 0.207 | 0.998 | 0.996 | 1.044 |
| 0.75 | 0.998 | 0.838 | 2% | 0% | 0.961 | 0.234 | 0.998 | 0.998 | 1.028 |
| 0.8 | 0.998 | 0.871 | 2% | 0% | 0.961 | 0.243 | 0.998 | 0.998 | 1.022 |
| 0.9 | 0.999 | 0.935 | 1% | 0% | 0.962 | 0.261 | 0.999 | 0.999 | 1.011 |
| 0.95 | 1.000 | 0.967 | 1% | 0% | 0.962 | 0.270 | 0.999 | 0.999 | 1.006 |
| 1 | 1.000 | 1.000 | 0% | 0% | 0.963 | 0.279 | 1.000 | 1.000 | 1.000 |
| 1.05 | 1.000 | 1.034 | 87% | 100% | 0.963 | 0.289 | 1.000 | 1.000 | 0.995 |
| 1.1 | 1.001 | 1.066 | 79% | 100% | 0.963 | 0.297 | 1.000 | 1.001 | 0.990 |
| 1.25 | 1.001 | 1.152 | 77% | 100% | 0.964 | 0.321 | 1.001 | 1.002 | 0.975 |
| 1.5 | 1.003 | 1.266 | 85% | 100% | 0.965 | 0.352 | 1.003 | 1.003 | 0.954 |
| 2 | 1.005 | 1.415 | 92% | 100% | 0.967 | 0.393 | 1.004 | 1.004 | 0.922 |
| 3 | 1.006 | 1.521 | 82% | 100% | 0.968 | 0.420 | 1.004 | 1.003 | 0.895 |
| 5 | 1.004 | 1.540 | 53% | 100% | 0.966 | 0.424 | 1.000 | 1.000 | 0.896 |

### Situation b, honest open

| α | deciles | rich | deciles: gain | rich: gain | against current: deciles | against current: rich | year 30 | CE γ=4 | tax paid to death |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.995 | 0.458 | 26% | 0% | 0.958 | 0.128 | 0.997 | 0.994 | 1.089 |
| 0.25 | 0.996 | 0.551 | 28% | 0% | 0.959 | 0.154 | 0.998 | 0.995 | 1.074 |
| 0.5 | 0.997 | 0.707 | 35% | 0% | 0.961 | 0.197 | 1.000 | 0.997 | 1.049 |
| 0.6 | 0.998 | 0.769 | 43% | 0% | 0.961 | 0.214 | 1.000 | 0.998 | 1.038 |
| 0.75 | 0.999 | 0.863 | 59% | 0% | 0.962 | 0.241 | 1.001 | 0.999 | 1.023 |
| 0.8 | 0.999 | 0.895 | 64% | 0% | 0.962 | 0.250 | 1.000 | 0.999 | 1.018 |
| 0.9 | 1.000 | 0.959 | 76% | 0% | 0.963 | 0.268 | 1.000 | 1.000 | 1.007 |
| 0.95 | 1.000 | 0.989 | 75% | 31% | 0.963 | 0.276 | 1.000 | 1.000 | 1.001 |
| 1 | 1.000 | 1.000 | 0% | 0% | 0.963 | 0.279 | 1.000 | 1.000 | 1.000 |
| 1.05 | 1.000 | 1.003 | 11% | 16% | 0.963 | 0.280 | 1.000 | 1.000 | 1.001 |
| 1.1 | 0.999 | 1.004 | 8% | 16% | 0.962 | 0.280 | 0.999 | 0.999 | 1.001 |
| 1.25 | 0.999 | 1.004 | 5% | 17% | 0.962 | 0.280 | 0.998 | 0.999 | 1.004 |
| 1.5 | 0.998 | 1.000 | 4% | 18% | 0.961 | 0.279 | 0.996 | 0.998 | 1.007 |
| 2 | 0.996 | 0.991 | 5% | 19% | 0.959 | 0.277 | 0.993 | 0.996 | 1.017 |
| 3 | 0.990 | 0.961 | 4% | 11% | 0.953 | 0.268 | 0.985 | 0.989 | 1.049 |
| 5 | 0.972 | 0.894 | 0% | 5% | 0.936 | 0.249 | 0.962 | 0.969 | 1.151 |

## B. The tolerant zone: α where final wealth stays within ε of honest

| mix | sit | opening | who | ε 1% | ε 2% | ε 5% |
|---|---|---|---|---|---|---|
| business | a | grandfathered | deciles | ≤0.1 to ≥5 | ≤0.1 to ≥5 | ≤0.1 to ≥5 |
| business | a | grandfathered | rich | 0.98 to 1.02 | 0.97 to 1.03 | 0.92 to 1.08 |
| business | a | honest open | deciles | ≤0.1 to 3.13 | ≤0.1 to 4.24 | ≤0.1 to ≥5 |
| business | a | honest open | rich | 0.97 to 1.11 | 0.95 to 2.58 | 0.90 to 3.39 |
| business | b | grandfathered | deciles | ≤0.1 to ≥5 | ≤0.1 to ≥5 | ≤0.1 to ≥5 |
| business | b | grandfathered | rich | 0.98 to 1.01 | 0.97 to 1.03 | 0.92 to 1.08 |
| business | b | honest open | deciles | ≤0.1 to 2.99 | ≤0.1 to 4.09 | ≤0.1 to ≥5 |
| business | b | honest open | rich | 0.95 to 2.04 | 0.93 to 2.37 | 0.89 to 3.32 |
| full_self | a | grandfathered | deciles | 0.50 to 1.38 | ≤0.1 to 2.07 | ≤0.1 to ≥5 |
| full_self | a | grandfathered | rich | 0.99 to 1.01 | 0.98 to 1.03 | 0.94 to 1.07 |
| full_self | a | honest open | deciles | 0.39 to 2.07 | ≤0.1 to 2.41 | ≤0.1 to 3.25 |
| full_self | a | honest open | rich | 0.98 to 1.03 | 0.96 to 1.07 | 0.92 to 1.22 |
| full_self | b | grandfathered | deciles | ≤0.1 to 1.39 | ≤0.1 to 1.86 | ≤0.1 to ≥5 |
| full_self | b | grandfathered | rich | 0.99 to 1.01 | 0.97 to 1.03 | 0.94 to 1.06 |
| full_self | b | honest open | deciles | ≤0.1 to 2.07 | ≤0.1 to 2.42 | ≤0.1 to 3.29 |
| full_self | b | honest open | rich | 0.97 to 1.06 | 0.94 to 1.14 | 0.91 to 1.36 |

## C. Government: present value of WDT receipts against honest

True value received. "Assessed" is the credited (declared-pound) assessment. 6.4% tax gap on the same basis would read 0.936 at every rate and horizon.

### business, situation a, grandfathered

| α | safe 30y | safe 100y | safe 300y | fund 300y | social 300y | assessed, safe 300y | % GDP 1-30 | % GDP 31-100 | fund stock y100 |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 1.096 | 1.005 | 0.998 | 1.038 | 1.000 | 0.986 | 4.73 | 3.65 | 1.043 |
| 0.25 | 1.080 | 1.005 | 0.998 | 1.032 | 1.000 | 0.989 | 4.66 | 3.69 | 1.035 |
| 0.5 | 1.054 | 1.003 | 0.998 | 1.021 | 1.000 | 0.992 | 4.55 | 3.75 | 1.025 |
| 0.6 | 1.044 | 1.003 | 0.999 | 1.017 | 1.000 | 0.994 | 4.51 | 3.77 | 1.020 |
| 0.75 | 1.028 | 1.002 | 0.999 | 1.011 | 1.000 | 0.996 | 4.44 | 3.81 | 1.013 |
| 0.8 | 1.023 | 1.001 | 0.999 | 1.009 | 1.000 | 0.997 | 4.42 | 3.82 | 1.011 |
| 0.9 | 1.013 | 1.001 | 1.000 | 1.005 | 1.000 | 0.999 | 4.37 | 3.84 | 1.005 |
| 0.95 | 1.007 | 1.000 | 1.000 | 1.003 | 1.000 | 0.999 | 4.35 | 3.86 | 1.003 |
| 1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 4.32 | 3.87 | 1.000 |
| 1.05 | 0.995 | 1.000 | 1.000 | 0.999 | 1.000 | 1.001 | 4.30 | 3.89 | 0.998 |
| 1.1 | 0.990 | 1.000 | 1.000 | 0.997 | 1.000 | 1.002 | 4.27 | 3.90 | 0.996 |
| 1.25 | 0.979 | 0.999 | 1.001 | 0.993 | 1.001 | 1.004 | 4.22 | 3.92 | 0.991 |
| 1.5 | 0.968 | 0.999 | 1.002 | 0.990 | 1.001 | 1.007 | 4.17 | 3.95 | 0.989 |
| 2 | 0.962 | 0.999 | 1.003 | 0.990 | 1.002 | 1.012 | 4.14 | 3.97 | 0.990 |
| 3 | 0.962 | 1.001 | 1.003 | 0.993 | 1.003 | 1.020 | 4.14 | 3.98 | 0.996 |
| 5 | 0.965 | 1.005 | 1.002 | 0.998 | 1.001 | 1.037 | 4.16 | 3.98 | 1.004 |

### business, situation a, honest open

| α | safe 30y | safe 100y | safe 300y | fund 300y | social 300y | assessed, safe 300y | % GDP 1-30 | % GDP 31-100 | fund stock y100 |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 1.083 | 1.005 | 0.998 | 1.030 | 1.000 | 0.986 | 4.69 | 3.68 | 1.038 |
| 0.25 | 1.068 | 1.004 | 0.998 | 1.023 | 0.999 | 0.989 | 4.62 | 3.72 | 1.032 |
| 0.5 | 1.042 | 1.003 | 0.999 | 1.013 | 0.999 | 0.993 | 4.51 | 3.78 | 1.020 |
| 0.6 | 1.032 | 1.002 | 0.999 | 1.009 | 0.999 | 0.994 | 4.46 | 3.80 | 1.016 |
| 0.75 | 1.018 | 1.001 | 0.999 | 1.003 | 0.999 | 0.996 | 4.40 | 3.83 | 1.010 |
| 0.8 | 1.013 | 1.001 | 0.999 | 1.002 | 0.999 | 0.997 | 4.38 | 3.84 | 1.008 |
| 0.9 | 1.006 | 1.000 | 1.000 | 1.000 | 1.000 | 0.999 | 4.35 | 3.86 | 1.003 |
| 0.95 | 1.003 | 1.000 | 1.000 | 1.001 | 1.000 | 0.999 | 4.33 | 3.87 | 1.001 |
| 1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 4.32 | 3.87 | 1.000 |
| 1.05 | 1.001 | 1.000 | 1.000 | 1.001 | 1.000 | 1.001 | 4.32 | 3.87 | 1.001 |
| 1.1 | 1.002 | 1.000 | 1.000 | 1.001 | 1.000 | 1.002 | 4.32 | 3.87 | 1.002 |
| 1.25 | 1.006 | 1.000 | 1.000 | 1.004 | 1.001 | 1.005 | 4.34 | 3.86 | 1.004 |
| 1.5 | 1.015 | 1.001 | 1.001 | 1.009 | 1.002 | 1.010 | 4.37 | 3.84 | 1.009 |
| 2 | 1.035 | 1.003 | 1.001 | 1.020 | 1.003 | 1.021 | 4.46 | 3.80 | 1.018 |
| 3 | 1.083 | 1.007 | 1.000 | 1.043 | 1.003 | 1.042 | 4.66 | 3.69 | 1.041 |
| 5 | 1.203 | 1.019 | 0.997 | 1.097 | 1.003 | 1.082 | 5.18 | 3.44 | 1.107 |

### business, situation b, grandfathered

| α | safe 30y | safe 100y | safe 300y | fund 300y | social 300y | assessed, safe 300y | % GDP 1-30 | % GDP 31-100 | fund stock y100 |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 1.067 | 0.993 | 0.985 | 1.013 | 0.985 | 0.990 | 6.60 | 9.56 | 1.018 |
| 0.25 | 1.056 | 0.994 | 0.987 | 1.011 | 0.988 | 0.992 | 6.53 | 9.62 | 1.015 |
| 0.5 | 1.037 | 0.996 | 0.991 | 1.008 | 0.992 | 0.995 | 6.41 | 9.71 | 1.010 |
| 0.6 | 1.030 | 0.997 | 0.993 | 1.006 | 0.993 | 0.997 | 6.37 | 9.75 | 1.008 |
| 0.75 | 1.020 | 0.998 | 0.995 | 1.004 | 0.996 | 0.998 | 6.30 | 9.81 | 1.005 |
| 0.8 | 1.016 | 0.998 | 0.996 | 1.003 | 0.996 | 0.999 | 6.28 | 9.82 | 1.004 |
| 0.9 | 1.009 | 0.999 | 0.998 | 1.002 | 0.998 | 1.000 | 6.24 | 9.86 | 1.002 |
| 0.95 | 1.005 | 0.999 | 0.999 | 1.001 | 0.999 | 1.000 | 6.21 | 9.89 | 1.001 |
| 1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 6.18 | 9.91 | 1.000 |
| 1.05 | 0.996 | 1.000 | 1.001 | 0.999 | 1.001 | 1.001 | 6.16 | 9.93 | 0.999 |
| 1.1 | 0.992 | 1.001 | 1.001 | 0.999 | 1.001 | 1.001 | 6.13 | 9.95 | 0.998 |
| 1.25 | 0.982 | 1.002 | 1.004 | 0.997 | 1.003 | 1.002 | 6.06 | 10.00 | 0.996 |
| 1.5 | 0.967 | 1.003 | 1.007 | 0.994 | 1.006 | 1.004 | 5.97 | 10.07 | 0.992 |
| 2 | 0.948 | 1.004 | 1.010 | 0.992 | 1.010 | 1.007 | 5.85 | 10.16 | 0.989 |
| 3 | 0.936 | 1.004 | 1.012 | 0.991 | 1.012 | 1.009 | 5.76 | 10.20 | 0.989 |
| 5 | 0.946 | 1.001 | 1.005 | 0.996 | 1.005 | 1.013 | 5.82 | 10.10 | 0.997 |

### business, situation b, honest open

| α | safe 30y | safe 100y | safe 300y | fund 300y | social 300y | assessed, safe 300y | % GDP 1-30 | % GDP 31-100 | fund stock y100 |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 1.060 | 0.995 | 0.987 | 1.010 | 0.988 | 0.990 | 6.56 | 9.62 | 1.018 |
| 0.25 | 1.048 | 0.997 | 0.990 | 1.008 | 0.990 | 0.993 | 6.49 | 9.68 | 1.015 |
| 0.5 | 1.029 | 0.998 | 0.994 | 1.004 | 0.994 | 0.996 | 6.37 | 9.78 | 1.010 |
| 0.6 | 1.022 | 0.999 | 0.995 | 1.003 | 0.995 | 0.997 | 6.33 | 9.81 | 1.008 |
| 0.75 | 1.012 | 1.000 | 0.998 | 1.001 | 0.998 | 0.999 | 6.27 | 9.86 | 1.004 |
| 0.8 | 1.009 | 1.000 | 0.998 | 1.000 | 0.998 | 0.999 | 6.25 | 9.88 | 1.003 |
| 0.9 | 1.004 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 6.21 | 9.90 | 1.000 |
| 0.95 | 1.001 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 6.19 | 9.91 | 1.000 |
| 1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 6.18 | 9.91 | 1.000 |
| 1.05 | 1.001 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 6.19 | 9.91 | 1.000 |
| 1.1 | 1.002 | 0.999 | 0.999 | 1.001 | 0.999 | 1.001 | 6.19 | 9.90 | 1.001 |
| 1.25 | 1.006 | 0.999 | 0.998 | 1.002 | 0.999 | 1.001 | 6.21 | 9.87 | 1.002 |
| 1.5 | 1.012 | 0.998 | 0.997 | 1.004 | 0.998 | 1.003 | 6.24 | 9.84 | 1.003 |
| 2 | 1.025 | 0.995 | 0.994 | 1.008 | 0.995 | 1.005 | 6.32 | 9.75 | 1.007 |
| 3 | 1.061 | 0.990 | 0.985 | 1.017 | 0.986 | 1.008 | 6.53 | 9.53 | 1.018 |
| 5 | 1.156 | 0.978 | 0.956 | 1.040 | 0.959 | 1.011 | 7.12 | 8.96 | 1.053 |

### full_self, situation a, grandfathered

| α | safe 30y | safe 100y | safe 300y | fund 300y | social 300y | assessed, safe 300y | % GDP 1-30 | % GDP 31-100 | fund stock y100 |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 1.376 | 1.008 | 0.997 | 1.121 | 1.005 | 0.970 | 3.87 | 3.92 | 1.131 |
| 0.25 | 1.338 | 1.008 | 0.997 | 1.109 | 1.005 | 0.974 | 3.76 | 3.98 | 1.117 |
| 0.5 | 1.247 | 1.007 | 0.998 | 1.081 | 1.004 | 0.982 | 3.52 | 4.13 | 1.083 |
| 0.6 | 1.205 | 1.006 | 0.999 | 1.067 | 1.003 | 0.985 | 3.40 | 4.19 | 1.068 |
| 0.75 | 1.136 | 1.004 | 0.999 | 1.044 | 1.002 | 0.990 | 3.21 | 4.29 | 1.046 |
| 0.8 | 1.112 | 1.003 | 0.999 | 1.036 | 1.002 | 0.992 | 3.14 | 4.33 | 1.037 |
| 0.9 | 1.060 | 1.002 | 1.000 | 1.020 | 1.001 | 0.996 | 3.00 | 4.41 | 1.021 |
| 0.95 | 1.032 | 1.001 | 1.000 | 1.010 | 1.001 | 0.998 | 2.92 | 4.45 | 1.011 |
| 1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 2.84 | 4.50 | 1.000 |
| 1.05 | 0.970 | 0.999 | 1.000 | 0.991 | 0.999 | 1.003 | 2.76 | 4.54 | 0.990 |
| 1.1 | 0.943 | 0.999 | 1.000 | 0.982 | 0.999 | 1.005 | 2.68 | 4.58 | 0.981 |
| 1.25 | 0.873 | 0.997 | 1.001 | 0.962 | 0.998 | 1.012 | 2.48 | 4.69 | 0.952 |
| 1.5 | 0.785 | 0.995 | 1.002 | 0.938 | 0.998 | 1.022 | 2.23 | 4.83 | 0.918 |
| 2 | 0.674 | 0.993 | 1.004 | 0.911 | 0.999 | 1.040 | 1.91 | 5.00 | 0.886 |
| 3 | 0.569 | 0.996 | 1.005 | 0.892 | 0.998 | 1.069 | 1.60 | 5.18 | 0.877 |
| 5 | 0.488 | 1.009 | 1.001 | 0.895 | 0.992 | 1.125 | 1.36 | 5.35 | 0.887 |

### full_self, situation a, honest open

| α | safe 30y | safe 100y | safe 300y | fund 300y | social 300y | assessed, safe 300y | % GDP 1-30 | % GDP 31-100 | fund stock y100 |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 1.354 | 1.008 | 0.997 | 1.111 | 1.005 | 0.971 | 3.81 | 3.96 | 1.124 |
| 0.25 | 1.313 | 1.007 | 0.998 | 1.099 | 1.004 | 0.975 | 3.70 | 4.02 | 1.112 |
| 0.5 | 1.221 | 1.006 | 0.998 | 1.070 | 1.003 | 0.982 | 3.45 | 4.16 | 1.078 |
| 0.6 | 1.179 | 1.005 | 0.999 | 1.056 | 1.002 | 0.985 | 3.33 | 4.23 | 1.063 |
| 0.75 | 1.111 | 1.003 | 0.999 | 1.034 | 1.001 | 0.991 | 3.15 | 4.33 | 1.039 |
| 0.8 | 1.087 | 1.002 | 0.999 | 1.026 | 1.001 | 0.993 | 3.08 | 4.37 | 1.031 |
| 0.9 | 1.038 | 1.001 | 1.000 | 1.010 | 1.001 | 0.995 | 2.94 | 4.44 | 1.016 |
| 0.95 | 1.015 | 1.000 | 1.000 | 1.004 | 1.000 | 0.997 | 2.88 | 4.47 | 1.005 |
| 1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 2.84 | 4.50 | 1.000 |
| 1.05 | 0.998 | 1.001 | 1.000 | 1.002 | 1.000 | 1.004 | 2.83 | 4.50 | 0.996 |
| 1.1 | 1.001 | 1.001 | 1.000 | 1.006 | 1.000 | 1.006 | 2.83 | 4.50 | 0.991 |
| 1.25 | 1.015 | 1.003 | 1.000 | 1.018 | 1.001 | 1.015 | 2.86 | 4.49 | 0.982 |
| 1.5 | 1.047 | 1.006 | 1.000 | 1.040 | 1.002 | 1.031 | 2.93 | 4.45 | 0.972 |
| 2 | 1.127 | 1.013 | 0.999 | 1.085 | 1.004 | 1.065 | 3.13 | 4.35 | 1.009 |
| 3 | 1.377 | 1.036 | 0.995 | 1.197 | 1.005 | 1.135 | 3.80 | 4.04 | 1.144 |
| 5 | 2.131 | 1.102 | 0.982 | 1.494 | 1.005 | 1.274 | 5.86 | 3.12 | 1.511 |

### full_self, situation b, grandfathered

| α | safe 30y | safe 100y | safe 300y | fund 300y | social 300y | assessed, safe 300y | % GDP 1-30 | % GDP 31-100 | fund stock y100 |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 1.243 | 0.977 | 0.980 | 1.037 | 0.983 | 0.988 | 5.28 | 10.09 | 1.045 |
| 0.25 | 1.217 | 0.979 | 0.981 | 1.034 | 0.984 | 0.992 | 5.17 | 10.19 | 1.041 |
| 0.5 | 1.158 | 0.985 | 0.986 | 1.025 | 0.988 | 0.994 | 4.93 | 10.40 | 1.030 |
| 0.6 | 1.130 | 0.987 | 0.988 | 1.021 | 0.990 | 0.995 | 4.81 | 10.51 | 1.025 |
| 0.75 | 1.086 | 0.992 | 0.992 | 1.014 | 0.993 | 0.998 | 4.63 | 10.67 | 1.015 |
| 0.8 | 1.071 | 0.993 | 0.994 | 1.011 | 0.995 | 0.998 | 4.57 | 10.73 | 1.013 |
| 0.9 | 1.039 | 0.996 | 0.997 | 1.006 | 0.997 | 1.000 | 4.44 | 10.85 | 1.007 |
| 0.95 | 1.020 | 0.998 | 0.998 | 1.003 | 0.999 | 1.000 | 4.36 | 10.92 | 1.004 |
| 1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 4.28 | 11.00 | 1.000 |
| 1.05 | 0.981 | 1.002 | 1.001 | 0.997 | 1.001 | 1.001 | 4.20 | 11.07 | 0.997 |
| 1.1 | 0.962 | 1.004 | 1.003 | 0.994 | 1.002 | 1.001 | 4.12 | 11.14 | 0.994 |
| 1.25 | 0.906 | 1.009 | 1.007 | 0.986 | 1.006 | 1.003 | 3.89 | 11.35 | 0.982 |
| 1.5 | 0.824 | 1.016 | 1.013 | 0.975 | 1.011 | 1.007 | 3.55 | 11.64 | 0.963 |
| 2 | 0.697 | 1.025 | 1.022 | 0.960 | 1.019 | 1.011 | 2.99 | 12.08 | 0.940 |
| 3 | 0.560 | 1.037 | 1.027 | 0.948 | 1.023 | 1.018 | 2.38 | 12.57 | 0.938 |
| 5 | 0.483 | 1.049 | 1.014 | 0.950 | 1.007 | 1.028 | 2.04 | 12.84 | 0.960 |

### full_self, situation b, honest open

| α | safe 30y | safe 100y | safe 300y | fund 300y | social 300y | assessed, safe 300y | % GDP 1-30 | % GDP 31-100 | fund stock y100 |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 1.230 | 0.979 | 0.981 | 1.034 | 0.984 | 0.989 | 5.23 | 10.15 | 1.046 |
| 0.25 | 1.202 | 0.981 | 0.983 | 1.030 | 0.986 | 0.993 | 5.11 | 10.25 | 1.041 |
| 0.5 | 1.140 | 0.987 | 0.988 | 1.021 | 0.990 | 0.994 | 4.86 | 10.48 | 1.028 |
| 0.6 | 1.112 | 0.990 | 0.991 | 1.017 | 0.992 | 0.995 | 4.74 | 10.59 | 1.022 |
| 0.75 | 1.068 | 0.994 | 0.995 | 1.010 | 0.996 | 0.998 | 4.56 | 10.75 | 1.014 |
| 0.8 | 1.052 | 0.995 | 0.996 | 1.007 | 0.997 | 0.999 | 4.50 | 10.81 | 1.010 |
| 0.9 | 1.020 | 0.998 | 0.999 | 1.002 | 0.999 | 0.999 | 4.37 | 10.93 | 1.002 |
| 0.95 | 1.005 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 4.30 | 10.98 | 1.000 |
| 1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 4.28 | 11.00 | 1.000 |
| 1.05 | 1.001 | 1.000 | 0.999 | 1.001 | 0.999 | 1.001 | 4.28 | 10.99 | 1.001 |
| 1.1 | 1.004 | 0.999 | 0.998 | 1.003 | 0.998 | 1.001 | 4.29 | 10.98 | 0.996 |
| 1.25 | 1.011 | 0.998 | 0.995 | 1.007 | 0.995 | 1.004 | 4.31 | 10.94 | 0.982 |
| 1.5 | 1.027 | 0.997 | 0.990 | 1.015 | 0.990 | 1.006 | 4.36 | 10.87 | 0.972 |
| 2 | 1.075 | 0.992 | 0.977 | 1.030 | 0.978 | 1.011 | 4.53 | 10.66 | 0.975 |
| 3 | 1.242 | 0.979 | 0.941 | 1.071 | 0.944 | 1.023 | 5.19 | 10.02 | 1.038 |
| 5 | 1.762 | 0.946 | 0.836 | 1.177 | 0.842 | 1.044 | 7.32 | 8.13 | 1.213 |

## D. Persistence bookends (UK mix with business wealth, grandfathered)

Every generation at α, against α at entry and honest after the first death. Final wealth to the first death is the same by construction, so only the government differs.

| sit | α | safe 300y: every generation | first only | fund 300y: every generation | first only |
|---|---|---|---|---|---|
| a | 0.1 | 0.998 | 0.998 | 1.038 | 1.045 |
| a | 0.5 | 0.998 | 0.999 | 1.021 | 1.026 |
| a | 0.8 | 0.999 | 0.999 | 1.009 | 1.010 |
| a | 1.25 | 1.001 | 1.001 | 0.993 | 0.992 |
| a | 2 | 1.003 | 1.002 | 0.990 | 0.984 |
| a | 5 | 1.002 | 1.003 | 0.998 | 0.977 |
| b | 0.1 | 0.985 | 0.983 | 1.013 | 1.016 |
| b | 0.5 | 0.991 | 0.990 | 1.008 | 1.009 |
| b | 0.8 | 0.996 | 0.996 | 1.003 | 1.004 |
| b | 1.25 | 1.004 | 1.004 | 0.997 | 0.996 |
| b | 2 | 1.010 | 1.012 | 0.992 | 0.990 |
| b | 5 | 1.005 | 1.018 | 0.996 | 0.986 |

## E. Route mix (α 0.8 and 1.25, grandfathered)

Fungible share f: ONS 0.22, with business wealth 0.33, register 0.58. Self-declared: 10% ("little"), register take-up, 100% ("all"; full self is f 0.33, 0/0/33/67).

| mix | sit | deciles .8 | deciles 1.25 | rich .8 | rich 1.25 | safe 30y .8 | safe 30y 1.25 | safe 300y .8 | safe 300y 1.25 |
|---|---|---|---|---|---|---|---|---|---|
| business | a | 0.998 | 1.002 | 0.869 | 1.131 | 1.023 | 0.979 | 0.999 | 1.001 |
| business | b | 0.998 | 1.001 | 0.871 | 1.152 | 1.016 | 0.982 | 0.996 | 1.004 |
| ons | a | 0.998 | 1.002 | 0.863 | 1.136 | 1.028 | 0.974 | 0.999 | 1.001 |
| ons | b | 0.998 | 1.002 | 0.865 | 1.157 | 1.020 | 0.978 | 0.996 | 1.004 |
| business_little | a | 1.000 | 1.000 | 0.931 | 1.070 | 1.005 | 0.998 | 1.000 | 1.000 |
| business_little | b | 1.000 | 1.000 | 0.931 | 1.080 | 1.004 | 0.998 | 0.999 | 1.001 |
| ons_little | a | 0.999 | 1.000 | 0.925 | 1.076 | 1.006 | 0.998 | 1.000 | 1.000 |
| ons_little | b | 1.000 | 1.000 | 0.925 | 1.087 | 1.004 | 0.998 | 0.999 | 1.001 |
| ons_all | a | 0.995 | 1.008 | 0.837 | 1.174 | 1.149 | 0.837 | 0.999 | 1.001 |
| ons_all | b | 0.996 | 1.007 | 0.840 | 1.194 | 1.095 | 0.881 | 0.993 | 1.007 |
| full_self | a | 0.995 | 1.007 | 0.839 | 1.169 | 1.112 | 0.873 | 0.999 | 1.001 |
| full_self | b | 0.996 | 1.006 | 0.841 | 1.191 | 1.071 | 0.906 | 0.994 | 1.007 |
| register | a | 0.999 | 1.001 | 0.888 | 1.112 | 1.014 | 0.988 | 1.000 | 1.001 |
| register | b | 0.999 | 1.001 | 0.888 | 1.130 | 1.010 | 0.989 | 0.997 | 1.003 |

## F. Haircut on all WDT receipts (honest, UK mix with business wealth)

| sit | haircut | PV (every rate) | nine retired: median year | p90 | not by 300 | government borrows | refunds unpaid | fund stock y100 |
|---|---|---|---|---|---|---|---|---|
| a | 0% | 1.000 | 230 | 301 | 14.0% | 0.0% | 0.0% | 1.000 |
| a | 5% | 0.950 | 230 | 301 | 15.0% | 0.0% | 0.0% | 0.951 |
| a | 10% | 0.900 | 230 | 301 | 16.5% | 0.0% | 0.0% | 0.903 |
| a | 15% | 0.850 | 230 | 301 | 17.5% | 0.0% | 0.0% | 0.852 |
| a | 20% | 0.800 | 230 | 301 | 18.0% | 0.0% | 0.0% | 0.803 |
| b | 0% | 1.000 | 195 | 213 | 0.0% | 0.5% | 0.0% | 1.000 |
| b | 5% | 0.950 | 195 | 213 | 0.0% | 0.5% | 0.0% | 0.945 |
| b | 10% | 0.900 | 195 | 213 | 0.0% | 0.0% | 0.0% | 0.889 |
| b | 15% | 0.850 | 195 | 213 | 0.0% | 0.0% | 0.0% | 0.834 |
| b | 20% | 0.800 | 195 | 213 | 0.0% | 0.0% | 0.0% | 0.780 |
