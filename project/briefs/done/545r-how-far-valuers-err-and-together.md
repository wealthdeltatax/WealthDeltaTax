# 545: How far do professional valuers err, and do they err together?

- **Status:** done; PR 350 merged and retired 2026-12-29
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-29
- **Depends on:** none
- **Read:** `results/543c-declaration-envelope/design.md` and `design-ext.md` (on `code/543c-declaration-envelope`, read only); `project/agents/agent-research.md`

## Goal
543c rests on assumed spreads of valuation error for chattels, art and other assets, proxies for the rest, and an assumed correlation between valuers. Find what evidence exists.

## Design
1. For property, private companies, chattels and art, and other assets: the spread of professional valuations against sale prices, or between valuers of the same asset. State what each figure measures and whether it converts to a standard deviation of log error.
2. Correlation or common error between independent valuers of the same asset.
3. A low, central and high value for each, or "no source found". Say which of 543c's figures would change.

## Touches
`results/545r-valuer-error/`; the reference database if a source is kept.

## Stages and session budget
S1: report, push.

## Acceptance criteria
Every figure has a source that was opened and read, or is marked as not found. Summaries and originals are told apart.

## Checks to run
`check_agent_docs.py`.

## Out of scope
Changing 543c's driver or its inputs (agent 4 decides with the guru).

## Open questions
None.
