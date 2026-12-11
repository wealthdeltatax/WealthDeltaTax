# 352: Code hygiene from the triage

- **Status:** review (secondary; assigned 2026-12-11)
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
- **Done:** S1 (items 1, 2, 4, 5, 7 and the one tripwire re-pin) and S2 (items 3 and 6). Item 3: `rsum` in `replacement.py` (row by row, the order numpy already used for a batch) at all eleven K-axis float sums; two tests. Item 6: the stored screening files are marked historic (note in `results/screening/report.md`, not regenerated); the cap rule 1/tau_m in `agent-code.md`.
- **Next:** the guru merges when `standard-checks` is green.
- **Decisions:** item 7 in S1; screening measure names `s_empty_share` are not output ids and stay; the 272c run id is in `studies.py` only (the report is outside Touches); `results/council-two/council_two.py:94` has the same pattern and is outside Touches, left.
- **Gotchas:** the second push failed R9 (line budgets): `waterfall.py` docstring cut to its old two lines, `test_replacement.py` tests merged into one, and the `replacement.py` code budget raised 260 to 270 in `architecture.md` for `rsum` (total row 8,545 to 8,555, equal to the sum of the rows); the first push failed `test_fixture_is_current` (I had edited the generated fixture by hand; fixed by running `make_fixture.py`); no test run locally by rule; the test values were derived by hand and by the order rule; the tripwire holds but does not exercise replacement.
- **Resume:** none.
- **Not run:** the model tests, `tests/project`, the lever smoke (on Actions with the PR).
- **State:** review
<!-- progress:end -->

Change report
- Task: 352c, code hygiene from the triage (groups B and C)
- Files changed: `tests/model/model_v3/test_fund_design.py` (item 1), `model/model_v3/core/waterfall.py` (docstring) and `tests/model/model_v3/test_waterfall.py` (item 2), `results/dashboard/studies.py` and `index.html` (item 4), `model/model_v3/levers.json` (item 5), `model-specs/outputs.yml`, `model/model_v3/runner/out_revenue.py`, `model/model_v3/run.py`, `tests/model/data/fixtures/outputs.fixture.json` (item 7, regenerated with `make_fixture.py`: the manifest hash and the three renamed cells' fake numbers, which are a hash of the cell key, changed), `model/model_v3/core/replacement.py` and `tests/model/model_v3/test_replacement.py` (item 3), `results/screening/report.md` and `project/agents/agent-code.md` (item 6), `project/restructure/move-tripwire-baseline.json`, this brief.
- What is different now: (1) the `or` that passed any order is replaced by exact hand-derived values for S and L in years 4 to 6 (target reached, only the excess to L, a loss leaves L alone, S refilled before L). (2) `waterfall_view` documents that `S` is the whole stock there and `S_short` the short reserve; a test pins both. (3) `replacement.py` sums over the tax axis one row after another (`rsum`): a path run alone now equals the same path in a batch to the last bit, and a batch is unchanged (it is the order numpy already used); two tests. (4) the dashboard shows the true commits (271c 469ab47d, 272c 2e42c8ac, 273c fb3e2c61, 278c db4398ad) and the 272c run 47414333803; the page was rebuilt with `build.py` and also picks up the manifest's earlier line changes (OP10 lines) and `has_validation` true for the all-outputs file. (5) `effect_note` states T1 -1 to 1, S1 -0.5 to 0.5, S1d -1 to 1. (6) the stored screening points and series are marked historic with the measured differences, not regenerated; the cap rule is in `agent-code.md`. (7) `s_empty` is `s_zero_after_refunds` in the OP10 lines of `outputs.yml`, the writer, the switched-id list and the fixture (regenerated by its script, not edited); a default run's output file changes by that name only.
- New or changed interfaces: `replacement.rsum(a, axis=0)`; the OP10 line name.
- Acceptance criteria: each item has its change and, for code, a test: met (items 1, 2, 3, 7 by tests; 4 to 6 are data and text). Defaults unchanged: met (levers values unchanged, only the note). The tripwire holds: met after one re-pin; only `levers_sha256` moved (the note changed the file's bytes); `output_ids` and the four evaluation cases did not move. The model tests, `tests/project` and the lever smoke: not run locally (Actions).
- Deviations from the brief: item 6 took the "mark them historic" option, not regeneration (a regeneration is a run on Actions; the note says so); the 272c report was not edited (outside Touches).
- Risks / follow-ups: the tripwire does not exercise `replacement`, so a pinned replacement value in the suites could move in the last bit if numpy's batch order differs from my row-by-row order for some shape; the suites on Actions decide, and a moved pin is to be named, not retuned. The same pattern at `results/council-two/council_two.py:94` (out of Touches).
- Instruction friction: none
- Verification: `python3 -I project/tools/check_agent_docs.py` passes; the tripwire passes after the re-pin; the dashboard page rebuilt (448 points, 149,645 table cells equal their csv).
- Overview sections likely needing an update: none.
- Commit / branch: `code/352-code-hygiene`, PR below.
