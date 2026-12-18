# 434: The majority block rebuilt on the household arm, with the rate cap lifted

- **Status:** hold; agent 4 (author, 2026-12-18); S1 to S4 done (PR 253 merged 2026-12-18, report `results/ldw-household/report.md`, provisional); S5a and S5b wait for run 10 (415c); the brief stays open; absorbs 432c (retired)
- **Agent:** 4
- **Needs:** 415c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-17
- **Depends on:** 430c; 428c (its measure, on `code/428c-declaration-thorough` until it merges); 433c; OA-20261216-03
- **Read:** `results/ldw-majority/report.md`, `definition.md`, `run.py` (430c: the block's definition, the target grid, the shapes, the cap); `results/headline/run.py` and `model-specs/household-arm-paths.md` (the household arm); `results/declaration-thorough/measure.py` and `measure.md` on branch `code/428c-declaration-thorough` (read only: its current-system comparator, death phases, route mix); `model-specs/limitations.md`; `project/progress/done/430c.md`

## Goal
430c's block (85 to 100% of households pay less than now) is a cross-section on the legacy arm: no household hook, no pension lien, no death settlement, wealth and income independent. It is not comparable with any main-model result, including 428c's household-arm wealth ratios and run 10. The author's question (2026-12-17): **what do a WDT that raises the nine's 31.13% of GDP and a 50% majority block look like, and how much would people pay?** On the legacy arm the WDT could not raise more than 13.8 to 15.4% of GDP at the 0.9 rate cap (90% of all gains above the threshold: the gains base is about 17 to 20% of GDP). Rebuild the block on the household arm, lift the cap above 100% of the year's gain (labelled), sweep the schedule's shape, and report the space. Exploratory: **no paper-facing headline**; the final version is S5a (formerly 432c), after run 10.

## Decisions (author, 2026-12-17)
- The LDW is built from the household arm and, at the end, from the rate schedule and council reactions run 10 gives; this brief runs on the council settings as they stand and is rerun in S5a below.
- Run above 100% of the year's gain, labelled (a rate above 100% takes capital, not only the gain); report and flag that region.
- Sweep tau_0 and k (the author: yes); the threshold is every adult (430c); unit: the household, then the adult.
- Model focus only; spouse transfers and defined-benefit schemes stay out of scope; old papers are not updated.

## Guru's rulings on S1 (G1 to G8, 2026-12-17; S2 may start)
`results/ldw-household/definition.md` (branch `code/434c-ldw-household`) is approved as proposed, with these points.
- **G1** approved: the bill is in life net of refunds plus the death assessments (the heir's tax included) plus the lien settled, per year over 30 years (a convention; say so), with in-life alone beside it.
- **G2** approved: steady state (all nine retired) primary; the council path (x 10 and 34) beside it; S2 first checks that the line flows do not depend on x before using one walk for both.
- **G3** approved, labelled: lift the cap on life assessments only; the heir assessment held at min(rate, 1.0). Confirm the wrapper is neutral at cap 0.9. **Add one cell with both lifted**, labelled, so the effect of the choice is visible.
- **G4** approved: rank correlation 0, 0.3, 0.5, 0.6, 0.9 (a Gaussian copula; marginals unchanged); the copula is symmetric and cannot match both ONS figures (50% and 42%) at once: say so. If the author attaches ONS ad hoc 15140 (`wgadhoc2022.xlsx`), add its published 5 x 5 table as a further arm; do not wait for it.
- **G5** approved: `etb` incidence as 430c, `proportional` beside it; the council shape at its own `tau_m` 0.9, and 430c's 0.7 shape run at the 7.68% cell to separate the shape from the arm.
- **G6** approved: the driver sets `pension_gain_lien` on (433c is not merged); the early check (the headline cell unchanged) runs with it off, as the stored headline was made.
- **G7** decided: **copy the death-wealth capture into the driver** (do not wait for 428c), and check it against `results/declaration-thorough/measure.md` at one cell (a line's final wealth over the current system must agree); swap to the merged version when 428c lands.
- **G8** approved: the reduced sweep (the main grid 108 cells a situation; the tau_0 x k table 96 cells; the correlation arm by re-weighting stored line bills; three seeds, 200 paths, situations a and b); time one walk before `[dry]`.
- **The solver** (section 2.2): approved. At rates near or above 100% the tax removes capital and receipts can peak and fall, so evaluate a grid of scales, report the largest receipts reached, take the smallest scale that hits each target (interpolate, confirm with one walk), and report a target above the peak as unreachable with the peak. Whether 31.13% of GDP is reachable on this arm is a result of the study.
- The guru corrected `lever-register.md` and `limitations.md`: joint income-by-wealth tables are published by quintile only (ONS ad hoc 12301 and 15140).

## Design
1. **S1: definition and inventory (read only).** (a) The block's definition on the household arm: a household is in the block if its WDT bill (in life, net of refunds, with the death settlement and the lien at the default on) is below its share of the nine retired taxes; keep 430c's definition and say what changes. Also report 428c's measure (final wealth under the WDT against the current system, same death date) beside it. (b) What the household arm gives per wealth line (tax by year, refunds, settlement, lien) and how a target for the WDT's receipts (% of GDP) is solved on it (430c's bisection on the scale). (c) **Wealth and income**: how a wealth line is paired with an income decile. Find a published ONS joint table of household wealth by income (the Wealth and Assets Survey), cited with its date and what it can and cannot give; if none is usable, say so. The paper's independence is one case; add a correlation arm (rank correlation 0, 0.3, 0.6, 0.9 between wealth and income) as a labelled sweep. (d) What would not reproduce 430c on this arm and why. Stop for the guru's approval before S2.
2. **S2: the driver.** Cells: shapes proportional, low_logistic and council_logistic; **cap** 0.9 (as 430c), 1.0, 2, 5 (the lifted rates are a labelled counterfactual); **targets** for the WDT's receipts 15.4 (the old ceiling), 20, 25, 31.13 (the nine's whole receipts) and the 430c grid below it (12, 8, 5, 3, 1.5); **tau_0** 0.02, 0.04, 0.1, 0.3 and **k** 0.5, 1, 3 on the logistic shapes; three seeds; situations a and b; x 10 and 34; the council settings as they stand (unreactive; the pension lien at its default). Early check: the household arm's headline cell unchanged (results/headline) with the new driver off; and 430c's council-shape cell at 7.68% of GDP rerun on this arm with the difference to 430c stated (not expected to equal it).
3. **S3: the run** (Actions; `[dry]` then `[run]`): predictions written first (the 392c pattern).
4. **S4: the report**, for every cell: the block share (households and adults) and its spread over paths; members' saving and the complement's extra tax by wealth line and income decile (£ a household a year); the implied rate on the year's gain by line (% of gain), **flagging every line above 100%**; the WDT's tax as a share of wealth each year (the honest rate when it exceeds the gain); the gains base achieved (the ceiling) on this arm against the legacy arm's 17 to 20% of GDP; **the target at which the block is 50%**, if one exists, or the floor the block approaches and why; the tau_0 and k sweep as one table; the correlation arm; and a table against 430c's cells at the same targets. State the limits.

## S5a: the block on the final schedule and the calibrated fund (absorbs 432c, author 2026-12-18)
Run 10 gives the final most appropriate schedule shape, the council's reactions and the calibrated fund (426c, 431c, 436c). Rerun the household-arm block once on them, with this brief's driver (`results/ldw-household/run.py`; not the legacy `results/ldw-majority/run.py`, which 430c built and which is not comparable). Read the shape's parameters from run 10 and the fund size from the architecture and rule the author chooses; say which arm and why.
- Reproduce first: the council-shape cell at 7.68% of GDP (a 93.4 and b 95.3 here; 430c's legacy 94.5) before any change.
- Report the block share (households, then adults), the members' saving, the complement's extra tax, and the **sensitivity to the fund return (3.5, 4.74, 5.5%) and to the fund size across the calibrated range**; name the tree and run ids. Use the paper-facing inputs (factor 0.9381, the nine 31.13% of GDP), never 0.927.
- State what in the 430c numbers is no longer comparable (the legacy arm: no household hook, no pension lien, no death settlement; wealth and income independent).
- A paper-facing headline only when the author chooses one (the author wants the space first).
- Out of scope: a by-age split; the expected-bill variants; spouse transfers and defined-benefit schemes; implementation.

## S5b: the chamber measures, after run 10 (author, 2026-12-18; from the note "Governing Council chambers" in `project/brief-suggestions.md`)
Run on run 10's final schedule and council reactions, on the household arm, so the fund returns and the schedule are calibrated. Not a political 50% target: the block is the measure of who materially benefits (bill below their share of the retired taxes; abolition would raise their bill or cut services at once). The dividend is the tax replacement itself. DR's vote share and nay threshold are fixed and do not depend on the block; the block informs only how motivated drawn members are. Produce, per individual (a household's net position split equally over its adults; say so):
1. **Time to majority and its duration**, not a level: the first year the beneficiary share passes half, and how long and how deeply it holds, by path (434c's report: 10 to 47% in years 1 to 30, 68 to 97% by years 71 to 100).
2. **Benefit size beside the sign**: the saving by wealth line and income decile against the top payers' extra tax; a materiality cut as a labelled sweep (the level to come from acceptance of drawn service: the evidence is a research brief to OpenAI, not an invented number).
3. **The DR pool** (adults who are neither TP nor FS): its net-beneficiary share, with acceptance modelled as a function of the stake (a labelled switch, no default).
4. **TP as a bond** (an idea; every parameter a council parameter, no default): bond = max(floor, b x stated net worth), refundable at par plus the safe return, held in cash. For a grid over floor and b: TP size, its share of WDT revenue, its mean net bill, the share of TP who are net beneficiaries, the carry (the wealth's return less the safe rate) against each wealth line's net position, and a flood test (for whom is the bond cheap against their stake). Forfeiture is not modelled: it is an enforcement matter outside the model.
Stage S5 (both parts) starts with a definition and inventory (read only) for the guru's approval, as S1 did. Old papers are not updated.

## Touches
`results/ldw-household/` (new: driver, report, tables, workflow `434c ldw household`); no model change; the cap lift is a driver setting only (the main model's schedule is not touched).

## Stages and session budget
- S1: definition and inventory. Checkpoint: pushed; the guru approves before S2.
- S2: the driver and the early checks. Checkpoint: pushed.
- S3: the run. Checkpoint: pushed.
- S4: the report. Checkpoint: pushed.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
See S2: the headline cell unchanged with the driver off, and 430c's cell rerun with the difference stated. Stop and ask if the headline cell moves.

## Acceptance criteria
The block, the saving, the complement and the rates are reported on the household arm for the full target grid to 31.13% of GDP with the cap lifted and labelled; the target for a 50% block is found or its floor explained; every external figure is cited; no headline is chosen; 430c's relation to it is stated; no model default changes.

## Checks to run
The driver's test, `check_agent_docs.py`, `build_lane_plan.py --check`, `test_budget.py` on the pull request; the run on Actions.

## Out of scope
A paper-facing headline; spouse transfers; defined-benefit schemes; changing the main model's schedule or cap; by-age splits; political and practical implementation; the final schedule and fund size (S5a (formerly 432c), after run 10).

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/434c.md`.
