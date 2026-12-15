# 424: The payment threshold indexed to asset values (a labelled switch)

- **Status:** ready; assigned to agent 4 (author, 2026-12-15), Automated mode; waits only on its Needs line
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-15
- **Depends on:** 419c
- **Read:** `results/productivity-trace/report.md`; `model/model_v3/core/revenue.py` (`run_lines`, `index`); `model/model_v3/core/threshold.py`; `model/model_v3/levers.json` (the threshold entry); `model-specs/phased-threshold-plan.md`

## Goal
Today the payment threshold W_min(t) moves with GDP per head (`index='gdp_pc'`; the other value is `none`). 419c showed this makes a productivity gain lower the fund, because GDP rises faster than the asset values the threshold is tested against. Add a second index, asset values, as a switch, so run 10 can show both. Which one is right is the council's decision, not the model's (author, 2026-12-15): the model offers both, labelled, and picks neither.

## Decisions (author, 2026-12-15)
Both are shown as a labelled switch. `gdp_pc` stays the default and every default run stays byte-identical.

## Design
A new value `asset` for `index` (set through the existing threshold lever, a new key `index`): W_min(t) = end threshold x A(t)/A(0), where A is the aggregate asset-value index of the run's own base (the wealth-weighted growth of the lines before tax in year t, not the path's GDP), so that a productivity gain which raises GDP more than assets does not lift the threshold with it. Decide and state in the report one definition: the lines' aggregate wealth per adult (preferred; it needs no new input) against the pack's asset-price index. The index is read for the year before (no circularity with the year's own tax). The income allowance keeps its own index. Interaction with `threshold_path` (descending, triggered, controlled): the phase multiplies as now. Off equals today byte for byte (neutral test). The report: on the 419c cells (a, coupled levy, none and p10) show the fund at year 100, breach, and payers at year 100 under `gdp_pc`, `asset` and `none`, one seed, so the three can be read side by side.

## Touches
`core/revenue.py` (the index choice), `core/threshold.py`, the threshold entry and note in `levers.json`, a lever smoke file, a test in `tests/model/model_v3/`, the lever's provenance row (unranked, not evidenced), `results/threshold-index/` (driver and report), a workflow caller `424c threshold index`. The 407c Touches checklist applies (levers.json, smoke file, budgets in `architecture.md`, provenance); `core/revenue.py` is a hot file, check its budget row.

## Stages and session budget
- S1: the `asset` index and the neutral test (off equals today). Checkpoint: pushed; check: the lever's test and its smoke entry.
- S2: the three-way comparison on the 419c cells and the report. Checkpoint: pushed.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
The 419c cell settings in `results/productivity-trace/`. Early check: with `index: gdp_pc` the 419c breach shares reproduce (22.7% none, 25.7% p10); with productivity 0 and `asset` the breach is near 22.7% (a threshold that follows the base's growth changes only how the base's growth enters); stop and report if the first fails.

## Acceptance criteria
Off is byte for byte today's output on every lever smoke entry; `asset` runs with every council control and threshold path; the report shows fund, breach and payers for the three indexes side by side, each labelled as a scenario and not a recommendation.

## Checks to run
The new lever's smoke entry, its test file, `tests/model/model_v3/test_budget.py`; the local pre-push check from `AGENTS.md`.

## Out of scope
Choosing the default; the receipts' weak response to the asset index (421c); evidence for the productivity size.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/424c.md`.
