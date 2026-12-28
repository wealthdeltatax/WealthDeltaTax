# 528: Precedent for attribution

- **Status:** done; PR 343 merged and retired 2026-12-27
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** none
- **Read:** `project/WDT-attribution.md`; `project/agents/reference/research/reference-workflow.md`

## Goal
Show where the attribution rules have working precedent and where they are new, before they go into a paper. This brief is the confirmed scope; no scope template is needed. UK first, other countries where they do it better or differently.

## Design
One note, `research/notes/528r-attribution-precedent.md`, four questions:
1. **Shared control.** How law and tax attribute a company, trust or charity that several people control, and what happens when they disagree or nobody will be named.
2. **Registers.** Beneficial or controlling ownership registers: what counts as control, stated shares, how they are checked, known failures.
3. **Retained rights.** How a life interest, lifetime occupation, income right or right of first refusal is valued when the asset is transferred (inheritance tax, stamp duty, accounting, courts).
4. **No bid.** What an auction with no bid is taken to show about value, in tax and insolvency.

Each answer ends with: supports the rule, against it, or silent, naming the point of `WDT-attribution.md`. The WDT adds no use or benefit test (2.2): report where others do, without proposing one. Claims carry a quote, locator, URL and date (research guide, source confirmation).

## Touches
The note, `project/progress/528r.md`. Proposed references are listed in the note only; nothing added to the bibliography.

## Stages and session budget
One question, one push.

## Acceptance criteria
All four answered or marked "not found"; every source read or labelled not read; gaps stated.

## Checks to run
`check_agent_docs.py` and `build_lane_plan.py --check`.

## Out of scope
Design recommendations. Editing `WDT-attribution.md`.

## Open questions
None.
