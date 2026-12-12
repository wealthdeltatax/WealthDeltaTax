# 372: The papers bridge note: what the 288c findings change in the papers

- **Status:** done (PR 161); the author has read the note (2026-12-12) and keeps it for the paper rewrite
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11
- **Depends on:** 348c (done), 288c, 367c
- **Read:** `results/papers-check/report.md` (348c); `model-specs/limitations.md` (367c); the 288c run record; `results/headline/predictions.md`; `project/OVERVIEW.md`

## Goal
348c found five claims in the papers that the model contradicts or bounds (the mechanism never fails; SRR at year 3; replacement within a decade of the LRR fill; the growth premium fills the reserve; the working majority gets a stake once the dividend flows). The 288c run and the 361c cap finding add more. Write a note, for the author to decide from, on what the papers should now say. The note proposes; it does not edit a paper (the author's decision).

## Design
A table, one row per paper claim the results touch: the paper and section, the claim as written, the finding that bears on it (with run id and file), whether it is contradicted, bounded or supported, the smallest honest rewording, and the limit to state (from `limitations.md`). Include the new findings: the cap fails at every setting tested, L unbounded, the fund's stock and not the returns the cause of failure, the unreactive baseline, severity beside the shares, the long-horizon limit. A short "what the first paper can claim" paragraph and a "what it must not claim" paragraph. Do not touch `papers/`.

## Stages
- S1: the table and paragraphs after the author has read the run

## Touches
`project/papers-bridge.md` (new).

## Acceptance criteria
- Every row has a source; no paper file changes; the note separates what the results show from what they do not.

## Checks to run
`python3 project/tools/check_agent_docs.py`

## Out of scope
Editing a paper; the crosslink workflow.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1: `project/papers-bridge.md` (14 rows of 348c read against run 8, 7 new-finding rows, what the first paper can and must not claim, what the author decides).
- **Next:** the author reads the note and decides (section 5 of the note).
- **Decisions:** none made; every rewording is a proposal; no paper touched.
- **Gotchas:** the brief said hold until 288c is read; the author said to do it, so it was done on run 8 (provisional numbers, labelled). F6 uses run 8's household-share columns, not 348c's earlier read; the two are not reconciled.
- **Resume:** none.
- **Not run:** no model run, no study; the Actions check on the PR is started, not read.
- **State:** done
<!-- progress:end -->

## Change report
- Task: 372c the papers bridge note (S1)
- Files changed: `project/papers-bridge.md` (new); this brief
- What is different now: one note with a table of 21 rows (F1 to F14 from 348c read against run 8, N1 to N7 for findings after 348c), each with paper:line, the claim, the finding with its source, a verdict (contradicted, bounded or supported), the smallest honest rewording and the limit to state; a paragraph on what the first paper can claim and a list of what it must not; what the results do and do not show; the decisions left to the author
- New or changed interfaces: none; no paper, model file, default or register row changed
- Acceptance criteria: every row has a source: met; no paper file changes: met; the note separates what the results show from what they do not: met (section 1)
- Deviations from the brief: the brief's status was hold until 288c is read; done on the author's instruction after run 8 was recorded (its numbers are provisional and labelled). No paper line in `papers/legacy/` states a cap on L, so row N1 has no paper locus and says so
- Risks / follow-ups: all run 8 figures are provisional (one seed for the point, a labelled fund choice); F6's household-share reading of run 8 is not reconciled with 348c's earlier read; rows F8, F9, F10, F13 and F14 rest on 348c's sources, not on run 8; I re-read 9 of the 42 cited paper lines, the rest are as 348c recorded them
- Instruction friction: none
- Verification: `check_agent_docs.py` rc 0 locally; every number copied from the file named beside it, none recomputed; `standard-checks` on the PR: started, not read
- Overview sections likely needing an update: none
- Commit / branch: code/372-papers-bridge, PR below
