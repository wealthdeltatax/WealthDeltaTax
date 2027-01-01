# 555: What a holder gains by timing a declaration, area against end-point

- **Status:** done; PR 367 merged and retired 2026-12-31
- **Agent:** 6
- **Needs:** none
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

## Added (guru, 2026-12-30): checks, and entry against later declarations
The author chooses the assessment rule by the pressure on declarations, so the timing gain is wanted with the checks a holder would face.

- **Checks, both rules.** Run each strategy with and without the ruled checks (`project/WDT.md` 4.7), as 543c's driver (`report-ext.md`): 1 sigma on the opening or entry figure, 2 sigma later, the chance of a look rising with age, a held figure judged against today's value, the cost as ruled. Without checks is the bound; with checks is the central answer. This replaces "checks and auctions" under Out of scope.
- **Where the low figure sits.** 508c's cells declare one ratio at entry and for life, heirs included, so they cannot say which part gains (OpenAI note OA-20261230-02, on `origin/inbox/openai`). Run apart: low or high at entry only, then honest; honest at entry, then low or high; both. Report the first 30 years and the whole horizon, tax and refunds, discounted and not.
- Say how a paper fall from an honest entry figure to a low one is treated (basis, refund cap, floor), from the code, and flag any difference from `WDT.md` 5.

## Added (guru, 2026-12-31): S1 choices
The 60-year horizon ending in a sale, no heir, and the annual window are accepted. State them in the report, and that 543c ran the refund floor from the entry figure without the threshold floor.
