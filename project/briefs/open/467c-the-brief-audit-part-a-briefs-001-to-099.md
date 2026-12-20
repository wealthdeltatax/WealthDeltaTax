# 467c: The brief audit, part A: briefs 001-099 against the code

- **Status:** hold; unassigned (the author assigns as agents free up); PR 273 (418c S1, the chain) merged 2026-12-21; may start
- **Agent:** none
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-20
- **Depends on:** 418c S1 (the supersession chain, merged first by the guru)
- **Read:** `project/briefs/open/418c-*.md` (the method: Goal, Decisions, Design; follow it exactly); `project/audit/briefs/chain.md` and `depends-on.md` (the chain; do not rebuild it); the briefs 001-099 in `project/briefs/done/` and `open/`; `project/decisions.md`; `model-specs/lever-register.md`; the code and tests at main

## Goal
Part A of the 418c brief audit: for each of the 98 briefs numbered 001-099 compare what was instructed, what was reported done, and what the code at main contains, and write one row per instruction. No source of truth: list the differences, the author judges each. Note: the old v2 model; read only briefs whose changes the v3 code still reads (the brief's out of scope rule); a brief the v3 rebuild dropped gets one row `superseded` naming the rebuild.

## Method (from 418c; read it there)
One row per instruction (goal, every rule, acceptance criterion, named file, lever, default, test, later ruling), then the reported side (progress block, change report, `decisions.md` entry), then the code and tests. One status per row: `matches`, `not in code`, `in code, not instructed`, `differs` (say how), `superseded` (name the later brief or entry, from the chain), `contradicts`, `cannot tell`. Code side cites file and line or test name. For each retired brief that says a check passed or a number was produced, confirm the file or test exists and gives that number. List dead and orphan items found in the range.

## Output
`project/audit/briefs/findings-001-099.md` only (a table per brief, then a short summary: counts by status, every `differs` and `contradicts`, the orphans). Touch no other file except `project/progress/467c.md`. No code or brief is changed.

## Stages and session budget
- S1: the first half of the range. Checkpoint: pushed, progress block updated.
- S2: the second half and the summary. Checkpoint: pull request green on `standard-checks` (docs only).
Stages are the order of work, not session limits; each ends with a push. Manual mode.

## Acceptance criteria
Every brief in the range has rows; every row has a status with the code side cited; the summary lists every non-`matches` row not covered by the chain. Nothing outside the findings file and the progress file changes.

## Checks to run
`standard-checks`; `check_agent_docs.py`; `build_lane_plan.py --check`. The guru spot-checks 10 rows against the code.

## Out of scope
Fixing anything; deciding which side is right; the other ranges; the papers' statements of the model.

## Implementation notes
Progress and change reports: `project/progress/467c.md`.
