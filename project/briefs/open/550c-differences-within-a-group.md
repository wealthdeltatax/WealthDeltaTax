# 550: What one outcome per group hides

- **Status:** ready
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-29
- **Depends on:** none
- **Read:** `model/model_v3/core/kernel.py`, `schedule.py`; `papers/legacy/19_Taxpayer_Welfare.md` 4.3 (read only); `model/model_v3/runner/arm.py` (`line_state`)

## Goal
Measure how far receipts, refunds and bill payment differ when households in one group get different returns, compared with the model's single representative. Say whether the main model needs it.

## Decisions (author, 2026-12-29)
A side study first; no change to the model. Behaviour (people choosing differently) is not part of it.

## Design
- Take the model's groups and opening balances. Give each group many households, with the same mean return and a spread of their own; run them through the same kernel and rate schedule, area and end-point. The comparison is the same code with no spread.
- Spread: a sweep from zero upwards, once redrawn yearly and once persistent for a household. Anchor the sizes on the sources in 19 §4.3 and label what has none.
- No fund, council or death beyond what the kernel does; years 1 to 100.
- Report by group: receipts, refunds, caps binding, payer share, liens or unpaid bills, and how often a year's bill exceeds net financial assets (a rough proxy: net of debt, not cash; say so).

## Touches
`results/550c-spread/`, a workflow named `550c-*` if the local run is too large. No model change.

## Stages and session budget
S1: plan, spread sources and cost, push. S2: runs and report.

## Acceptance criteria
Zero spread reproduces the representative figures. The report states the gap for each measure and recommends for or against building it into the model, with the run-time cost.

## Checks to run
The zero-spread case; `standard-checks` on the pull request.

## Out of scope
Model changes; agent-based behaviour; the liquidity facility's design.

## Open questions
None.
