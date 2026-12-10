# 345: Triage the open brief suggestions

- **Status:** review (secondary task; released by the author 2026-12-09 while 288c waits on 341c) after the agent has refreshed PR 116 (288c S0) first
- **Agent:** 5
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
- **Done:** S1 and S2. `project/suggestions-triage.md`: every open entry (25 entries, 5 side-notes, the template) has a finding, evidence and a proposed status; the keep entries are grouped A to E. `project/brief-suggestions.md` unchanged.
- **Next:** the guru reads the triage and sets the statuses; 288c S0 is on PR 116 (refreshed against main first, as the brief asked).
- **Decisions:** the brief counted 29 entries; the file has 25 titled entries, the template and 5 dated side-notes. Nothing reproduced by a study run; evidence is reads and short commands only.
- **Gotchas:** while refreshing PR 116 I found 288c S0 had overwritten 292c's `results/headline/tables.py`; restored and my file renamed `dry_tables.py`.
- **Resume:**
- **Not run:** any study; the tripwire (no file under `model/` touched).
- **State:** review
<!-- progress:end -->

```
Change report
- Task: 345c, triage the open brief suggestions
- Files changed: project/suggestions-triage.md (new); this brief
- What is different now: each open suggestion has a finding and a proposed status; 9 are proposed for drop, 2 for folding, 4 are author decisions, the rest kept in five groups.
- New or changed interfaces: none
- Acceptance criteria: all open entries have a finding and a proposed status with evidence: met; the suggestions file unchanged: met (git diff)
- Deviations from the brief: entry count 25 + 5 side-notes + template, not 29; entries 6, 9, 16, 18c, 18d not reproduced (marked keep, group D)
- Risks / follow-ups: the drop of 22 and 18 rests on 341c and 334c superseding them; the guru confirms
- Instruction friction: the brief asks to refresh PR 116 first; main had moved and the 288c brief conflicted: resolved by keeping the guru's text and my notes below it
- Verification: test_budget (3 passed); capped_fund call on main; greps quoted in the table; check_agent_docs run
- Commit / branch: code/345-triage
```
