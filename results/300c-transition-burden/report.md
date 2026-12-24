# 300c: the transition burden (M17), the size of a household's net position

Runs: 200 paths **47705825124** (commit `f3d9200`, green, read; the first run 47705668700 lost its artifact to a `tables.py` bug, the study step was green) and 1,000 paths by seeds 20261118 to 20261120 **47706073990** (commit `4b1eebe`, green, read; 3,000 paths pooled). The 268c council, situations (a) 1.1% growth and (b) 2.1% growth, scenario none and A1 to A4, the six and the nine retired. Definition: `model-specs/metrics.md` M17; function `support.burden`; the walk is 296c's. Full tables: `tables.md` (the csv files are in the run's artifact `transition-burden-results`; the sandbox could not download it).

## Limits (beside every table)
The pack has one mean saving per income decile and no joint income-by-wealth table, so wealth and income are independent: every income decile holds the base's 50% of payers, and the payers' WDT is spread over all ten deciles. The burden is a **gross shortfall net of the retired taxes**, not the incidence of any rebate. Pounds are base-year pounds a household a year; cells are P10 / mean / P90 over paths.

## The early check held
The share in burden equals one minus the 296c bloc share within the zero band in every year and path of every run (60 cells of run and set): the largest excess over the band is 9e-16 and no year-path falls outside it. In burden, the bloc and the share at exactly zero make 1.

## Result (scenario none; peak, cumulative and years are over the payer households that are in burden at some point; mean over the ten deciles)
| | (a) six | (a) nine | (b) six | (b) nine |
|---|---|---|---|---|
| households in burden, year 10 / 30 / 100 (%) | 40.5 / 29.7 / 21.6 | 40.5 / 29.7 / 7.0 | 55.3 / 31.8 / 30.2 | 55.3 / 25.2 / 15.8 |
| aggregate burden, % of GDP, year 10 / 30 / 100 | 2.94 / 3.26 / 2.96 | 2.94 / 3.26 / 1.11 | 5.81 / 6.72 / 9.24 | 5.81 / 5.83 / 5.06 |
| peak burden, pounds a year (P10 / mean / P90) | 12.6k / 31.7k / 52.4k | 11.4k / 29.5k / 49.3k | 41.9k / 69.2k / 92.5k | 38.1k / 62.8k / 83.5k |
| peak, % of the decile's income (mean) | 68 | 66 | 151 | 141 |
| year of the peak (P10 / mean / P90) | 30 / 69 / 93 | 25 / 53 / 78 | 57 / 77 / 94 | 52 / 72 / 91 |
| cumulative burden, years of income (mean) | 6.9 | 6.4 | 17.4 | 13.7 |
| years in burden before the position first turns positive (mean) | 3.5 | 4.0 | 6.3 | 7.6 |
| payers never positive | 0% | 0% | 0% | 0% |
| payers never in burden (mean) | 16.1% | 27.7% | 2.2% | 17.6% |
| **largest yearly aggregate burden of the worst decile, % of GDP** (P10 / mean / P90) | 0.85 / 2.60 / 4.42 | 0.78 / 2.40 / 4.21 | 4.30 / 6.83 / 9.61 | 3.79 / 6.30 / 9.01 |
| mean peak x payers, summed over deciles, % of GDP (the brief's form) | 33.3 | 26.3 | 83.3 | 65.0 |

## The rebate-sized figure
The pounds a year a compensating rebate would have to carry in the worst decile at the peak is **2.6% of GDP (six) and 2.4% (nine) in (a), and 6.8% and 6.3% in (b)** (means over paths; P90 4.4 / 4.2 and 9.6 / 9.0). This is the largest yearly aggregate burden of the worst decile, the quantity a rebate would face. The brief's literal form, the mean peak burden times the payers, gives 33% of GDP in (a) and 83% in (b): **it is not a rebate size**, because it adds each household's own peak although the peaks fall in different years (mean year 53 to 77, P10 to P90 spanning 25 to 94), and the peak is dominated by the wealthiest payer lines, whose WDT runs to millions of pounds. It is kept in `tables.md` as an upper bound only. Nothing is designed.

## What it says
- **The burden is not a one-off start-up cost.** In (a) a third to two fifths of households are in burden for the first thirty years and the aggregate stays near 3% of GDP; with six taxes retired it is still 2.96% at year 100 (21.6% of households), with nine 1.11% (7.0%). In (b) it grows: 5.8% of GDP at year 10, 9.2% at year 100 with six.
- **Retiring the other three taxes is what ends it.** Between six and nine the share in burden at year 100 falls from 21.6% to 7.0% in (a) and from 30.2% to 15.8% in (b); at year 10 and 30 the two are the same or close, because the three extra taxes retire late.
- **Every payer's position does turn positive at some point** (never positive 0%), after a mean 3.5 to 7.6 years in burden before the first positive year, but a position that turns positive can fall back (the share in burden does not fall monotonically; the bloc of 296c falls back in nearly every path).
- **Situation (b) carries about two and a half times the burden of (a)** (peak 151% of the decile's income against 68%); the saving schedule is the same, so the difference is the WDT the payers pay (not decomposed here).
- **The scenarios A1 to A4 lower the burden** (largest yearly aggregate of the worst decile, six / nine, % of GDP; none for reference): (a) A1 1.88 / 1.74, A2 2.12 / 1.96, A3 1.50 / 1.42, A4 1.98 / 1.84 (none 2.60 / 2.40); (b) A1 4.51 / 4.16, A2 5.76 / 5.28, A3 3.16 / 3.00, A4 5.46 / 4.97 (none 6.83 / 6.30). A3 is the lightest in both.

## Departures and cautions
- The peak is a mean over payer households that are in burden at some point, and includes the wealthiest payer lines; a peak above 100% of the decile's income (situation b) means those lines pay more WDT than their decile's whole mean income, which the independence assumption allows. Read the aggregate, not the per-household peak, for the size of the problem.
- The mean burden of those in burden by year has a heavy tail across paths (a few top lines); `tables.md` shows P10, the median and P90 for it.
- Brief S2 used seeds 20261118 to 20261120 at 1,000 paths, as the brief says; the 200-path run used the first seed only.
