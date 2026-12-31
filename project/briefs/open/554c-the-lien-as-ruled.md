# 554: The pension lien and the lien rate as ruled

- **Status:** underway; agent 5; PR 364 open, then the default switch
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-30
- **Depends on:** 508c
- **Read:** `project/WDT.md` 4.10, 5.1; `results/552c-rules-against-code/report.md` items 1 and 2

## Goal
Bring the two lien differences that move 508c's long-run figures into line with the rules, and measure the change.

## Decisions
Already ruled: refunds reduce a lien first, not limited by cap or floor (5.1); the lien carries the fund's return (4.10).

## Design
- A lever, off by default, that sets every fall against the pension lien first, including a line with no route units, without paying extra cash.
- A lien rate setting that follows the fund's return of the path.
- Rerun 508c's central cells with both on, one at a time and together, same seeds. Report years 1 to 30, 31 to 100, tier 1, retirement year and fund.

## Touches
`model/model_v3/`, lever register, `results/554c-lien-as-ruled/`, a workflow named `554c-*`.

## Stages and session budget
S1: build, tests, the 552c local check reproduced. S2: runs and report.

## Acceptance criteria
Off is byte-equal. The I1 check passes. The report says which 508c figures move and by how much.

## Checks to run
Model tests; `standard-checks` on the pull request.

## Out of scope
Liens on kept auctions and resets; sales; closure bonds.

## Added (guru, 2026-12-30)
- Include the death reset bill: `forced_reset_lien on` carries it to the next death, but `WDT.md` 4.10 repays a lien at death (552c). Either repay it at that death or show that no kept cell uses the lever, and say which.
- Then, in its own pull request (author, 2026-12-30): switch the defaults listed under 'For the author to rule' in `results/508c-new-design/report.md`, with 554c's two levers on. `assessment_rule` stays as it is. Pension shortfall at collection stays written off.

## Added (guru, 2026-12-31): the default switch (author)
- First merge main into pull request 364 and resolve `core/kernel.py` and `model-specs/parameter-provenance-ranking.csv` (536c, 514c, 546c, 549c merged ahead of it).
- Then, in its own pull request: option 1 of the progress file. Every listed setting and both lien levers become defaults, except `fund_units`, `unit_holders`, `units_in_base`.
- The author approves re-pinning the tripwire baseline and fixtures in that pull request (2026-12-31). Report each headline figure before and after.
- `refund_form units` with `lien_refunds` and reset timing stopped on I1 without the other 508c settings (546c, `project/brief-suggestions.md`): check the default run does not, and trace it if it does.

## Added (guru, 2026-12-31): before the default switch merges (author)
- `test_shared_walk`: the whole-grid tolerance becomes 1e-4, with the reason beside it. This is the author's ruling; the byte-for-byte test beside it is unchanged.
- **Do not merge pull request 369 yet.** First find which settings move the headline ranges (top of `S_high`: long-run net revenue 14.5 to 29.6% of GDP, burden with settlement at death 48.6 to 76.4% a year; also O3, 100 to 125%). Switch them on one at a time and leave one out, on those outputs. Say for each large move whether it is what the rules give or a fault, with one traced household line. A fault is fixed in its own pull request first.
- Report to the author, who then says whether to merge.

## Added (guru, 2026-12-31): the old figures carry a fault (559c)
Under `route_d_timing annual`, on market paths, Route D bills above the units held are never collected (`results/559c-unpaid-route-d/report.md`; fix in pull request 371). Part of the headline move is this fault going away with reset timing. In the attribution, separate it: compare against `main` with 371's fix as well as against `main` as it is.
