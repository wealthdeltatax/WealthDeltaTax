# 399c: the multi-instrument proactive council (pace, threshold, rate multiplier)

One seed (the first 1,000 paths of 20261118), levy N1, end threshold GBP 150,000, 385c's reference cells (situations a and b; x 10, 20, 30 in core, 10 and 20 in variants). Differences of about a point are noise. All tables are in `tables.md`; cells in `cells_core.csv` and `cells_variants.csv`. The runs: core 49146161506, variants 49222183254, smoke 49146045118 (all success). **No setting is chosen.** This is the evidence for the guru's ruling on the rate default, which stops the stage.

## What was run
Core, twelve settings: the unreactive, pace only (364c), threshold only and both (386c) cells; the rate alone, with the pace, with the threshold; all three together; all three staggered by 10 years of runway in three orders; and an identity cell. Variants (all three together, one change at a time): the rate's range (0.75 to 1; 1 to the cap; 0.5 to the cap), steps 2 and 12, lag 3, dwell 5, one-way, pace levels 3 and 9. The rate multiplier runs on a ladder of six steps, launching at exactly 1, default 0.75 to the 249c cap (1.11 on the 0.9 top rate), bands 20 and 40 years of runway.

## The identities hold
The identity cell (pace, threshold and a rate fixed at 1 on every level) equals the 386c "both" cell in every shared column, in all six cells (checked in the CSV). Instruments off is 364c's pace cell and 386c's cells by construction (the same rows reappear: pace only a x 20 breach 0.1 percent, both 0.8 percent).

## Findings
1. **The pace does the work, again, and the rate adds nothing on top of it.** Breach shares with the pace: situation a x 10: pace 0.8 percent, pace plus rate 0.7, both 1.0, all three together 1.4. x 20: 0.1, 0.1, 0.8, 0.9. Situation b x 20: 0.7, 0.6, 0.4, 0.5. No cell has a 20-plus severity share above 0.1 percent with the pace on. The three failure axes do not separate the pace-only cell from the all-three cell by more than the noise.
2. **The rate alone does not protect.** Rate only breaches more than the unreactive in situation a (x 10: 19.6 percent against 15.1; x 20: 67.3 against 59.0) and in b at x 20 (43.5 against 40.2). The cause is in its own record: the median multiplier sits at the lowest step (0.75) from year 100 on, because the runway is long on most paths and the control walks down the lowering side; the rate then gives revenue away, as the threshold gave payers away in 386c. The up side is used on only about a quarter of the years (rate years above 1: 26.8 in a x 10).
3. **The lowering side is what costs.** In the variants the rate that never lowers (range 1 to the cap, or one-way) has the lowest breach and the fewest "never reaches nine" paths: a x 10 breach 0.8 and 1.1 against 1.4 for the default, never-nine 21.6 and 21.5 percent against 24.3; the wide range 0.5 to the cap is the worst (1.8; 27.5 percent). Range 0.75 to 1 (never above 1) is level with the default. At x 20 the same ordering holds but the gaps are within noise. A rate that only goes up is the least bad; none beats the pace alone.
4. **Steps, lag, dwell and pace levels hardly matter.** Steps 2 and 12, lag 3, dwell 5 and pace at 3 or 9 levels are inside two points of the default on breach and of three on never-nine. The one-way rate is the exception only through finding 3.
5. **Ordering moves the retirement reads, not the failure axes.** Staggering makes the first-ranked instrument act earliest (its bands move up 20 years of runway). All three orders give breach 0.0 to 0.1 percent in situation a x 10; in a x 20 and x 30, 0.1 and 0.0. They differ in the retirement reads: the share who never reach nine is 32.6 (rate first), 27.3 (threshold first) and 21.3 percent (pace first) at a x 20, against 41.5 with no stagger, with the nine median at 160, 157, 173 against 138. Pace first is best on both and takes the fewest passes (9 against 15 to 26 at a x 20); this is mostly the pace acting at a higher runway, so the ordering result is confounded with the pace's own band and says "pace earlier", not that the order is a free choice. The sequence after the first is an assumption (design.md).
6. **The threshold still gives payers away.** Wherever the threshold is on, payers at year 100 fall from 58 to 27 percent of households in situation a x 10 (and the never-nine share rises), as in 386c; adding the rate does not change that.

## What this does not show
One seed. The stall shocks and the 342c bracket sensitivities (S1's answers) were not run: they ask for reference cells of a chosen setting and none is chosen. The rate ladder's multiplier is read at the default top rate 0.9. The pace, rate and threshold bands were not tuned. A rate that only rises was run as a variant of the three-instrument cell, not alone.

## The ruling the guru has to make
Evidence for the default of the rate's range (currently 0.75 to the cap, six steps): the lowering side costs retirement and gives no failure protection; the rate on top of the pace adds nothing measurable. The options the data bear on: (1) keep the default as built; (2) move the low end to 1.0 (the rate only rises, range 1 to the cap, or keep the one-way flag), the best of the variants; (3) drop the rate from the council. 397c's report bounds the buildable range above 1.0 (the cap); the evidence here does not argue for going above it. Whichever is chosen, the change is a one-line default and a small follow-up, as the brief says.

## Ruled (2026-12-14): the rate only rises
The guru took option 2. The default range of `rate_control` is now **1.0 to the 249c cap** (`m_lo` 1.0, six steps, launch at exactly 1: no lowering side); the old 0.75 to the cap is the setting `{"m_lo": 0.75}` (a `lever_smoke.json` entry keeps it run). The rate stays off in every default scenario (`levers.json`: `rate_control` off), and this study claims no benefit from it. Run 9's `rate_control` arm used the old default; it is not rerun.

**The two sensitivities, on the ruled setting** (`cells_ruled.csv`, run 49251818324): situations a and b at x 10, 500 paths of seed 20261118, the unreactive, the pace alone (364c), and all three with the ruled rate (together, no stagger), under the 256c stall scenarios A1 to A4 and the 342c selected-effects bracket (`selected_up`, `selected_adverse`). Breach share, percent of paths:

| scenario | a: unreactive | a: pace | a: all three | b: unreactive | b: pace | b: all three |
|---|---:|---:|---:|---:|---:|---:|
| none | 15.8 | 0.8 | 1.2 | 0.2 | 0.0 | 0.0 |
| A1 growth 0 | 23.2 | 0.8 | 1.4 | 7.8 | 0.8 | 0.4 |
| A2 fall 30% | 24.6 | 1.2 | 1.0 | 6.8 | 0.4 | 0.0 |
| A3 slow growth | 26.2 | 0.6 | 2.2 | 11.2 | 1.4 | 0.2 |
| A4 two falls | 26.0 | 1.2 | 1.0 | 8.0 | 0.8 | 0.2 |
| 342c up | 11.6 | 1.6 | 1.6 | 0.2 | 0.0 | 0.0 |
| 342c adverse | 16.8 | 0.4 | 0.6 | 1.0 | 0.0 | 0.0 |

- The shocks do not change the reading. In a the council (pace alone or all three) holds breach to 0.4 to 2.2 percent against 11.6 to 26.2 unreactive; in b the shocks lift the unreactive to 7 to 11 percent and either council holds it under 1.5. No 20-plus severity path with the pace on, bar 0.2 percent in b under A1.
- The ruled rate adds nothing the pace does not: in a all three is level with the pace alone to within a point and a half (A3 2.2 against 0.6 is the largest gap, 11 paths of 500) and worse on "never reaches nine" (21.8 against 15.2 with no shock; 33.2 against 25.4 in A3), because the threshold control in the combination gives payers away (finding 6). In b all three is a little better than the pace under shocks (A3 0.2 against 1.4), at 500 paths and one seed: the size of noise, and the threshold is also in that cell, so it is not the rate's doing. The rate was above 1 in about 5 to 11 years in a and 0 to 1.5 in b (mean per path) (`rate_years_above1_mean`).
- The 342c bracket moves the levels (a unreactive 11.6 up, 16.8 adverse) and not the order of the cells.
- Not claimed: that the rate helps, or that all three beat the pace. One seed, 500 paths; no second seed; the rate alone with the ruled range was not run as its own cell.
