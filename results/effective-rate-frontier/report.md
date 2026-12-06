# 286c: how far does a higher net effective rate speed the replacement of the nine?

Study runs: stage 1 **47648930696** (commit `320b221`, 200 paths, 432 cells, neutral check passed) and stage 2 **47653560751** (commit `e228a25`, 1,000 paths by seeds 20261118 to 20261120, 432 runs, no errors). The 268c council, both situations, scenario none. Files: `stage1-run47648930696/`, `stage2-run47653560751/` (`tables2.md`, `cells2.csv`, `curve2.csv`, `reading.md`). Success is political success (no unmet committed replacement in any year); the 75% line is a screening line.

## What could be built
The rate is set by `lam`, a multiplier on the whole schedule (259c), solved until the mean wealth-tax equivalent M2 of the short window hits the target. **Only M2 1.0 and 1.5% of wealth a year can be built.** At 2.0, 3.0, 4.0 and 5.0 `lam` passes about 1.11, the top marginal rate exceeds 100% of the gain (the 249c cap) and I1 fails, in both situations and at ratios 0.25, 0.5 and 1.0. So the brief's question for rates above about 1.5 to 1.8% (the 217c schedule is about 1.5, 268c) is not answered: this construction cannot reach them. Scaling `tau_0` alone does not work either (M2 is not monotone in it; `s1-tau0-route/`).

## The curve: fastest nine among cells that pass 75%
Pooled success of three seeds, cells nearest each stage-1 boundary only (a faster passing x between grid points is not seen). Median payer = median taxpayer's net WDT, % of wealth a year.

| situation, levy | M2 | fastest nine, median of those that finish | where (ratio, pace, x) | success | never finish | 75% of all paths within | median payer | M2 D10 |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| a credited | 1.0 | 82 yr | 0.5, m 1.0, 10 | 0.886 | 35% | none | 0.17% | 1.27% |
| a credited | 1.5 | 82 yr | 1.0, m 1.0, 10 | 0.870 | 35% | none | 0.25% | 1.81% |
| a constant 2.82% | 1.0 | 69 yr | 0.5, m 0.5, 15 | 0.764 | 14% | 81 yr | 0.17% | 1.27% |
| a constant 2.82% | 1.5 | 63 yr | 0.5, m 1.0, 15 | 0.818 | 4% | 71 yr | 0.27% | 1.91% |
| b credited | 1.0 | 45 yr | 0.25, m 0.5, 20 | 0.768 | 3% | 46 yr | 0.27% | 1.28% |
| b credited | 1.5 | 39 yr | 0.5, m 1.0, 20 | 0.755 | 1% | 41 yr | 0.34% | 1.97% |
| b constant 2.82% | 1.0 | 39 yr | 0.5, m 1.0, 20 | 0.806 | 1% | 40 yr | 0.21% | 1.29% |
| b constant 2.82% | 1.5 | 32 yr | 0.5, m 1.0, 25 | 0.752 | 1% | 33 yr | 0.34% | 1.98% |

At the parallel pace (277c) no situation (a) cell finishes the nine (phase two never starts in time: six done, nine never 92 to 97%); in (b) it finishes only at x 100, in 72 to 79 years with 38 to 58% never finishing.

## Where it flattens, and what binds
- **The rate buys pace, a little.** At the same x, success rises with M2 (b, credited, ratio 0.5, m 0.5, x 20: 0.726 at M2 1.0, 0.804 at 1.5; a, x 15: 0.43 to 0.61). The 75% boundary moves right by about 1.5 to 2 grid units of x for +0.5 points of M2 (interpolated). The nine then comes about 6 years sooner in (b) (45 to 39) and not at all in (a) (82 and 82).
- **Situation a is bound by phase two and the levy, not the rate.** At the passing cells 24 to 25% of paths finish the six and never the nine, 35% never finish the nine, and with the credited levy 22 to 25% of paths have a fund failure at any x (the constant levy: under 1%). Raising M2 from 1.0 to 1.5 leaves these shares where they are.
- **Situation b is bound by the political line on the pace.** The nine takes 39 to 45 years at the highest passing x (20) and the success there is the first thing to go as x grows.
- **The median payer** pays 0.17 to 0.34% of wealth a year net; the top decile (D10) bears M2 1.3 to 2.0%, D8 to D9 0.4 to 0.7%. The rate that buys the speed is carried by D10 at roughly six times the median payer's net rate.

## Reading line: first rate at which 75% of all paths finish the nine within 50 / 75 / 100 years, at 75% success
- **(a) credited levy:** none on the buildable rates (M2 1.0, 1.5), for any Y.
- **(a) constant 2.82% levy:** Y 50: none; Y 75: M2 1.5 (ratio 0.5, m 1.0, x 15; 71 yr; median payer 0.27%, D10 1.91%); Y 100: M2 1.0 (ratio 0.5, m 0.5, x 15; 81 yr; payer 0.17%, D10 1.27%).
- **(b) credited levy:** M2 1.0 at all three Y (ratio 0.25, m 0.5, x 20; 46 yr; payer 0.27%, D10 1.28%). Y 50 is already met at the lowest buildable rate.
- **(b) constant levy:** M2 1.0 at all three Y (ratio 0.5, m 1.0, x 20; 40 yr; payer 0.21%, D10 1.29%).

The Y-reading is "none" in (a) credited because the nine never finish for 35% or more of paths, which leaves 75% of all paths unfinished. That is a limit of the phase-two pace and the levy in this model, not a finding that no rate could do it.

## For the author
**Asks:** which point on the curve is the headline rate. This study gives no point above M2 1.5, so (1) say whether M2 1.0 to 1.5 is the range, or whether a different construction is wanted for 2 to 5% (a schedule that raises the base, not the top rate; the cap is out of scope here), and (2) pick between the levy routes for (a).

**Caveats.** Stage 2 ran only the three x nearest each stage-1 boundary (200 paths, one seed), so cells outside them were not re-measured and a boundary may sit between grid points. Years are means of per-seed medians. Success intervals (Wilson 95%) on 3,000 paths are about ±1.6 points; the three seeds agree to about 1 point. The constant levy was run at ratio 0.5 only.
