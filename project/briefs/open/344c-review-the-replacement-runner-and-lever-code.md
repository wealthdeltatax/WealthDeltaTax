# 344: Review the replacement runner and lever code

- **Status:** ready (secondary task; released by the author 2026-12-09 while 288c waits on 341c)
- **Agent:** 6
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
- **Done:** S1 the lever-by-lever table (47 keys of `levers.json`); S2 the findings (15 mismatches, the `levers.csv` coverage, test gaps, runner tidy-ups) and four entries in `project/brief-suggestions.md`.
- **Next:** the guru reads `results/code-review/replacement-runner-levers.md` and routes the four suggestions.
- **Decisions:** `levers.csv` coverage judged against `levers.json` keys, as the brief asks; the effect-note ranges were already in the suggestions file (333c), so not repeated.
- **Gotchas:** none.
- **Resume:** branch `code/344c-lever-review`.
- **Not run:** nothing run; no file under `model/` touched. Behaviour read against the notes for `pace_carry`, `levy_phase` and `fund_cap` only.
- **State:** done
<!-- progress:end -->

```
Change report
- Task: 344c Review the replacement runner and lever code
- Files changed: results/code-review/replacement-runner-levers.md (new); project/brief-suggestions.md (four entries appended); this brief.
- What is different now: nothing in the model. Findings: `levers.csv` is built from the register tables, so 20 of the 47 lever keys (fund_cap, cap_release, reserve_unit_gdp, l_bound, the five promise regime keys, promise_k, promise_fall, retirement_pace, levy_phase and years, the four gov_cost keys, two dead keys) have no row of their own; the register's retirement-order default (one at a time) is not the file's (parallel); three statuses and the n, s ranges are stale; `effect_note` ranges are stale (already suggested); `schedule_family` and `threshold_basis` have no reader; `gov_cost_floor` has no test above 0; runner.py can free about 25 lines.
- New or changed interfaces: none.
- Acceptance criteria: a row per lever (register, range, default, reader, test): met (47 rows, register by line, tests by name search); each mismatch with file and line, no code changed: met.
- Deviations from the brief: none. The test column counts name hits, not coverage.
- Risks / follow-ups: the four suggestions; 288c's `levers.csv` as written would show the register's default for the retirement order.
- Instruction friction: none new.
- Verification: `check_agent_docs.py` passes; no file under `model/` changed, so the tripwire was not run.
- Overview sections likely needing an update: the lever register (guru).
- Commit / branch: code/344c-lever-review, PR below. READY TO MERGE (diff inside Touches, plus this brief).
```
