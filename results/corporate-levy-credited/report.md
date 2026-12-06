# 285c report: what the 268c headline rests on once the corporate levy is credited

Brief 285c. Final study run 47648161003 (commit 7404b23, success; read by 47653013283), boundary search run 47646139086 (commit a94f7c8). 387 runs of 1,000 paths, seeds 20261118, 20261125, 20261201 (3,000 paths a cell, Wilson 95% intervals); council of 268c (G1 plus the stall hold, ascending order, phase two as in 268c: no pace chosen, a council decision, 277c); situations a (1.1% growth) and b (2.1% growth); scenario none and A1 to A4. Full tables: `tables.md`, `cases.csv`. Ranges are the low and high values of 283r (OA-20261205-07), not P10 and P90. Nothing under `model/` changed.

**Neutral check:** the `constant` case reproduces 268c on the same 1,000 paths with 0 differences (a: 236 political and 2 fund failures; b: 193 and 0; x 23.7 and 49.4; `stage1/checks.json`).

## Answer

1. **The levy carried the pace.** The 75% boundary x falls from 23.3 (a) and 48.9 (b) at the constant 2.82% to 16.7 and 36.4 at the credited central levy, about 28% and 26% slower. The credited levy is worth about 0.2% of GDP gross (0.14% net) against 2.82%, so it is almost the no-levy case (boundary 16.9 and 35.8).
2. **Fund failure moves from about 0% to 12 to 34% at the boundary.** At each case's own 75% pace, fund failure is 34% (a) and 12% (b) under the credited central levy, against 0.1% and 0.0% at the constant levy. Political success is what the line tests, so the credited rows sit at the line with a fund that fails in a third of paths in a. Read the line and this together.
3. **The nine.** Situation a: no path completes the nine within 100 years at the credited central or low-corner pace (never 100%); at the constant levy the median is 84 years (46% never). Situation b: median 51 years, 10% never, against 42 and 4%.
4. **The six.** Median years rise from 39 to 54 (a) and from 21 to 22 (b).
5. **Only the high corner moves it back, and only part way.** At tau 15%, market cap 175.3% of GDP and s_in 11.6% the boundary is 19.5 (a) and 41.5 (b), still under the constant levy. Net levy there is about 1.4% of GDP.
6. **Each single range moves the boundary by under 1 in a** (16.6 to 16.8; tau 15% is above 17.1, not bracketed) **and 0.3 to 2 in b** (36.9 to 38.98, tau 15% the largest); the low corner is the central case within noise (16.58 and 36.85 against 16.72 and 37.04). The levy rate is the only input that matters; market cap and s_in are not.

## Verdict table (each case at its own boundary pace; 268c's pace in the last column)

| situation | case | x | success | fund failure | six median | nine: median, never | success at 268c's pace |
|---|---|---:|---:|---:|---:|---|---:|
| a | constant (268c) | 23.7 | 77.0% | 0.1% | 39 | 84, 46% | 77.0% |
| a | low corner | 16.5 | 79.3% | 34.6% | 54 | -, 100% | 44.3% |
| a | credited central | 16.6 | 79.6% | 34.1% | 54 | -, 100% | 45.1% |
| a | high corner | 19.5 | 79.6% | 33.9% | 47 | 92, 91% | 60.6% |
| b | constant (268c) | 49.4 | 79.9% | 0.0% | 21 | 42, 4% | 79.9% |
| b | low corner | 36.1 | 76.2% | 12.2% | 22 | 51, 10% | 63.5% |
| b | credited central | 36.4 | 75.7% | 12.2% | 22 | 51, 10% | 63.9% |
| b | high corner | 41.5 | 75.8% | 12.1% | 21 | 47, 7% | 70.8% |

Adverse scenarios (success, levy shocked with the scenario; unshocked in `tables.md` section 3): in a, central A1 73%, A2 64%, A3 84%, A4 60% against the constant 71, 60, 90, 58. In b, central 15, 40, 7, 37 against 18, 46, 16, 45: the credited levy loses 3 to 9 points in b (A3 7% against 16%) even at its own slower pace.

## The drain on companies (calm paths, 100-year mean)

| case | gross, % GDP | share of profit base (20.4% / 23.2%) | multiple of the CT it replaces (3.37%) | multiple of what companies pay today (2.89%) | net (outside holders) | credit (inside holders) |
|---|---:|---|---:|---:|---:|---:|
| constant 2.82% | 2.82 | 13.8% / 12.2% | 0.84 | 0.98 | 2.82 | 0 |
| low corner | 0.155 | 0.76% / 0.67% | 0.05 | 0.05 | 0.091 | 0.064 |
| central | 0.205 | 1.00% / 0.88% | 0.06 | 0.07 | 0.143 | 0.061 |
| high corner | 1.60 | 7.9% / 6.9% | 0.48 | 0.56 | 1.42 | 0.19 |

What companies pay today: £87.9bn of liabilities in 2024-25, 19.3% of trading profits (a liabilities-to-trading-profits proxy, not an effective rate; 283r). The credited levy at central takes about 1% of the profit base, a fifteenth of the corporation tax it stands in for. Inside holders bear nothing net of the credit; the net part falls on holders outside the household base. By decade the gross mean is flat (central 0.20 to 0.21%; p10 0.10, p90 0.32); the levy's share of receipts at central is 2 to 4% of M1a plus M1b (constant: 20 to 40%). In stall and crash paths the levy falls with the return: A1 (years 30 to 49 no gain) gives 0 in decade 40 and 0.02 in decade 50 (central, decade means); A3 (0.5% a year, years 20 to 59) gives 0.017 over decades 30 to 50. The drain table is the same for situations a and b because the return paths are the same; only the pace differs.

## Judgement and limits

- **Shocked levy.** 268c's adverse scenarios stall or crash households' growth and the fund's return, not the return the levy reads. The driver also shocks the levy's return with the scenario (A1 to A4 as stated in `run.py`); shocked rows are the main reading, unshocked (268c's reading) in brackets. This is a judgement: the choice moves central A3 in a from 86% to 84% and the high corner's from 91% to 83%.
- **Pace x.** Each credited case is run at its own boundary and at 268c's pace; the second is what the same council gets if the levy is switched without re-pacing (45% in a, 64% in b at central).
- **Anomaly.** In `tables.md` the central case's net share, decade 90, situation a, has a mean of 30.2% against a p90 of 6.0%: a few paths where M1a plus M1b is near zero, so the share explodes. The means in that column are not a summary; use the medians.
- **Return path.** The levy reads the pack's real capital return, as in 284c (not an equity price return); market cap is anchored, not compounded.
- **Fund failure at the credited boundary** is not what the 75% line tests; a rule on both would move the credited pace lower still.
- **Ranges** are low and high values (283r has no distribution); the corners combine them, so they bound, they do not estimate.
