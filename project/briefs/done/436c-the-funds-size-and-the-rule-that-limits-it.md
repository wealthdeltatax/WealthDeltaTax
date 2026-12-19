# 436: The fund's size and the rule that limits it

- **Status:** done; PR 254 merged and retired 2026-12-18
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-17
- **Depends on:** 336c; 360c; 361c; 391c; 426c; 431c; 433c
- **Read:** `model-specs/fund-cap.md`; `results/fund-cap/`, `results/fund-cap-trace/report.md`; `results/headline/run9-report.md` (the 391c cap arms); `results/fund-size-rule/report.md` and `report_s3b.md` (426c); `results/architecture/report.md` and `model-specs/refund-architecture.md` (431c); `model-specs/pension-lien-default` is not a file: see `results/pension-lien-default/base-tables.md` (433c)

## Goal
The fund's size is the author's main worry: the year-100 median is 4 to 16 times GDP (2.0 to 32 cell by cell) at x 10 to 70, compounding, above the endowment identity (about 1.9 to 3.4 times GDP), and by year 300 it is not physical. Four studies limited it by a rule: the cap (336c, 391c; 360c and 361c its trace), 426c's actuarial rule (failed: it releases early surplus and cannot rebuild), and 431c's gate (retention m 0, 0.25, 0.5 gives 4.5, 5.9, 8.4 times GDP at x 34, bought with more paths that never finish the nine). No one study ran them side by side. **Which rule, if any, brings the fund near what the gap needs without breaching or stalling the replacement, and what does each cost?** Which rule is a council decision; the model shows each.

## Decisions (author, 2026-12-17)
Run the rules side by side and against the endowment identity. The fund is reported as a multiple of GDP and of the asset base in every cell.

## Design
1. **S1: the inventory and the grid (read only).** What each rule's lever is and its default (`fund_cap_gdp` and its release modes `replace`, `replace_safe`, `rebate`; the 431c gate's tolerance, retention and commitment; architecture A, B or C; 426c's `fund_size_rule` and `commit_basis`); which combinations are legal; the endowment identity as the model computes it; the cost of the grid. Stop for the guru's approval before S2.
2. **S2: the arms**, on the same paths (situations a and b; paces x 10, 34, 70; the proactive council lag 1; fund return 3.5, 4.74, 5.5% since the fund's size depends on r - g; the pension lien at its default; three seeds, 1,000 paths):
   - **Uncapped** (the reference);
   - **the GDP-form cap** at 3, 5 and 10 times GDP, release `replace` (and `replace_safe` at 5);
   - **the gate** at tolerance 1.00, 0.90, 0.75, retention 0, 0.25, 0.5, commitment `step` and `completion` (architectures A, B and C as one gated arm unless S1 finds a reason to separate them: 431c found them nearly equal);
   - **426c's rule** as built, a reference cell only;
   - **cap with gate** at one cell, to show the interaction.
3. **S3: the run** (Actions; `[dry]` then `[run]`), predictions written first.
4. **S4: the report.** Per arm and cell: the fund at years 50, 100 and 300 as a multiple of GDP and of the asset base (listed equity about 40 times GDP, 413c), against the endowment identity; breach; years to six and nine; the share of paths that never finish the nine; years the gate is shut; reversals; the cap's release and what it buys (years saved); unpaid refunds and the Treasury claim. Say which settings bring the fund within a stated multiple of the identity without breaching, and which stall the nine.

## Report contract (OpenAI OA-20261217-01, -04; author 2026-12-17)
The report is a map of conditional viability, not a search for a preferred setting; no value is presented as the model's choice. It must contain:
1. **Viability as a vector, never one pass or fail:** the six replaced and kept; the nine replaced and kept; time to each milestone and the share of paths that never reach it; refund performance (unpaid or backstopped claims); the fund as a multiple of GDP and of the asset base; revenue coverage and the residual; who pays (payer and non-payer shares). A cell may pass one and fail another; say which.
2. **Boundaries and regions**, not only cells: where each outcome changes from sustained to unsustained, across the fund rules and their settings; show an irregular or non-monotonic boundary as it is; **a region outside the simulated grid is unknown, not failed or passed.**
3. **Interactions visible:** compare with the other axes held constant; do not read a general effect from a comparison where several levers moved.
4. **Uncertainty:** seed-to-seed spread and path distributions (quantiles and tails), sampling uncertainty on the breach and completion shares; stochastic uncertainty kept apart from sensitivity to an assumed parameter.
5. **Every axis labelled** as an empirical input, a model assumption, an institutional rule, or a counterfactual; a viable region is not a forecast and its points are not equally likely.
6. **The combined-funding condition** reported per path and window: T_t + p_t F_t >= D_t, with T the net WDT flow genuinely available (the reconciled flow ledger, after refunds and refund liabilities, reserve and stress-capital additions, costs, backstop repayments and amounts already allocated by the waterfall, nothing subtracted twice) and p the sustainable distribution rate (give the rule used: constant share of GDP, p = r - g; or constant real value, p = r); T_t/GDP and its parts, p_t F_t/GDP, D_t/GDP, the break-even F_t = max(D_t - T_t, 0)/p_t beside the actual fund. **The legacy arm's 13.8 to 15.4% take is an upper bound on T, not a spendable flow; it is not used as T.**
7. **Horizons:** the fund, the nine and the six reported at years **100, 200 and 300**, so a reader sees the cut-offs.
8. **A claim table** for the findings: claim, metric, conditions and range, result range, counterexamples and failure region, source report and table, limits; every tested scenario kept, the unattractive ones too.

**Scale context (OA-20261217-05, -06):** report the fund also against the observed sovereign funds (Norway's GPFG about 3.8 times GDP at the end of 2025, Kuwait about 6.4; the 2012 WTO snapshot 0.75 to 2.09; cite and check the sources) and against the identity that a fund of 1,000 times GDP over 300 years needs only about 0.77 points of net return above growth [CORRECTED 2026-12-19 by 416r: 1000^(1/300)-1 is 2.33% a year, so about 2.3 points, not 0.77; the note's arithmetic was wrong] (the size comes from the horizon and a small margin, not an extreme return). Context only; it does not show a fund of any size is feasible.

## Touches
`results/fund-rules/` (new: driver, report, tables, workflow `436c fund rules`); no model change.

## Stages and session budget
- S1: inventory and grid. Checkpoint: pushed; the guru approves before S2.
- S2 and S3: the arms and the run. Checkpoint: pushed.
- S4: the report. Checkpoint: pushed.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
The state of `main` after 427c. Early check: the uncapped cell reproduces 433c S4's lien-on base and 431c's fund figures (4 to 16 times GDP) with all rules off; stop and ask on any difference.

## Acceptance criteria
Every rule is reported on the same paths with the fund against GDP, the asset base and the identity; the report names the settings that hold the fund near the identity without breaching, and what each costs in time and in never-finished paths; no default is chosen.

## Checks to run
The driver's test, `check_agent_docs.py`, `build_lane_plan.py --check`, `test_budget.py` on the pull request; the run on Actions.

## Out of scope
Choosing a rule (a council decision); a new rule (a later brief if this shows a gap); backstop credibility; changing a default; political and practical implementation.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/436c.md`.
