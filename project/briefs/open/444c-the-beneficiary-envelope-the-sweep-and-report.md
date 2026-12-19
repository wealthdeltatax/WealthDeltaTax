# 444: The beneficiary envelope, part 2: the sweep and the report

- **Status:** underway; agent 4; S1, S2 and S3 done (report `results/beneficiary-envelope/report.md` on `code/444c-beneficiary-envelope`, read by the guru 2026-12-19); S4 rulings below: stage 2 sensitivities, the b-own-scale test, the 54 `I1` failures; then the PR
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-18
- **Depends on:** 443c (the model update and the definition); 415c (run 10's base); 435c (R); 434c; 436c; 433c
- **Read:** `results/beneficiary-envelope/definition.md` (section 8 is the plan for this brief) and `checks.md` (443c's definition, checks and cost note); the guru's ruling G12 in the 443c brief; `results/run10/report.md`; `project/brief-suggestions.md` ("The beneficiary envelope"); `project/coverage-gaps.md`

## Goal
Map the space the author described: how much of the last three taxes the WDT can retire (rho) at what rate, while the funding is feasible, and how large and how durable the beneficiary block is across that space. The output is a map, not a solution: the viable region (breach at or near zero and the refund promise kept), the block's four time measures over it, and where both are good. The block is an outcome; the nine's completion is not a failure.

## Decisions (author, 2026-12-18)
**G12 (guru, 2026-12-18; carried from 443c):** the headline block counts refunds (position = relief minus the smoothed bill, negative when refunded); report the refunds-floored block as a labelled variant beside it and say which years and paths differ. The 3.82% (59% in the largest year) with no relief at all is a property of the definition: state it in the report.

The 443c decisions stand: rho a council parameter; the rate level and shape swept; failure = breach against the promised rho and the refund promise; the block time measures labelled, not a pass mark; R a separate costless arm; the individual the unit; a materiality sweep; no legitimacy rule yet. A range wherever the evidence gives no single value.

## Design
1. **S1: the grid and predictions (read only), then stop for the guru.** Axes: rho (0 to 1 on the last three), the schedule's rate level and shape (the 434c scales and shapes, cap lifted and labelled above 100%), pace x (run 10's), fund return (3.5, 4.74, 5.5) and growth (the situations a and b at their own anchors; no `raise`), R as an arm (0, 25, 50, 75), the materiality cut as a sweep. The cost from 443c; the predictions written before dispatch (the block against rho and rate; where it is not monotone; time to majority).
2. **S2: the driver and the run** (`[dry]`, `[run]`; the caller from the current template: branch `code/NNN*`, the tag in the concurrency group). Per-path outputs stored; three seeds.
3. **S3: the report.** The viable region (breach, refund promise) with the block's four time measures overlaid; the block's materiality version; the combined-funding condition by cell; **the open-loop map the council's legitimacy rule will be designed from** (which direction moves the block up where it is below 50%: say what the map shows, do not design the rule); the 432c items (the sensitivity to the fund return and the fund size; what in 430c's numbers is no longer comparable; no paper headline until the author chooses one).
4. **The chamber measures moved to 445c** (agent 6, author 2026-12-18): the DR pool and TP bond measures run there from the household arm's per-person net positions and do not need rho. S3 links to 445c's report; do not repeat it here.

## Touches
`results/beneficiary-envelope/` (driver, report, tables; workflow `444c beneficiary envelope`); no model change.

## Stages and session budget
S1 (stop), S2, S3; each ends with a push. S1 may start from 443c's pushed definition before 443c merges; S2 waits for the merge.

## Acceptance criteria
The viable region and the block's time measures over it, with seeds and ranges; rho = 1 at the base reproduces 443c's check; predictions scored; the unknowns named (the pace limit, the data for thresholds).

## Checks to run
`check_agent_docs.py`; `build_lane_plan.py --check`; the driver's tests.

## Guru's rulings on S1 (Q1 to Q10, 2026-12-19; S2 may start)
1. **Q1: two sets of runs, confirmed.** Full model for the funding side; the household arm's line walk for the block; one pair per cell, overlaid. The rate scale and shape are patched into the full model in the study driver (as `results/schedule-authority/run.py`), not a lever. Add a driver test that the walk's retired path (`phi`) is the one the full-model run produced at that cell, or say in the report how and by how much they differ.
2. **Q2: rate levels changed.** Keep receipts targets 5, 8 and 12% of GDP at rho = 1 in situation a (434c's `solve`, then held as rho falls; the level names a rate, not an outcome). Replace the 20% target (the base cannot yield it, so it has no solved scale) by a fourth level defined as **1.5 times the scale of the 12% level**, labelled "beyond the receipts peak in a; cap lifted": it shows what a higher rate does after receipts stop rising. Prediction 2's 20% line becomes: this level is within 2 points of the 12% level, and its receipts are not above the 12% level's. The same scales apply in b (b's peak is higher, so its levels sit lower on its own curve; say so).
3. **Q3: approved.** `proportional` and `council_logistic` (tau_m 0.9).
4. **Q4: approved.** x 10, 34, 70; no x 20. Run 10's map is the reference for other paces; say in the report that rho changes what pace means for the last three.
5. **Q5: approved.** Growth is the situation axis (a and b), one axis of two; the count is 864 cells, not 1,152. No `raise`, no W axis (435c: W trusted only to 3).
6. **Q6: approved.** Independent primary; ONS 15140 a labelled second arm on stage-2 cells only.
7. **Q7: approved, with a label.** H = 100 for stage 1. H = 300 on the three cells 443c's ruling named, plus the cells where the block never reaches 0.5 by year 100 or the retired part is incomplete. Say in the report that the second set is chosen by outcome, so its share is not a rate over all cells.
8. **Q8: approved.** R on its separate 96-run grid, never inside the core grid; labelled as a hypothesis (OA-20261218-06) in every table; the test that the block with R on equals R off; R reported as a range, with the four response types named (reporting requirements above).
9. **Q9: approved.** Materiality cuts and the lines 0.3, 0.4, 0.5 are outputs read from the stored series, not axes.
10. **Q10: approved.** Scalar in stage 1; the threshold raise (labelled lognormal, sigma 0.6; sigma swept 0.4, 0.6, 0.8 on the stage-2 cells) as a sensitivity. The HMRC table stays optional and replaces the lognormal if the author attaches it.
- **Cost and dispatch:** 864 funding cells x 3 seeds is about 38 core-hours over about 30 jobs: approved. S2 first times one cell-seed on Actions (`[dry]`) and reports the figure before `[run]`. **Stage by return:** dispatch return 4.74 across every other axis first (288 cells); read it; then 3.5 and 5.5. If the first stage shows a problem, the rest are not spent on it. The block's 288 walks are shared across the three returns. The reproduction checks in section 3 of the grid (79.93% and 436c's stored base) must pass before any `[run]`.
- The 14 predictions stand as written, with prediction 2 changed as in Q2; each is scored in S3, wrong ones as findings, not fixes.

## Guru's rulings after reading the S3 report (S4, 2026-12-19)
The report is good and stays provisional. Four things before the PR is marked ready:
1. **Stage 2 sensitivities: implement and run** (ONS pairing, the threshold sigma 0.4, 0.6, 0.8, H = 300 for the block) on the stage-2 cells only (the three H = 300 cells of 443c's ruling plus the cells where the block is under 0.5 at year 100, 23 in b), as the brief set out. Prediction 13 is scored then.
2. **The situation-b gap (20 points at year 100; predictions 9, 3, 6 wrong).** Test the obvious cause before any claim: re-solve the rate scales in b (b's own receipts at the same levels) for the 12 cells at x 34 and x 10, council and proportional, and compare the block at years 30 and 100 with the a-solved scales. Report both: "level as a rate" (a-solved) and "level as receipts" (b-solved). If the gap closes, say it is the anchor; if not, say it is not explained and what was ruled out.
3. **The 54 failed cell-seeds (`I1`).** Diagnose before anything else: run one failing cell-seed with the invariant's detail printed and say whether the driver's patch (scale above the model's rate range) or the model is at fault. If the driver: fix it and rerun the 54 cells at one return; if the model: do not fix the model in this PR; write the cause and the failing input as a bug entry in `project/agents/friction-log.md` and label the 54 cells "two seeds" in every table.
4. **Headline pointer.** The rate-level finding (a higher rate lowers the block at year 30 in 69% of cells and raises it at year 100 in 65%) goes in the report's first section as a result in its own right, labelled provisional; no rule is derived from the map (the legitimacy rule is not designed yet).
- OA-20261219-11 (tax-by-tax decomposition, the corporation-tax incidence range) is **not** added here: it is brief 448c, after this one.
- The PR is marked ready after S4; the guru merges when the author asks.

## Reporting requirements (OA-20261218-05 and -07, guru 2026-12-19)
- **Three layers, shown separately, then overlapped:** financial feasibility (refund promise, breach against the chosen rho); distributional incidence (share of individuals and of households who are net beneficiaries, the size of gains, the materiality sweep); durability (the four time measures at reference lines 30, 40 and 50%, none called a validated tipping point). The envelope is where the layers overlap; it is not a selected optimum.
- **Name:** a financial-beneficiary block, not a voting bloc and not a measure of consent.
- **Household beside individual:** keep the household result visible beside the individual one; if they differ, say why.
- **Path aggregation and censoring:** say how paths are aggregated (mean across paths, median path, pooled person-years are different questions); mark never-reached and never-sustained paths explicitly, never drop them; H = 300 on the planned cells; refunds counted and floored (443c G12) side by side.
- **Counterfactual:** state it: each person's WDT bill against the relief from the retired share, on the same incidence basis; retained shares of the last three taxes cancel in the increment unless the model changes them; say how death settlement, refunds and the heir's bill enter.
- **R:** report separately from the core block. Name the four response types the hypothesis can be (lower take-up or eligibility as disposable income rises; lower need through earnings or savings; support that does not respond; offsetting take-up elsewhere). The EITC and in-work-benefit literature (OA-20261218-07) is the starting precedent and does not validate the size; the Finnish experiment shows a small response is possible.

## Out of scope
The council's legitimacy rule; a paper headline; spouse transfers and defined-benefit schemes; political and practical implementation.

## R is a behavioural-feedback hypothesis (author clarification, 2026-12-18; OA-20261218-06)
R is not an exogenous spending cut and not a free saving. The hypothesis: lower-income households face a lower tax burden under the WDT; their disposable income rises; their need for state support falls; support spending therefore falls as a consequence of the tax relief. "Costless" describes the accounting (no separate cost is imposed on top of the tax change), not an empirical claim. Keep the R arm separate from the core results and labelled as this hypothesis. The driver wrapper (an exogenous ramp of size R) stays as the first, simple form; the report states that the real mapping from relief to reduced support (which support responds, the lag, which households, and whether it reaches expenditure) is untested and is the next question, and the R size is swept as a range, never one value.
