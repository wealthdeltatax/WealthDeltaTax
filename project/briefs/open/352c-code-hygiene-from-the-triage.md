# 352: Code hygiene from the triage

- **Status:** hold (secondary; after 341c and 350c S2, so it does not conflict with the gating work)
- **Agent:** none
- **Needs:** 341c, 350c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-10
- **Depends on:** 343c (done), 345c (done)
- **Read:** `project/suggestions-triage.md` groups B and C

## Goal
The small defects the triage kept: the group B and C items.

## Design
1. The `or` assertion in `test_short_reserve_is_refilled_before_the_long_reserve` (suggestion: Fund wiring, defect 2).
2. `waterfall_view`: the key `S` is the whole stock and `S_short` the short reserve; rename or document it, with a test.
3. A path run alone against its batch: write the `(phi * base).sum(axis=0)` pattern (`replacement.py:111`) as an explicit row-by-row sum; trace the last-bit difference; pins may move, so say which.
4. The dashboard's true commit and run id for the four studies (`results/dashboard/studies.py`).
5. `levers.json` `effect_note`: the current ranges of T1, S1 and S1d.
6. Saved household series and the stored 217c points: regenerate on main with equality checks against aggregates, or mark them historic; put the tax-multiplier cap rule (1/tau_m, 1.111) into `agent-code.md`.
7. Rename the output id `s_empty` to `s_zero_after_refunds` in `outputs.yml`, the fixtures and every reader (author ruling 2026-12-10); a default run's output file changes by that name only; re-pin the tripwire once for all items.

## Stages
- S1: items 1, 2, 4, 5 and the tripwire re-pin once
- S2: items 3 and 6

## Touches
`model/model_v3/core/`, `tests/`, `results/dashboard/`, `levers.json`, `results/screening/`, `agent-code.md`, the tripwire baseline.

## Acceptance criteria
- Each item has its change and, for code, a test; defaults unchanged; the tripwire holds.

## Checks to run
The model tests, `tests/project`, the tripwire, the lever smoke, `python3 project/tools/check_agent_docs.py`.

## Out of scope
Any change to a default or a result; the 288c run.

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
