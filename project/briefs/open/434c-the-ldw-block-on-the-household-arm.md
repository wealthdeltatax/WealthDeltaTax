# 434: The majority block rebuilt on the household arm, with the rate cap lifted

- **Status:** ready; assigned to agent 4 (author, 2026-12-17), Manual mode; S1 may start now
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-17
- **Depends on:** 430c; 428c (its measure, on `code/428c-declaration-thorough` until it merges); 433c; OA-20261216-03
- **Read:** `results/ldw-majority/report.md`, `definition.md`, `run.py` (430c: the block's definition, the target grid, the shapes, the cap); `results/headline/run.py` and `model-specs/household-arm-paths.md` (the household arm); `results/declaration-thorough/measure.py` and `measure.md` on branch `code/428c-declaration-thorough` (read only: its current-system comparator, death phases, route mix); `model-specs/limitations.md`; `project/progress/done/430c.md`

## Goal
430c's block (85 to 100% of households pay less than now) is a cross-section on the legacy arm: no household hook, no pension lien, no death settlement, wealth and income independent. It is not comparable with any main-model result, including 428c's household-arm wealth ratios and run 10. The author's question (2026-12-17): **what do a WDT that raises the nine's 31.13% of GDP and a 50% majority block look like, and how much would people pay?** On the legacy arm the WDT could not raise more than 13.8 to 15.4% of GDP at the 0.9 rate cap (90% of all gains above the threshold: the gains base is about 17 to 20% of GDP). Rebuild the block on the household arm, lift the cap above 100% of the year's gain (labelled), sweep the schedule's shape, and report the space. Exploratory: **no paper-facing headline**; the final version is 432c, after run 10.

## Decisions (author, 2026-12-17)
- The LDW is built from the household arm and, at the end, from the rate schedule and council reactions run 10 gives; this brief runs on the council settings as they stand and is rerun in 432c.
- Run above 100% of the year's gain, labelled (a rate above 100% takes capital, not only the gain); report and flag that region.
- Sweep tau_0 and k (the author: yes); the threshold is every adult (430c); unit: the household, then the adult.
- Model focus only; spouse transfers and defined-benefit schemes stay out of scope; old papers are not updated.

## Design
1. **S1: definition and inventory (read only).** (a) The block's definition on the household arm: a household is in the block if its WDT bill (in life, net of refunds, with the death settlement and the lien at the default on) is below its share of the nine retired taxes; keep 430c's definition and say what changes. Also report 428c's measure (final wealth under the WDT against the current system, same death date) beside it. (b) What the household arm gives per wealth line (tax by year, refunds, settlement, lien) and how a target for the WDT's receipts (% of GDP) is solved on it (430c's bisection on the scale). (c) **Wealth and income**: how a wealth line is paired with an income decile. Find a published ONS joint table of household wealth by income (the Wealth and Assets Survey), cited with its date and what it can and cannot give; if none is usable, say so. The paper's independence is one case; add a correlation arm (rank correlation 0, 0.3, 0.6, 0.9 between wealth and income) as a labelled sweep. (d) What would not reproduce 430c on this arm and why. Stop for the guru's approval before S2.
2. **S2: the driver.** Cells: shapes proportional, low_logistic and council_logistic; **cap** 0.9 (as 430c), 1.0, 2, 5 (the lifted rates are a labelled counterfactual); **targets** for the WDT's receipts 15.4 (the old ceiling), 20, 25, 31.13 (the nine's whole receipts) and the 430c grid below it (12, 8, 5, 3, 1.5); **tau_0** 0.02, 0.04, 0.1, 0.3 and **k** 0.5, 1, 3 on the logistic shapes; three seeds; situations a and b; x 10 and 34; the council settings as they stand (unreactive; the pension lien at its default). Early check: the household arm's headline cell unchanged (results/headline) with the new driver off; and 430c's council-shape cell at 7.68% of GDP rerun on this arm with the difference to 430c stated (not expected to equal it).
3. **S3: the run** (Actions; `[dry]` then `[run]`): predictions written first (the 392c pattern).
4. **S4: the report**, for every cell: the block share (households and adults) and its spread over paths; members' saving and the complement's extra tax by wealth line and income decile (£ a household a year); the implied rate on the year's gain by line (% of gain), **flagging every line above 100%**; the WDT's tax as a share of wealth each year (the honest rate when it exceeds the gain); the gains base achieved (the ceiling) on this arm against the legacy arm's 17 to 20% of GDP; **the target at which the block is 50%**, if one exists, or the floor the block approaches and why; the tau_0 and k sweep as one table; the correlation arm; and a table against 430c's cells at the same targets. State the limits.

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
A paper-facing headline; spouse transfers; defined-benefit schemes; changing the main model's schedule or cap; by-age splits; political and practical implementation; the final schedule and fund size (432c, after run 10).

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/434c.md`.
