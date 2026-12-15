# 419: Why an assumed productivity gain lowers the fund

- **Status:** ready; assigned to agent 4 (author, 2026-12-15), Automated mode; waits only on its Needs line
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-15
- **Depends on:** 411c
- **Read:** `project/decisions.md` 411c entry; `results/corporate-levy-credited/` (the effects sweep); `model/model_v3/core/effects.py`; `model/model_v3/core/waterfall.py`

## Goal
411c found that an assumed productivity gain (levy case in a: breach 22.7% none, 23.7% at 2%, 25.7% at 10%) lowers the fund at year 100 and does not help the failure axes. A gain that makes the economy larger should raise receipts. Say why it does not, by tracing one cell, and say whether it is a model fault, a design property or an assumption interaction.

## Decisions (author, 2026-12-15)
Trace it as a small brief for an idle agent. Model only.

## Design
Take the 411c cell (a, levy coupled to retirement, productivity none against 10%), one seed, 1,000 paths. Decompose the year-100 fund difference and the breach difference into: receipts of the nine taxes, the replaced-tax demand D, refunds and the retired-tax relief, the levy net, fund return, running cost. Check the identity L/GDP ≈ (D − take)/(r − g): does the gain raise g (which lowers L/GDP) while raising D with GDP? Check whether the pace or the pension accrual scales with the gain. Report: the one mechanism, with numbers, and one line on whether the sign is a fault. No model change unless a fault is found; a fault is reported, not fixed.

## Touches
A new `results/productivity-trace/` driver and `report.md`; its caller workflow named `. productivity trace` unless a brief number is used (`419c productivity trace`).

## Stages and session budget
- S1: the decomposition on the two cells and the report. Checkpoint: the report pushed; check: the components sum to the stored totals.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
The 411c cell settings are in `results/corporate-levy-credited/`. Early check: reproduce its stored breach shares for none and 10% (22.7 and 25.7%); stop and report if not.

## Acceptance criteria
The components sum to the totals within 1e-8; the report names one mechanism and shows which line moves most.

## Checks to run
The new driver's own smallest case (≤ about 2 minutes) and its test file.

## Out of scope
Changing any default; evidence for the size of the gain.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/419c.md`.
