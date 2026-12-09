# 348: Check the papers against the record

- **Status:** hold (secondary task; released by the guru only after 288c is dispatched; the author's rule 2026-12-09: all focus goes to 288c)
- **Agent:** none
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-09
- **Depends on:** none
- **Read:** `papers/` (the papers and appendices), `project/decisions.md`, `results/` reports, `model-specs/lever-register.md`, `project/STATUS.md`

## Goal
Before the papers bridge note ('what the model says so far') is written after 288c, list every place the papers state something the model work has since changed or contradicted, and every claim that cites a result that no longer stands.

## Design
For each paper, read its numerical and mechanism claims about replacement time, the fund, the refund promise, the political block, the effects and the corporate levy. Compare with `decisions.md` and the reports (for example 335c, 336c, 338c, 339c, 319c findings). Write `results/papers-check/report.md`: paper, section, claim, what the record now says, a file and line for both, and a proposed action (edit, add a limit, leave). Do not edit the papers.

## Stages
- S1: the comparison
- S2: the report and the action list

## Touches
`results/papers-check/report.md` (new)

## Acceptance criteria
- Each paper is covered; each listed claim has two references.
- No paper changed.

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
