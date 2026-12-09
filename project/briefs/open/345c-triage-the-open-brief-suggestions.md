# 345: Triage the open brief suggestions

- **Status:** hold (secondary task; released by the guru only after 288c is dispatched; the author's rule 2026-12-09: all focus goes to 288c)
- **Agent:** none
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-09
- **Depends on:** none
- **Read:** `project/brief-suggestions.md` (29 entries with status open at 2026-12-09), `project/decisions.md`, `project/briefs/done/`

## Goal
Triage every open entry in the suggestions file so the guru can brief the worthwhile ones and drop the rest. Only the guru changes an entry's status, so the agent proposes.

## Design
For each open entry: check whether it is already fixed (search main and `project/briefs/done/`), still true (reproduce with a command or a read), or moot (the code is retired). Write `project/suggestions-triage.md`: entry, finding, evidence, proposed status (briefed, drop with reason, fold into brief X, keep open), and a proposed grouping of the keep entries into small briefs. Do not edit the suggestions file.

## Stages
- S1: check each entry and write the triage
- S2: the grouping into proposed briefs

## Touches
`project/suggestions-triage.md` (new)

## Acceptance criteria
- All open entries have a finding and a proposed status with evidence.
- The suggestions file is unchanged.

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
