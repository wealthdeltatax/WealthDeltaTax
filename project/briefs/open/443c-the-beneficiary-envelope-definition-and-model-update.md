# 443: The beneficiary envelope, part 1: the definition and the model update

- **Status:** ready; assigned to agent 4 (author, 2026-12-18); start with S1 (read only) and stop for the guru
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-18
- **Depends on:** 434c (S1 to S4: the household-arm block driver, merged); 415c (run 10's per-path outputs); 435c (the R channel, 410c); 433c; 440c
- **Read:** `project/brief-suggestions.md` ("The beneficiary envelope"); `results/ldw-household/report.md`, `run.py`, `definition.md`; `results/run10/report.md` (the viability map); `results/carries-the-nine/definitions.md` (the R channel and the combined-funding condition); `model-specs/household-arm-outputs.md`; `model-specs/inputs.md` rows I-H and I-W (decile incidence and wealth lines)

## Goal
Run 10 and 435c show a funding envelope almost everywhere: the WDT, the fund and a spending reduction can fund a retired share of the nine across paces, growth and fund returns. The author's reframing (2026-12-18): **the nine's completion is no longer a failure.** Keep a share u of the **last three taxes** (the three beyond the six, which stay fully retired) at a lower effective rate and retire rho = 1 - u; the council sets rho. A world that retires only part of the three but keeps a beneficiary block above 50% is politically viable. The block (who pays less because the WDT exists; abolition would raise their bill or cut services at once) becomes a **labelled outcome with time measures**, not a hard failure. This brief builds what the study of the space (444c) needs: the definition and the model changes. It runs no sweep.

## Decisions (author, 2026-12-18)
- rho is a council parameter, not fixed; the rate (level and shape) is **swept** so the viable space is revealed; the schedule is not solved to fund rho.
- Failure axes: breach (the shortfall against the promised rho) and the refund promise. The nine's completion is not a failure.
- The block's time measures, labelled, not a pass mark: time to first reach 50%; time after which it stays at or above 50%; the share of years below 50%; the longest spell below 50% after first reaching it. Current democracies are decided by as few as 30% of voters.
- R (the spending reduction) is a **separate, labelled, costless arm**: assumptions stated in the report (lower demand for NHS services, fewer benefits claimed, public pay falling with the cost of living). It does not reduce anyone's measured position.
- Mechanism: a scalar on each retired tax's incidence first; then a threshold raise (for example the income tax allowance) for the lines where distribution data are held, which requires a model update.
- The unit is the individual (a household's net position split equally over its adults, stated); the household is a labelled sensitivity.
- A materiality cut (the block of those who gain more than a stated amount) is a second output, as a sweep, with no default.
- The council's legitimacy rule is **not** designed here: map the block open-loop first (444c), then design the rule from the map.
- Model focus only; old papers are not updated.

## Design
1. **S1: the definition and the inventory (read only), then stop for the guru.**
   - The block as a yearly series per path: the household's WDT bill against its relief from the retired fraction (the six at their share, the three at rho times their share), per individual; how 434c's steady-state walk and `run.py` compute it and what differs.
   - The four time measures, defined exactly (including paths that never reach 50%).
   - What the household arm and the driver lack: the retired-fraction input; a per-year block; benefit size; a within-band income distribution (the model has band means; the ONS tables are decile or quintile; the joint income-wealth table is quintile only): the options (ONS decile tables, a labelled within-band shape) with their data; how a threshold raise works on income tax, NICs, CGT exemption and the IHT nil-rate, and which of the three last taxes it cannot touch.
   - The model changes, each a labelled switch with the default unchanged and the equalities that prove it; the files, the budgets (`architecture.md` rows) and the ledger rows the guru writes.
   - The cost, and the early check: rho = 1 reproduces 434c's block cells (the council-shape 7.68% cell: 93.4 a, 95.3 b).
2. **S2: the model update** (after approval): the retired fraction; the threshold mechanism for the lines approved; the per-year block with the time measures; the benefit size and the materiality cut; the R arm wired as costless. Tests; `test_lever_register`, `test_budget`; smoke entry; provenance rows; no default moves.
3. **S3: the early checks and the cost note:** rho = 1 reproduces 434c; rho = 0 gives a block of nothing to measure (no relief; say what the code returns); the time measures on a worked path; the cost of one cell-seed and a plan for 444c.

## Touches
`model/model_v3` (the household arm, the block output), `results/beneficiary-envelope/` (new: definition, tests, cost note), `levers.json`, the lever register, `model-specs/` (spec, ledger rows by the guru). Outside the brief's Touches only with the guru's word.

## Stages and session budget
S1 (stop), S2, S3; each ends with a push. A model change is a code PR with `standard-checks` green.

## Acceptance criteria
The definition and the four time measures written and approved; every model change a labelled switch with the default unchanged (the equalities exact); rho = 1 reproduces 434c; a cost plan for 444c.

## Checks to run
`check_agent_docs.py`; `build_lane_plan.py --check`; the model tests, the smoke size and the tripwire.

## Out of scope
The sweep and report (444c); the council's legitimacy rule; the chamber measures (444c); spouse transfers and defined-benefit schemes; political and practical implementation.
