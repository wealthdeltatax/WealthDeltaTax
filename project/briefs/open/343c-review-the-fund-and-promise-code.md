# 343: Review the fund and promise code

- **Status:** hold (secondary task; released by the guru only after 288c is dispatched; the author's rule 2026-12-09: all focus goes to 288c)
- **Agent:** none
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
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** hold
<!-- progress:end -->
