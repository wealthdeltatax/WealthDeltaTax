# 555: What a holder gains by timing a declaration, area against end-point

- **Status:** ready; starts when 508c is merged
- **Agent:** 6
- **Needs:** ~508c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-30
- **Depends on:** 508c
- **Read:** `project/WDT.md` 3, 4.6 to 4.8; `results/508c-new-design/report.md`; `results/543c-declaration-envelope/` (driver)

## Goal
The measure 508c could not give, needed to choose the assessment rule: the gain from bunching a rise into one declaration, or declaring high just before a fall.

## Design
- Single holders through the model's kernel and schedule, as 543c. No model change.
- Strategies against honest yearly or five-yearly declaration: hold and declare once after a long rise; declare a high figure then let it fall; choose the reset date within what the routes allow. Both rules.
- Price paths: fixed gain, market paths, and hand cases of rise then fall. Holder sizes across the rate curve.
- Each gain in present value and as a share of opening value; the state's side beside it. Say what a holder would need to know in advance.

## Touches
`results/555c-timing/`, a workflow named `555c-*` if needed.

## Stages and session budget
S1: strategies and hand cases, push. S2: runs and report.

## Acceptance criteria
Hand cases match the driver. The report answers which rule rewards timing more, and by how much.

## Checks to run
The hand cases; `standard-checks` on the pull request.

## Out of scope
Recommending the rule; checks and auctions (543c).
