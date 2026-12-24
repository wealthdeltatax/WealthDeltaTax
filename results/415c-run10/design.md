# Run 10 (415c S1): the design, counted

Agent 6, 2026-12-18, from the 415c brief as trimmed on 2026-12-17 (the fund's rules are 436c, the reverse hypotheses 435c), the 427c plan (`results/427c-pre-run-10/plan.md`, measured cost) and the arm settings read out of the 408c to 413c, 424c reports. Nothing here is a choice of the model: every axis is a map axis with a label, and a region outside the grid is unknown, not failed or passed.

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
| W | growth x fund return, C, x 20 and 50: a W 0.5, 1.0, 1.1 (the default), 1.5, 2.0, 3.0; b W 0.5, 1.0, 1.5, 2.1 (the default), 2.5, 3.0; R 2.5, 3.0, 3.5, 4.0, 4.74, 5.0, 5.5 | 168 | 3 | 1,000 | 504 | growth: empirical environment, scenario; return: empirical, scenario (the register mean 4.74 is the reference) |
| L | lien gross (`lien_netting` gross), C, 10 paces | 20 | 3 | 1,000 | 60 | institutional rule (a council decision) |
| T | threshold index asset (424c), C, paces 10, 20, 30, 50, 100 | 10 | 3 | 1,000 | 30 | institutional rule (a council decision) |
| R | required-tax cut R 5 and 10% (410c), C, the same 5 paces; R 0 is arm C | 20 | 3 | 1,000 | 60 | assumption (an assumed reduction of the replaced revenue; no empirical value) |
| K | corporate burden coupling (411c, `levy_phase with_retirement`) and its matched control (the phase fixed), both on 411c's central holder rows, C, the same 5 paces | 20 | 3 | 1,000 | 60 | assumption |
| Z | size-dependent fund return z 0.2, 1, 5 (413c; B0 81, g 2.5%), C, the same 5 paces | 30 | 3 | 1,000 | 90 | assumption; B0 and g are fixed at 413c's middle |
| P1 | two-phase council, coarse: `p2_f` 0.1, 0.25, 0.5, 0.75 x switch year 5, 10, 20, 40, 60 x fast pace 20, 40, 70, 100 | 160 | 2 | 500 | 160 | institutional rule (how extreme is a council judgement); a wide sweep |
| P2 | two-phase council, refine: the 40 cells (25%) chosen by a rule fixed below, 3 seeds, 1,000 paths | 40 | 3 | 1,000 | 120 | as P1 |
| **total** | | | | | **2,028** | |

At 53 s a cell-seed this is 29.9 runner-hours of cell wall, 7.5 hours with four cells at a time. The coarse run is 1,908 cell-seeds in four parts of 105 minutes each (four runners at once, the cap 350 minutes); P2's 120 are a second dispatch of about 27 minutes after the coarse sweep is read. The 427c approval was 2,730 cell-seeds and 10 hours: this grid is 702 cell-seeds smaller and drops the fund-rule arms (436c) and the reverse hypotheses (435c). What is new against the approved list: the two extra paces beyond the grid (24 cell-seeds), a second pace for the growth by return arm (504 cell-seeds at 168 cells and two paces, against 504 at 168 cells and one pace in the old plan: the same size), and K's matched control (30). (An earlier version of this file said 1,914; the coupling arm needs its fixed-phase control, and the growth axis in a is 0.5 to 3.0 with the ceiling measured, so the count is 2,028.)

P2's refinement rule (fixed now, before any run; `results/415c-run10/select_p2.py`): from P1, every cell is ranked by `|breach share - that of arm C at the same situation and pace|` and by `|six median - that of arm C|` on the same two seeds; the 40 cells with the smallest rank sum are refined (the largest distances), ties by the cell's order in the sweep; no cell is chosen for being attractive. P2 runs as a second dispatch from `results/415c-run10/p2_cells.json`.

## The mapping, and what is not a lever
Run 10 changes nothing under `model/`; the driver `results/415c-run10/run.py` sets cells (S2; `--plan` prints the job list and weights).
- **Growth W** is the external anchor of the line growth (`hl.ANCHOR[sit]`, 413c); the default is 1.1 in a and 2.1 in b, and the reference cell of the growth by return arm is that default at R 4.74 (it must equal arm C, checked). **It is a ceiling**: above the arm's own growth it does nothing (413c: about 1.7 in a, 3.3 in b). A 60-path probe found a's ceiling between 2.0 and 2.5 and b's above 3.5, so the `[dry]` measures it at full size (`ceiling_*_rel_diff_to_W5` in `meta.json`); in a, W 3.0 is then the ceiling cell and the region above is unknown, not failed or passed. A growth above the ceiling needs another switch (435c's axis).
- **Return R** (the fund's mean return, 2.5 to 5.5%) is the 413c shift of the fund's mean (`wf.waterfall_fund` r + shift; the households' returns are not touched). A driver patch, labelled as such.
- **R (required-tax cut)** is `rpm.factor`, not a run 9 `eff` key; **lien gross, the two-phase control, the threshold index and z** are levers or council keys (409c, 424c, 413c, 433c). S2 maps each on its own and the `[dry]` checks that each moves a number against arm C.
- 411c's coupling ran one seed at x 10 with the plain council; 410c and 424c ran older cells (constant levy or no proactive control, x 10, one seed). Their numbers are priors, not reference values. The reference cell's breach at a, x 10 is 17.9 (411c), 15.1 (413c, unreactive) and 14.8 (run 9) in the three studies, unexplained; run 10 reports its own.
- The 412c top-up, cover switch and productivity effect are parked; 435c (growth to 6%, a fund-free cell, R to 75%) and 436c (the fund rules) are not here.

- **R (required-tax cut)** is 410c's factor on the replaced revenue: channel `single` (weight 1), ramped over 20 years, no administration cost; R 0 is arm C. **K** is 411c's `couple` of corporation tax and business rates on the central holder rows (15%, ratio 2, 50%, 41.2%), with the fixed-phase twin as the control; arm C's own holder rows differ, so K is read against its twin, not against C. **Z** uses B0 81 and g 2.5% (413c's middle). The fund-to-asset-base ratio reported in every row uses the same assumed base (B0 81, g 2.5%): an assumption, not a measurement.
- **Payer shares** (the household bill by decile) come from the model's extract, which costs about two thirds of a cell; they are taken on arms U and C at paces 10, 30 and 100 only. The other cells report no payer shares: the contract's "who pays" is answered at those paces.
- **Not stored per path:** the paths' full per-year series; the per-path arrays (the six and nine times, the fund multiple and the retained fractions at years 100, 200 and 300, the maximum gap, the council's level at years 50 to 300, its number of changes and years at each level, and the retained fraction of each tax at years 100, 200 and 300 as the final schedule's state) are in each job's `.npz` in the artifact.

## What every cell stores
Per cell and seed: the vector of outcomes (the six and the nine replaced and kept, time to each milestone and the share of paths that never reach it, refund performance, the fund as a multiple of GDP and of the asset base at years 100, 200 and 300, revenue coverage, payer and non-payer shares); the combined-funding condition T_t + p_t F_t >= D_t per path and window with the break-even fund, the rule for p given (constant share of GDP, p = r - g; and constant real value, p = r); per-path council and shape outputs; the final schedule's parameters and the council's reactions (for 432c). The 13.8 to 15.4% legacy take is an upper bound on T and is not used as T.

## Reading rules
Seed-to-seed spread and 10, 50, 90 quantiles beside every share; sampling error shown (about 1.6 points at 50% for 1,000 paths); stochastic spread kept apart from sensitivity to an assumed parameter; an interaction is read only from cells where one lever moved. Each prediction in `predictions.md` is scored in the report, hit or miss.

## The dry run (run 50243883412, commit 646ba8d3, 1,000 paths, 300 years, 4 cells at a time on a 4-core runner)
27 jobs, none failed, 367 s. Timing a cell-seed: 52 to 55 s for every arm kind (G chunk 53, U 52, C 52, W 53, L 54, T 53, R 53, K 53, Z 53, P1 53.5). **The household arm** (the model's extract for the payer shares) 89 s, 36 s (69%) over a plain cell: 36 jobs (arms U and C, paces 10, 30 and 100) add about 22 runner-minutes, 5 minutes to a part; the plan stands at about 105 minutes a part. Equalities: R at the register mean equals arm C exactly (0.0); W at the default equals arm C (relative 1.4e-13). **The growth ceiling is not sharp:** relative difference of a W row to W 5.0 in a: W 1.7 7.5, 2.0 3.1, 2.5 0.098, 3.0 1.1e-4; in b: W 2.1 19.8, 3.0 4.3, 3.3 2.2, 3.5 0.68, 4.0 0.053. So in a the anchor stops mattering near W 3.0 (the grid's last cell) and in b it still moves the numbers beyond W 4.0: b's grid to 3.0 is inside the active range, and what lies above 3.0 in b is unknown. The payer share is one number a path (the columns of the ten deciles are equal in the extract), so it is reported once.

## What the coarse run (run 50245027398, commit 6e4012cb) changed
2,044 of 2,068 jobs ran. The 24 that failed are all of arm B: the model's replacement spec accepts a pace x in (0, 1] (`replacement` range check: "x 1.25 ... each in (0, 1]"), so x 125 and 150 cannot be run without changing the model, which run 10 does not do. **The pace axis therefore ends at 100; "a few cells to about 150" in the brief is outside the model's domain and is reported as unknown, not as failed or passed.** My `[dry]` did not include arm B, and `--plan` does not range-check, so I found it in the run; the other 2,044 rows are unaffected. Counted cell-seeds actually run: 1,908 - 24 = 1,884 in the coarse run, then P2's 120 (cells in `p2_cells.json`, chosen by `select_p2.py` from the coarse sweep by the rule above; the table is `p2_selection.md`).
