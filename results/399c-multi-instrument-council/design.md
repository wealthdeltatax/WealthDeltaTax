# The multi-instrument proactive council: design note (brief 399c, stage 1)

Written by `code`, 2026-12-13, for the author's reading. **Stage 1 stops here: nothing is built until the author accepts or changes the assumptions in section 8.** No model change in this stage. 399c needs 397c (the control authority of the tax schedule, agent 3, S1 pushed, not merged) for the rate multiplier's buildable range; where this note needs it, it says so, and S2 starts only after 397c's wiring is on main.

## 1. What is built on
- **Pace** `f x` (364c, `core/council.py` `Control`): a signed level -h..h read in the year, scales the planned step or reinstates retired taxes pro rata.
- **Threshold** (386c, `core/threshold.py` `control_levels`): a level on a ladder of multiples of the end threshold, one step a year, read from the runway through the year before; solved as a fixed point over passes (`runner._controlled`).
- **Rate multiplier** (new, this brief): a factor `m` on the whole schedule's rate, a level on a ladder like the threshold's.
All three read the same signal: the runway `R = L / (D - mean cash of the last k years)` from cash, `L` and the council's own `D`; never the situation, growth or the path ahead (364c). Each has its own lag, smoothing (EWMA), dead band, step limit (one level a year) and minimum dwell after a direction change.

## 2. The rate multiplier
`m_j`, level `j` on a ladder of `n_m` steps from `m_lo` to `m_hi` (defaults 0.75 and 1.5, six steps, geometric), launch at 1. The schedule's marginal rate at wealth `W` becomes `min(1, m x r(W))`: **smooth and continuous** (no step curves, the author's ruling), bounded by the 249c cap of 100% of the gain, so `tau_m x m <= 1`. A level above the cap is clipped, and the clip is counted (years at the cap). **Assumption** (to be set when 397c reports): the range 0.75 to 1.5 is what the model can run without the cap binding at the central schedule (`tau_m` 0.7 in the smoke point); 397c's map gives the buildable range, and S2 uses it.
Walk-side, like the threshold: the walk of year `t` comes before the waterfall of year `t`, so the rate of year `t` reads the runway through year `t - 1` (one year later than the pace, which acts in the year). **Cost of this lag is a finding of 386c's kind: the walk-side instrument is always late.**
**Pricing.** A rate move changes the year's receipts in the walk at once (the schedule's rate on the change in declared wealth of the payers); the replaced taxes' cost `D` is as before; the take's path is `M1a` as a share of GDP (the brief's M2 read) and is kept per year. Because the kernel taxes the change in declared wealth, a higher rate is not a proportional rise in receipts (declared wealth responds through the same-year net-of-tax return); S2 reads what it gives, no elasticity is assumed beyond the model's.

## 3. Menus, one design
Every instrument is a signed level menu with the same three parts: the band (`r_low`, `r_high`) mapping the smoothed runway to a wanted move (lower runway: more revenue or slower cuts; higher runway: less), the step limit and the dwell. Pace: the levels of 364c (5 by default; 3, 5, 9 swept). Threshold and rate: the one-step ladders of 386c and section 2 (the two-way control: a raise and a lowering are the same kind of move). Lags 0, 1, 3 years swept as 364c; the walk-side instruments carry the extra year structurally.

## 4. Coordination: the ordering is a swept policy
The order is a policy choice, not a fact. **Stagger rule** (an assumption): the instrument `k` in the order (k = 0 first) takes its default bands moved up by `s (2 - k)` years of runway, `s` = 10: the first acts at the earliest warning, the last at the lowest runway; `s` = 0 is *all together*. Defaults before the move: pace 10 and 30 years, threshold 20 and 40, rate 20 and 40. Four orderings: **rate first**, **threshold first**, **pace first**, **together**. De-escalation (a longer runway) follows the same bands, so the instrument that acted first also lets go first (a first in, first out reading, since a band is one number); the last-in-first-out reading is the same stagger reversed in the high band, `r_high` moved by `s k`, and is a sensitivity (section 8, item 3).

## 5. The loop
The pace acts in the year; the threshold and the rate are in the walk. The runway of year `t - 1` depends on the levels of year `t - 1`, so the walk-side levels are a fixed point over passes like 386c's, now joint: pass `p` takes the threshold's and the rate's levels from pass `p - 1`'s runway, walks again, until no level of any path moves or `max_passes` (60). The paths still moving are reported per cell, never dropped. Cost: 386c's threshold cells took 3 to 28 passes (mean 14), 6 to 15 minutes a cell; a joint fixed point of two instruments is expected to take more passes and may cycle (hysteresis); S2 measures this on one part first (the brief's S3 asks for that) and reports the passes.

## 6. Stable, and what is read
Stable and settled need every instrument at rest: the pace at its band level (364c), and the threshold and the rate each unmoved and with no wanted move left (386c `pending`), for 10 consecutive years (stable) or to the horizon (settled, at least 10 years of it). Read for each ordering, with the unreactive baseline (288c), the pace-only council (364c, lag 1) and the threshold council (386c) beside it on the same paths: the three failure axes (382c: severity, persistence, lowest runway from year 50); the retired share at years 100, 200, 300; the years to replace the six and the nine; the use of each instrument (years at the top and bottom of its range, years at the cap, number of changes, direction changes); the take's path (`M1a`, % of GDP, at years 25, 50, 100, 200 and its peak); the payers. Cells: the 288c situations (a) and (b) at x 10, 20, 30, levy N1, the first 1,000 paths of seed 20261118, the four orderings and, as labelled sensitivities, the stall shocks (the 288c stall cases) and the 342c effects bracket. No setting is chosen.

## 7. Identities
Every instrument but the pace off: the cells equal 364c's. The rate multiplier fixed at 1 (the ladder never moves): the cells equal 386c's (threshold and pace). All off: the unreactive cell. These are S2's tests (and the identity run), as the brief asks.

## 8. Hand case (for the tests) and the questions for the author
**Hand case.** Runway observed in years 1 to 6: 50, 28, 18, 9, 35, 45. Rate: three levels `m` 1, 1.25, 1.5, launch at 1, up (more revenue) when the smoothed runway of the year before is at or under 30, down at or over 45, no dwell. Threshold: 386c's ladder (level 4 of 6 at launch), lower at or under 20, raise at or over 40. Pace: three levels (-1, 0, 1), bands 10 and 30, read in the year (rounded half away from zero: at or under 15 reverses, 15 to 25 holds, at or over 25 goes forward).

| year | R seen by the pace (year t) | pace level | R seen by the walk (year t-1) | rate level | threshold level |
|---|---|---|---|---|---|
| 1 | 50 | 1 | none | 0 (1.00) | 4 |
| 2 | 28 | 1 | 50 | 0 (floor) | 3 (raised) |
| 3 | 18 | 0 | 28 | 1 (1.25) | 3 |
| 4 | 9 | -1 | 18 | 2 (1.50) | 4 |
| 5 | 35 | 1 | 9 | 2 (top) | 5 |
| 6 | 45 | 1 | 35 | 2 | 5 |
Year 3 is the first year the pace holds and the rate rises: the pace reads 18 in the year, the rate only sees 28 from year 2; by year 4 the walk instruments have caught up with the pace's reversal one year after it. This table is the *together* ordering with the default bands; under the other three orderings the bands move by the stagger rule of section 4 (for *rate first* the rate band is 40 and 60, so the rate rises at once in year 2 on the 50 it reads, and the threshold and pace follow at their later bands). S2 tabulates every ordering the same way as a test.

**Questions for the author (S1 stops for them):**
1. The rate multiplier's menu: 0.75 to 1.5 in six geometric steps, launch 1, clipped at the 249c cap; to be tied to 397c's buildable range. Accept, or give the range?
2. The stagger rule (`s` = 10 years of runway between instruments) as the meaning of "which moves first". Accept, or name another (for example the same band for all with a delay in years)?
3. De-escalation: first-in-first-out (same band), or last-in-first-out as the sensitivity?
4. The one-year lag of the walk-side instruments is kept (the walk comes before the waterfall), against building an in-year read, which needs the walk to be re-entered inside the waterfall (a rebuild of `revenue.py`, out of this brief). Accept the lag?
5. Stall shocks and the 342c bracket as labelled sensitivities on the reference cells only: accept?

## Author's answers (2026-12-13)
1. Rate menu 0.75 to 1.5, six geometric steps: accepted (narrowed in S2 if 397c shows less is buildable). 2. Stagger of 10 years of runway: accepted. 3. First in, first out: accepted (last in, first out not swept). 4. The one-year lag of the walk-side instruments: kept. 5. Stall shocks and the 342c bracket as sensitivities on the reference cells only: accepted.

## Built (S2)
- `rate_control` lever (`levers.json`, default off): `m_lo` 1.0 (ruled 2026-12-14; built as 0.75, `m_lo` 0.75 reaches that range), `m_hi` 'cap' (1 over the schedule's top rate, `tau_m` or the last knot; a number overrides: the range is a parameter, the 397c report fixes the buildable range later), `steps` 6 (three levels below 1, three above; launch at exactly 1), `r_low` 20, `r_high` 40, `lag`, `ewma`, `dwell`, `up`, `max_passes`. The ladder is anchored at 1 (the note's six geometric steps from 0.75 to the top, split at 1) so that the launch is exactly the schedule.
- The multiplier enters the walk as `revenue._scaled` (the rate times m, at most 1, zero below the threshold unchanged): no kernel change; the household arm only.
- `runner._controlled` is the joint fixed point of the threshold control (386c) and the rate control; with the threshold control alone its record is 386c's.
- The ordering sweep is `council.staggered(order, pace, threshold, rate, s)`: orders `rate_first` (rate, pace, threshold), `threshold_first` (threshold, pace, rate), `pace_first` (pace, threshold, rate), `together`; the rest follow in the order shown (the note named the first only: an assumption).
- Identities: no rate control and no controlled threshold: no code path changes (364c's cells); `m_lo` = `m_hi` = 1: the same numbers as the run without the control (compared on a 2-path run, council levels 3); threshold control without the rate control: 386c's cells (its tests pass unchanged).
- Not built: the study driver (S3, waits for the 397c report).


## S3: the study (driver `run.py`, workflow `multi-instrument-council.yml`)
Reference cells as 386c: situations a and b, x 10, 20, 30 (variants 10, 20), levy N1, end threshold GBP 150,000, the first 1,000 paths of seed 20261118, horizon 300, fund and effects as run 8. The driver imports 288c's and 385c's code and changes nothing in the model; the rate setting rides the run context (`ctx.rate`) by wrapping `set_sit`; a cell whose threshold stays fixed hides the rate's record from `headline.extract`, which reads `raw.thr` as the threshold's levels.

**Core** (twelve settings): unreactive (288c); pace only (364c, lag 1); threshold only; both (386c): the baselines. The rate alone (the pace is the unreactive rule, a watching control reads the runway); the rate with the pace; with the threshold; all three together (no stagger) and staggered by 10 years of runway in the three orders rate first, threshold first, pace first (`council.staggered`; the sequence after the first is the assumption of S2); and the identity cell: both plus a rate at multiplier 1 on every level, which must equal `both` in every shared column.

**Variants** (all three together, one change at a time): the rate's range (0.75 to 1 only; 1 to the cap only; 0.5 to the cap), steps 2 and 12, lag 3, dwell 5, one-way, the pace at 3 and 9 levels.

**The rate's range is the evidence, not a choice.** 397c's report (results/397c-schedule-authority) shows that a top rate above 1.0 changes little at a given take and that the take itself moves failure little in situation (b); the variants run the three ranges it bounds and the report reads what each buys. The default (0.75 to the cap, six steps) stays as built until the guru rules.

Read per cell: the three failure axes, the retired share, the six and the nine, the use of each instrument (steps each way, direction changes, years at the ends, the rate's multiplier at years 50, 100 and the end), passes and unsettled paths, stable and settled. No setting is chosen.
