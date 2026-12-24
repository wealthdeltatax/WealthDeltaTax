# 263c: a funding-ratio pace for replacement, tested and tried to falsify

Driver `fr.py` (subclass of the 256c council hook; no change under `model/`), tables `tables.py` → `tables.md`, `table_all.csv`, `boundary.csv` (620 runs). Study run 47405012226 (green; read with run 47408349542). Household arm, `median_mid`, 217c schedule, n 3, p 0.75, o 20 bp, E0, seed 20261118, corrected reinvestment (255c: s 68.64% for 1.1% a year, 98.17% for 2.1%). Stage 1: 200 paths, x of 2, 3, 4, 5, 6, 8, scenarios none and A1 to A4, both growths. Stage 2: 1,000 paths for P0, G1 and the two best rules (FR3, FR4) at the three x nearest each P0 boundary and at x 3. `results.json` and `series.npz` are in the artifact `funding-ratio-results`, not in the repo (the read workflow printed `tables.md`, `table_all.csv` and `boundary.csv`; the last two are committed here).

## The rule

FR(t) = (L + PV of expected net WDT receipts over H years) / (PV of committed replacement over H years). Expected receipts: the trailing 5-year mean of net receipts grown at that mean's own growth over the last 10 years (clipped to ±5% a year; zero before 15 years of history). Committed replacement: D (the revenue of taxes already cut) plus the step under test, grown at trailing 10-year GDP growth. Discount 1% real. The step of the year is taken when FR ≥ margin, otherwise held (no ramp); the rule never speeds up the plan, and the hook's own pause (L under p L*) is unchanged. Information up to year t only.

| rule | H | margin | other |
|---|--:|--:|---|
| FR1 | 10 | 1.2 | |
| FR2 | 20 | 1.2 | |
| FR3 | 20 | 1.5 | |
| FR4 | 20 | 1.2 | growth minus one standard deviation of the trailing growth |
| FR5 | 20 | 1.2 | plus G1 |

FR1 to FR3 have no separate volatility haircut: the margin is the haircut. These definitions, and the discount rate, window and growth clip, are my implementation choices where the brief was silent. "Two bases" is read as P0 (passive) and G1. Neutral check (a margin that never binds, and FR5 with a G1 that never binds, against P0 at x 5, both growths): **0 differing per-path fields**.

## Headline at x 3% a year, 1,000 paths

The schedule alone finishes the six in 34 years. Success is the share of paths with no unmet commitment (the 75% line). Fund failure is refunds or running costs unpaid, in percent; with 1,000 paths a zero means below about 0.4% at 95%.

| growth | scenario | rule | success | fund failure % | six taxes done, years p10 / median / mean / p90 | never done in 100 yr |
|---|---|---|--:|--:|---|--:|
| 1.1% | none | P0 | 0.80 | 0.00 | 34 / 34 / 34 / 34 | 1% |
| | | G1 | 0.86 | 0.00 | 36 / 37 / 37 / 38 | 1% |
| | | FR3 | 0.96 | 0.00 | 34 / 35 / 41 / 54 | 6% |
| | | FR4 | 0.95 | 0.00 | 34 / 34 / 39 / 51 | 7% |
| | A1 | P0 | 0.43 | 0.60 | 34 / 34 / 34 / 34 | 3% |
| | | G1 | 0.52 | 0.20 | 36 / 37 / 37 / 38 | 6% |
| | | FR3 | 0.90 | 0.00 | 34 / 52 / 54 / 84 | 23% |
| | | FR4 | 0.85 | 0.00 | 34 / 34 / 50 / 83 | 25% |
| | A2 | P0 | 0.65 | 0.20 | 34 / 34 / 34 / 34 | 2% |
| | | G1 | 0.71 | 0.00 | 36 / 37 / 37 / 38 | 4% |
| | | FR3 | 0.89 | 0.00 | 34 / 35 / 44 / 68 | 16% |
| | | FR4 | 0.86 | 0.00 | 34 / 34 / 42 / 65 | 16% |
| 2.1% | none | P0 | 0.92 | 0.00 | 34 / 34 / 34 / 34 | 0% |
| | | G1 | 0.94 | 0.00 | 36 / 37 / 38 / 38 | 0% |
| | | FR3 | 0.98 | 0.00 | 34 / 34 / 39 / 48 | 1% |
| | | FR4 | 0.98 | 0.00 | 34 / 34 / 38 / 47 | 2% |
| | A1 | P0 | 0.65 | 0.40 | 34 / 34 / 35 / 34 | 1% |
| | | G1 | 0.72 | 0.20 | 36 / 37 / 38 / 38 | 2% |
| | | FR3 | 0.94 | 0.00 | 34 / 46 / 49 / 76 | 9% |
| | | FR4 | 0.93 | 0.00 | 34 / 34 / 47 / 79 | 12% |
| | A2 | P0 | 0.82 | 0.00 | 34 / 34 / 34 / 34 | 1% |
| | | G1 | 0.87 | 0.00 | 36 / 37 / 37 / 38 | 2% |
| | | FR3 | 0.95 | 0.00 | 34 / 34 / 42 / 59 | 5% |
| | | FR4 | 0.94 | 0.00 | 34 / 34 / 40 / 56 | 6% |

A3 (0.5% growth in years 20 to 59) and A4 (20% falls in years 30 and 60): fund failure at x 3 is P0 1.6% / 0.9% (A3, 1.1% / 2.1%), G1 1.1% / 0.5%, FR3 0.00 / 0.00, FR4 0.10 / 0.00; A4 is 0.00 for FR3 and FR4 and 0.2 / 0.1 for P0. Success in A3: P0 0.11 / 0.24, G1 0.17 / 0.32, FR3 0.84 / 0.90, FR4 0.79 / 0.87. Full columns for every x, scenario and rule are in `table_all.csv`.

## Results by measure

- **Fund failure.** At x 3, 1,000 paths, FR3 and FR4 are at 0.00 in A1 and A2 at both growths (P0 0.6 and 0.2 at 1.1%; 0.4 and 0.0 at 2.1%). The only non-zero entry for the two is FR4 in A3 at 1.1%: 0.10 (one path). At 200 paths FR2 to FR5 are also 0.00 at x 3 in all four scenarios, but P0 shows 0.00 in A1 and A2 at 200 paths and 0.60 and 0.20 at 1,000, so 200 paths cannot see failure below about 1%; read FR1 to FR5 at 200 paths as not-worse-than-zero, not as zero.
- **FR1 is G1-like.** H 10 with margin 1.2 rarely binds: boundary 3.7 against G1 3.8, A3 fund failure 1.5% (G1 1.5%), no gain over G1.
- **Unmet commitment.** Success at x 3 rises from P0 0.80 and G1 0.86 to 0.96 (FR3, none, 1.1%), and in A1 from 0.43 and 0.52 to 0.90. Unmet years in failing paths (P14a, median): P0 25, G1 23, FR3 9, FR4 14 (none, 1.1%). **Success counts unmet commitments; a held step is a deferral, not an unmet commitment, so part of this gain is the plan not being made.**
- **L over L*.** The lowest point from year 30 (A1, 1.1%, median): P0 0.0, G1 0.43, FR3 3.7, FR4 3.2. The reserve L still reaches zero in 10.5% (FR3) and 15.3% (FR4) of A1 paths at 1.1% (P0 57.5%, G1 48%); the fund pays refunds from S, which is why fund failure is zero.
- **The pace ceiling at 75% success** (stage 1, none; `boundary.csv`): 1.1%: P0 3.17, G1 3.8, FR1 3.7, FR2 5.62, FR5 6.38, FR3 and FR4 above 8; 2.1%: P0 4.94, G1 6.5, FR1 6.56, FR2 to FR5 above 8. A rule that holds steps lifts the nominal x at which the 75% line holds because the realised pace self-limits: at nominal x 8 (1.1%) the six take 18 to 22 years at the median under FR2 to FR4, against 13 for P0.
- **Reversals** (stop-and-go): 3.0 per path for FR3 and 1.9 for FR4 against 0.26 for P0 and G1 (x 3, none, 1.1%); 4.0 and 2.5 in A1. The pace is held in 64% (FR3) and 54% (FR4) of paths at some point, and still held at year 100 in 12% and 15% (30% and 37% in A1).
- **The funding ratio itself** (FR3, median over paths, 1.1%, none): about 6.2 at year 10, 2.5 at year 20, 2.8 at year 30, 2.4 at year 40, 2.6 at year 50, 4.1 at year 75, 7.1 at year 100. The rule binds in the early middle years while commitments are growing, not in the late years.

## Cost of caution (none scenario)

Years to complete the six, by rule (p10 / median / mean / p90), x 3, 1,000 paths: 1.1%: P0 34 / 34 / 34 / 34, G1 36 / 37 / 37 / 38, FR3 34 / 35 / 41 / 54, FR4 34 / 34 / 39 / 51; 2.1%: FR3 34 / 34 / 39 / 48, FR4 34 / 34 / 38 / 45. Slowdown against P0 at 1.1%: median +1 (FR3), 0 (FR4); mean +7 and +5; p90 +20 and +17; share of paths that never finish in 100 years 6% and 7% (P0 1%, G1 1%). At 2.1%: mean +5 and +4; p90 +14 and +11; never 1% and 2%. G1 costs +3 years for everyone and no tail. At x 5, 1.1%, 200 paths: FR3 20 / 25 / 31 / 52, P0 20 / 20 / 21 / 20.

Under stress the completion measure is not comparable with P0: P0 "completes" on paper while failing to pay (A3 success 0.11). In A3 the six take a median 75 years (FR3) and are never done in 47% (1.1%) and 25% (2.1%) of paths; in A1 the median is 52 and 46 and never-done 23% and 9%.

## Falsification

The brief's test: the best rule still has fund failure above zero in A1 or A2 at x 3, or its slowdown in the none scenario is more than 10 years for the six.
- **Fund failure: not falsified.** FR3 and FR4 are 0.00 in A1 and A2 at x 3, 1,000 paths, both growths. A zero over 1,000 paths bounds the true share below about 0.4%.
- **Slowdown: not crossed on the median or the mean, crossed in the tail.** Median +1 or 0, mean +4 to +7, but p90 +11 to +20 at x 3, and 6 to 7% of paths (1.1%) never finish in 100 years. The brief does not say which statistic; the author's rule is to report p10, median, mean, p90 and the never share, and on the p90 and never-done the test is crossed at 1.1% and, for FR3, at 2.1% (p90 +14). Which statistic decides is for the author.
- No part of the base fails here, so "the base, not the pace" does not arise: the fund survives A1 to A4 at x 3 under FR3 and FR4 with the base as it is.
- **Most sensitive parameter** (FR2, x 3, 200 paths, mean years to complete the six, 1.1%): the margin (1.0: 36.9, 1.2: 38.2, 1.5: 40.6, 2.0: 44.2; range 7.3 years) and the horizon H (10: 35.1, 20: 38.2, 30: 42.2; range 7.1). The discount rate (0%: 39.3, 3%: 37.4), the receipts window (3: 38.5, 10: 38.5) and the volatility haircut (39.4) move the mean by 2 years or less. At 2.1% the same order (margin 35.8 to 40.8, H 35.1 to 39.2). Fund failure stays 0.00 in none, A1 and A2 across all variants, but at 200 paths that cannot separate variants.

## Verdict, by growth

- **1.1% a year: partly.** Holds: fund failure zero in A1 to A3 at x 3 (FR4 0.1% in A3), success above 75% in every scenario for FR3 and FR4 (0.79 to 0.96), median completion 34 to 35 years, L below its target at its lowest point in only 14 to 31% of stall paths (P0 37 to 91%). Does not hold: "six taxes in 25 to 40 years" is true only at the median and mean for x of 3 and above (mean 39 to 41 at x 3); the tail is 51 to 54 years at x 3 in none and 82 to 84 in A1, 6 to 7% of paths never finish in the none scenario (23 to 25% in A1, 47 to 50% in A3), reversals are about two to three a path, and L still empties in 10 to 20% of the stall paths.
- **2.1% a year: holds, with a cost.** Fund failure zero in A1 to A4 at x 3, success 0.93 to 0.98 for FR3 and FR4, mean slowdown 4 to 5 years, p90 +11 to +14, never-done 1 to 2% (none), 9 to 12% (A1). The stall-scenario cost in A3 is still large (never-done 25 to 29%).
- **Not shown.** One seed and one set of stylised rule choices (window, growth clip, discount, no ramp, binary hold), not tuned or optimised; only FR3 and FR4 run at 1,000 paths, FR1, FR2 and FR5 at 200; sensitivity at 200 paths (blind below about 1%); the model's own receipts process is the one the rule forecasts, so a stall the receipts process cannot produce is not tested; success counts a held step as no failure; whether the held plan is politically acceptable (a government that never finishes the six in a quarter of the stall paths); phase two and the rate-cut rules (265c), the register and any real pace commitments are out of scope; no comparison with an actuarial valuation outside the model.

## Tables

`tables.md` (boundaries, fund failure by rule and scenario at x 3, cost of caution at every x, sensitivity) and `table_all.csv` (every run; includes the funding ratio by decade, held share, never-done share, L over L*, recovery, P14a to P14d).
