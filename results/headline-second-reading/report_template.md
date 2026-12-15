# A second reading of run 9: what the stored data already says (brief 408c)

By `code`, 2026-12-15. No model run, no new lever. Every table below is built by `run_all.py` from the stored files of run **49184342133** (brief 392c, commit `fae72ed4`; the merged files on branch `results/288c-49184342133-chunk-1000`), joined with the six rows of its rerun (run **49251464422**, commit `0bfdb0ad`: schedule_397, b, x 10 and 20, `flat_0.1_end_300k`) into the complete table of **456 rows and 456 unique keys** (arm, situation, x, levy, seed and the arm's setting columns; the run artifacts are unchanged), all checked against `INPUTS.sha256`; `tables.md` and `tables/*.csv` hold all of them and the source of each is printed under it. Prose numbers are read from those tables. Situations a and b are never pooled. Arm cells are three seeds of 1,000 paths; a grid cell is exact over 3,000 paths. The report is run 9's, read again; the predictions are the guru's.

**What is stored limits what can be said.** Per-path outputs exist only for the unreactive reference point (`paths.csv`, x 10, 10,000 paths a situation). The council and schedule cells are stored as quantiles and shares, so "which paths" is answered below as far as a quantile and a share go; no council path is identified.

## Answers in brief
1. **The council does not slow the six; it holds the nine, in a.** The council's six median is within 0.5 years of the unreactive six in all 14 cells. The nine is slow in three different ways: pace-bound at x 5 and 10, a half-replaced stall in a from x 20, and a funding wait of 20 to 62 years after the six in every cell from x 20 (the pace alone needs 1.4 to 5).
2. **The schedule moved breach so much because the fund sits near the level its own return needs.** Where the median fund is close to `l* = (D - take)/(r - g)` a small shift in the fund moves breach by tens of points; where it is far above (b x 10) it moves by 2.6 points. The guru's range was read at x 10; the same schedule at x 20 is in the other regime.
3. **The fund's return carries the fund from year 21 on, in the mean.** In a the return exceeds the take in every decade from year 21 at x 5 to 50, and is 97% of gross additions by years 91 to 100 at x 5 and 10, 91% at x 30. This is the mean over paths, carried by the minority whose fund compounds; the median path at a x 30 has fallen to 30% of GDP by year 100.
4. **The six flatten because of a fixed first step in year 8 and a floor that stops falling, not because of the pace.** At x 70 the six take 25 (a) and 22 (b) years: 8 to the first step, 10 for the floor (carry on), 5 to 7 above it. A pace up to 100 could take at most 4 years off.
5. **The misses cluster by type.** Where a variable is bounded the extreme cells were less extreme than predicted (breach and six at x 70); the council did better than predicted at x 40 and above; the schedule did more than predicted at x 20. Eight of the 13 missed cells are at x 40 and above, outside run 8's grid.

## 1. The council's remaining slowness, and when failure starts

{{q1_council_cells}}

**The six.** Not the council: its six median is within 0.5 years of the unreactive six at every cell and its p10 is identical; only the p90 is later, by at most 3.4 years (a x 30).

**The nine, by group of cells.**
- *Pace-bound, x 5 and 10.* At x 5 the nine never complete in 300 years in either situation (100%): the six alone take 175 (a) and 147 (b). At x 10 the council equals the unreactive cell (nine median 226 a, 194 b; never 14.2% and 0.1% against 13.8% and 0.0%).
- *The stall in a, x 20 to 70.* The nine median is 178, 270, 272, 252 and 182 years, and 39.6, 47.1, 47.2, 44.8 and 35.6% of paths never complete. The unreactive cells never complete in 46.5 to 75.7%, so the council lowers that share by 7 points at x 20 and by 14 to 40 points from x 30, and still leaves 36 to 47% of the paths short. The medians of the two arms are not comparable where the unreactive median is censored (">300").
- *b, x 20 to 70.* The nine complete in 93 to 106 years (median) and at most 0.4% never; the council ends the unreactive never-finish (3.3 to 18.1%). At x 30 it is slower in the median (104 against 82) and faster from x 40 (106 against 134; 93 against 147 at x 70).
- *Not pace.* The fastest decile reaches the nine 20 to 62 years after the fastest decile reaches the six from x 20 (a 62, 43, 36, 39, 36; b 52, 35, 27, 24, 20), against 5 to 1.4 years that phase two needs at the pace alone. The wait is for the fund.

{{q1_council_behaviour}}

**What the council does in the stalled cells (a, x 30 to 70).** 72 to 77% of the started years are at full pace, 8 to 10% held and 8 to 10% reinstating; 52 to 68 level changes a path; 83 to 98% of paths reinstate at least once, and of those only 38 to 44% settle at one level by year 300. The mean share of the nine replaced at year 300 is 0.45 to 0.52 (b: 0.88 to 0.92). The council keeps about half of the nine's receipts in force on the average path and the other half is held back. The stored rows do not say which constraint binds in each decade; that is 409c's decomposition.

**Which paths.** Cannot be named from the stored outputs. What they bound: in a at x 30 to 70 between 36 and 47% of paths never complete the nine and 83 to 98% reinstate at some point; in b under 0.4% never complete. A per-path file for the council cells (as `paths.csv` is for the reference point) would answer it; see the run 10 axes.

**When failure starts.**

{{q1_failure_start_unreactive}}

- *Unreactive.* The first 5% of paths are in breach in the same year in decade 31 to 40 at x 70 and 50, 41 to 50 at x 40, 51 to 60 at x 30, 71 to 90 at x 20, 151 to 160 at a x 10 and not at all at x 5 or b x 10. At the reference point (10,000 paths) the first breach is in years 91 to 100 (3 paths) and peaks in years 141 to 180 (`tables.md`, Q1).
- *Council.* The 0.03 to 0.73% that still breach are of two kinds.

{{q1_failure_council}}

(i) One or two paths with a first breach in years 3 to 10, before or at the median first step (year 8), the same at every pace: the year-10 path is seed 20261125 in a at x 5, 30, 40, 50 and 70, consistent with one path the pace does not touch. (ii) Late breaches after year 100, median first-breach year by seed: a x 10 (22 of 3,000 paths) 254 to 269; a x 20 (2 paths of one seed) 130; b x 20 (16 of 3,000) 144 to 197; b x 30 (4) 139 to 165. The council moves the late drain of the unreactive cells out, it does not remove it at x 10 and 20.

## 2. Why the schedule curve and `k_ln` moved breach so far

{{q2_regimes}}

**The mechanism, in the stored numbers.**
- The fund is bimodal. At the reference point 15.3% of a paths have a lowest runway under 5 years and 0.56% have one between 5 and 20; the rest are above 20 (b: 1.1% and 2.6%). A path either compounds or collapses; a shape moves how many fall into the collapse side, it does not tip marginal paths (`q2_runway_reference`).
- `l*` is the fund the median path needs to carry its own replaced revenue after the take: D is the replaced share of the nine, the take the net wealth-tax receipts, r the fund's return from the stored flows (5.1%) and g 1.57%. Against it the 14 default cells fall in three regimes: p10 of the fund above `l*`, or the take covering D (breach 0.3 to 15.8%); `l*` between p10 and p50 (b x 20, 41.0%); p50 below `l*` (a x 20 at the border, then every higher pace: 62.8 to 97.7%).
- The shape spread (highest minus lowest breach over the nine shapes) is largest where `l*` sits inside the distribution: **59.9 points at a x 20 and 55.9 at b x 20**, against 32.6 at a x 10 (p10 is 2 times `l*`) and **2.6 at b x 10** (p10 is 14 times `l*`).
- Across the 36 shape cells breach falls with the median year-100 fund over `l*` with a Spearman correlation of -0.985, one curve for both situations and both paces (ratio under 0.1: 68 to 88%; 0.2 to 0.6: 53 to 60%; 0.9: 62%, the one inversion of size, a default against b's end_300k; 2.1 to 2.6: 40 to 44%; 3.8 to 4.6: 24 to 36%; 8.7: 14.8%; 15.8: 3.7%; above 24 (all b x 10): 0.5 to 3.0%; `tables.md`, `q2_curve`). The shapes move the median year-100 fund by a factor of 0.5 to 1.8 at a x 10 and from 0 to 4.3 at a x 20 (the flat curves leave none there). M2 alone does not order them (397c: at x 10 M2 of 1.38 gives 25.9% and 1.48 gives 14.8%), the fund's position does.

**What it implies for prediction 10.** The guru read the 397c control table at x 10, where b sits far above `l*` (flat 0.1: +2.4 points, a hit) and a sits at twice `l*` (+13.1, over the range). The same schedule at x 20 puts b in the edge regime (+28.3). The authority of a lever is a function of the pace, because the pace moves D and so `l*`. Where the shapes act: on the lower tail of the fund distribution (p10 to p40) that crosses `l*`, in years after 90 (first breach 91 and later at the reference point). **Not answerable from the stored files:** the shape cells store no fund fan and no per-path outcome, so no path is named, and `l*` for a shape uses the default schedule's take.

## 3. The fund's return against the take, years 21 to 300

{{q3_return_share_a}}

{{q3_crossover}}

- *Where the return exceeds the take.* In a at every x from 5 to 50 in every one of the 28 decades from year 21; lowest decade ratio 1.36 to 1.58, in decade 21 to 30. At x 70 in 27 decades (the exception is years 51 to 60, ratio 0.91). Year by year it is 90.0 to 98.9% of years 21 to 300 (the rest are receipts-pulse years, see below). In b the return exceeds the take in all 28 decades to x 50 (lowest ratio 1.11, years 51 to 60) and in 24 at x 70 (lowest 0.73, years 51 to 60); every decade from year 91 is above.
- *Share of the fund's growth that is its own return.* Of gross additions (return plus take) it is 55 to 61% in years 21 to 30 and, in years 91 to 100, 97.2% at x 5, 94.9% at x 20, 90.4% at x 30 and 60.9% at x 70. After GDP growth takes its dilution, the own net return is 51% of own net return plus take in years 21 to 30 at a x 30, 87% in 91 to 100 and 94% in 101 to 150 (`tables.md`, `q3_accounts_a_x30`). From year 151 the take is under 1% of additions at x 5 to 30 (the take is 3.6 to 4.6% of GDP, the return 429% to 10,458% of GDP at x 30).
- *The identity.* The fund's stock closes against its flows to 0.75% at worst (year 20, x 70) and 0.015% from year 100 on, so the decade sums are the run's. L/GDP in a steady state is `(D - take)/(r - g)`; the fund in a x 30 is above it only in the surviving paths: the mean stock at year 100 is 959% of GDP, the p90 2,625% and **the median 30%** (`l*` 614% in Q2). The statement "the fund's return carries the replacement" describes the paths that compound, not the median path of a x 20 and above, where the breach is 63 to 98%.
- *The 3-year pulse.* `receipts` is about 3.4% of GDP in two years and 11.5% in the third (a x 30), a pulse in years 3, 6, 9 and so on in every case; a decade holds three or four pulse years, so its mean take is 5.8 or 6.6, 14% apart, from the count alone. The cause is not traced here (consistent with the death phases of the lines).

## 4. The six near 22 to 25 years

{{q4_six_observed}}

- The brief's floor `6 ceil(100/x)` is the carry-off floor. Run 9 ran with `pace_carry` on, where the unused part of a finishing tax's step opens the next tax in the same year; the six then take 10 years at x 70, not 12 (re-played over the pack's six taxes, a computation, not a stored number; it equals the step floor where 100/x is an integer).
- **At x 70** the six median is 25 (a) and 22 (b). The median first step is year 8, the floor 10 years, and the median path's time from its first step is 16.7 (a) and 15.0 (b): 6.7 and 5.0 above the floor (medians of separate quantities do not add exactly). The first step is year 8 in every cell, whatever the pace: it is the fund's fill, not the pace. The time above the floor shrinks with x (a 28.0, 16.7, 12.3, 9.0, 8.0, 6.7 from x 10 to 70), so the observed fall tracks the floor's: x 50 to 70 saves 2.7 (a) and 2.0 (b) years while the floor falls 2.
- 60 to 86% of the time from the first step is the floor.

{{q4_faster}}

**A pace above x 70** can take at most 4 years off, at x 100, and 1 to 3 at x 80 to 99, if the time above the floor and the first-step year do not change: the six median would stay at 21 (a) and 18 (b) or more. The step floor is 12 for any x from 50 to 99, so the only pace that changes the carry-off floor is x 100. By this bound the pace alone cannot bring the six under about 21 (a) and 18 (b) years.

## 5. The predictions that missed

{{q5_summary}}

Re-scored from the stored files (`q5_scored`, 44 cells; prediction 3 below): 13 cells miss, and the hits and misses agree with run 9's report wherever it scored the same cell. **8 of the 13 are at x 40 and above**, outside run 8's grid (predictions 1, 2, 5); the other five are the cap (2) and the schedule (3), both questions of a lever's authority.

- *Bounded variables saturate (1, 2).* Both misses are at x 70: breach 97.7 and 94.9% against 99 to 100 and 98 to 100 (under), the six at 25 and 22 against 19 to 22 and 16 to 19 (over). The prediction extrapolated the trend of x 10 to 30; the breach cannot pass 100% and the six cannot beat 8 plus the floor.
- *The levy order reverses at high pace (3).* The constant levy is above N3 in 9 of 14 cells, all from a x 20 and b x 30; the full order holds only where breach is small (a x 5, x 10; b x 10, x 20). N1 > N2 > N3 holds in 13 of 14.
- *The council did better than predicted at high pace (5, 9).* All four misses of 5 are under the range (a x 40 to 70 at 0.03%, b x 70 at 0.00%): the council was predicted to weaken as the runway shortens. Cap 2 x GDP missed on both sides at the ends of the grid (a x 30 8.5%, b x 10 98.5%).
- *Lever authority was larger than predicted at the edge (10).* Three of four cells over the range; the one hit is b x 10, far from `l*` (Q2).
- *Hits.* The council's lag order (6, weak in 14 of 14), council plus threshold within 1 point (7, 8 of 8) and the council under 1% to x 30 (4, 8 of 8).

## What it implies for run 10's axes
- **Drop x 50 and 70 from the unreactive grid, or keep one as a control.** Breach is 91 to 98% (a) and 84 to 95% (b) from x 40 and the six is 22 to 34 years: no information. The informative unreactive pace is 10 to 30 (breach 15.8 to 83.0 a, 1.0 to 69.4 b): add 15 and 25.
- **Test the schedule at x 20, not x 10**, and under the council; x 10 is far from the edge in b and near it in a. A shape lever's authority depends on the pace.
- **The nine, not breach, is what the council leaves open.** The council's x 40 to 70 cells cannot lower breach further (0.03% already) and the nine is 252 to 272 at x 30 to 50 in a. The pace is not what limits it (Q1, Q4): the axes are the fund and the take (the schedule shape at the edge pace, the council's runway bands and hold rules), not x. 409c decomposes the early years.
- **Record what would answer the open questions:** a per-path file for each council and shape cell (first breach, six and nine year, phi of the nine at year 100 and 300, lowest runway); the fund's p10, p50 and p90 at years 25, 50 and 100 for every arm cell; the runway for the council cells (prediction 13 was not scorable).
- **Do not carry a lever's authority from one pace to another** (prediction 10 did).

## Not answered, and why
- Which council paths never complete the nine, and which paths each shape moves: no per-path council or shape output is stored (above).
- The binding constraint of the council by decade: 409c.
- Whether `l*` explains a path rather than a median: it is an identity of medians; a path-level test needs the per-path fund.
- Predictions 8, 11, 12, 13 and 14's b clause: scored in run 9's report; not re-scored here (no stored file for 12 (run 8's) or 13).
