# 548: A second reading of the stacked model builds before they merge

- **Status:** done; PR 353 merged and retired 2026-12-29
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-29
- **Depends on:** none
- **Read:** briefs 531c, 534c, 536c, 514c; `project/WDT.md` 4.6, 4.7, 5.1, 7.6; `model-specs/route-moves.md`; the diffs of `code/531-split-runner`, `code/534-close-differences`, `code/536-route-moves`, `code/514-unit-levers`, each against the one before (the first against `code/508-new-design`)

## Goal
Faults in the four builds are found by someone who did not write them, while fixing them is still cheap.

## Design
Read each diff against its brief and the ruled design. Check: levers off change nothing; each on does what the rule says, with a hand case where one is doubtful; levers together (lien refunds, route moves, unit levers) do not count anything twice. Report findings by branch, worst first, each with a case that shows it. Change no code.

## Touches
`results/548c-build-review/report.md`, `project/progress/548c.md`.

## Stages and session budget
S1: the report, push.

## Acceptance criteria
Each finding has a file, a line and a case; what was not checked is said.

## Checks to run
`check_agent_docs.py`.

## Out of scope
Fixing (agent 3 does); style; speed.

## Open questions
None.
