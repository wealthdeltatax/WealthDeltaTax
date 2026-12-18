# 441: The death-phase timing sensitivity: how many phases does the headline need

- **Status:** ready; assigned to agent 5 (author, 2026-12-18); 415c merged (PR 251): start with S1, the inventory, and stop for the guru
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-18 (coverage ruling 9; OA-20261218-01)
- **Depends on:** 149c (the static phase comparison); 415c; 433c
- **Read:** `model-specs/limitations.md` (the six-phase convention); `results/` for 149c (M1a at 6, 10, 15, 30 phases: 11.1, 6.7, 4.6, 1.0 pp of GDP swing, static); `project/coverage-gaps.md`; `model-specs/assumptions-ledger.md` N12, N17, N18

## Goal
Deaths are lumped into six 30-year phases. The static M1a comparison (149c) moved the swing by 11.1, 6.7, 4.6 and 1.0 points of GDP at 6, 10, 15 and 30 phases, but the effect was never measured on a headline. The author wants a death-phase timing sensitivity **before the papers**. This brief measures it on run 10's calibrated base and says whether the six-phase convention can stand. Spouse transfers and defined-benefit schemes stay out of scope.

## Design
1. **S1: inventory (read only).** How the phases enter the code (the household arm's death settlement, the pension lien, refunds); what changes when the phase count changes; which outputs to read; the cells; the cost. Stop for the guru.
2. **S2: the paired study.** The current six-phase convention against 10, 15 and 30 phases; same paths, seeds and settings; situations a and b; x 10 and 34; the proactive council at lag 1, lien on (the base 415c uses). Report: annual household-arm receipts and refunds; the pension-lien settlement; the combined funding condition T_t + p_t F_t >= D_t; fund and refund headlines; the block at the 8% target; the nine's completion year with its seed range.
3. **S3: the report.** For each measure the range across phase counts, the verdict (the six-phase convention stands, or the headline moves by X), a one-line statement the papers can carry; a range, not a single value.

## Touches
`results/death-phases/` (new: driver, report, tables, workflow `441c death phases`); no model change unless the phase count is not already a setting (then a labelled switch, default unchanged).

## Stages and session budget
S1 (stop for approval), S2, S3; each ends with a push.

## Acceptance criteria
The six-phase cell reproduces run 10's base to the digit; a range on every headline above; a stated verdict; no default moved.

## Checks to run
`check_agent_docs.py`; `build_lane_plan.py --check`; the tests for the new driver.

## Out of scope
Spouse transfers; defined-benefit schemes; changing the death convention.
