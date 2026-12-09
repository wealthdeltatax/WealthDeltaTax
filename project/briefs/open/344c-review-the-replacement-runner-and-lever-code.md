# 344: Review the replacement runner and lever code

- **Status:** hold (secondary task; released by the guru only after 288c is dispatched; the author's rule 2026-12-09: all focus goes to 288c)
- **Agent:** none
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-09
- **Depends on:** none
- **Read:** `model/model_v3/core/replacement.py`, `runner/runner.py`, `out/final_run.py`, `levers.json`, `lever_smoke.json`; `model-specs/lever-register.md`; `model-specs/architecture.md`

## Goal
A read-only review of the replacement, runner, final-run writer and lever code against the lever register: does each registered lever do what the register says, with the stated range and default, and does the final-run writer record every lever in `levers.csv`?

## Design
For each lever in `levers.json`: the register row, range, default, the code that reads it, and whether a test covers it. List mismatches, stale text (for example the `effect_note` ranges), and levers with no test. Also review `runner.py` (at its line budget) for tidy-ups that would free lines. Do not fix. Write `results/code-review/replacement-runner-levers.md`; append real defects to `project/brief-suggestions.md`.

## Stages
- S1: the lever-by-lever table
- S2: the findings and suggestion entries

## Touches
`results/code-review/replacement-runner-levers.md`, `project/brief-suggestions.md` (append only)

## Acceptance criteria
- A row per lever: register, range, default, reader, test.
- Each mismatch listed with file and line; no code changed.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the tripwire if any file under `model/` is touched (it must not be).

## Out of scope
Any change to a model default or result; anything that touches the 288c run or its driver; a rerun of any study.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** hold
<!-- progress:end -->
