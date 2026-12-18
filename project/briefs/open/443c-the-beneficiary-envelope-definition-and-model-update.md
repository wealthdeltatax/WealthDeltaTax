# 443: The beneficiary envelope, part 1: the definition and the model update

- **Status:** underway; S1 approved by the guru 2026-12-18 (rulings G1 to G11 below); S2 may start; agent 4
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

## Guru's rulings on S1 (G1 to G11, 2026-12-18; S2 may start)
`results/beneficiary-envelope/definition.md` is approved as proposed, with these additions.
- **G1 (unit), G4 (the six along the path), G5 (pairing), G6 (the four measures), G8 (the R arm), G11 (materiality):** approved as written. On G5 report **both** pairings (independent primary, the raked ONS 15140 table beside): the author wants a range, not a point. On G6 sweep the line at 0.3, 0.4 and 0.5 as a column.
- **G2 (the bill):** approved: the three-year centred mean, the horizon year dropped, the in-life bill beside. **The three-year window is the death-phase spacing**, so it must follow the phase convention: when 441c varies the phase count (6, 10, 15, 30), the window must change with it. Make the window an argument derived from the phase spacing, not a constant, and say so in the code.
- **G3 (rho as a cap):** approved. Keep the cap array `(K, 1)` now but write it so that it can become a time series `(K, T)` later: the council will choose rho (and may flex it) in the legitimacy rule designed after 444c. Name it `retired_cap` (the class has a property `cap`). "The nine complete" becomes "the retired part completes (reaches rho)".
- **G7 (threshold):** income tax (the allowance) and NICs (the employee's primary threshold) only; VAT stays a scalar; the six's thresholds are out. Use **option 3**, a labelled within-decile lognormal, with the **dispersion an explicit argument and swept** (a range; no default value presented as an estimate), tested on a hand-solved case; replace by option 1 (the HMRC table) if the author attaches it. The model refuses a raise that retires more than the tax. Open question 1 answered: the NICs primary threshold is **£12,570 a year** (£242 a week), the employee's main rate 8% to the upper earnings limit of £50,270 and 2% above, the employer's secondary threshold £5,000 at 15% (gov.uk, "Rates and thresholds for employers 2026 to 2027", read 2026-12-18); the personal allowance is also £12,570 (frozen to April 2028). A raise acts on the employee's part only; say so. Add the primary threshold to the register as a row with that source (the guru writes the row).
- **G9 (rho = 0):** show both cases, as proposed.
- **G10 (budgets):** the guru has raised `core/replacement.py` to 400 and `core/burden.py` to 470 in `architecture.md` (main). Do the work in those files; no new module.
- **Open questions 2 and 3 (the author's):** 2, the HMRC table: proceed on option 3 now; if the author attaches the table, swap it in. 3, the horizon: **H = 100 for the block** as the brief's runs; run the time measures at H = 300 for three cells to show what censoring hides; 444c decides the sweep's horizon from the cost note.
- **Note:** `results/run10/` is on `main` now (PR 251 merged); `results/carries-the-nine/` is not (435c, PR 252 draft).

## Guru's ruling on S3 (G12, 2026-12-18)
- **G12 (refunds in the bill).** A refund is a real receipt: the WDT's loss offset and the lien turned back are part of the promise, and a household that is paid is better off than under abolition. So the **headline block counts refunds** (position = relief minus the smoothed bill, the bill negative when refunded), as the code does. Also report the **refunds-floored block as a labelled variant** beside it (the bill is what a household pays, never what it receives), and say which years and paths differ. The 3.82% (59% in the largest year) with no relief at all is a property of the definition and is stated in the report as such. 444c reports both versions. This is a modelling choice for the author to overrule; no default is claimed beyond "counted".
- Register row for `retired_share` and the ledger rows (retired_cap/rho, threshold dispersion, NICs primary threshold £12,570, the threshold raise's individual-income reuse for NICs and no allowance taper above £100,000) are the guru's, written after the merge.

## R is a behavioural-feedback hypothesis (author clarification, 2026-12-18; OA-20261218-06)
R is not an exogenous spending cut and not a free saving. The hypothesis: lower-income households face a lower tax burden under the WDT; their disposable income rises; their need for state support falls; support spending therefore falls as a consequence of the tax relief. "Costless" describes the accounting (no separate cost is imposed on top of the tax change), not an empirical claim. Keep the R arm separate from the core results and labelled as this hypothesis. The driver wrapper (an exogenous ramp of size R) stays as the first, simple form; the report states that the real mapping from relief to reduced support (which support responds, the lag, which households, and whether it reaches expenditure) is untested and is the next question, and the R size is swept as a range, never one value.
