# 238c: can a rule that limits or reverses committed replacement move political failure?

**A design test, not a policy proposal. No change under `model/`.** Driver `brake.py` (a subclass of the 208c replacement hook and a wrapper on `waterfall_fund`, both put in place for the run and restored; see section 5), tables by `tables.py` into `tables.md` and `brake_table.csv`, per-path records `brake_paths.npz`, all numbers `brake_results.json`. Household arm, `median_mid`, the 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), 200 paths, seed 20261118, n 3, p 0.75, o 20 bp, case E0 (the 217c stage-2 base), x = 1 to 10% (the brief's 1, 2, 5, 10 in section 3; the rest for the boundary). Commit of the run: `39075a9`.

## 1. Answer

**Two rules move political failure, neither enough, and each at a visible cost; the third does nothing.**

| rule | what it does to political success (no rule: 99% / 82% / 25% / 4.5% at x = 1 / 2 / 5 / 10) | cost | boundary x at 75% (no rule 2.24) |
|---|---|---|--:|
| **Cap at 0.5 l A** (an extra beyond the brief; the demand D after a step may not exceed half of l A) | +1.0 / **+10.0** / **+17.0** / +6.5 points | six taxes replaced at year 100: -14.9 / -4.5 / -0.7 / -0.6 points; all nine: -3.8 / -5.9 / -9.3 / -6.8 points; T(six, 0.9) median 97.5 / 54 / 24 / 15 years against 95 / 50 / 23 / 14, and 88% / 22% / 4.5% / 5% of paths never reach 0.9 (no rule: 1 / 0 / 2 / 2%); T(six, 0.5) unchanged | **2.85** |
| **Reversal, k = 3, q = 25%** (L under p L* three years running: every phi falls by a quarter, the count restarts) | +0.5 / **+5.0** / **+15.0** / **+14.5** points | six taxes replaced at year 100: -0.4 / -9.8 / -36.2 / -39.7 points; all nine: -0.1 / -2.8 / -14.7 / -19.2 points; T(six, 0.5) and T(six, 0.9) unchanged (section 4) | **2.49** |
| Cap at 1 l A | +0.0 / +0.5 / +2.5 / +1.0 points | six: -0.7 / 0 / 0 / 0; all: -0.2 / -0.7 / -2.5 / -1.9 points | 2.26 |
| Cap at 2 or 3 l A | none (0 to +0.5 points) | none | 2.24 |
| Reversal k = 3, q = 10%; k = 5, q = 10% or 25% | none to +3.5 points (k = 5, q = 25%: +0 / 0 / 0 / +3.5) | six taxes -31 to -41 points at x = 5 and 10 | 2.24 to 2.25 |
| **Trigger on the gap** (pause also when M1 has been negative k = 3 or 5 years) | **none**: 0 of 70 per-path fields differ from no rule at any x | none | 2.24 |

- **Which rule lifts success, and where.** Only the 0.5 cap and the three-year, quarter reversal. Where the no-rule success is already above 75% (x = 1 and 2) they leave a high figure (the 0.5 cap: 100% and 91.5%). Where it is far below (x = 5 and 10) they add 15 to 17 points and stay well under 75% (the 0.5 cap at x = 5: 42%; the reversal at x = 10: 19%). They move the boundary step from 2.24% a year to 2.85% (cap) and 2.49% (reversal): about 0.6 and 0.25 of a point of x.
- **What it costs in speed.** The two rules pay differently. The cap costs mainly the speed and reach of **phase two** and, at the smallest x, of the six: replaced shares at year 100 fall by 4 to 9 points of all nine taxes at x of 2 to 10, and the six are barely touched at x of 5 and 10 (-0.7 and -0.6) but lose 14.9 points at x = 1, where the 0.5 cap binds throughout. The reversal pays by **giving back** what was replaced: the six taxes' replaced share at year 100 falls 36 to 40 points at x of 5 and 10 (0.995 to 0.633, 0.991 to 0.594), the nine by 15 to 19 points. T(six, q) does not see this (section 4).
- **A smaller shortfall is bought the same way.** Cumulative unmet replacement (percent of GDP, summed over the years, section 4) falls from 180 to 89 (cap 0.5) and to 10.5 (reversal k 3, q 25%) at x = 5; 19.4 to 4.7 and 1.2 at x = 2; 344 to 213 and 16.6 at x = 10. Fund failure falls with the reversal (1% to 0% at x = 5; 2.5% to 0.5% at x = 10) and, less, with the 0.5 cap (1% to 0.5%; 2.5% to 1%); the other rules leave it as it is. The reversal moves the size of the shortfall far more than the binary.
- **Why the caps at 2 and 3 do nothing and the gap trigger does nothing.** In the 217c runs the largest D over 3 A reaches a median of 0.85 (x = 1), 1.26 (x = 2), 1.61 (x = 5) and 1.68 (x = 10) of three A (`D_over_3A_max_median` in `results/217c-screening/household_points.json`), so a cap at 2 or 3 times l A (= 3 A) is reached in few paths, the 1 times cap in some paths from x of 2, and half of l A binds from the start. The gap trigger adds no pause: the paused years per path, the failure count, T(six, 0.5) and T(six, 0.9), the unmet size and the replaced shares are identical to no rule in 70 of 70 per-path comparisons (7 fields, x = 1 to 10, both k), so every year in which M1 has been negative for k years is already a paused year. This is read from the numbers; why M1 and the pause coincide was not traced further.

## 2. What a reinstated tax means in the model

A reversal sets phi_k to (1 - q) phi_k for every tax k (the six and the three of phase two) in the year the count of paused years reaches k. From the next year the demand D_t = sum of phi_k b_k(t) falls by that share, so L has less to pay, and M1d (the forgone receipts, percent of GDP) falls with it: the budget again receives the share q of those taxes' base receipts, a fixed share of GDP, in the year after. Nothing else changes: the model does not give the reinstated tax a collection lag, a response of its base, a political or transition cost, or a link back to the wealth-tax receipts (the replaced-tax path is a share of GDP). A shortfall already booked stays booked (the political-failure flag of a past year is not undone), so a reversal can lower later shortfalls and the binary only on paths where the shortfall had not yet started when the first reversal fires. **None of this is a policy proposal;** it measures what limiting or undoing committed replacement would do to the model's failure flag, the way 229c measured the pause.

## 3. Tables

All four x, every rule, with the no-rule row (equal to 217c, section 5): `tables.md` (and `brake_table.csv`, one row per x and rule, with the changes against no rule). T is the median over the paths that reach it; "never" is the share that does not within 100 years. Shortfall is cumulative unmet replacement, percent of GDP summed over the years (the 240c measure does not exist yet; this is the register's P3). The boundary row is at the foot of `tables.md` (political success by x, 1 to 10).

At x = 5% (the base):

| rule | political success | fund failure | T(six, 0.5) | T(six, 0.9) | six replaced, year 100 | all replaced, year 100 | years paused | shortfall (% GDP-years) |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| none | 25.0% | 1.0% | 15 | 23 | 0.995 | 0.394 | 37.6 | 180.3 |
| cap 0.5 | 42.0% | 0.5% | 15 | 24 | 0.987 | 0.301 | 28.5 | 89.2 |
| cap 1 | 27.5% | 1.0% | 15 | 23 | 0.995 | 0.369 | 36.7 | 166.4 |
| cap 2 | 25.0% | 1.0% | 15 | 23 | 0.995 | 0.391 | 37.5 | 179.5 |
| cap 3 | 25.0% | 1.0% | 15 | 23 | 0.995 | 0.394 | 37.6 | 180.2 |
| rev k3 q10 | 25.0% | 0.0% | 15 | 23 | 0.650 | 0.266 | 31.4 | 39.6 |
| rev k3 q25 | 40.0% | 0.0% | 15 | 23 | 0.633 | 0.247 | 23.3 | 10.5 |
| rev k5 q10 | 25.0% | 0.0% | 15 | 23 | 0.680 | 0.283 | 34.5 | 69.3 |
| rev k5 q25 | 25.0% | 0.0% | 15 | 23 | 0.644 | 0.258 | 28.2 | 27.4 |
| gap k3 | 25.0% | 1.0% | 15 | 23 | 0.995 | 0.394 | 37.6 | 180.3 |
| gap k5 | 25.0% | 1.0% | 15 | 23 | 0.995 | 0.394 | 37.6 | 180.3 |

## 4. How to read the cost

- **T does not see a reversal.** T_G(q) is the first year the replaced share reaches q. The six taxes reach 0.5 by year 15 and 0.9 by year 23 at x = 5 before any pause, so a reversal that fires later cannot move it. The cost of a reversal is the replaced share it leaves at year 100 and the years in which replacement is held below its peak, which T does not count. A time-weighted share (for example the mean of Phi over years 50 to 100) would show it directly; it was not computed.
- **The paths are the same in every run** (one seed, paired), so a change in a share is a change in particular paths; with 200 paths one path is 0.5 point. The +0.5 points of the 1 times cap at x = 2 is one path; changes of 2.5 points or less are not read as an effect.
- **Success at 75% (the boundary)** is read on x = 1 to 10 by linear interpolation between the integer points (the brief's four x are not dense enough to place a boundary near 2).

## 5. Equality check and what the driver approximates

**Equality check (acceptance criterion 1).** The no-rule point, run through the driver, against the 217c per-path records (`results/217c-screening/household_paths.npz`, household, n 3, E0, p 0.75, o 20, x = 1, 2, 5, 10): **0 differences in 164 fields** (41 per-path fields at each x, exact equality).

**Approximations and choices, listed:**
1. **The hook is a copy.** `Brake.after` copies the 208c step for case E0 (no extra cut, `cap` false) and `Brake.demand` copies `demand`; the equality check above is the proof that the copy is faithful. The rules need receipts, refunds, return and the reserve unit A, which the hook is not given: a wrapper on `waterfall_fund` (patched in `revenue`, restored after each run) hands them over, computing A with the waterfall's own formula. Nothing under `model/` is edited.
2. **Rule 1, the cap.** "What L plus expected receipts can back" is taken as K times l A (l = 3 as in I-D8h), the reserve-unit target L would hold without the n term; A is itself built from receipts and refunds, and there is no separate forecast of receipts. The multiple of 1, 2, 3 are the brief's; **0.5 is an addition** because the 217c runs (D over 3 A peaking at 0.85 to 1.7) leave 2 and 3 idle. The cap scales the planned step so that D after it stays within K l A (a path already above it makes no step in that year); the council vector, the pause and the fill are unchanged, and Delta (the cost of the next step, which L* reads through n) is the capped step. D still grows with GDP, so a cap stops cuts but does not lower D.
3. **Rule 2, the reversal.** Every tax (six and phase two) is reduced by the share q of its phi; the count of paused years (L under p L*, after the fill) restarts when it fires, so a continuing shortfall reverses again after another k years (reversals per path: 4.8 to 17.5 at x of 5 and 10). Both the restart and the all-taxes reduction are my choices.
4. **Rule 3, the gap.** M1 is rebuilt in the hook for the year (E0: closing stock S + L + residual - planned paid, M1 = M1a + M1b + M1c - M1d); the rebuild equals the run's own M1 to **3e-12** at the worst point of the 110 runs. A negative M1 is counted only after the fill (as the register's P4 does, which keeps the 20 bp running cost of the fill years out) and the test reads the years up to the last one, since this year's cut is not yet made.
5. **One schedule, one seed, E0, n 3, p 0.75, o 20.** E1 to E3, other n and p, other schedules are not run; the legacy arm is out of scope.
6. **Shortfall size** is the register's P3 (cumulative unmet, percent of GDP summed over the years), as 240c's measure does not exist yet; rerun the table with the 240c measure when it does (the per-path unmet is in `brake_paths.npz`).

## 6. Reproduce

`NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/238c-commitment-brake/brake.py` (about 4.5 minutes, 110 runs), then `python -I results/238c-commitment-brake/tables.py`.
