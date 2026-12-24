# 423c: where the fixed-return cell moved between 401c and 413c

By `code`, 2026-12-15. Branch `code/423c-drift-bisect`. Analysis only; no model file changed.

## Verdict
**The move is 389c (`5100f443`, "S1 rebase the pack to the real income-tax series", PR 178), and it is intended.** The unreactive fixed-return cell (the 288c cell, x 10, levy N1, 300 years, seed 20261118, 1,000 paths) gives 15.8% of paths in breach in situation a and 0.6% in b at every commit before 389c, and 15.1% and 0.5% at 389c and at every commit after it up to main. Seven paths leave the breach set in a and none enters; one path leaves in b. Nothing merged after 401c moved it (scan 1: 20 commits, no flipped path).

401c's reported 15.8% and 0.6% were true on the tree it ran on (`180d1f0`, branch base `096f0bb`), which did not yet have 389c. 401c was then rebased onto main as `8a6abaab` (PR 191), after 389c and four other merges, and the study was not rerun. So 401c's report states old-pack numbers, and its merge commit gives 15.1% and 0.5%. 413c's 15.1% is the right number on today's main.

## The move on each failure axis (situation a, shares of all paths, %)
The severity and the persistence buckets each add up to the breach share. Before is `f4e920d3` (the parent of 389c in the list; same as `180d1f0`), after is `5100f443`.

| axis | bucket | before | after |
|---|---|---|---|
| breach | paths with breach | 15.8 | 15.1 |
| severity | under 5 | 0.0 | 0.1 |
| severity | 5 to 10 | 2.1 | 2.1 |
| severity | 10 to 20 | 7.0 | 6.6 |
| severity | 20 or more | 6.7 | 6.3 |
| persistence | 1 to 9 years | 0.2 | 0.2 |
| persistence | 10 to 49 | 1.3 | 1.4 |
| persistence | 50 to 99 | 5.3 | 5.4 |
| persistence | 100 or more | 9.0 | 8.1 |
| runway | 30 years or more | 82.1 | 82.9 |
| runway | 20 to 30 | 1.5 | 1.4 |
| runway | 10 to 20 | 0.6 | 0.5 |
| runway | 5 to 10 | 0.0 | 0.1 |
| runway | under 5 | 15.8 | 15.1 |

Fund, median path at year 100: 1,810% of GDP before, 1,820% after (P10 411 to 411, P90 7,731 to 7,757). The median earned return is the same to the digit (year 10 4.72%, year 100 5.01%, year 300 4.70%): the fixed return is unchanged, so the move comes from the pack (389c changes nothing else on this path). The paths that leave the breach set are 136, 340, 345, 430, 625, 651 and 875; I did not look at the size of their gaps.

Situation b: breach 0.6% to 0.5% (path 495 leaves, none enters); fund median at year 100 3,140% to 3,156%; severity 10 to 20 0.3 to 0.2, 20 or more 0.2 to 0.1, 5 to 10 0.1 to 0.2; persistence 1 to 9 years 0.6 to 0.5; runway under 5 years 1.0 to 0.8.

## Does 389c's own record account for it? Yes
- The brief (S2, point 3) says to rerun the unreactive 288c cell on the new pack and report how far each failure axis moves against run 8: "expect small". The change is the nine starting receipts from 31.46% to 30.958% of GDP (OBR October 2026 outturn) and the six of phase 1.
- `results/389c-pack-rebase/report.md` reports the same direction and size on the reference cell at 10,000 paths: political failure 16.5% to 15.8% in a and 1.2% to 1.0% in b, falling in 27 of 32 cases and rising in none. The fixed-return cell here falls by 0.7 points in a as well. **The two 15.8% figures are a coincidence of rounding:** 389c's is the rebased pack at 10,000 paths, 401c's is the old pack at 1,000 paths.
- 389c's merge commit message says only what the pack change is, not the effect; its change report and `results/389c-pack-rebase/report.md` carry the effect.

## What the check found about the drivers
413c's `off` cell equals 401c's `off` cell at every one of the 26 distinct commits scanned (same breach set; the anchor round trip `100 x / 100` is exact for both anchors and the zero shift on the fund's return changes nothing). So the 15.8 to 15.1 move is not a driver difference.

## What this means for 401c's report (a finding for the guru; fixing is out of scope)
`results/401c-return-size/report.md` and `tables.md` quote the fixed-return baseline as 15.8% (a) and 0.6% (b), fund 1,810% and 3,140%. Those are on the old vintage. The relative reading of 401c (each M and floor cell against the fixed return) was run entirely on that one tree, so it is internally consistent. I did not rerun 401c's other cells on the rebased pack, so I do not say how its other numbers move.

## Runs
All from the job logs (`gh run download` is blocked from a session). Seed 20261118, 1,000 paths, 300 years.
- Scan 1: run 49545450900, commit `c853c00`, 20 commits from `8a6abaab` to `49ba20d` (model as of `a531ad9`), 60 cells, none failed: `tables-scan1.md`. No commit moves the cell.
- Scan 2: run 49631470742, commit `d7de625`, `180d1f0`, the five merges and `8a6abaab`, 21 cells, none failed: `tables-scan2.md`, `summary-scan2.json`. The first two tables were written with a caption that called the severity and persistence rows "among breaching paths"; they are shares of all paths, as above (fixed in `tables.py`).
- Second run, to reproduce the first moving commit: run 49634548946, commit `b46058b`, the scan 2 list again, 21 cells, none failed. Every cell equals scan 2 (breach set, the three axes and the fund percentiles): `5100f443` gives 15.1% (a) and 0.5% (b) again, its parent `f4e920d3` 15.8% and 0.6%.
- An earlier scan 2 attempt, run 49626387723, failed before any cell (a fetch by short sha was refused); it produced no number.

## Not done
No other lever or cell was run on the old and the new pack. The five commits between `180d1f0` and `5100f443` other than 389c were run in scan 2 and do not move the cell; 389c is the only one that does.
