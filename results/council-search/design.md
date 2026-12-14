# 400c: the search design, its cost and the guard (S1 approved by the guru 2026-12-13, with the answers at the end)

Written by `code`, 2026-12-13, after the guru update of that evening: filled for the levers on `main`, with 399c's rate multiplier (merged, PR 194) added on the guru's ruling. Driver: `run.py` (the parameter list is its `PARAMS` table). No file under `model/` changes; no rule is chosen.

## A rule and its cells
A rule is one point of the table below. Every other setting is run 8's: levy N1, fund A2 s 6, horizon 300, the council through 364c's control on the study hook. A rule is scored on **14 cells**: situations a and b (never pooled) x {no shock, crash A1 to A4, the 342c effects bracket selected up and adverse}.

| parameter | role | range or values | reference | from |
|---|---|---|---|---|
| x (pace) | core | 10 to 70 | 34 | 364c |
| end threshold, GBP | core | 75k to 600k (log) | 150k | 385c |
| k_ln | core | 0.5 to 4 (log) | 1.0 | 397c |
| council lag, years | core | 0, 1, 3 | 1 | 364c |
| threshold path | screen | fixed; descending from GBP 10m over 20, 50, 100, 200 years; controlled (screen only) | fixed | 385c, 386c |
| tau_0 | screen | 0.04 to 0.12 | 0.04 | 397c |
| tau_m | screen | 0.5 to 1.0 | 0.9 | 397c |
| schedule family | screen | logistic_ln, ramp, flat 0.2 | logistic_ln | 397c |
| fund cap, x GDP (release `replace`) | screen | off, 1, 2, 3, 5 | off | 391c |
| menu levels | screen | 3, 5, 9 | 5 | 364c |
| runway bands, years | screen | 5-15, 10-30, 15-45 | 10-30 | 364c |
| EWMA length | screen | 1, 5 | 1 | 364c |
| dwell | screen | 0, 5 | 0 | 364c |
| step limit | screen | off, 1 | off | 364c |
| dead band | screen | 0 to 0.5 | 0 | 364c |
| rate_control (the rate multiplier's top) | screen | off; 0.75 up to the cap (1 / top rate, the lever's default) or up to 1.5; six steps, bands 20-40, lag 0 | off | 399c |

The gap window k stays 3. The instrument order is 399c's and is not searched. tau_m is capped at 1. The rate control and a descending threshold are not combined: `runner._controlled` walks a fixed threshold when the rate control is on, so the descent would be silently dropped (a design rule with both takes the fixed threshold). "Core" follows the guru's reading of 397c: k_ln and the threshold move the breach share most and tau_m least, so the search starts with x, the end threshold, k_ln and the lag, and a screen parameter joins only if the screen says it matters.

## The score
Per cell: the share of paths that breach (unmet replaced revenue above 0.01% of GDP) and 382c's axes (`path_features`: severity = the share of paths with a largest gap of 20% or more, the 100-year persistence share, the runway under 5 years); **years until the six first-retired taxes are replaced** (median, a path that never finishes counted as horizon + 1), written twice, from launch and from the start of replacement; the share of the six replaced at year 100; the time to the nine; the council's level changes, direction changes and take volatility.
A rule's score is the mean over its 14 cells and the worst cell. The report draws the front of (breach share, severity, years to replace six), both ways, and lists the settings that replace the six in about 20 years with a breach share under 5% in a and in b (no shock). No rule is chosen.

## Method and stages
1. `screen`: one parameter at a time around the reference, on all 14 cells (35 rules: the reference, the unreactive reference and 33 one-parameter changes), 300 paths of seed 20261118.
2. `design`: 2^m scrambled Sobol rules (`scipy` 1.18.1, seeded) over the core four and what the screen keeps, plus the unreactive baseline and the pace-only council at x 10, 20, 34, 50, 70.
3. Local refinement of the non-dominated set (not yet written; after the guru picks: random restarts, numpy only, is the default; CMA-ES on scalarised scores, `cma` 4.6.0, the option).
4. `fresh`: the front re-scored on 1,000 paths of each of the seeds 20261125 and 20261201, which no rule was selected on. Search front and fresh front on one plot, with the share of search-front points still non-dominated.

## Cost
One weight is 1,000 paths for 300 years: about 90 CPU-seconds (389c: 22.5 s of wall per weight at 4 workers; 385c: 83), about 30 s of wall at 3 workers. A rule is 14 x 0.3 = 4.2 weight in the search, 28 weight on both fresh seeds. A controlled-threshold or rate-control cell takes about 14 passes (386c). These are estimates; the identity run prints each reference cell's wall time and replaces them.

| stage | rules | weight | CPU-hours | job-hours (3 workers) |
|---|---|---|---|---|
| screen (2 parts) | 32 plain + 3 fixed-point | about 320 | 8 | 2.7 |
| design, m = 8 | 256 + 10 reference | about 1,120 | 28 | 9 (3 parts of 3 h) |
| refinement | 200 | about 840 | 21 | 7 |
| fresh front | 40 | about 1,120 | 28 | 9 |
| total | | about 3,270 | about 82 | about 27 |

Lean option: m = 7, 100 refinement rules, a front of 25: about 1,850 weight, 46 CPU-hours, 15 job-hours.

**Measured** (run 49165490206, commit c8de0d8b, 3 workers, the reference rule at 300 paths): a plain cell takes 15 to 25 s of one worker's wall, a controlled-threshold cell 292 s. So a plain rule is about 90 s of job wall and a fixed-point rule about 14 times that; the screen is about 2 job-hours. The table above stands as the upper figure. Identity run 49167189811 (commit 2fbbbbaa): all five hold; its rate-control cell took 153 s.

**The design stage** (after the screen, `screen.md`): x, end, k_ln, lag, cap, bands, ewma, path, tau_0; 256 Sobol rules and the 10 reference points, 3 parts. At the measured cell times about 7 job-hours; the screen took 2.1.

**The refinement** (after the design, `design-read.md`): the non-dominated set has 3 points, so CMA-ES by the guru's ruling; 320 rules in 4 parts, about 8 job-hours (design 6.8 measured).

## The guard and the check
- Selection never sees the fresh seeds.
- Identity (stage `identity`, 1,000 paths, situation a, array by array on the per-path record, M1a, the fund's L and unmet): the reference schedule written out, unreactive, equals run 8's cell; the pace rule equals the 364c construction; a descending-threshold rule equals the direct 385c cell; a cap rule equals the 391c construction; the rate multiplier fixed at 1 equals the pace rule. The committed 364c and 391c numbers are printed beside, not tested: main's pack was rebased (389c) after those runs.
- A cell the model cannot build is written with its reason and the job fails; its rule has no score.

## The guru's answers (2026-12-13)
1. The full budget, staged: the screen first; the design and refinement are sized from what it keeps.
2. The parameter table and the reference rule as above, tau_m at most 1, plus `rate_control`.
3. "About 20 years" counts from launch; from the start of replacement is written beside it.
4. Refinement by random restarts (numpy); CMA-ES only if the non-dominated set after the design stage has fewer than 10 points.
5. All 14 cells in every stage.
