# 444c S1: the grid, the cost and the predictions (read only)

Stage S1. Nothing under `model/` changed and nothing was run for a result. Base: `main` after PR 256 (443c merged: `retired_share` lever, `results/443c-beneficiary-envelope/definition.md`, `checks.md`, `run.py`). Read: the 444c brief; 443c's `definition.md` (section 8 is the plan), `checks.md`, `run.py` (`council_walk`, `block_series`, `checks`, `cost`) and the `retired_share` row of `levers.json`; `results/415c-run10/report.md`; `results/435c-carries-the-nine/report.md` (R and the V1 to V3 tests); `results/434c-ldw-household/report.md` (the rate scales, shapes and the block against receipts); `results/440c-route-split/report.md` (the pace cells 10, 34, 70); `project/brief-suggestions.md` ("The beneficiary envelope"). The stop is the brief's: the guru reads this and rules before S2.

## 0. What the guru is asked to rule on

| # | Point | Proposal |
|---|---|---|
| Q1 | Two sets of runs | The funding side (breach, the refund promise, the fund, the retired part's completion) needs the **full model**, as run 10 and 435c; the block needs the **household arm's line walk**, as 443c's `council_walk`. A cell is one pair: the full-model run at (rho, rate scale, shape, x, situation, return) and the walk at the same cell. The report overlays them. Confirm this is the intended reading, and that the **rate scale and shape are patched into the full model in the study driver** (as `results/397c-schedule-authority/run.py` does; not a lever) |
| Q2 | The rate-level axis | The scale of 434c's rate function, **fixed per level at the value that gives a stated receipts target at rho = 1 in situation a** (434c's own `solve`), and then held as rho falls. So the level names a rate, not an outcome. Levels: receipts targets 5, 8, 12 and 20% of GDP at rho = 1 (cap lifted above 100%, labelled). 434c found 11 to 13% (a) is the most the household arm raises, so 20 is above the peak and is a rate the base cannot yield: it shows the lifted-cap region and nothing else. Confirm the four levels, or ask for the 434c 15.4 |
| Q3 | Shapes | Two: `proportional` and `council_logistic` (tau_m 0.9, the council's own, 434c G5). `low_logistic` is dropped (434c: within 0 to 2 points of the council shape) |
| Q4 | The pace | x 10, 34, 70 (440c's cells) rather than run 10's full 5 to 100. Run 10's map is the reference for the other paces; the six's median years at x 5 to 100 are known (177 to 21 in a) and the block's early years follow the six. Add x 20 if wanted |
| Q5 | Growth and situation | The brief lists "growth (the situations a and b at their own anchors; no `raise`)": read as **one axis, situation a and b**. 443c's plan counted growth and situation as two axes of two (1,152 cells); that double-counts, and the count here is half |
| Q6 | Pairing | Independent is the primary arm everywhere; the ONS 15140 table is run as a labelled second arm on the cells within stage 2 only (a pairing change is a block change, not a funding change, so it adds block time only) |
| Q7 | H | 100 years for stage 1, and 300 (to match run 10's fund) only for cells where the block never reaches 0.5 by year 100 or the retired part is not complete (443c section 9, item 3) |
| Q8 | The R arm | Run on a **separate small grid** (section 3), never inside the core grid; R = 0, 25, 50, 75 and ramp N 20 as 435c; the labelling of the R hypothesis (OA-20261218-06) is carried into every table |
| Q9 | Materiality and the lines | Outputs, not axes: the cuts 0, 100, 250, 500, 1,000, 2,500 pounds an adult a year and the lines 0.3, 0.4, 0.5 are read from every cell's stored series, at no extra run |
| Q10 | Threshold raise | The HMRC table is not attached (443c section 6.2); stage 1 uses the scalar only. The raise (labelled lognormal shape, sigma 0.6) runs as a **sensitivity** on the stage-2 cells, as 443c's check did (92.5 against 91.5% at year 100, six paths: shape evidence only) |

## 1. The grid

Stage 1 (the open-loop map). Every axis crossed:

| Axis | Values | n |
|---|---|---|
| rho, the retired share of the last three | 0, 0.2, 0.4, 0.6, 0.8, 1.0 | 6 |
| Rate level (receipts target at rho = 1, % of GDP) | 5, 8, 12, 20 | 4 |
| Rate shape | proportional, council_logistic | 2 |
| Pace x | 10, 34, 70 | 3 |
| Situation | a, b (1.1 and 2.1 points over GDP; the line anchor as run 10; no `raise`) | 2 |
| Fund return (mean, %) | 3.5, 4.74, 5.5 | 3 |

6 x 4 x 2 x 3 x 2 x 3 = **864 cells**. Fixed in every cell: proactive council at lag 1, lien on (net), tranche N1, fund uncapped, asset base 40 x GDP (run 10, 436c), the six retire along the council's `phi`, the three stop at rho (443c G3 and G4), independent pairing, individual unit with the household version beside (G1), the smoothed yearly bill with the in-life bill beside (G2), the headline block counting refunds with the **refunds-floored block as the labelled variant** (G12).

The fund return acts on the funding side only (435c: R and return act on D and L, not on a household's position), so the block is **computed once per (rho, level, shape, x, situation)** = 288 walks and shared across the three returns. The funding runs are 864.

Stage 2 (refinement): the 40 to 60 cells nearest each of the block's lines (0.3, 0.4, 0.5) and the edge of the viable region, at more seeds and paths, with the ONS pairing, the threshold raise and, where needed, H = 300.

## 2. What is read from each cell

- **Funding (full model, three seeds, 1,000 paths a seed at stage 1: see cost):** breach share against the promised rho (unmet replacement above 0.01% of GDP in some year; the retired part's own completion is **not** a failure); the refund promise (unpaid refunds); the fund at years 100 and 300; the combined-funding condition `T + (r - g) L >= D` at years 100, 200, 300 (as 436c and 435c); the retired part's completion year and share of paths never completing. The viable region = breach at most 1% (as run 10) and zero unpaid refunds; 5% is shown as the second, looser line.
- **Block (household arm, same cell):** the yearly individual block share; the four time measures at lines 0.3, 0.4, 0.5 (T_first, T_stay, share of years below, longest spell below after first reaching), each with the share of paths where undefined; the benefit size by year (mean, p10, p50, p90 in pounds an adult and as a share of income); the materiality block at the six cuts; the refunds-floored variant and the years and paths where it differs from the headline (G12).
- The 3.82% (59% in the largest year) block with no relief at all is stated in the report as a property of the definition (G12), with the floored block empty.

## 3. The R arm and the other separate arms

R: a separate grid of 6 cells x R 0, 25, 50, 75 = rho 0.4, 0.8, 1.0 at levels 8 and 12 (council shape), x 34, situation a and b, return 3.5 and 4.74: 3 x 2 x 2 x 2 x 4 = 96 funding runs. R lowers D and not the measured position (443c section 4; a test in S2 that the block with R on equals R off). Labelled throughout: the R **hypothesis** that lower-income households' disposable income rises and support spending falls as a consequence of the relief; "costless" is accounting, not an empirical claim; the real mapping from relief to reduced support is untested and is the next question. R is a range, never one value.

Reproduction check (S2, a test in the driver): rho = 1 at the base reproduces 443c's check (headline cell, independent arm: adults 79.93%, households 79.93%) and the stored funding base of 436c (`results/436c-fund-rules/runs.csv`, `uncapped`, a, x 34, seed 20261118, return 4.74: fields compared, 0 differ).

## 4. Cost (extrapolated from 443c's `--cost`; the first S2 step times one cell-seed on Actions)

443c measured about 0.01 s a path for the walk above a fixed 0.3 s and 0.7 s for the block series on 1,000 x 100 x 14: about 11 s a cell-seed at 1,000 paths and H = 100 for the household side. The funding run of a cell is run 10's: 52 to 55 s a cell-seed at 300 years (436c: 53 s). Stage 1 (864 funding cell-seeds x 3 seeds = 2,592 runs at 53 s ~ 38 hours of one core; 288 walks x 3 seeds at 11 s ~ 2.6 hours): spread over about 30 parallel jobs, about 1.5 hours a job. **To cut it**: a pace of 34 and 70 only at return 4.74 in the first pass (the return axis is the funding side's known axis) would take the funding runs to 576. I propose 864 and stage by return if the jobs queue. S2 times it before dispatch.

## 5. The predictions (written before any run; each is scored in S3)

Numbers from 434c and 443c's probes are the anchors; where they come from a probe of six or twenty paths they are shape evidence.

1. **The block rises with rho at a fixed rate**, in every (level, shape, x, situation) except for decile-line steps (a step is 1 to 10 points: 434c): predict a fall of more than 10 points in no more than 5% of cells.
2. **The block falls with the rate at a fixed rho** and is **not monotone in rho and rate together** because more relief needs a higher rate: at rho = 1 the block at the 12% level is 80 to 86% (434c, 82.7 a proportional; 83.6 b); at the 5% level 95 to 98%; at 20 (above the base's peak) it is within 2 points of the 12% level (the rate cannot raise more than the base).
3. **Where the block is below 0.5 in the steady state**: nowhere on the household arm (434c: lowest 78.8%); **below 0.5 only in the early years of the transition**, so every cell's T_first is a transition time, not a feature of the steady state.
4. **T_first by pace**: at x 34 the line 0.5 is first reached in years 10 to 60 across cells with rho at least 0.4 (443c's six paths at rho 0.5: 13 to 59); at x 10 a factor of about 2 to 3 later (the six retire at 96 against about 37 years). At x 70 within 5 years of x 34.
5. **rho moves T_first little**: for rho from 0.2 to 1 at a fixed x, the median T_first differs by under 10 years, because the six alone (22% of the nine's pounds) lift the block above 0.5 (443c: rho = 0 gives 77% at year 50, 86% at year 99). rho decides the level of the block more than the time to the majority.
6. **T_stay**: later than T_first by 0 to 30 years; share of paths that never stay within 100 years below 10% at rho at least 0.4 and at the 8 and 12% levels; higher at the 20% level and at x 10.
7. **Viable region** (breach at most 1% and zero unpaid refunds): covers at least 90% of cells at return 4.74 and 5.5 (run 10: at most 1.0% at every pace); at return 3.5 breach exceeds 5% only in the cells with high rho and a low level (run 10: R at most 3.5% at x 20). The promise is not broken by a low rho: a low rho lowers D.
8. **The retired part's completion**: at rho at most 0.4 the retired part completes in every path in b and in at least 90% in a; at rho 1 the share never completing is run 10's (14 to 39% in a, under 1% in b); the time falls with rho (the cap is reached in rho/(m x) years).
9. **Situation b** lowers the block by 0 to 4 points against a at the same level (434c: 78.8 against 81.7) and brings T_first forward (the six retire faster: 79 against 96 years at x 10).
10. **Materiality**: the cuts 100 and 250 move the block by under 1 point; 1,000 by 2 to 4 points; 2,500 by 10 to 20 (443c six-path probe at rho 0.5, year 99: 91.5, 91.5, 91.3, 90.6, 88.6, 76.2). A small rho gives a large block of small gains.
11. **Refunds-floored block** differs from the headline by under 1 point in every year once the relief is above 0 (443c: no change to one decimal at rho 0.5); it differs only where relief is zero (the first years of a cell and the rho = 0, x = 10 cells).
12. **R**: with R on the block is unchanged to the last digit, breach falls (more at return 3.5), the viable region widens at return 3.5 and not at 4.74.
13. **ONS pairing** raises the block by 3 to 8 points at the 8% level (434c: 93.4 to 97.5), less at the 12% level above.
14. **rho = 1 at the base** reproduces 443c's check (79.93%) and 436c's stored base: yes or no.

## 6. Unknowns to name in the report

The pace limit (run 10 maps x only to 100 and rho changes what the pace of the last three means); the data for thresholds (HMRC Table 2.1 is not attached: the raise is a labelled shape); the real mapping behind R; the fund return above 5.5 or below 3.5; the sensitivity to the fund's size (the asset base held at 40 x GDP: 413c's elasticity z); wealth-income pairing beyond independent and ONS 15140; what in 430c's numbers is no longer comparable (the legacy arm's one-year, no-death bill against the household arm's smoothed cash bill) and the 432c items; no paper headline until the author chooses one.
