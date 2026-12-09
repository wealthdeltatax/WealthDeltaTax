# 343: Review the fund and promise code

- **Status:** review (secondary task; released by the author 2026-12-09 while 288c waits on 341c)
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-09
- **Depends on:** none
- **Read:** `model/model_v3/core/fund_design.py`, `core/waterfall.py`, `core/levy.py`; `model-specs/swf-redesign.md`, `model-specs/fund-cap.md`, `model-specs/promise-regimes.md`; `results/fund-cap/report-336c.md`

## Goal
A read-only code review of the fund, waterfall, levy and promise-regime code, against their specs and the claims the reports make. An earlier report (336c) said the fund target grows with the refund bill and the code does not support that; the aim is to find such mismatches and real bugs before the headline run is read.

## Design
Read each function against its spec. List: bugs (with a failing input and the wrong output), claims in reports that the code does not support, dead or duplicated code, defaults that differ from the spec. Do not fix. Write findings to `results/code-review/fund-and-promise.md`, each with file, line, severity (bug, claim, tidy) and a one-line proposed fix; add real bugs to `project/brief-suggestions.md` as entries.

## Stages
- S1: read and write the findings
- S2: the report and the suggestion entries

## Touches
`results/code-review/fund-and-promise.md`, `project/brief-suggestions.md` (append only)

## Acceptance criteria
- Every function in the three files is covered.
- Each finding has a line reference and a severity; no code changed.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the tripwire if any file under `model/` is touched (it must not be).

## Out of scope
Any change to a model default or result; anything that touches the 288c run or its driver; a rerun of any study.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 and S2: `results/code-review/fund-and-promise.md` (4 bugs, 5 claims, 8 tidy; every function of the three files in the coverage table) and one entry in `project/brief-suggestions.md`. No code changed.
- **Next:** the guru reads the findings, opens briefs for B1 to B4 and the claim fixes, and merges PR on green.
- **Decisions:** the findings are by reading, none run; one of them (C5, where planned and extra draws are booked) is a question, not a confirmed bug.
- **Gotchas:** none.
- **Resume:** `gh run list --branch code/343-fund-review`
- **Not run:** standard-checks, started by the push, not read.
- **State:** done, waiting for standard-checks
<!-- progress:end -->

## Change report
```
Change report
- Task: brief 343c, review of the fund, waterfall, levy and promise-regime code
- Files changed: results/code-review/fund-and-promise.md (new), project/brief-suggestions.md (one entry appended), the brief, the lane plan
- What is different now: findings only; no model code, default or result changed
- New or changed interfaces: none
- Acceptance criteria: every function of the three files covered (section 5): met. Each finding has file, line, severity and a one-line fix; no code changed: met
- Deviations from the brief: none; the findings are read, not run (the brief forbids runs)
- Risks / follow-ups: B1 to B4 want a brief; C3 may change a reading of 339c's share paid; C4 touches my own 349c wording; C5 needs one conservation test
- Instruction friction: none
- Verification: check_agent_docs.py and build_lane_plan.py --check pass; no file under model/ touched, so no tripwire needed
- Overview sections likely needing an update: none
- Commit / branch: code/343-fund-review
```
