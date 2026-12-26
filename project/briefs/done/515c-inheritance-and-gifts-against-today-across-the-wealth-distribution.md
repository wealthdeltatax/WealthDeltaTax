# 515: Inheritance and gifts against today's system across the wealth distribution

- **Status:** done; PR 333 merged and retired 2026-12-26
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** 510c, 513c, 434c (household arm)
- **Read:** `results/510c-rate-rules/{hand.py,hand.md}`; `results/513c-gifting/`; `results/434c-ldw-household/`

## Goal
510c and 513c compare holdings in the tail. The author expects far smaller differences from today in the lower deciles, who are most WDT payers, growing with wealth. Test it, and report the sign at each level as well as the size.

## Decisions (author, 2026-12-26)
Transfers are taxed as received; the heavier charge on inheritance is accepted.

## Design
1. Wealth levels: the decile points and the top 1% and 0.1% of the repo's wealth data (name the source), plus 510c's top holder as the check.
2. At each level: what is inherited, and the tax over holding and passing it (the holder's tax on the rise plus the heir's on receipt), under WDT area (end-point beside it) and today's inheritance and capital gains tax, sources cited. One heir and two.
3. At these levels today's allowances matter: show a single person and a couple (spouse exemption, both nil bands, residence nil band), with a home where the decile's wealth is mainly a home. Say how the WDT threshold treats the same cases.
4. Give pounds and share of the amount passed. Say where WDT is higher than today.
5. Separately, a table of total tax by decile against today only if the merged household arm already holds it; cite it, do not rerun.

## Touches
`results/515c-inheritance-deciles/`; no model change.

## Stages and session budget
One stage: tables, report, pull request.

## Acceptance criteria
The top-holder row equals 510c's. Each level states which system charges more.

## Checks to run
`check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
New rules; paper text.

## Open questions
None.
