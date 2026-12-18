# 435: What carries the nine: the two reverse hypotheses

- **Status:** review; S1 to S5 done (PR 252 draft; S5 report `results/carries-the-nine/s5-report.md`); S5 accepted by the guru 2026-12-18; the agent marks PR 252 ready and fixes the two items below; the author asks for the merge; Mode: Automated
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-17
- **Depends on:** 410c; 415c (the grid's driver pattern); 430c; 434c; 431c
- **Read:** `results/headline/run.py` and `arms9.py` (the run 9 driver); `model-specs/endowment-identity` is not a file: the identity is in `results/fund-size/report.md` and 431c's report (section 4); `results/ldw-majority/report.md` (the gains base, 430c); `model-specs/limitations.md`; `project/parked-levers.md` (410c)

## Goal
Two questions the author asked on 2026-12-17, each the reverse of a feasibility claim:
1. **How much growth in private wealth, in proportion to GDP, is needed for the WDT to be viable without the fund's return?** The endowment identity gives a first bound: wealth growth >= D / (rate x wealth / GDP). Guru's rough figures (wealth about 3.7 times GDP, from earlier work, not verified here): the six need about 2.3% a year of real wealth growth at a 90% rate and 4.2% at 50%; the nine about 9.3% and 17%. Expected reading, to be tested: the six are covered by the take at plausible growth; the nine are not at any plausible growth, so the nine need the fund's return.
2. **How much slower than GDP must the spending that the nine fund grow for the nine to be sustainable on WDT revenue alone?** The 410c required-tax cut R is the same lever. Guru's rough figures: the WDT's take at the legacy arm's cap is 13.8 to 15.4% of GDP against the nine's 31.13%, so R is about 51 to 56% at the cap and about 75% at a mid rate; halving the nine's share over 50 years is about 1.4% a year slower than GDP, over 100 years about 0.7%.
**Correction (OA-20261217-04):** the guru's R figures use the legacy arm's 13.8 to 15.4% cap take as if it were the WDT's sustainable take; it is an upper bound on the spendable take, so those R values are lower bounds. The household arm's time-varying net T replaces them. Both ask how much of the nine the WDT can carry. The model measures; it does not judge whether a growth or a spending path is achievable (political and practical).

## Decisions (author, 2026-12-17)
Test both as labelled counterfactuals. The wealth-growth axis is extended to about 6%; a fund-free cell has the fund return equal to GDP growth (r - g = 0); R is extended to 0, 5, 10, 25, 50 and 75%. Model focus only.

## Design
1. **S1: the definitions and the check (read only).** (a) The identity as the model computes it: D, the take, wealth over GDP, the rate, in the model's own terms and where each is read; say how the guru's rough figures differ. (b) Confirm that R applies cleanly to the nine on the household arm (410c's study was on the six; 412c parked R on the six). (c) Where wealth growth is a lever (the situations a and b are 1.1 and 2.1 points over GDP; 415c's continuous axis 0.5 to 3%) and what extending it to 6% needs. (d) The cells and the cost. Stop for the guru's approval before S2.
2. **S2: the cells.** Wealth growth over GDP 0.5 to 6% (about 8 values) by fund return 2.5, 3.5, 4.74, 5.5% (and the fund-free cell r = GDP growth); R at 0, 5, 10, 25, 50, 75%; paces x 10, 34, 70; the proactive council (lag 1); the pension lien at its default (on); three seeds, 1,000 paths. A coarse pass first (two seeds, 500 paths), then refined where the boundary lies.
3. **S3: the run** (Actions; `[dry]` then `[run]`), predictions written first (the 392c pattern).
4. **S4: the report.** For each cell: breach, years to six and nine, the share of D the take covers, and the fund as a multiple of GDP; the required growth from the identity beside the growth the cell has; the **viable boundary** on the growth by return grid (the growth needed at each return); for R, whether the WDT alone is sustainable, the share of D covered, and the implied annual spending-growth gap over 50 and 100 years, (1 - R) = (1 - s) to the power of the years. Say whether the six are self-funding at plausible growth and whether the nine are not, and cite a source for the growth considered plausible (long-run real returns and household wealth growth; do not use memory).

## Report contract (OpenAI OA-20261217-01, -04; author 2026-12-17)
The report is a map of conditional viability, not a search for a preferred setting; no value is presented as the model's choice. It must contain:
1. **Viability as a vector, never one pass or fail:** the six replaced and kept; the nine replaced and kept; time to each milestone and the share of paths that never reach it; refund performance (unpaid or backstopped claims); the fund as a multiple of GDP and of the asset base; revenue coverage and the residual; who pays (payer and non-payer shares). A cell may pass one and fail another; say which.
2. **Boundaries and regions**, not only cells: where each outcome changes from sustained to unsustained, across the growth by return grid and the R axis; show an irregular or non-monotonic boundary as it is; **a region outside the simulated grid is unknown, not failed or passed.**
3. **Interactions visible:** compare with the other axes held constant; do not read a general effect from a comparison where several levers moved.
4. **Uncertainty:** seed-to-seed spread and path distributions (quantiles and tails), sampling uncertainty on the breach and completion shares; stochastic uncertainty kept apart from sensitivity to an assumed parameter.
5. **Every axis labelled** as an empirical input, a model assumption, an institutional rule, or a counterfactual; a viable region is not a forecast and its points are not equally likely.
6. **The combined-funding condition** reported per path and window: T_t + p_t F_t >= D_t, with T the net WDT flow genuinely available (the reconciled flow ledger, after refunds and refund liabilities, reserve and stress-capital additions, costs, backstop repayments and amounts already allocated by the waterfall, nothing subtracted twice) and p the sustainable distribution rate (give the rule used: constant share of GDP, p = r - g; or constant real value, p = r); T_t/GDP and its parts, p_t F_t/GDP, D_t/GDP, the break-even F_t = max(D_t - T_t, 0)/p_t beside the actual fund. **The legacy arm's 13.8 to 15.4% take is an upper bound on T, not a spendable flow; it is not used as T.**
7. **Horizons:** the fund, the nine and the six reported at years **100, 200 and 300**, so a reader sees the cut-offs.
8. **A claim table** for the findings: claim, metric, conditions and range, result range, counterexamples and failure region, source report and table, limits; every tested scenario kept, the unattractive ones too.

## Touches
`results/carries-the-nine/` (new: driver, report, tables, workflow `435c carries the nine`); no model change unless S1 finds R needs one (then stop and ask).

## Stages and session budget
- S1: definitions and check. Checkpoint: pushed; the guru approves before S2.
- S2 and S3: the cells and the run. Checkpoint: pushed.
- S4: the report. Checkpoint: pushed.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
The state of `main` after 427c. Early check: 427c's lien-on base cell reproduces with R 0 and the standard growth and return; stop and ask on any difference.

## Acceptance criteria
The viable boundary on growth by return is found or its absence explained; the identity's required growth is reported beside every cell; R to 75% is reported with the implied growth gap; the guru's rough figures are replaced by the model's own; every external figure is cited; no policy is chosen.

## Checks to run
The driver's test, `check_agent_docs.py`, `build_lane_plan.py --check`, `test_budget.py` on the pull request; the run on Actions.

## Out of scope
Judging whether a spending path or a growth rate is achievable; changing a default; the fund rule (436c); political and practical implementation.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/435c.md`.

## S5: trace the breach that does not fall with growth (author and guru, 2026-12-18)
Two results contradict the predictions and have no traced mechanism: in 435c the model's breach share **rises** with W under `line_anchor: raise` (a 1.5% at W 0.5 to 15.4% at W 6; b 0.7 to 16.1%; cells 11 to 42% at W 6, fund small or absent); in run 10 (415c) breach is **non-monotone in growth** at the default anchor (a, x 20, fund return 2.5%: 1.6, 9.5, 11.3, 13.4, 8.1, 13.7% for W 0.5 to 3.0; seed range 0.2 to 1 point) and a lower growth **lowers** breach. Do not quote the growth axis above about 4 points until this is traced. Scope: model behaviour only.
1. **Inventory and hypotheses (read only), then stop for the guru.** What breach measures (unmet replacement above 0.01% of GDP in some year; 0.01 percent, 288c's tier); the terms that move with growth (the take T, the replacement D, the fund's draw); how `raise` scales the realised class gain (the untested suspect: shocks scaled with the mean, so a fall is amplified by mu); the cells and paths to trace (435c W 6 fund-free x 10 a; 415c a x 20 R 2.5 W 2.0 against 1.5 and 3.0).
2. **The trace** (small, paired, 3 seeds): for the chosen cells, per year, the take, D, the fund draw, the realised class gain and mu, the year and path of each breach; the first breach year against the return path. Decompose the breach: how many paths breach because a negative return year is amplified, how many because the take is below D in the transition. A paired variant that scales **the mean only** (a labelled switch, off by default, for diagnosis only; a model change needs the guru's approval before it is kept) to confirm or reject the suspect.
3. **The report:** the mechanism, in one paragraph each for the two results; whether the 435c growth axis is trusted above 4 or labelled; whether run 10's dip is noise, a mechanism or a defect; a statement the papers can carry. If a defect is found, say where in the code and stop for the guru.
No default moves. The brief stays open until S5 reports.

### Guru's rulings on S5 step 1 (2026-12-18; step 2 may start)
`results/carries-the-nine/s5-inventory.md` is approved; the five hypotheses H1 to H5 and the cells A and B stand.
1. **415c's cell.** Its driver is on `origin/code/415c-run10-design` (`results/run10/run.py`; `git fetch` and read it; PR 251). The cell is arm C: the proactive council at lag 1, the pension-gain lien on (net), the uncapped fund, a x 20, fund return 2.5%, `external` at the growth W; a's grid is W 0.5, 1.0, 1.1, 1.5, 2.0, 3.0 (breach 1.6, 9.5, 11.3, 13.4, 8.1, 13.7%), so **the dip is at W 2.0**; trace 2.0 against 1.5 and 3.0 as proposed. Use the run 10 job function if it can be imported, else rebuild from your driver and say so.
2. **The diagnostic switch:** the driver wrapper of `arm._year`, no model change; nothing is kept in the model. If the trace shows a defect, stop and tell the guru before proposing a fix.
3. **The breach unit is 0.01% of GDP** (corrected above; my S5 text said 1%).
Step 2, then step 3 (the report). The brief stays open until S5 reports.

### Guru's rulings on S5 (2026-12-18)
`results/carries-the-nine/s5-report.md` is accepted. What it establishes: **the breach that rises with growth is a late-horizon event** (first breach in years 101 to 300; at most 1.2% by year 100 in every cell), not the scaling of shocks (H1 rejected: a mean-only variant breaches as often or more); with more growth the replacement D grows to 19 to 23% of GDP by year 300 and the lumpy take must meet it; 415c's lower breach at lower growth follows the same item. **Two results stay unexplained and are not claimed:** the sign of scaled against kept at W 6 and at W 1.0 to 1.5 (paired difference about 1.3 standard errors), and why the fund's buffer is larger at W 2.0 (the 415c dip). Limits stand (200 paths, 3 seeds).
- **H5 (class gain below -100%):** not a defect of any default or `external` cell: it needs `raise` at mu above about 3.3 (W above about 4), a labelled counterfactual. **Ruling: no fix.** Record it as a limit: ledger N35 now says W above about 4 is outside the supported range, shown for the record only. Add one sentence to `report.md` and `s5-report.md` saying so.
- **The growth axis:** trusted only to W 3 with the label "wealth over GDP of the order of 10^3 at year 300"; above that, only the year-100 reading and nothing about the sign of growth's effect on the breach. The statement for the papers in `s5-report.md` is approved as written.
- **Headline consequence:** the any-year breach share is a long-horizon number; report the year-100 reading (V2, V3) and the any-year breach side by side wherever breach is quoted (run 11, 437w).
- **To do before PR 252 goes ready:** (1) mark it ready for review; (2) the one sentence on H5 above; push once only if a check fails. Tell the guru the tip SHA. The brief stays open until the author asks to merge and retire.
