# 418: What each brief instructed and reported done, against the code as it stands

- **Status:** hold; S1 done and merged (PR 273, 2026-12-21); S2 is the five part briefs 467c to 471c, assigned by the author as agents free up; this brief is S3, the summary, and the guru's spot checks (agent 6 wrote S1; the author names who writes S3)
- **Agent:** 6
- **Needs:** 467c, 468c, 469c, 470c, 471c
- **Length:** 5
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-14
- **Depends on:** none
- **Read:** `project/briefs/done/` (all, about 393) and `project/briefs/open/`; `project/decisions.md` (the order of rulings); the code and tests at main; `model-specs/lever-register.md`; `project/tools/build_lane_plan.py` for the header format

## Goal
Over 390 briefs have changed the model, each written by one agent and built by another. Compare, brief by brief, what was instructed, what was reported done, and what the code at main actually contains, to find bugs, inconsistencies and mistakes. Runs in parallel with, and independently of, 417c.

## Decisions (author, 2026-12-14)
No source of truth: not the code, not the brief, not the report. The agent lists the differences; the author judges each one.

## Design
**One row per instruction, per brief.** Extract from each brief: the goal, every rule in Decisions and Design, every acceptance criterion, every named file, lever, default and test, and later rulings added by the guru. Then extract what was reported done: the progress block, the change report, the `decisions.md` entry. Then look for it in the code and tests at main.
**Per row, one status:** `matches` (instructed, reported and found); `not in code` (instructed or reported, not found); `in code, not instructed` (found, no brief asked for it); `differs` (found, with different value or behaviour, say how); `superseded` (a later brief or `decisions.md` entry changed it, name it); `contradicts` (two briefs or a brief and the code disagree and neither is superseded); `cannot tell`.
**Supersession.** Build the chain first: briefs that change a lever, default or rule of an earlier brief, from `decisions.md` order and the `Depends on` lines, so an old rule that was deliberately replaced is `superseded` and not a finding.
**Dead and orphan items.** List levers, defaults and modules with no brief that asked for them, and briefs whose changes no code reads (as `schedule_family` and `threshold_basis`, found 2026-12-14).
**Reported versus real.** For each retired brief that says a check passed or a number was produced, confirm the file or test exists and gives that number (a stored result, a test name that runs).

## Parallel split
Split by lane and number range into parts that touch only their own output file under `project/audit/briefs/`: e.g. `001-099`, `100-199`, `200-299`, `300-399`, `400+` and the open ones. Each part is one agent; the guru names the parts and merges the supersession chain first (S1) so every part uses the same chain.

## Touches
`project/audit/briefs/` (new: chain, one findings file per part, summary). No model code.

## Stages and session budget
- S1: the supersession chain, one file for all parts. Checkpoint: pushed; check: every lever in `levers.json` appears in it.
- S2: the parts, in parallel, each its own PR and file. Checkpoint: each part pushed.
- S3: the summary: counts by status, every `contradicts` and `differs`, the dead and orphan list. Checkpoint: pushed; the author then judges each row (outside the agents' work).

## Acceptance criteria
Every brief in `done/` and `open/` has rows; every row has a status with file and line or test name for the code side; the summary lists every non-`matches` row not covered by supersession. No code or brief is changed by this work.

## Checks to run
`standard-checks` (docs only); a spot check by the guru of 10 rows per part against the code.

## Out of scope
Fixing anything; deciding which side is right; briefs of the old v2 model before the v3 rebuild unless the code still reads them.

## Open questions
Whether to include the papers' statements of the model (the guru recommends not, until the author decides what the papers will say).

## Implementation notes
Progress and change reports: `project/progress/418c.md` (the agent's file, 407c).

## Split into parts (guru, 2026-12-20 23:50)
S2 is briefs 467c (001-099), 468c (100-199), 469c (200-299), 470c (300-399), 471c (400-466). Each writes `project/audit/briefs/findings-<range>.md`. This brief now waits for them and then does S3.
