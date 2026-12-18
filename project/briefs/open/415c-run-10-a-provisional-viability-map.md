# 415: Run 10 (provisional): a viability map

- **Status:** review once P2 is read; the coarse map is reported (`results/run10/report.md`, PR 251 draft); rulings of 2026-12-18 in the section below; P2 run 50288302499 still unread
- **Agent:** 6
- **Needs:** 408c, 409c, 410c, 411c, 412c, 413c, 414w, 421c, 423c, 424c, 425c, 426c, 431c, 433c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-14
- **Depends on:** 392c; 399c; 400c; 408c to 413c; 425c; 426c; 431c; 433c
- **Read:** The reports of 408c to 413c; `results/headline/run9-report.md`; `project/next-phase.md`

## Goal
One full run of the viability map, on the levers and findings of the briefs before it. Provisional: axes and arms are the list below, and the author will add more before release. No rush (author, 2026-12-14).

## Design (provisional)
- Pace x to 100, with a few cells beyond (to about 150) so the upper end is implausible or a constant failure and shows the boundary of the investigation (author, 2026-12-15).
- Continuous wealth-growth axis 0.5 to 3% and fund-return axis 2.5 to 5.5%, with the size-dependent return (413c) as an option.
- Proactive council (lag 1); rate only rises (399c); the 400c front schedule; levy size and threshold.
- The 409c two-phase council, the 410c required-tax reduction (assumed, with a zero arm; R to 10% here, the larger cuts are 435c), the 411c corporate burden arm as arms; the 412c top-up, the cover switch and the productivity effect are parked (`project/parked-levers.md`); the pension lien (425c, 433c) in every arm, **on by default since 2026-12-17**, with `lien_netting` net (default) and gross as a labelled arm (a council decision; gross collects about £16 to 35bn a year more and leaves the order of the findings unchanged, 433c S4). The fund's rules (the GDP-form cap, 431c's gate and 426c's rule) are studied in 436c, not here: run 10 uses the uncapped fund.
- The two-phase council as a wide sweep: the cap `p2_f` 0.1 to 0.75, the switch year 5 to 60, the fast-phase pace x 20 to 100; coarse first (two seeds, 500 paths), then refined where it matters. How extreme is a council judgement; a wide sweep is a better start than none (author, 2026-12-15).
- Three seeds for every arm (author, 2026-12-15); the per-path council and shape outputs stored, so "which paths" can be answered (408c; author, 2026-12-15); the arms on the post-389c base (212 and 184 at the neutral cell), not the 268c counts.
- Axes ruled by the author (2026-12-15): add all of these as labelled arms: the threshold indexation switch (lever in 424c; GDP per head, as now, against asset values; both shown, labelled: which one is a council decision, not the model's), the 410c required-tax cut R (zero, 5, 10), the 411c corporate coupling, the 413c size-dependent return (z 0.2, 1, 5). The 409c two-phase arm is added when its sweep is read.
- Report breach, years to six, years to nine and payers, for each, with the predictions written before dispatch (the 392c pattern: predictions file, `[dry]`, then `[run]`, tolerance 1e-8 relative).

## Moved to their own briefs (2026-12-17)
The fund's size and the rule that limits it (the GDP-form cap, 431c's gate, 426c as a reference) is **436c**; the two reverse hypotheses (the wealth growth needed without the fund's return, with the growth axis to about 6% and the fund-free cell; and the required-tax cut R to 75% with the implied spending-growth gap) are **435c**. This brief keeps the core map. Run 10 reports the fund as a multiple of GDP in every cell, on the uncapped fund; 437w brings the results together.

## Findings since 2026-12-14 that this design reads (guru, 2026-12-17; to be updated again when 428c and 427c are done)
- **The fund** (431c): the year-100 median is about 4 to 16 times GDP (2.0 to 32 cell by cell) at x 10 to 70, compounding, above the endowment identity (about 1.9 to 3.4 times GDP); the largest backstop claim is 0.19% of GDP; the gate waits instead of failing (at x 34 the six take a median 46 years, the nine are never replaced on 13% of paths). Report the fund as a multiple of GDP and of the asset base in every cell, not only breach.
- **The lien** (433c): on by default; receipts +32% at x 10, breach down 0 to 2 points; the lien stock reaches 28.7% of GDP (a) and 61.6% (b) by year 100.
- **Tolerant zone** (428c S2, provisional): understating is self-defeating for the richest; the zone is narrow for them and wide for the deciles; this is a separate population run (428c S3), not a run 10 axis.
- **The majority block** (430c, 434c): 430c is a legacy-arm cross-section; the block is rebuilt on the household arm in 434c and finally in 434c S5a after run 10, from run 10's schedule and council reactions. Run 10 must therefore **store the final schedule's parameters and the council's reactions per cell** so 432c can read them.
- **A reading of base counts:** with the lien on, the neutral counts and the 423c cells are the lien-off numbers (212/2 a, 184/0 b; 15.1%, 0.5%); the lien-on reference is 433c S4 (`results/pension-lien-default/base-tables.md`); 427c reproduces both.

## Report contract (OpenAI OA-20261217-01, -04; author 2026-12-17)
The report is a map of conditional viability, not a search for a preferred setting; no value is presented as the model's choice. It must contain:
1. **Viability as a vector, never one pass or fail:** the six replaced and kept; the nine replaced and kept; time to each milestone and the share of paths that never reach it; refund performance (unpaid or backstopped claims); the fund as a multiple of GDP and of the asset base; revenue coverage and the residual; who pays (payer and non-payer shares). A cell may pass one and fail another; say which.
2. **Boundaries and regions**, not only cells: where each outcome changes from sustained to unsustained, across the axes of this brief; show an irregular or non-monotonic boundary as it is; **a region outside the simulated grid is unknown, not failed or passed.**
3. **Interactions visible:** compare with the other axes held constant; do not read a general effect from a comparison where several levers moved.
4. **Uncertainty:** seed-to-seed spread and path distributions (quantiles and tails), sampling uncertainty on the breach and completion shares; stochastic uncertainty kept apart from sensitivity to an assumed parameter.
5. **Every axis labelled** as an empirical input, a model assumption, an institutional rule, or a counterfactual; a viable region is not a forecast and its points are not equally likely.
6. **The combined-funding condition** reported per path and window: T_t + p_t F_t >= D_t, with T the net WDT flow genuinely available (the reconciled flow ledger, after refunds and refund liabilities, reserve and stress-capital additions, costs, backstop repayments and amounts already allocated by the waterfall, nothing subtracted twice) and p the sustainable distribution rate (give the rule used: constant share of GDP, p = r - g; or constant real value, p = r); T_t/GDP and its parts, p_t F_t/GDP, D_t/GDP, the break-even F_t = max(D_t - T_t, 0)/p_t beside the actual fund. **The legacy arm's 13.8 to 15.4% take is an upper bound on T, not a spendable flow; it is not used as T.**
7. **Horizons:** the fund, the nine and the six reported at years **100, 200 and 300**, so a reader sees the cut-offs.
8. **A claim table** for the findings: claim, metric, conditions and range, result range, counterexamples and failure region, source report and table, limits; every tested scenario kept, the unattractive ones too.

## Touches
`results/headline/` pattern (new `results/run10/`); a workflow caller named `415c run 10 viability map`.

## Stages and session budget
- S1: the design and predictions, ruled by the author. Checkpoint: pushed.
- S2: `[dry]`, then `[run]`. Checkpoint: report pushed.

## Acceptance criteria
Every arm has its prediction scored in the report; the map names where the model's conclusions hold and where they fail.

## Checks to run
`standard-checks`; the dry run; the full run on Actions.

## Out of scope
Papers; political and practical implementation.

## Open questions
None open on axes (ruled 2026-12-15); the threshold indexation switch needs a lever if none exists (check `threshold.py` first).

## Implementation notes
Progress and change reports: `project/progress/415c.md` (the agent's file, 407c).

- **Workflow (guru, 2026-12-17):** write run 10's caller from the updated `project/github/study-caller.yml.template` (branch pattern `code/NNN*`; the tag is in the concurrency group, so the commit that records a run id cannot replace a queued study run).

## Guru and author rulings after the coarse report (2026-12-18)
- **Pace above 100 is not defined, not unknown.** x is a share of the nine retired a year and the model accepts x up to 100%; 100 is full retirement at once. No model change. Drop arm B (pace 125 and 150) from the grid and the claims; the pace axis is 5 to 100. Say so in the report in place of "unknown".
- **The unexplained breach results are handed to 435c** (S5 there): the non-monotone dip at growth 2.0 (a, x 20, R 2.5) and the lower breach at lower growth, which contradicted prediction. Do not trace them here; list them as open with that handoff.
- **P2** (the two-phase refinement) is read before the report is final; then PR 251 to ready, a push only if a check fails.
- The report's claim that breach alone overstates viability (the nine fail to complete in 22 to 39% of a paths with breach at most 1%) is kept as a headline for 437w.
