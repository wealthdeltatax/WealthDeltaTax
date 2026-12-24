# 253c: a council that does more than cut the rate (the 2 by 2)

Status: study run 47184960470 (Actions, green) read; results below. Labels: every result is by **realised wealth growth**, not by "50% or 85% reinvested" (see "Labels").
Directional only: household arm, `median_mid`, the 217c schedule, seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, case E0, x of 2, 3, 4, 5, 6, 8, s (share of the yield reinvested) of 50 and 85 through the 247c override.

## Design (driver `council_two.py`)
Nothing under `model/` changes. The council is a subclass of the 208c replacement hook put in the model's place for the run. It decides each year's step from that year's L (after step 6), the residual cash and the targets only; the step taken is the schedule's step times g in [0, 1], so a rule only slows or stops and is never faster than x. L* keeps the passive target, so L over L* means the same in every case (G3 changes n and p on purpose).

| case | rule |
|---|---|
| P0 | passive: no council |
| G1 | g = 1 when L/L* >= 1.5 and the projected L three years ahead stays above p L*, else 0; rises back by 0.25 a year. Projected L = L + 3c - 6d (c residual cash after step 6, d the full next step in pounds; returns and growth ignored) |
| G2 k 2, k 3 | pause when L/L* has fallen k years running and is under 1.5; resume after k years of rising |
| G3 | projected L below 0.9 L*: n 3 to 5 (by inflating the reported Delta, since n is a scalar in the waterfall) and p 0.75 to 0.9; back when L/L* reaches 1.5 |
| G4, G4+G1 | the surplus above 3 L* is released as extra replacement (E1, water-filled), paid through the planned draw (cash, then L) |
| G5 | G1 plus the 249c rate rule limited to L/L* above 3: mu x 0.98 after 3 years above 3, no rise, floor 0.25, cap 1.111 (the cap is not reached: the rule only lowers mu) |

G1 to G4 are one pass each. G5 needs L, which the waterfall computes after the receipts, so it uses the 249c truncated replay (a run on the first Y rows gives L for years 1 to Y - 1). G5 runs at x of 3, 5, 8 (adverse at x 5) for cost.
Adverse scenarios (a driver override of `HouseholdHook._gn` and of the fund's return, every case and x except G5 at x 5 only): **A1** wealth growth zero in years 30 to 49 (every class gain and the fund's asset return 0); **A2** a one-off 30% fall in the value of every class and of the fund's assets in year 40. The fall hits the taxed base and the fund together; the fund's asset return is held at its modelled path in the other years.

Measures per case, s, x and scenario: political success, fund failure, share of the six taxes replaced at years 30, 50, 100 against the schedule (x a year from the path's fill year) and the area ratio, years to complete the six, deferrals (years and size in steps), reversals (a stop after a step was made while taxes remain open; count per path), L over L* and over GDP by decade with the share at zero, refunds due and paid, P14a to P14d, and the share of paths at the rule's floor (g = 0; hardened for G3; released for G4; mu floor for G5). Delivered replacement stands beside every success figure in `tables.md`.

## Checks (run first on Actions; also run once by hand on the driver before pushing)
Local run of the checks block at 200 paths: P0 at s 50 against the stored 247c point: **0 fields differ at x of 2, 3, 4, 5, 6, 8 and no aggregate measure differs** (the 247c points were stored after 241c). P0 at s 0, x 5 against the 217c point: 4 per-path fields differ on one path, the known 241c change (see `results/249c-council-rule/report.md`). A constant mu of 0.5 equals the halved schedule: 0 differences; a truncated run's rows equal the full run's: 0; each rule set never to bind (G1 hi 0, G2 k 10^6, G3 never short, G4 threshold 10^18) equals P0 at x 5 for s 50 and 85: 0 differences. No stored s = 85 point exists, so the s = 85 base is covered by the never-binding checks. The Actions run repeats them (`tables.md`, "Checks").

## How to read the results
`tables.md` (all tables) and `table_all.csv`; `results.json` has every measure. Read the artifact with `council-two-read.yml` (the agent cannot reach the artifact store).

## Labels: realised growth, not "s of 50 and 85"
The runs use the 247c override with s of 50 and 85. That override double counts the overlap (254c, 252c). With the overlap removed, **s 50 gives only about 0.4 to 0.5% a year of wealth growth and s 85 about 1.5 to 1.6%**. So "low growth" below means run as s 50, "growth 1.5 to 1.6%" means run as s 85; nothing here is "50% or 85% reinvested". The growth of 1.1% (s about 71) and 2.1% (s about 100) that the hypothesis asks about is **not run** (follow-up below).

## Results (200 paths, seed 20261118, directional)
Every success figure stands beside delivered replacement (share of the six taxes replaced by years 30 and 50, area against the schedule, years to complete) and reversals per path. x of 2 is in `tables.md` and `table_all.csv` (P0 / G1 success with no adverse scenario: 90 / 94 low growth, 96.5 / 97 at 1.5 to 1.6%; fund failure 0; G1 area 0.95; reversals 0.13 / 0.15 and 0.08 / 0.08).

**Low growth (about 0.4 to 0.5% a year; run as s 50).** Political success (%) with no adverse scenario / A1 / A2; delivered replacement; reversals; fund empty at year 100.

| x | case | success: none / A1 / A2 | fund failure % | six taxes replaced by yr 30 / 50 (%) | area vs schedule | years to complete (schedule) | reversals per path | L = 0 at yr 100 (%) |
|--:|---|---|--:|--:|--:|--:|--:|--:|
| 3 | P0 | 79 / 42 / 57 | 0 | 74 / 100 | 1.00 | 34 (34) | 0.33 | 12 |
| 3 | G1 | 84 / 47 / 66 | 0 | 63 / 100 | 0.96 | 37 (34) | 0.28 | 10 |
| 3 | G2k3 | 80 / 43 / 57 | 0 | 74 / 99 | 1.00 | 34 (34) | 0.35 | 12 |
| 3 | G3 | 79 / 42 / 57 | 0 | 74 / 100 | 1.00 | 34 (34) | 0.27 | 12 |
| 3 | G4 | 0 / 0 / 0 | 16 | 100 / 100 | 1.15 | 6 (34) | 1.17 | 50 |
| 3 | G5 | 77 / n/a / n/a | 0 | 63 / 99 | 0.96 | 37 (34) | 0.42 | 18 |
| 4 | P0 | 60 / 26 / 48 | 2 | 98 / 100 | 1.00 | 25 (25) | 0.56 | 20 |
| 4 | G1 | 72 / 36 / 53 | 0 | 84 / 100 | 0.96 | 29 (25) | 0.47 | 16 |
| 4 | G2k3 | 62 / 26 / 48 | 2 | 97 / 99 | 1.00 | 25 (25) | 0.59 | 20 |
| 4 | G3 | 60 / 26 / 48 | 2 | 98 / 100 | 1.00 | 25 (25) | 0.51 | 20 |
| 4 | G4 | 0 / 0 / 0 | 16 | 100 / 100 | 1.09 | 7 (25) | 1.27 | 49 |
| 5 | P0 | 52 / 19 / 38 | 3 | 100 / 100 | 1.00 | 20 (20) | 0.66 | 22 |
| 5 | G1 | 61 / 24 / 46 | 1 | 99 / 100 | 0.96 | 24 (20) | 0.60 | 19 |
| 5 | G2k3 | 53 / 21 / 38 | 3 | 99 / 99 | 1.00 | 20 (20) | 0.77 | 22 |
| 5 | G3 | 52 / 19 / 38 | 3 | 100 / 100 | 1.00 | 20 (20) | 0.59 | 22 |
| 5 | G4 | 1 / 0 / 1 | 16 | 100 / 100 | 1.06 | 7 (20) | 1.29 | 46 |
| 5 | G5 | 52 / 16 / 37 | 2 | 99 / 100 | 0.96 | 24 (20) | 0.70 | 30 |
| 6 | P0 | 45 / 11 / 27 | 5 | 100 / 100 | 1.00 | 17 (17) | 0.85 | 23 |
| 6 | G1 | 54 / 21 / 39 | 2 | 99 / 99 | 0.96 | 21 (17) | 0.76 | 22 |
| 6 | G2k3 | 48 / 12 / 29 | 5 | 99 / 99 | 1.00 | 17 (17) | 0.96 | 22 |
| 6 | G3 | 46 / 12 / 28 | 5 | 99 / 99 | 1.00 | 17 (17) | 0.76 | 22 |
| 6 | G4 | 1 / 0 / 1 | 16 | 100 / 100 | 1.04 | 7 (17) | 1.39 | 48 |
| 8 | P0 | 31 / 5 / 18 | 6 | 99 / 100 | 1.00 | 13 (13) | 1.20 | 27 |
| 8 | G1 | 45 / 7 / 23 | 6 | 99 / 100 | 0.96 | 16 (13) | 0.98 | 24 |
| 8 | G2k3 | 34 / 5 / 19 | 6 | 99 / 99 | 1.00 | 13 (13) | 1.34 | 26 |
| 8 | G3 | 34 / 5 / 19 | 6 | 99 / 99 | 1.00 | 13 (13) | 1.08 | 26 |
| 8 | G4 | 1 / 0 / 1 | 17 | 100 / 100 | 1.02 | 8 (13) | 1.45 | 46 |
| 8 | G5 | 32 / n/a / n/a | 4 | 99 / 100 | 0.96 | 16 (13) | 1.06 | 34 |

**Growth about 1.5 to 1.6% a year (run as s 85).** Political success (%) with no adverse scenario / A1 / A2; delivered replacement; reversals; fund empty at year 100.

| x | case | success: none / A1 / A2 | fund failure % | six taxes replaced by yr 30 / 50 (%) | area vs schedule | years to complete (schedule) | reversals per path | L = 0 at yr 100 (%) |
|--:|---|---|--:|--:|--:|--:|--:|--:|
| 3 | P0 | 90 / 64 / 82 | 0 | 74 / 100 | 1.00 | 34 (34) | 0.17 | 3 |
| 3 | G1 | 94 / 70 / 84 | 0 | 63 / 100 | 0.96 | 37 (34) | 0.17 | 2 |
| 3 | G2k3 | 92 / 65 / 82 | 0 | 74 / 100 | 1.00 | 34 (34) | 0.21 | 3 |
| 3 | G3 | 90 / 66 / 82 | 0 | 74 / 100 | 1.00 | 34 (34) | 0.16 | 3 |
| 3 | G4 | 2 / 0 / 1 | 10 | 100 / 100 | 1.15 | 7 (34) | 1.35 | 18 |
| 3 | G5 | 88 / n/a / n/a | 0 | 63 / 100 | 0.96 | 37 (34) | 0.21 | 6 |
| 4 | P0 | 84 / 50 / 68 | 0 | 98 / 100 | 1.00 | 25 (25) | 0.28 | 4 |
| 4 | G1 | 88 / 57 / 78 | 0 | 84 / 100 | 0.96 | 29 (25) | 0.27 | 4 |
| 4 | G2k3 | 84 / 50 / 69 | 0 | 98 / 100 | 1.00 | 25 (25) | 0.33 | 4 |
| 4 | G3 | 84 / 50 / 68 | 0 | 98 / 100 | 1.00 | 25 (25) | 0.25 | 4 |
| 4 | G4 | 4 / 0 / 1 | 12 | 100 / 100 | 1.09 | 7 (25) | 1.25 | 19 |
| 5 | P0 | 76 / 38 / 56 | 1 | 100 / 100 | 1.00 | 20 (20) | 0.43 | 6 |
| 5 | G1 | 84 / 47 / 67 | 0 | 99 / 100 | 0.96 | 24 (20) | 0.36 | 4 |
| 5 | G2k3 | 79 / 40 / 58 | 1 | 99 / 100 | 1.00 | 20 (20) | 0.47 | 5 |
| 5 | G3 | 77 / 38 / 57 | 1 | 100 / 100 | 1.00 | 20 (20) | 0.36 | 5 |
| 5 | G4 | 2 / 0 / 1 | 11 | 100 / 100 | 1.06 | 7 (20) | 1.32 | 16 |
| 5 | G5 | 76 / 34 / 56 | 0 | 99 / 100 | 0.96 | 24 (20) | 0.47 | 10 |
| 6 | P0 | 68 / 29 / 50 | 2 | 100 / 100 | 1.00 | 17 (17) | 0.53 | 6 |
| 6 | G1 | 80 / 40 / 58 | 1 | 100 / 100 | 0.96 | 21 (17) | 0.46 | 6 |
| 6 | G2k3 | 72 / 30 / 51 | 2 | 100 / 100 | 1.00 | 17 (17) | 0.67 | 6 |
| 6 | G3 | 70 / 29 / 50 | 2 | 100 / 100 | 1.00 | 17 (17) | 0.54 | 6 |
| 6 | G4 | 1 / 0 / 1 | 10 | 100 / 100 | 1.04 | 7 (17) | 1.34 | 16 |
| 8 | P0 | 52 / 14 / 38 | 4 | 100 / 100 | 1.00 | 13 (13) | 0.94 | 8 |
| 8 | G1 | 68 / 23 / 47 | 2 | 100 / 100 | 0.96 | 16 (13) | 0.76 | 7 |
| 8 | G2k3 | 59 / 17 / 40 | 4 | 99 / 100 | 1.00 | 13 (13) | 0.99 | 7 |
| 8 | G3 | 56 / 15 / 40 | 4 | 99 / 100 | 1.00 | 13 (13) | 0.85 | 8 |
| 8 | G4 | 2 / 0 / 1 | 12 | 100 / 100 | 1.02 | 8 (13) | 1.32 | 16 |
| 8 | G5 | 58 / n/a / n/a | 5 | 100 / 100 | 0.96 | 16 (13) | 0.84 | 11 |



### Boundary (success crosses 75%) by case, interpolated between grid x (no adverse / A1 / A2)
| case | low growth (s 50) | growth 1.5 to 1.6% (s 85) |
|---|---|---|
| P0 | 3.2 / below 2 / 2.2 | 5.2 / 2.4 / 3.5 |
| G1 | 3.8 / 2.0 / 2.5 | 6.8 / 2.7 / 4.2 |
| G2 k2 | 3.3 / below 2 / 2.3 | 5.7 / 2.5 / 3.6 |
| G2 k3 | 3.3 / below 2 / 2.2 | 5.6 / 2.5 / 3.5 |
| G3 | 3.2 / below 2 / 2.2 | 5.3 / 2.5 / 3.5 |
| G4, G4+G1 | below 2 (success 0 to 1.5%) | below 2 |
| G5 | about 3.2 (x of 3, 5 only: coarse) | about 5.1 (coarse) |

The 252c boundary at 1.07% growth is about 5.0 if growth reaches all classes and about 3.2 if only through net financial and pension. P0 here gives 3.2 at 0.4 to 0.5% and 5.2 at 1.5 to 1.6%: the same order, and the growth-to-all-classes reading is the one these runs resemble (the driver's override moves every class). It is a bracket, not a match: the growths differ.

## Plain statements per economic case
**Low growth (about 0.4 to 0.5% a year).** Passive success is 79% at x 3 and falls to 31% at x 8; it crosses 75% at x about 3.2. The pace governor G1 is the only rule that helps: +5 to +14 points (x 3 to 8) and the boundary moves to about 3.8. It pays with delivery: the six taxes are replaced about 3 to 4 years later (area 0.95 to 0.96; by year 30 74% becomes 63% at x 3), and it cuts reversals (0.33 to 0.28 at x 3, 1.20 to 0.98 at x 8). Its gain is mostly a start delay (median 5 deferred years, about 3.5 steps) that builds a larger fund first. The slope rule G2 adds 0 to 3 points with more reversals; G3 (n 5, p 0.9) adds 0 to 3 points and fewer reversals; G5 is G1 with a small extra and no better than G1 (77 against 84 at x 3). G4 (releasing the surplus above 3 L* as extra replacement) is not viable: success about 0%, fund failure 16 to 17%, L is zero at year 100 on 46 to 50% of paths; it replaces the six taxes in 6 to 8 years, but the fund runs out. In the adverse scenarios no rule reaches 75% at x of 3 or more: A1 (zero growth years 30 to 49) leaves P0 at 42% at x 3 and G1 at 47%; A2 (a 30% valuation fall in year 40) 57% and 66%. The boundary under A1 is at or below x of 2 for every case; under A2 about 2.2 (P0) to 2.5 (G1).

**Growth about 1.5 to 1.6% a year.** Passive success is 90% at x 3 and 52% at x 8; the boundary is x about 5.2. G1 moves it to about 6.8 (+4 to +16 points; 94 / 88 / 84 / 80 / 68 at x 3 / 4 / 5 / 6 / 8) at the same cost in delivery (3 to 4 years later, area 0.96) and with fewer reversals (0.94 to 0.76 at x 8). G2 k3 gives +2 to +7 points, G3 +0 to +4, G5 about as good as P0 to +6 and below G1, G4 again fails (success 1 to 4%, fund failure 10 to 12%). Under A1 the passive boundary falls to 2.4 and G1 only to 2.7; under A2 3.5 and 4.2. So growth of 1.5 to 1.6% lifts the whole picture by about 2 points of x, and G1 adds about 0.6 to 1.6 points of x on top, but no council tested rescues the adverse scenarios at x of 3 or more.

Across both: the council helps by delaying and slowing, not by finding extra money; the one rule that releases money (G4) breaks the fund. The honest reading is that G1 buys a few points of success for a few years of delay.

## Acceptance criteria
- Five council cases plus the passive base at both economic cases and six x (2, 3, 4, 5, 6, 8), with delivered-replacement and reversal measures beside every success figure: met (G5 at x of 3, 5, 8 only, as designed and stated).
- Adverse scenarios A1 and A2 for passive, G1 and every other case (G5 at x 5 only): met.
- A plain statement per economic case: above, by realised growth.
- Wrapper checks: 0 differences in the Actions run (`tables.md`, Checks), P0 at s 50 equals the stored 247c point; s 85 is covered by the never-binding checks only. The only difference is the known 241c one (4 per-path fields, 1 path, s 0 x 5).

## Weakest assumptions
200 paths and one seed: differences of 1 to 3 points (G2, G3) are within noise; G1's 5 to 16 points are not. The boundaries are interpolated between grid points 1 point apart. One schedule, `median_mid`, household arm. The override double counts, so the growth labels are the 252c/254c estimates, not measured here. The A1 and A2 overrides hit every class and the fund together. G4 is the E1-like limit, not a designed release rule.

## Follow-up: s 71 and s 100
The hypothesis at 1.1% and 2.1% growth needs s of about 71 and about 100 (P0 and G1 at x of 2 to 8, with A1 and A2). A second Actions run was not started: the study workflow is not on main so it cannot be dispatched by name, and a reduced run needs a changed workflow beyond the two the author approved. Command for that run: `python -I results/253c-council-two/council_two.py --workers "$(nproc)" --out council-two-out --cases P0,G1 --s 71,100`, then `tables.py`. A brief for it would be small.
