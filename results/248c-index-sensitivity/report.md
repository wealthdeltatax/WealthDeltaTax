# 248c: does the schedule's index explain the falling rate?

Analysis only; nothing under `model/` changed. Driver `index_sens.py`, tables `tables.py` (CSVs beside this file), raw numbers `results.json`. Household arm, `median_mid`, 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, E0. One seed and 200 paths: directional only (the paths are the same in every case, so differences between cases are paired).

## 1. Answer

- **Only no indexation (d) holds the rate near its year-1 level.** Average rate on gains, wealth-weighted, year 1 to year 100: 0.900 to 0.836 under (d); 0.900 to 0.749 under (a) GDP per head, 0.739 under (b), 0.696 under (c), 0.729 under (f). Head-count mean rate: 0.402 to 0.349 under (d), 0.237 under (a).
- **Only (d) keeps receipts from falling against GDP.** M1a, decade 1 to decade 10 (mean over paths): (d) 4.11% to 4.41%; (a) 3.93% to 2.37%; (b) 3.89% to 2.03%; (f) 3.84% to 1.87%; (c) 3.81% to 1.39%.
- **The index is part of the story, not all of it.** Wealth-linked indexes (b, c, f) are *worse* than GDP per head for receipts, because on this arm mean wealth per adult outgrows GDP per head on average (b's index is 1.14 times the GDP index by year 100, mean over paths) and the threshold rises with it. Taken with 235c (the fall comes from the top lines growing more slowly than the threshold), no index that moves with GDP or wealth restores the rate; only letting the threshold fall against both does.
- **The cost of (d) is who pays.** Payers go from 26.05m in year 1 to 52.0m in year 100 (v2's base had 51.0m adults; I did not tabulate the adult count here), so about everyone pays, down to the 0.15 to 0.3 band (3% of payers). Average rate on gains by band at year 100, (d) against (a): 0.75 to 1.5: 24.5% against 6.6%; 1.5 to 3: 37.3% against 11.5%; 3 to 15: 64.3% against 28.3%.

## 2. Cases

| Case | Index `il_t` | Note |
|---|---|---|
| a | GDP per head | the model, no patch; equals 217c (section 6) |
| b | `yy_1` x (mean wealth per adult of the path at t) / (same at year 1) | all adults, headcount-weighted over lines and phases |
| c | same with the weighted median wealth per adult (interpolated between lines) | |
| d | 1: fixed real pounds | |
| e | prices only | the arm is in real terms, so the index is constant; run through the live-index code and equal to (d) in the index, M1a and L array for array (`e_vs_d` in `results.json`) |
| f | `yy_t` x max(1, rho_t), rho_t = (mean wealth_t / mean wealth_1) / (yy_t / yy_1) | read one-sided; the literal GDP x drift reading is (b) |

Year 1 is the same in every case (il_1 = 1.016, the model's). Later years use the wealth the book holds at the start of the year, so the iteration is exact (the index is live), not a fixed point. The reconstruction of wealth gains from the run (`wgain`) matches the run's own to 1e-15 in every case, which checks that the index the rate function read is the one tabulated.

## 3. Rate path, receipts, L (x 5% and x 1%)

Files: `factors_by_decade.csv` (F1 to F4 and M1a), `rate_distribution.csv` (years 1, 10, 30, 60, 100), `fund_by_decade.csv` (M1a, receipts, D, net M1), `L_by_year.csv`, `index_path.csv`. M1a is the same at every x (checked: max difference 0 across x), x acts on D and L.

| Case | M1a % GDP, mean over years and paths | M1a decade 1 to 10 | Payers, year 1 to 100 (m) | Wealth-weighted rate, year 100 | x 5%: L median at 100 / share at zero | x 1%: L median at 100 / share at zero | Net M1 decade 10, x 5% / x 1% (% GDP) |
|---|---|---|---|---|---|---|---|
| a | 2.65 | 3.93 to 2.37 | 26.05 to 37.26 | 0.749 | 0 / 0.67 | 1533 / 0.01 | -3.53 / 4.75 |
| b | 2.51 | 3.89 to 2.03 | 26.05 to 36.39 | 0.739 | 0 / 0.715 | 1560 / 0.00 | -4.03 / 4.67 |
| c | 2.08 | 3.81 to 1.39 | 26.05 to 25.01 | 0.696 | 0 / 0.77 | 1434 / 0.01 | -4.47 / 4.30 |
| d | 3.72 | 4.11 to 4.41 | 26.05 to 51.99 | 0.836 | 3.9 / 0.405 | 1867 / 0.00 | -1.51 / 5.54 |
| e | = d | | | | | | |
| f | 2.39 | 3.84 to 1.87 | 26.05 to 32.77 | 0.729 | 0 / 0.715 | 1494 / 0.01 | -4.05 / 4.54 |

L is in % of GDP (median over paths). Under (d) L is higher and fewer paths exhaust it, but at x 5% it still empties on 40.5% of paths by year 100; the index does not remove the exhaustion problem, it moves it.

Wealth by bracket and payers by decade are in `factors_by_decade.csv` (F1 is payer wealth over GDP) and `rate_distribution.csv` (`wealth_share_*` by band of W/il, `payers_m`).

## 4. The 75% boundary and political success

Largest x at which at least 75% of paths meet every commitment (linear interpolation on x 1 to 10; `boundary.csv`): a 2.24, b 2.30, c 2.17, d 2.56, e 2.56, f 2.23. Political success at x 1, 2, 3, 5, 10 (`political_success.csv`):

| Case | 1 | 2 | 3 | 5 | 10 |
|---|---|---|---|---|---|
| a | 0.99 | 0.815 | 0.54 | 0.25 | 0.045 |
| b | 1.00 | 0.835 | 0.55 | 0.23 | 0.03 |
| c | 0.99 | 0.80 | 0.51 | 0.215 | 0.025 |
| d | 1.00 | 0.865 | 0.66 | 0.37 | 0.06 |
| f | 0.99 | 0.815 | 0.535 | 0.225 | 0.035 |

(d) moves the boundary by about 0.3 points of x. a, b, c and f differ by less than the sampling noise of 200 paths (a standard error of about 3 points on a success share).

## 5. Who pays

`who_pays.csv`: for each case at x 5% and x 1% (the tax does not depend on x), years 1 and 100, by band of real base-year pounds m per adult (W_min is 0.15): payer share, wealth share, average rate on gains, share of the wealth tax; plus the share of the wealth tax paid by the top 1% and top 10% of payers by wealth (a line that straddles the cut is taken in part; descriptive only, no M2 burden outputs).

Year 100, x 5%:

| Case | Average rate on gains: 0.75 to 1.5 | 1.5 to 3 | 3 to 15 | 15+ | Tax paid by top 1% / top 10% of payers |
|---|---|---|---|---|---|
| a | 6.6% | 11.5% | 28.3% | 79.4% | 19.9% / 84.9% |
| b | 7.3% | 9.4% | 25.5% | 77.8% | 19.6% / 85.4% |
| c | 5.5% | 6.2% | 16.2% | 72.5% | 15.7% / 80.6% |
| d | 24.5% | 37.3% | 64.3% | 87.7% | 23.1% / 86.6% |
| f | 6.2% | 8.7% | 22.2% | 76.8% | 18.4% / 84.0% |

At year 1 every case has the same pattern (top 1% of payers pay 7.6% and top 10% pay 76.9% of the tax; the 15+ band holds 99.99% of payer wealth).

## 6. Who the author intends to pay, and which cases move it

What the design papers say (read, not opinion): a payer is an adult whose net wealth is at or above W_min, half the median house price per adult (`model-specs/metrics.md` conventions; `drivers.md` D3, decided); that is "about half of adults, 93% of wealth" in v2 (`drivers.md` item on omega); W_min is indexed to GDP per head (`household-arm-paths.md`), and metrics S1 says the threshold is fixed at launch and indexed by the stated rule, so responses act through wealth values and the payer count, not through a moving threshold. No spec states a reason for GDP per head over another index, nor a target payer share. I take the intent to be: about half of adults pay, held there by the index, with the rate rising steeply with wealth.

- **(a) GDP per head:** payers rise 26.05m to 37.26m (+43%); the payer set drifts out toward more of the middle, but at low rates (6.6% on the 0.75 to 1.5 band).
- **(d), (e) fixed real pounds: the largest change.** The payer count doubles to about the whole adult population, and the middle bands pay several times (a)'s rate. That is a tax on ordinary wealth the author did not describe. It is the only case that holds receipts.
- **(c) median wealth:** the closest to "about half of adults": payers stay near 25m, which is the property the index is built to keep. It costs the most receipts (M1a 1.39% of GDP in decade 10) and moves the burden up (top 10% of payers pay 80.6% against 84.9% under (a), and the middle bands pay less).
- **(b) mean and (f) GDP x drift:** payers between (a) and (c) (36.4m, 32.8m); the burden barely differs from (a).

## 7. Limits and deviations

- **Equality (a) against 217c: 0 differences at the pre-241c commit, not on current main.** The unpatched case (a) on current main differs from the saved `household_series*.npz` in 20 of 48 fields at x 5% and at x 1% (at most 7 of 20,000 path-years each: `S_pct_gdp`, `L_pct_gdp`, `relief_pct_gdp`, `refunds_due`, `refunds_paid` and others in `results.json`). The cause is the 241c change (commit `aa8458a`), merged after the series were saved. At `aa8458a~1` in a scratch worktree the driver reproduced 96 of 96 fields exactly. So the brief's expected 0 holds for the pre-241c model and the saved series are stale on main; I did not regenerate them (a suggestion is in `project/brief-suggestions.md`). Case (a) here uses current main, so its numbers carry 241c.
- The live index uses the walk as one book over all phases (`batch=True`, which 200c states is bit for bit the same as the phase loop); at 200 paths the default would have walked phase by phase. The patch only adds the argument, nothing under `model/` changes.
- (f) is read one-sided (max with 1) because the literal reading, GDP per head x wealth drift, is (b). A two-sided version would be (b).
- Cases b, c, f depend on the wealth of the book at the start of each year, which includes pension balances, as the rate function's argument does.
- "Top 1% and 10% of payers by wealth" are shares of payers (headcount-weighted), not of adults.
- Not run: M2 burden outputs, other seeds, other schedules, x on a finer grid. A threshold that falls only partly (a negative real drift) is not tested; (d) is the only case below the GDP index.
- No index recommended (out of scope). What (d) shows is the cost of the one index that holds receipts; whether a partial index is better is a design question for the guru.
