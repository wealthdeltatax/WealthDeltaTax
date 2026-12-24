# 312c: a smooth pace rule, the remainder carried to the next tax

Study run 47998409418, brief 312c, commit f31190d (workflow `pace-carry.yml`). 268c council, both situations, 200 paths by three seeds (600 per cell), 100-year horizon, tranche levy N 3 and N 1, and the constant levy, `off` against `on`, 654 runs, 0 errors. Tables: `tables.md`, `cells.csv`. Nothing here changes a default; the author decides it.

Years are from the start year. `on` hands the unused pounds of a year's step to the next tax of the six in the same year; it never opens phase two, and the funding checks read the total step. The carry is in pounds, so the six's time is not exactly 100 n / x when the receipts differ.

## 1. Checks
- `off` is the rule as it was: the carry key absent against `off`, 0 differences in a and b (1,000 paths, 100 years). Against 268c's stored counts: political 236 and fund 2 in a, 193 and 0 in b, both match.
- `on` against `off` where 1/x is an integer (x 10, 20, 25): the six's time differs on 0 of 1,000 paths at x 10 and 20, and on 1 (a, x 25); a few record fields differ (relief and replaced shares at the margin). Reason: the first tax of the six starts part replaced (phi 0.9 or 0.95 in the central schedule), so its first year has a remainder even where 1/x is an integer. From a zero start `on` equals `off` (unit test). The brief's line "on equals off where 1/x is an integer" holds for the six's time, not for every field.

## 2. The old steps, and whether `on` is smooth
- **Old steps (`off`).** Situation a: at 100/6 (x 16.66 to 16.67) the six's median falls 55 to 48 years and political failure rises 2.2 to 5.2%; at 100/5 (19.9 to 20) 47 to 41 years, political 7.7 to 15.8% (8.2 points constant levy, 9.3 at N 3), fund failure 24.5 to 30.3% at N 3 (5.8 points); the 100/7 step (14.2 to 14.3) is 62 to 56 years, small in outcomes. In b no step exceeds 0.3 points.
- **`on`.** The jumps are gone at those three points: six median 49, 49 at x 16.66 and 16.67; 42, 41 at 19.9 and 20; 57, 56 at 14.2 and 14.3. The steps at the 100/n points are now 0.2 (16.66 to 16.67), 1.7 (19.9 to 20) points of political failure and 0.8 of fund failure at N 3.
- **The criterion of 2 points between neighbours is not met in a** (b meets it: largest step 0.3). In a the largest neighbouring step under `on` is fund failure 0.2 (constant levy) and 2.8 (N 3), political failure 5.7 (constant) and 5.3 (N 3), against `off` 0.0 and 5.8, 8.2 and 9.3. The remaining steps lie on a steep slope, not at the old jumps: political failure under `on` rises 2 to 6 points per half point of pace between x 18 and 24 (the 0.5 grid is coarse against a slope of about 8 points per point of pace), and the largest is 22 to 22.5 in both `off` (3.7) and `on` (5.7), which is not at a 100/n point (cause not found; `off` shows it too). With 600 paths a cell, a difference of two proportions near 20% has a standard error of about 2.3 points before pairing, so a 2-point rule is inside the noise in a.
- Verdict: `on` removes the step shape of the rule (the jumps at 100/5, 100/6, 100/7) and leaves the real slope of the outcome in x; it is smooth at the old step points, not within 2 points on a 0.5 grid in a.

## 3. Headline numbers that move (not overwritten)
All at the 268c council, 600 paths, `off` then `on`:

| earlier headline | cell | six median / P90 | nine median / never | fund failure | political |
|---|---|---|---|---|---|
| 299c base pace, a, tranche N 1 | x 18.6 | 47 / 63 to 45 / 60 | never / 95.3% to never / 91.5% | 35.0% to 38.8% | 24.8% to 29.8% |
| 299c base pace, b, tranche N 1 | x 39.8 | 22 / 24 to 21 / 23 | 49 / 7.5% to 48 / 8.8% | 12.7% to 14.7% | 23.8% to 27.2% |
| 301c pace at the 75% line, a, N 3 | x 22.7 | 40 / 55 to 37 / 52 | never / 53.8% to 95 / 49.5% | 35.7% to 37.8% | 23.8% to 29.2% |
| 268c x_used, a, constant levy | x 23.7 | 40 / 54 to 35 / 50 | 93 / 47.0% to 92 / 45.0% | 0.0% to 0.3% | 23.8% to 32.7% |
| 268c x_used, b, constant levy | x 49.4 | 21 / 23 to 17 / 18 | 42 / 3.0% to 39 / 4.8% | 0.0% | 22.0% to 32.3% |

- The 299c cells are the 299c paces on the tranche N 1 levy, interpolated, not re-solved; the 299c and 301c numbers are 299c's and 301c's own studies, not re-run here, so these `off` rows are this study's `off`, the comparison basis.
- Under `on` at the same x the six finish 1 to 5 years sooner (a), 1 to 4 (b), and political failure is higher by 3 to 10 points. A carry makes the pace faster in effect, so the move is mostly "same x, faster", not a different outcome at the same speed. A comparison at equal six median would need `on` at a lower x; `cells.csv` has the grid for it.
- The 301c 33% fund failure across a jump between x 16.6 and 16.94 is not explained here: under `off` at N 3 the fund failure steps 1.3 points at 16.66 to 16.67, and the larger fund steps are at 19.9 to 20 (5.8) and 22 to 22.5 (2.7).

## 4. Choices and limits
- The carry is in pounds (the next tax's share is pounds over its receipts, capped at its own step), the six's time is therefore not 100 n / x exactly.
- The carry does not open phase two; the planned step of phase two opens the year after Phi_six reaches theta, as before.
- Both situations, N 3 and N 1 and the constant levy; the grid has no N 1 grid (only the two 299c cells).
- Fund failure is any unpaid refund or running cost in 100 years; refund and cost are split in `tables.md`.
