# 513: Lifetime gifting against today's system at death

- **Status:** done; PR 330 merged and retired 2026-12-26
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** 503c (gifts and family splitting), 510c (today's system)
- **Read:** `results/503c-spending-gifts/`; `results/510c-rate-rules/{report.md,hand.py,hand.md}`

## Goal
A large holding leaves the heir far less under WDT than today (510c: a top holder ending at 200 leaves 14 to 22 against 106 to 161, GBP m). How much does giving through life close that gap?

## Design
Same holdings and growth as 510c's heir table. WDT: no gifts; gifts to one, two and four recipients, early, steady and late; recipients with and without wealth. Today: the same gift patterns under inheritance tax's lifetime gift rules and capital gains on gifts, sources cited. Show what the family holds, total tax by each system, and what the giver gives up in control and own wealth. Say where the gap stays.

## Touches
`results/513c-gifting/`; no model change.

## Stages and session budget
One stage: tables, report, pull request.

## Acceptance criteria
With no gifts, the figures equal 510c's. Both systems are given their gift strategies.

## Checks to run
`check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
New rules; paper text.

## Open questions
None.
