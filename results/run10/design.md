# Run 10 (415c S1): the design, counted

Agent 6, 2026-12-18, from the 415c brief as trimmed on 2026-12-17 (the fund's rules are 436c, the reverse hypotheses 435c), the 427c plan (`results/pre-run-10/plan.md`, measured cost) and the arm settings read out of the 408c to 413c, 424c reports. Nothing here is a choice of the model: every axis is a map axis with a label, and a region outside the grid is unknown, not failed or passed.

## What is held fixed
Situations a (1.1% wealth growth, net financial and pension) and b (2.1%, all four classes), never pooled; the rebased pack; levy N1 unless the arm says otherwise; the lien on, `lien_netting` net; the uncapped fund (A2, s 6); promise regime backstop; 300 years; seeds 20261118, 20261125, 20261201; the proactive council is `BASE_CTL` of run 9 (lag 1, rate only rises, the 400c front schedule as 399c and 400c leave it). Three seeds for every arm except the 10,000-path grid cases (one seed, as run 9) and the coarse two-phase sweep (two seeds, 500 paths).

## The paces
`XS10 = 5, 10, 15, 20, 25, 30, 40, 50, 70, 100` (15 and 25 are added by 408c's advice). Beyond the grid: `125, 150`, N1 only, unreactive and council, both situations, to show the upper boundary (author, 2026-12-15). Nothing above 150 is simulated.

## The arms and the count
One cell-seed is one seed of one cell at 1,000 paths (the 427c unit; measured 50 to 54 s on a 4-core runner, four at a time, lien on, 1.7 GB a worker).

| id | arm | cells | seeds | paths | cell-seeds | label of the axis |
|---|---|---|---|---|---|---|
| G | grid cases, unreactive: 2 situations x 10 paces x 4 levies (N1, N2, N3, constant) | 80 | 1 | 10,000 | 800 | pace: policy parameter; levy: policy |
| U | unreactive pair, N1, 10 paces | 20 | 3 | 1,000 | 60 | pace: policy |
| C | proactive council lag 1, N1, 10 paces: **the reference arm** | 20 | 3 | 1,000 | 60 | pace: policy; the control: institutional rule |
| B | beyond the grid: x 125 and 150, U and C | 8 | 3 | 1,000 | 24 | pace: policy, implausible by design (shows the boundary) |
| W | growth x fund return, C, x 20 and 50: a W 0.5, 1.0, 1.5, 1.7 (own); b W 0.5 to 3.0 in 0.5; R 2.5, 3.0, 3.5, 4.0, 4.74, 5.0, 5.5 | 140 | 3 | 1,000 | 420 | growth: empirical environment, scenario; return: empirical, scenario (the register mean 4.74 is the reference) |
| L | lien gross (`lien_netting` gross), C, 10 paces | 20 | 3 | 1,000 | 60 | institutional rule (a council decision) |
| T | threshold index asset (424c), C, paces 10, 20, 30, 50, 100 | 10 | 3 | 1,000 | 30 | institutional rule (a council decision) |
| R | required-tax cut R 5 and 10% (410c), C, the same 5 paces; R 0 is arm C | 20 | 3 | 1,000 | 60 | assumption (an assumed reduction of the replaced revenue; no empirical value) |
| K | corporate burden coupling (411c, `levy_phase with_retirement`), C, the same 5 paces | 10 | 3 | 1,000 | 30 | assumption |
| Z | size-dependent fund return z 0.2, 1, 5 (413c; B0 81, g 2.5%), C, the same 5 paces | 30 | 3 | 1,000 | 90 | assumption; B0 and g are fixed at 413c's middle |
| P1 | two-phase council, coarse: `p2_f` 0.1, 0.25, 0.5, 0.75 x switch year 5, 10, 20, 40, 60 x fast pace 20, 40, 70, 100 | 160 | 2 | 500 | 160 | institutional rule (how extreme is a council judgement); a wide sweep |
| P2 | two-phase council, refine: the 40 cells (25%) chosen by a rule fixed below, 3 seeds, 1,000 paths | 40 | 3 | 1,000 | 120 | as P1 |
| **total** | | | | | **1,914** | |

At 53 s a cell-seed this is 28.2 runner-hours of cell wall; four cells at a time, **7.0 hours of wall** over four parts (a part holds up to 350 minutes), 0.30 of the four parts' 23.3 hours. The 427c approval was for 2,730 cell-seeds and 10 hours: this grid is 816 cell-seeds and 3.0 hours smaller and drops the fund-rule arms (436c) and the reverse hypotheses (435c), so condition 1 of 427c is met by a recount, not a rise. What is new against the approved list: the two extra paces beyond the grid (24 cell-seeds) and the second pace of W (the old plan had one pace at 168 cells; this one has two paces at 140 cells and a growth axis cut at 3%).

P2's refinement rule (fixed now, before any run): from P1, the 40 cells with the largest `|breach - breach of the single-phase cell at the same fast pace|` plus the six-median difference rank-summed, ties broken by the cell index; no cell is chosen for being attractive.

## The mapping, and what is not a lever
Run 10 changes nothing under `model/`; the driver `results/run10/run.py` sets cells (S2).
- **Growth W** is the external anchor of the line growth (`hl.ANCHOR[sit]`, 413c). **It is a ceiling**: above the arm's own growth (about 1.7 in a, 3.3 in b) it does nothing. So in a the cells above 1.7 are not run and read as *unknown by this lever*; S2's `[dry]` checks that W = 1.7 and W = 3.0 are identical in a. A growth above the own growth needs another switch (435c's axis).
- **Return R** is the 413c shift of the fund's mean (`wf.waterfall_fund` r + shift; the households' returns are not touched). A driver patch, labelled as such.
- **R (required-tax cut)** is `rpm.factor`, not a run 9 `eff` key; **lien gross, the two-phase control, the threshold index and z** are levers or council keys (409c, 424c, 413c, 433c). S2 maps each on its own and the `[dry]` checks that each moves a number against arm C.
- 411c's coupling ran one seed at x 10 with the plain council; 410c and 424c ran older cells (constant levy or no proactive control, x 10, one seed). Their numbers are priors, not reference values. The reference cell's breach at a, x 10 is 17.9 (411c), 15.1 (413c, unreactive) and 14.8 (run 9) in the three studies, unexplained; run 10 reports its own.
- The 412c top-up, cover switch and productivity effect are parked; 435c (growth to 6%, a fund-free cell, R to 75%) and 436c (the fund rules) are not here.

## What every cell stores
Per cell and seed: the vector of outcomes (the six and the nine replaced and kept, time to each milestone and the share of paths that never reach it, refund performance, the fund as a multiple of GDP and of the asset base at years 100, 200 and 300, revenue coverage, payer and non-payer shares); the combined-funding condition T_t + p_t F_t >= D_t per path and window with the break-even fund, the rule for p given (constant share of GDP, p = r - g; and constant real value, p = r); per-path council and shape outputs; the final schedule's parameters and the council's reactions (for 432c). The 13.8 to 15.4% legacy take is an upper bound on T and is not used as T.

## Reading rules
Seed-to-seed spread and 10, 50, 90 quantiles beside every share; sampling error shown (about 1.6 points at 50% for 1,000 paths); stochastic spread kept apart from sensitivity to an assumed parameter; an interaction is read only from cells where one lever moved. Each prediction in `predictions.md` is scored in the report, hit or miss.
