# 537: Make the new-design walk cheaper before the next full rerun

- **Status:** ready; agent 3 (author, 2026-12-28); merge after 508c is merged
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-28
- **Depends on:** none (508c merges first)
- **Read:** OA-20261228-01 (`project/inbox/from-openai/`); `results/508c-new-design/`; the job logs' seconds per cell

## Goal
A full rerun of the new design costs much less. On 508c's core a new-arm cell took about 800 to 1,900 s against 90 to 200 s for control.

## Design
Profile one new-arm cell and one control cell on the code of `code/508-new-design` (read it; never push to it), at small path counts first. Look for redundant loops, repeated setup and work redone for every path or year that could be done once. Name where the difference goes; change the implementation only where the results stay byte for byte. Report the saving. No change to paths, seeds or cells.

## Touches
`model/model_v3/`, `tests/model/model_v3/`, `results/537c-walk-cost/`, a workflow named `537c-*`.

## Stages and session budget
- S1: profile and report. Push.
- S2: the changes, if any pays for itself. Pull request.

## Acceptance criteria
Seconds per cell before and after on the same runner type; outputs unchanged.

## Checks to run
`standard-checks` on the pull request.

## Out of scope
Starting, stopping or editing anything of 508c's. Screening or adaptive designs; fewer paths.

## Open questions
None.
