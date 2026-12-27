# 517: Understand the open items of WDT.md section 11

- **Status:** done; PR 336 merged and retired 2026-12-26
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** none
- **Read:** `project/WDT.md` section 11; `project/decisions.md`; `results/` of 505c, 510c, 502c, 446c, 483c, 434c, 515c, 507c, 514c as each item needs; OA-20261225-09

## Goal
The author wants to understand each open item before ruling on it.

## Design
Theory and existing results; no new runs. For each item: what it is in plain words; the choices; what each changes and for whom, with a worked example where it helps; what is already known (with its source); what is not known; the cheapest way to find out; a recommendation or why none.

Items: area against end-point (say what 508c will add, do not repeat it); the rate ceiling; window charges; the start-up source; the liquidity facility; a time charge on corrective auctions; units for other government bills; how each decile is affected against today.

## Touches
`results/517c-open-items/report.md`. No model change.

## Stages and session budget
One stage; push after each two items.

## Acceptance criteria
- Every item covered under those headings, readable by the author without opening the sources.
- A closing table: item, what is needed to settle it, whether it blocks the papers.

## Checks to run
None beyond `standard-checks` on the pull request.

## Out of scope
Ruling; new model runs; the legacy papers.

## Open questions
None.
