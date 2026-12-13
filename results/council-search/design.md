# 400c S1: the search design, its cost and the guard (a note for the guru; nothing is run)

Written by `code`, 2026-12-13. 400c needs 399c, which is not written or merged (399c waits for 397c and 386c, and is agent 6's). So this note fixes what does not depend on 399c: the method, the scoring, the guard against overfitting and the cost as a formula. The parameter list, each instrument's range and the shock set are the 399c report and design's; they are left as `TBD(399c)` and the cost table is filled when they exist. No file under `model/` changes; no rule is chosen.

## The space (TBD(399c))
The rule parameters of 399c: runway bands (R_low, R_high), the EWMA length, the dead band, the step limit, the dwell, the lag, the menu size, the instrument order and each instrument's range. The 364c council has seven of these (`results/proactive-council/design.md`, section 1): k (the gap window), lag, e (smoothing), levels, R_low and R_high, dead, step, dwell. A discrete parameter (levels, lag, order) is a categorical coordinate; a continuous one is scaled to [0, 1].

## The score of a rule (one vector, not one number)
For each of the scenarios below the cell is 288c's own, unreactive council replaced by the rule, N1, x as 399c fixes it, one seed of paths:
- the share of paths failing and the 100-year persistence share and the runway under 5 years (382c's three axes, `results/threshold-grid/run.py` `path_features` is the reader);
- the retired share and the time to replace the six and the nine;
- the council's own movement: level changes per started year, direction changes per path, the take's volatility (the standard deviation of the year-on-year change of M1a as % of GDP).
Scenarios: situations a and b, each at the crash scenarios named by 399c (the headline's A1 to A4 shock set, `results/headline/run.py`) and at the 342c effects bracket (selected up and adverse). A rule's score is the vector under each scenario; its robust score is the worst scenario beside the mean (both written, the front is drawn on both). A cell that cannot be built is written with its reason and is dominated, not dropped.

## The method
1. A space-filling design: a scrambled Sobol sequence (`scipy.stats.qmc`, installed here; on Actions through the caller's `pins`) of 2^m rules, categoricals mapped by the unit interval; the same design for every part (seeded), so a part's units never change.
2. Local refinement of the non-dominated set: random restarts from the front (a perturbation of one coordinate at a time, accepted if it is not dominated), numpy only. CMA-ES (`cma` 4.6.0 is pip-installable; `scipy` 1.18) is the alternative on a scalarised score with random weight vectors; it needs a new pin in the caller and, for a Pareto front, many scalarisations, so it is not the default. The guru chooses.
3. Fresh seeds: the search uses paths of seed 20261118 (a fixed block, fewer paths a cell); the front is re-scored on 1,000 paths of each fresh seed 20261125 and 20261201, which no rule was selected on. The report shows the search front and the fresh-seed front on one plot, and the share of search-front points still non-dominated on the fresh seeds.
4. The reference points on the same plot: the unreactive baseline, the pace-only council (364c), and 399c's default rule (a point on the front only if it is non-dominated).

## Cost (formula, from 385c's measured rate)
One weight is 1,000 paths for 300 years, about 83 CPU-seconds (385c's timing part: weight 179.7 in 4,965 s at three workers). A rule costs `scenarios x paths / 1000` weight in the search. The scenarios are situations a and b, each with no crash and the four crashes A1 to A4 (10 cells), and each with the effects bracket up and adverse (4 cells): 14 cells a rule. at 300 paths a cell: 4.2 weight a rule, 0.1 CPU-hour. A design of 512 rules plus 400 refinement evaluations is 912 rules: 3,830 weight, 88 CPU-hours, about 29 hours at three workers, so 4 parts of about 7 hours do not fit the 355-minute cap: 8 parts of 3.7 hours (or fewer scenarios in the search: the worst-case scenarios only after a screen on the base case). The fresh-seed front costs the front size (say 40 rules) x 14 scenarios x 2 seeds x 1.0 weight = 1,120 weight, about 26 CPU-hours. Final numbers wait for 399c's scenario list; the driver will print the plan (`--list`) as 385c's does.

## The guard and the check
- Selection never sees the fresh seeds (no tuning of the search on them).
- The identity (Checks to run): a rule at the 399c default equals its cell (399c's own cell for the same paths), array by array, at the size of the study before any search part.
- The pace-only rule inside the space equals 364c's cell (the search space contains the 364c council as a point, or this is said not to be so).

## For the guru
1. The method choice in 2 (random-restart refinement by default, CMA-ES on scalarisations as the option).
2. The scenario set (14 cells a rule above) and whether the search screens on the base case first.
3. The search size: the budget in hours the author accepts for S2.
4. Everything marked TBD(399c) stays open until 399c is merged; S1 cannot be closed before.
