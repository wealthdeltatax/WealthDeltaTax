# 352: Code hygiene from the triage

- **Status:** ready (secondary; assigned 2026-12-11)
- **Agent:** 4
- **Needs:** none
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
- **Done:** S1: item 1 (the `or` replaced by exact values, hand-derived), 2 (docstring and test for `S` in `waterfall_view`), 4 (true commits for 271c, 272c, 273c, 278c and the 272c run id 47414333803 in `studies.py`; page rebuilt with `build.py`, which also brings in earlier manifest drift), 5 (`effect_note` ranges), 7 (`s_empty` renamed `s_zero_after_refunds` in `outputs.yml`, `out_revenue.py`, `run.py`, the fixture; the fixture's manifest hash updated); the tripwire re-pinned once (only `levers_sha256` moved; `output_ids` and the four evaluation cases unchanged).
- **Next:** S2: items 3 and 6.
- **Decisions:** item 7 done in S1 (it touches the manifest, which the one re-pin covers); the screening measure names `s_empty_share` in study scripts and stored points are not output ids and stay; `results/stall-detector/report.md` is outside Touches, so the run id is in `studies.py` only.
- **Gotchas:** no test run locally by rule; the new test values were derived by hand.
- **Resume:** none.
- **Not run:** the model tests, `tests/project` and the lever smoke (on Actions with the PR).
- **State:** in progress
<!-- progress:end -->
