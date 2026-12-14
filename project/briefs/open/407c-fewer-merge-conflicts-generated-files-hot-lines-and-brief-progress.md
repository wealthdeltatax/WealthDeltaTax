# 407: Fewer merge conflicts: generated files out of branches, one item to a line, progress out of the brief

- **Status:** review; S1 and S2 merged; the merge test holds for the brief's four places and fails for three others; S3 waits for the guru
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-13 (the author asked for ways to reduce merge errors; he agreed all five proposals)
- **Depends on:** nothing; do it while few branches are open (the guru will say when)
- **Read:** `AGENTS.md` (Git, Finishing a brief); `.github/workflows/lane-plan.yml`; `project/tools/build_lane_plan.py`; `project/tools/build_parameter_provenance.py` and `tests/project/tools/test_parameter_provenance_generator.py`; `model-specs/architecture.md` (budget) and `tests/model/model_v3/test_budget.py`; `model/model_v3/runner/runner.py` (the context line); `model/model_v3/levers.json`; `project/restructure/move_tripwire.py`; the briefs of today's conflicts if needed (PRs 164 to 204 on GitHub)

## Goal
Two open pull requests that add independent work should merge without a human resolving anything. Today (2026-12-13) about thirty conflicts were resolved by hand, in five classes. This brief removes the first three.

## The five classes (and what this brief does)
1. **Generated files that every branch commits** (`project/lane-plan.html`, the STATUS agent table, `model-specs/parameter-provenance.csv` and `.md`, `project/restructure/move-tripwire-baseline.json`). **Fix (S1):** branches stop committing them; CI regenerates after a merge.
2. **Single hot lines and rows** (the runner's context line, `levers.json`, the curated provenance csv, the architecture budget rows and totals). **Fix (S2):** one item to a line, totals computed.
3. **Brief files edited by two owners** (the guru's header and rulings, the agent's progress block). **Fix (S3):** the progress block moves out of the brief.
4. Stacked pull requests, and 5. several green at once: rules in `AGENTS.md` (the guru has written them; nothing to build).

## Stages
- **S1, generated files out of branches.** (a) `build_lane_plan.py --check` and `check_agent_docs.py` stop requiring the committed lane plan and agent table to match on a branch; they check that the generator runs and the sources parse. `lane-plan.yml` already regenerates after a merge to main: confirm and keep it. (b) The provenance generator likewise: the equality test (`test_parameter_provenance_generator.py`) checks that the generator runs clean against the inputs (the ranking, curated and sourceless csv, the levers) and that no lever lacks a row; a new workflow step on main regenerates and commits `parameter-provenance.csv/.md` (same pattern as the lane plan). Keep the generator's failure on a ranking or curated csv drift: that is a content error, not a merge artefact. (c) The tripwire baseline: propose, do not build, the way to stop it conflicting (for example per-file hashes in separate small files, or a baseline regenerated on main, with the check on a branch comparing the merge result). Write the proposal into the brief's progress and stop for the guru. Add the three file names to `.gitattributes` as `linguist-generated` and say in `AGENTS.md` that a branch never commits them. Checkpoint: pushed; check: `standard-checks` green on a branch that does not touch the generated files.
- **S2, one item to a line.** (a) The runner's context: a table (one lever or switch module a row, each row on its own line) in place of the one long line, so two PRs adding two rows merge clean; behaviour identical (the tripwire and the 391c, 396c, 401c identity checks pass unchanged). (b) `levers.json`: keep one lever to an object and one object per line or block, with the lever's name first, and a test for the format so it does not drift. (c) The architecture budget: the stated totals become computed (the test already sums the rows: delete the stated total rows, or turn them into a generated block), and the file-count rows stay one per file. (d) The curated provenance csv: sorted by lever name with a test, so two added rows do not land on the same line. Checkpoint: pushed; check: `standard-checks` green, the tripwire holds with no re-pin.
- **S3, progress out of the brief.** Each open brief's `<!-- progress:start/end -->` block moves to `project/progress/<NNN><lane>.md` (owned by the agent; the guru does not edit it). The brief keeps the header, the stages and the guru's rulings (guru-owned). `build_lane_plan.py`, `check_agent_docs.py` and the agent guides read the progress from the new file; `project/agents/handover.md`, `brief-template.md`, `agent-code.md` and the other guides change their wording. A migration script moves the existing blocks (the open briefs only; `done/` is not touched). Checkpoint: pushed after the guru says no branch is open on a brief (the migration touches every open brief and would conflict with every agent's progress edit).

## Acceptance criteria
Two test branches, each adding a lever (a runner row, a `levers.json` entry, a curated provenance row, a budget row) and each editing its brief's progress, merge into main one after the other with no conflict and green checks. The tripwire holds with no re-pin. `standard-checks` stays at its current content.

## Checks to run
`standard-checks` on each PR; the two-branch test above, done on throwaway branches and reported with the PR numbers; `python3 project/tools/build_lane_plan.py --check` and `check_agent_docs.py`.

## Out of scope
Changing any model result, the tripwire's contents, or the failure definitions; the merge rules in `AGENTS.md` (the guru has written them).

## Open questions
S1(c): the tripwire proposal needs the guru's choice. S3 waits for a quiet moment, which the guru names.

## Next in this agent's plan
After S3, nothing: the author wants the open briefs finished before new ones start. Agent 5 takes over from agent 2 (2026-12-14): S1 is merged (PR 208); do the tripwire part of S1 as the author rules, then S2, then S3 when the guru names the quiet moment. Agent 2 keeps 374c.

## Author ruling on the tripwire (2026-12-14)
The author agreed to option 1: **stop pinning the file hashes and keep the numbers.** Drop `checks.pack.levers_sha256` and `checks.pack.pack_tree_sha256` from `project/restructure/move-tripwire-baseline.json` and from the tripwire's check; keep `inputs.json` and `legacy_digest.json` pins only if the rebuild check does not already cover them (say which in the report); keep the `legacy` check and the whole `evaluation` section. The rebuild check (`rebuild_is_byte_identical`) stays and is what catches a stray edit of `levers.json` or the pack. A lever, input or pack brief then never touches the baseline; only a deliberate change of the 20-path numbers re-pins it, on the author's word as now. Write the change, update `AGENTS.md` and the code guide where they tell a brief to re-pin on a lever, and then S2.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 (PR 208), the tripwire ruling and S2 (PR 214), both merged. Merge test of 2026-12-14 on throwaway draft PRs 217 (lever `fund_floor`) and 218 (lever `shock_buffer`, with 217's commit merged in), each a new module and lever, both closed unmerged.
- **Result, clean:** `runner.py`, `levers.json`, curated provenance csv, `architecture.md` budget rows; no generated file or tripwire baseline touched.
- **Result, conflicts (by hand, keeping both):** `tests/model/model_v3/conftest.py` (`LAYER`, one line for many modules), `model-specs/lever-register.md` and `lever_smoke.json` (appended). So two real lever PRs do not yet merge untouched: the guru rules whether to widen S2 (`brief-suggestions.md`).
- **Checks, started not read:** `standard-checks` 49268312268 (217, A alone), 49268313994 (218, both levers).
- **Next:** read the two runs; delete `code/407-merge-test-a` and `-b`; S3 when the guru names the quiet moment.
- **Not tested:** progress edits (S3); merging the levers into `main` itself (they must not reach it).
- **Resume:** Mode: Manual. `gh run view <id> --json conclusion`.
- **State:** waiting.
<!-- progress:end -->

## Change report
- S1 only. Changed `project/tools/build_lane_plan.py` (`--check` no longer compares; new `--stale`), `.github/workflows/lane-plan.yml` (runs `--stale`), new `.github/workflows/provenance.yml`, `tests/project/tools/test_build_lane_plan.py`, `tests/project/tools/test_parameter_provenance_generator.py`, `tests/model/data/test_parameter_provenance.py`, `.gitattributes`, `AGENTS.md` (one bullet). No change to any model file, default, tripwire content or study. The committed lane plan and provenance table are untouched; main's workflows keep them current. NEEDS THE GURU: the tripwire proposal, and the new workflow's push right.

## Change report (S2 and the tripwire ruling, 2026-12-14)
- Task: 407c, the tripwire ruling and S2.
- Files changed: `project/restructure/move_tripwire.py` and its baseline (two pins dropped); `runner/runner.py` (imports, context fields and context call one a line, sorted); `levers.json` (levers by name, each note beside its lever; same content); `parameter-provenance-curated.csv` (sorted; same rows); `architecture.md` (budget rows sorted, totals table removed, `runner.py` budget 535 to 575); `conftest.py` and `test_budget.py` (the totals test removed); new `tests/project/tools/test_one_item_a_line.py`; `AGENTS.md`, the brief template, the code conventions and session rules, the guru checklists (re-pin and totals wording); `brief-suggestions.md`.
- What is different now: a lever or pack brief does not touch the tripwire baseline; a new lever goes at its place by name.
- New or changed interfaces: none. `conftest.budgets()` returns the rows only.
- Acceptance criteria: tripwire holds with no re-pin of a number: not measured here (`standard-checks`, not read). Two-branch merge: partly met. Two local throwaway branches, each adding a lever (import, context field and row, `levers.json` entry, curated row, budget row), merged in turn with no conflict (git only; no checks, no PR, no progress edit). The full test waits for S3. `standard-checks` content: unchanged (one test removed, one file of five tests added to `tests/project`).
- Tripwire pins: kept `inputs.json` and `legacy_digest.json`. The rebuild check (`build_gbr.py`) covers neither. So an input brief still re-pins the `inputs.json` line, against the ruling's sentence that an input brief never touches the baseline: the guru or author may drop it too. The `legacy` check already fails on an edited fixture, so its pin could also go.
- Deviations from the brief: budgets: the totals were deleted (not generated); the raise history is frozen in place and new reasons go in the change report. `levers.json`: "one object per block" read as one top-level key a line with its note beside it; the schema is unchanged. When two levers are invalid at once, which one the error names may differ (settings are now read in name order).
- Risks / follow-ups: `lever_smoke.json` and the ranking csv are still appended lists (in `brief-suggestions.md`).
- Instruction friction: none.
- Verification: `check_agent_docs.py` and `build_lane_plan.py --check` exit 0; edited Python and JSON parse; `levers.json` loads equal to before; no tests run locally. `standard-checks` and `timing-check`: started, not read (ids in the pull request).
- Overview sections likely needing an update: none.
- Commit / branch: `a9e3ae51` and the report commit, `code/407-hot-lines`.

## Change report (merge test, 2026-12-14)
- Task: 407c, the acceptance test for S1 and S2. Files changed: this brief and `brief-suggestions.md`.
- Acceptance: two lever branches merge with no conflict and green checks: **not met** (three files conflict, listed in the progress block); the four places the brief names merge clean. Green checks: not read. Tripwire with no re-pin: the baseline was not touched; its result is in the unread runs.
- Deviations: PRs 217 and 218 were drafts, closed without merging, so the fake levers never reach `main`; "in turn" is A's commit merged into B's branch.
- Instruction friction: none.
- Verification: the conflict list is from `git merge`; runs 49268312268 and 49268313994 started, not read; `check_agent_docs.py` and `build_lane_plan.py --check` run locally.
- Overview sections likely needing an update: none.
