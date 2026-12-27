# 526: Clear the suggestions list and check the model-differences table

- **Status:** done; on `main` and retired 2026-12-27
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** none
- **Read:** `project/brief-suggestions.md`; `project/WDT.md` section 12; `project/briefs/open/508c-the-new-design-confirmation-rerun.md` (what it already covers); `project/agents/brief-template.md`; the code each entry names

## Goal
Every suggestion is either briefed, dropped with a reason, or parked on a named event, and WDT.md section 12 says what the code does today. Runs while 508c holds the runners: no model runs.

## Design
1. For each entry without a finished status, check it against `main` (read the named code; do not trust the entry's line numbers).
2. Give it one status: `briefed NNN`, `dropped (reason)` (fixed already, superseded by a ruling, or not worth a session, saying which), or `parked (event)`, such as "after 508c is read".
3. Group what is worth doing into a few briefs by area. New briefs are `hold` or `unassigned`; the author assigns them. A fix that could change a 508c figure says so in its `Asks`.
4. Entries that need the author are listed together at the end of the report, each as one question with your proposal.
5. Section 12: check every row against the code, starting with the two on 519c (threshold under end-point, units in net worth). Change only rows the code shows to be wrong; quote file and line in the report.
6. Move finished entries to `archive/project/2026-12-27/brief-suggestions-finished.md`, as was done on 26 December. Entries not in the `###` format are entries too.

## Touches
`project/brief-suggestions.md`, `archive/project/2026-12-27/`, `project/WDT.md` section 12, `project/briefs/open/` (new briefs), `project/progress/526g.md`. No code.

## Stages and session budget
One stage; push after each group of about ten entries.

## Acceptance criteria
No entry left `open`. Every `dropped` carries a reason and, where it says "fixed", the file or commit. Every changed section 12 row has its code line.

## Checks to run
`check_agent_docs.py` and `build_lane_plan.py --check`.

## Out of scope
Fixing anything. Changing a ruling. The brief 508c.

## Open questions
None at the start.
