# 307: The jump in the pace rule between x 16.6 and 16.94, and two 298c anomalies

- **Status:** ready
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 293c, 298c, 301c (done)
- **Read:** `results/levy-baseline/report.md` (section 1: K 0, situation a, fund failure 34.9% at x 16.6 and 42.1% at x 16.94); `results/threshold-path/report.md` (298c); `core/replacement.py`; `core/waterfall.py`; `runner/`

## Goal
Three unexplained results: (1) fund failure and political failure jump 7 and 9 points between pace x 16.6 and 16.94 (K 0, situation a); (2) `fixed` reaches 100% of adults as payers by year 100; (3) N60 receipts exceed `fixed` from year 60 (298c). Explain each from the code, or find the defect.

## Design
1. **The jump.** At K 0, situation a, 3,000 paths, x at 16.6, 16.7, 16.8, 16.9, 16.94: fund failure, the first failing year, the share of paths in each of 301c's three causes, the pace rule's L against L* at the start of each failing year. Find the rule or state change that produces the step (a path-level switch, a rounded index, the feasibility grid). One path that flips between 16.6 and 16.94, traced year by year.
2. **100% payers.** Show from the threshold index (GDP per head) and the wealth walk why the threshold is passed by every line: is it the model's growth of wealth against GDP per head, the 14-line discretisation, or the top line? Say whether it is intended.
3. **N60 above fixed.** Receipts of the N60 path against `fixed` from year 60: the payer set, the schedule and the base each year; the cause.
4. Each finding: a defect (a fix brief is written, not done here), an intended behaviour (stated, with the code), or unexplained (what was tried).

## Touches
`results/pace-rule-anomalies/` (new: `run.py`, `report.md`, `tables.md`), its workflow. No change under `model/`.

## Stages
- S1: the three drivers; dispatch with `[run]`; push.
- S2: read, report, change report, pull request.

## Acceptance criteria
- A cause for the jump with the traced path, or what was tried.
- A one-paragraph answer each for 2 and 3.
- Run ids, brief and commit on every figure.

## Out of scope
Fixing a defect found (the guru briefs it), the levy ramp, the cost rule (304c).

<!-- progress:start -->
- S1 done: drivers, tables and workflow pushed on `code/307-pace-rule-anomalies`. Run 47816931264 (stages jump, trace, payers, n60): started, not read.
- S2 to do: read the run, write `results/pace-rule-anomalies/report.md` and `tables.md`, classify the three findings, change report, PR.
<!-- progress:end -->
