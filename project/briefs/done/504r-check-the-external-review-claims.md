# 504: Check the external review's legal and literature claims

- **Status:** done; PR 319 merged and retired 2026-12-25
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24
- **Depends on:** none
- **Read:** `project/inbox/from-openai/OA-20261224-04-consolidated-external-review-and-response.md` sections 2.5, 2.9, 5 (brief I); `project/agents/agent-research.md`

## Goal
Know which of the report's outside claims can be quoted.

## Design
One row per claim: IMF "How to tax wealth" (2024); German ruling of 22 June 1995; Dutch ruling of 24 December 2021 and the 2029 actual-return system; US Billionaires Income Tax bill; UK capital gains loss rules; French and Californian proposals; Guvenen and others; Kaplow (NBER 3709); Auerbach; Vickrey 1939. Each: verified, wrong, or not opened, with a quote of at most 30 words, a locator, URL and date. Separate legal fact, finding, argument and the reviewer's reading.

## Touches
`research/notes/504r-external-review-claims.md`; `literature/` only as the research guide allows.

## Stages and session budget
One stage.

## Acceptance criteria
Every claim above has a row; nothing filled from memory.

## Checks to run
`python -I project/tools/check_agent_docs.py`.

## Out of scope
Judging the WDT; editing papers.

## Open questions
None.
