# 372: The papers bridge note: what the 288c findings change in the papers

- **Status:** ready (priority set by the author and the guru, 2026-12-12): after 370c
- **Agent:** 2
- **Needs:** ~370c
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
- **Done:** nothing yet.
- **Next:** hold until 288c is read.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** hold
<!-- progress:end -->
