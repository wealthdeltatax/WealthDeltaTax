# 350c: the middle path (fund cap with L bounded, S on A2 at s 6), swept over the pace x

Brief 350c, stage 2. Run 48642742131 at commit 045880d8 (eight jobs: situations a and b at x = 5, 10, 20, 30; 0 failed cells; 672 cell runs = 28 cells x 3 seeds x 8 jobs). Driver `results/350c-fund-middle-path/run.py`, tables `tables_{a,b}_x{5,10,20,30}.md`. The tables were read from each job's Tables step in the run log (plain text, not sha-verified); the artifacts hold the files and `runs.jsonl`.
Every number is a scenario value at a labelled setting, never a forecast. x is a council parameter that is swept, not picked.

## Setting

The 268c council, household arm, `line_growth: cohort`, `line_anchor: external` (the GDP index plus 1.1% a, 2.1% b), the fixed threshold, `pace_carry` on, tranche levy N 3 (net 3% of GDP), `fund_cost: government` share 1 for 20 years, cooperates, opening reserve 0.5% of year-1 GDP, 200 paths by seeds 20261118 to 20261120 (pooled), 300 years. Every cell runs `promise_regime: backstop`, `promise_ceiling: unlimited`: a refund the fund cannot pay is paid by government borrowing, so "refund unpaid" is 0.0 everywhere and the measure is the borrowing. Cap flag (`cap`) off in the 24 middle-path cells.
28 cells per job: S on A2 at s 6 with `fund_cap` c in {1, 2, 3, 5} x use {`replace`, `rebate`} x `l_bound` {1, 2, 3} x GDP (24), and four comparisons: the base (A2 s 3, nothing else), A2 s 6 alone, A2 s 6 with the cap flag on, A2 s 6 with the cap flag on and `l_bound` 2.
Columns as 349c's, plus borrowing: share of paths with any borrowing (all years, and by year 25 and 100), the peak year's borrowing (% of GDP, median and worst path over the paths that borrow), the total borrowed (multiple of one GDP, median), and how many of the borrowing paths repay by the horizon. "Rebate + surplus release" is the sum over the years of the cap's rebate to the payers and the surplus release (the header in the printed tables said "release to no one"; that label was wrong and is fixed in `tables.py`, the run itself used the old text).

## Answer

**No cell keeps S rarely short, L bounded and the political failure no worse than the base, at any x in either situation.** Test used (mine, stated so it can be changed): S short at most 5% of path-years after the fill; L at most 300% of GDP (3 x GDP) at year 100 and at the last year; political failure at most the base's at the same x and situation. Of the 26 cells with the cap on (24 middle-path and the two cap-flag comparisons), 0 meet the third condition at any of the 8 (situation, x) pairs. The first two together are met only by `rebate` cells (all four c at x 5; c 1 at x 10, 20, 30 in a; c 1 and 2 at x 10 and c 1 at x 20 and 30 in b), and those cells stop the replacement: the six never finish at c 1 at any x, and the nine mostly never.

| political failure, % of paths | x 5 | x 10 | x 20 | x 30 |
|---|---|---|---|---|
| a, base (A2 s 3) | 0.0 | 6.0 | 46.2 | 71.0 |
| a, A2 s 6 alone | 0.7 | 5.0 | 41.2 | 66.0 |
| a, cap cells | 93.5 to 100 | 93.8 to 100 | 95.0 to 100 | 95.7 to 100 |
| b, base (A2 s 3) | 0.0 | 0.2 | 31.7 | 57.5 |
| b, A2 s 6 alone | 0.2 | 0.3 | 26.5 | 51.7 |
| b, cap cells | 62.5 to 100 | 63.3 to 100 | 64.8 to 100 | 65.7 to 100 |

## What the cells do

**A2 s 6 alone (no cap) against the base.** S short is a little higher (a: 0.1, 0.3, 4.6, 8.9% against 0.0, 0.2, 2.7, 5.2; b: 0.0, 0.0, 0.6, 2.3 against 0.0, 0.0, 0.3, 1.3), because S* doubles. The borrowing is smaller: share of paths in a 0.7 to 0.0% at x 10, 18.0 to 5.5% at x 20, 35.7 to 14.8% at x 30; in b 3.0 to 0.0% at x 30; none at x 5 in either. Where it borrows, the peak year is smaller too (a x 20 median 0.69 to 0.31, worst 7.09 to 3.92 of GDP; a x 30 worst 7.19 to 4.58). Political failure is at most 0.7 points above the base (x 5, a; 0.1 to 0.2 in b at x 5 and 10) and 1 to 6 points below it at x 20 and 30 (1 point at x 10 in a), and the six and nine finish in the same years (a x 20: six 46 against 45, nine 109 against 108). But L is not bounded: it is 14 to 44 times GDP at year 100 at x 5, 10 and 20 and 2 to 6 times at x 30 (a: 3,035% at x 5, 2,682% x 10, 1,448% x 20, 192% x 30; b: 4,376, 3,860, 2,171, 615%) and 6,100 to 10,000 times at year 300 at x 5 (611,450% a, 1,001,550% b); at x 30 in a it is 0 at year 300 because the tax is retired by then.

**Cap flag on (the comparison).** The same at every x, as in 349c: L is 0, the six come in in 1 year, political failure 100%, S short 19.1% (a) and 11.6% (b), borrowing 32 to 33% of paths in a (peak median 0.93, worst 8.21) and 5% in b. `l_bound` 2 with the flag on is identical to the flag on alone.

**`replace` (c 1, 2, 3, 5).** All twelve look like the cap flag on, whatever c, `l_bound` or x: L 0, S short 18.1 to 19.1% (a) and 10.3 to 11.6% (b), political failure 100%, borrowing 31.7 to 33.0% (a) and 4.2 to 4.8% (b), the six in 1, 4, 5 to 6 and 8 to 9 years (c 1, 2, 3, 5). The nine: in a 58 to 70 years at c 1 (64 to 65% never) and 8 to 11 years at c 2 to 5 (49 to 61% never); in b 92 to 96 years at c 1, 75 to 83 at c 2 and 3, 17 to 19 at c 5 (7 to 12% never). Nothing is released to the payers. I did not trace why L ends at 0 whatever c is; the spec says L never falls below L* by a release, so this is the first thing to read in `fund-cap.md`, not a result about the multiples.

**`rebate`.** L is bounded (c 1: 20, 13, 13% of GDP at years 25, 100, 300 in a; 28, 39, 10% in b) and S is rarely short at c 1 (3.1 to 3.2% a, 0.8 to 0.9% b) and less so as c grows (a c 5: 4.7 to 14.5%; b c 5: 3.1 to 7.8%). The cost is that the replacement stalls: at c 1 neither the six nor the nine finish in any path at any x; at c 2, 3, 5 the six finish later than the base (a x 20: 95, 59, 47 years against 45) and the nine mostly never (a x 20: 99, 96, 90% never). Political failure is 93.5 to 100% in a and 62.5 to 100% in b. The sums rebated to payers are large (4,660 GDP-years % at b c 1, x 5; 2,246 in a), since the payers are repaid what the fund holds above c x L*.
Borrowing in `rebate` cells: a 5.8 to 28.8% of paths, peak median 0.42 to 1.27 of GDP, worst 3.9 to 6.0; b 1.5 to 4.3%, peak median 0.18 to 0.62, worst 0.5 to 2.7.

**`l_bound` (1, 2, 3 x GDP).** It leaves every printed column unchanged in 26 of the 32 (x, c, use) groups in a and 10 of the 32 in b (most `replace` cells and the `rebate` cells at larger c in a). Where it differs the effect is small: b x 30, c 2 `rebate`: the nine's never-finish share is 46% at `l_bound` 1 and 51% at 2 and 3, and every other column is the same.

## Which cell is best at each x, and does one setting hold

On the brief's three conditions there is no best cell: none passes. Ranked on the two it can pass, `rebate` at c 1 is the only cell that keeps S short under 5% and L under 300% of GDP at every x in both situations, and it fails the third badly (62.5 to 66.2% in b against a base of 0.0 to 57.5%; 93.5 to 95.7% in a against 0.0 to 71.0%; the smallest gap is b at x 30, 65.7 to 66.2 against 57.5, a gap of 8.2 to 8.7 points) and it never finishes the six. The ranking is the same at x 5, 10, 20 and 30, so one setting does hold across the four x, but the setting that holds is the failing one; the winner does not change with x. At x 5 the nine never finish in the base in either situation (and in most cap cells), so there the cells are read over the years that exist (the six and the borrowing).
The tables make plain that x moves the base far more than any fund setting does: political failure of the base goes 0, 6, 46, 71% (a) with x, and the cap cells stay at 93 to 100%.

## Proposed headline fund setting (the guru's call; labelled so, not the author's)

**S on A2 at s 6, no `fund_cap`, no `l_bound`, cap flag off (the cell "A2 s 6 alone"), held at every x tested (5, 10, 20, 30) in both situations.** At every x it has political failure within 0.7 points of the base or below it, the six and nine finish when the base's do, and it borrows less than the base (none at x 5 and 10 in b, a share of paths between 0 and 14.8% elsewhere, the worst path 4.6% of GDP in a and none in b). What it does not do is bound L: no cell tested bounds L without raising political failure to at least 62%, so the third wish of 349c (S rarely short and L bounded) cannot be had at this base. The author decides whether an unbounded L (14 to 44 times GDP at year 100 at x 5 to 20) is acceptable, or whether a bounded L at the price of the replacement stalling (`rebate` c 1) is wanted; the guru's reading is the first, as the political failure is the larger harm.
The x it names: the proposal does not depend on x, so it names none; at the x the author picks it gives the political failure in the first table.

## Not read, not done

- Seed spread: the tables pool the three seeds. A per-seed spread was not read, so differences of a few points (the 0.7 at x 5, a 1 point gap between two cells) are inside what three seeds can show.
- S and L over GDP at years 50, 150, 200 and the percentiles of the borrowing (P10, P90) are in `runs.jsonl` in the artifacts; the artifact host is blocked from the workspace, so the tables carry L at years 25, 100 and 300 and the borrowing medians and worst paths only. 349c's S over GDP series is not in the tables.
- The `replace` cells that look like the cap flag on at every c, `l_bound` and x are unexplained (above). The change in the l_bound effect between a and b (26 and 10 identical groups) is also unexplained.
- Nothing here changes a default; the headline run is out of scope.
