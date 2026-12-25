# 501: State the settled choices: Route D, inflation, losses, payments

- **Status:** done; retired unmerged 2026-12-25 (author: the legacy papers are not to be edited). The work stays on branch `write/501-settled-choices` (PR 321 closed), for reference
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24
- **Depends on:** none
- **Read:** `papers/legacy/1_Wealth_Delta_Tax_Whitepaper.md` section 3; `5_Valuing_Wealth.md` sections 3.2, 4.4; `5a` appendix A.4 and E; `project/decisions.md` 2026-12-24; `OA-20261224-04` sections 3 and 4.2

## Goal
The papers say what the author has decided and that does not depend on the rate rule now under study.

## Decisions (author, 2026-12-24)
1. **Route D:** self-valued each window; checked only as a statistical outlier; the bill is calculated then and charged at sale.
2. **Inflation:** nominal; the burden is accepted, for the council and political debate.
3. **Losses:** no general carry-forward. State the consequence: a loss before entry or inheritance cannot offset a later recovery.
4. **No debt for a WDT bill:** tax is taken only down to net worth at the threshold; the rest is written off.
5. **WDT payments and refunds are not counted in the change in net worth.**

## Design
1. List every passage, in all papers, that says otherwise or depends on these. Then edit.
2. **Leave alone:** how a change is taxed (end point or area), what windows do to the amount, and the Route C refund rule. All three are under study (505c, 499c). List those passages for later.
3. Where a point has no home, propose one before writing.

## Touches
`papers/legacy/` (the passages listed), generated site files as the write guide says.

## Stages and session budget
- S1: the passage list, pushed. S2: the edits, the format checker, pull request.

## Acceptance criteria
- Every listed passage edited or left with a reason; no number changed without a source.
- Format checker and site build clean. The author reviews: `NEEDS THE AUTHOR`.

## Checks to run
The write guide's format checks; `standard-checks` on the pull request.

## Out of scope
The model; new results.

## Open questions
None.
