# 307: The jump in the pace rule between x 16.6 and 16.94, and two 298c anomalies

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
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
- S1 done: drivers, tables and workflow pushed. Run 47816931264 (jump, trace, payers, n60), green, read.
- S2 done: `results/pace-rule-anomalies/report.md` and `tables.md`; PR 90.
<!-- progress:end -->

## Implementation notes

```
Change report
- Task: 307c, the pace-rule jump and two 298c anomalies
- Files changed: results/pace-rule-anomalies/run.py (four stages: jump, trace, payers, n60); tables.py (tables.md and cells.csv); report.md and tables.md (findings, figures from run 47816931264); run-47816931264/ (decoded meta files); .github/workflows/pace-rule-anomalies.yml (four-stage matrix, dispatch or [run] push); this brief (progress, notes)
- What is different now: the three results are explained. 1: the jump is at x = 100/6, a rounding step of the one-at-a-time order (council_two.py line 92: a tax takes ceil(1/x) years, the remainder is not carried), also at 100/7 and 100/5; fund failure 35.1% at x 16.66, 41.9% at 16.67 (3,000 paths), six done a median 6 years earlier. 2: lines D1 to D5 grow 2.9% to 6.2% a year against an index at 1.57%, so each crosses the threshold (median years 14 to 70); fixed reaches 100% payers at year 90 (median path). 3: N60 has the same payers as fixed from year 59 with 20% more wealth taxed at a 26% higher mean rate (net 1.54 times fixed in year 60)
- New or changed interfaces: none (analysis only; nothing under model/ changes)
- Acceptance criteria: a cause for the jump with traced paths (paths 27 and 35, seed 20261118): met, with the hold in path 27's years 45 to 74 inferred and not read from a flag; one paragraph each for 2 and 3: met (2 leaves the cause of the lowest lines' 6.2% growth unexplained); run id, brief and commit on every figure: met (run 47816931264, 307c, bafcfa56)
- Deviations from the brief: none
- Risks / follow-ups: a design decision for the author: carry the remainder to the next tax (the `pounds` pace) so the rule is smooth in x; 2: split the growth of D1 by asset class; whether 100% payers is wanted. No defect found, so no fix brief. meta_payers.json and meta_n60.json repeat the jump stage's paths and x grid (a driver slip; the tables are right)
- Instruction friction: none
- Verification: local doc checks pass (check_agent_docs, build_lane_plan --check); study run 47816931264, four stages green, read from the log; standard checks on PR 90: not read at writing
- Overview sections likely needing an update: the replacement rule (the council's step is quantised, steps at x = 100/n); the 298c threshold results
- Commit / branch: code/307-pace-rule-anomalies, PR 90
```
