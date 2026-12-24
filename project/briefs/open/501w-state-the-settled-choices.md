# 501: State the settled choices plainly: windows, Route D, inflation, losses

- **Status:** ready; agent 5
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** should WDT payments and refunds be left out of the change in net worth (the model leaves them out; no paper rule found)
- **Author/date:** K. Ogata with the guru, 2026-12-24
- **Depends on:** none
- **Read:** `papers/legacy/1_Wealth_Delta_Tax_Whitepaper.md` section 3; `5_Valuing_Wealth.md` sections 3, 4.4; `5a` appendix A.4 and E; `project/decisions.md` 2026-12-24; `model/model_v3/core/window.py` (docstring); `OA-20261224-04` sections 3 and 4.2

## Goal
The papers say what the author has decided, where they are now silent or outdated.

## Decisions (author, 2026-12-24)
1. **Windows** (the whitepaper is outdated): a window changes the amount, not only the timing. The rate is read once, at the window's end, on the whole change. 1, 2, 3, 5 or 7 years, the taxpayer's choice.
2. **End-point rate:** intended. Equal start and end values can give different bills by path. Do not present the speed effect as aimed at the largest fortunes.
3. **Route D:** self-valued each window; checked only as a statistical outlier; the bill is calculated then and charged at sale.
4. **Inflation:** nominal; the burden is accepted and is for the council and political debate.
5. **Losses:** no general carry-forward. State the consequence: a loss before entry or inheritance cannot offset a later recovery.
6. **No debt for a WDT bill:** tax is taken only down to net worth at the threshold; the rest is written off.

## Design
1. List every passage, in all papers, that says otherwise or depends on it (timing-only windows, "equivalent to annual assessment", "no liability accrues" on Route D). Then edit.
2. Do not touch the Route C refund rule or the refund cap: they wait for 499c. List the passages for it (the appendix caps refunds in pounds, the code in units).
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
The model; new results; the reviewer's curve formula.

## Open questions
The Asks line: write nothing on it until ruled.
