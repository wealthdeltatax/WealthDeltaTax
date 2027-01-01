# 521: Who gains and who pays, by decile, on the new design

- **Status:** hold; S1 done on `code/521-deciles`; S2 after 560c S1 (the I1 fix)
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** 508c
- **Read:** `results/517c-open-items/report.md` section 8; `results/434c-*/`, `results/505c-area-rule/`, `results/515c-*/`; `results/508c-new-design/`

## Goal
One table per decile of what households pay and are relieved of against today, year by year, before any paper says who gains.

## Decisions (author, 2026-12-26)
A household study after 508c. Expectation to test (515c): small differences low down, growing with wealth.

## Design
Rerun 434c's household study on 508c's design, under area and end-point: tax paid and tax relieved, by wealth decile and by income decile, for years 1 to 10, 11 to 30, 31 to 100 and after retirement; the spread inside a decile; the levy's and retired business taxes' incidence stated as an assumption with a low and high case.

## Touches
`results/521c-deciles/`, a workflow named `521c-*`. No model change.

## Stages and session budget
S1: plan and cost, push. S2: runs. S3: report.

## Acceptance criteria
The tables above; where 434c or 515c overlap, the difference is explained.

## Checks to run
The driver's smallest case; `standard-checks` on the pull request.

## Out of scope
Changing defaults or the model; papers.

## Open questions
None.

## After 508c's rerun (guru with the author, 2026-12-28)

Show liens written off, by decile. Label defined-benefit pensions, annuities and the State Pension as not covered (`research/notes/OA-20261228-02-wdt-pension-trap.md`).

## Released 2026-12-29: order and conflicts (author, with the guru)

- Moved to agent 5. S1 (plan, cost, driver) now. S2 starts only when 508c and 534c are merged and the affected 508c cells are rerun.
- No model change, so no code conflict. The driver must read the lien and unit output fields as 508c and 534c leave them: check them again after merging `main`.
- S2 takes many runners: see the run order in `project/STATUS.md`.

## Ruled for S2 (author, 2026-12-29)
The two choices in `project/progress/521c.md` are accepted: the low and high incidence cases as S1 set them, and "after retirement" read as after all nine taxes are retired.

## Added (guru, 2026-12-30)
Baseline for runs: 508c's new arms plus 554c's two lien levers, once 554c is merged. Refunds do not yet reduce the pension lien in every case (`results/552c-rules-against-code/report.md`), which moves long-run receipts. If the author has not switched the defaults by then, set the levers in the driver.

## Added (guru, 2026-12-31): what the finished briefs change
- 508c and 534c are merged.
- 550c: a line is one representative household, so the model holds no spread inside a decile. Report the spread between lines only and say so; do not present it as the spread between households. 550c found receipts in years 1 to 30 low by 3 to 18% for this reason (`results/550c-spread/report.md`).

## Added (guru, 2027-01-01)
- The default switch is merged (369). 560c fixes an accounting fault that stops some long-run points (554c follow-up 2): merge main after 560c S1, and list any point left out.
