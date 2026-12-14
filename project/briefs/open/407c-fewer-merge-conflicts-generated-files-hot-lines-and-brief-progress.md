# 407: Fewer merge conflicts: generated files out of branches, one item to a line, progress out of the brief

- **Status:** review; S1 pushed, stops for the guru at the tripwire proposal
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

## Implementation notes
<!-- progress:start -->
- **Done:** S1 (a), (b) and the rule. (a) `build_lane_plan.py --check` now parses the headers and renders (exit 0) and no longer compares the committed lane plan and agent table; `--stale` is the old comparison and `lane-plan.yml` runs it after it regenerates. (b) `tests/model/data/test_parameter_provenance.py` reads the generator's rows, not the committed csv and md; `test_parameter_provenance_generator.py` checks that the generator runs clean and that no lever of `levers.json` lacks a row (a ranking or curated-csv drift still fails); a new `provenance.yml` regenerates `parameter-provenance.csv` and `.md` on main after a merge (same pattern as `lane-plan.yml`). `.gitattributes` marks the lane plan, the provenance csv and md and the tripwire baseline `linguist-generated`; `AGENTS.md` (Git) says a branch never commits them.
- **Next:** the guru rules on the tripwire proposal below (S1 (c)); then S2 (one item to a line), then S3 when the guru names a quiet moment.
- **Decisions:** none yet. **S1 (c), the tripwire proposal (not built; for the guru).** What conflicts: `project/restructure/move-tripwire-baseline.json` pins four file hashes on single lines (`checks.pack.levers_sha256`, `checks.pack.pack_tree_sha256`, `checks.inputs.inputs.json`, `checks.inputs.legacy_digest.json`) and the numbers of the 20-path evaluation. In the last 13 changes of the baseline on main, `pack.levers_sha256` changed in 12, `inputs.json` in 3, `pack_tree_sha256` in 2, `legacy_digest.json` in 2, and **the `evaluation` hashes (the numbers) in none**. So every conflict was a file hash, almost always the one `levers_sha256` line that every lever brief re-pins. Options. (1) **Recommended: stop pinning the file hashes and keep the numbers.** Drop `levers_sha256` and `pack_tree_sha256` (the check `rebuild_is_byte_identical` already shows `build_gbr.py` reproduces the committed pack and `levers.json` byte for byte, so a stray edit of either fails there) and keep `inputs.json` and `legacy_digest.json` only if the guru wants them; keep the `legacy` check and the whole `evaluation` section. A lever, input or pack brief then never touches the baseline; only a deliberate change of the numbers re-pins it, on the author's word as now. Risk: a hand edit of `levers.json` or the pack that the builder also produces (so the rebuild matches) and that moves no 20-path number goes unseen by the tripwire; the 20-path numbers and the lever tests still see a change that matters. (2) Per-file pins in separate small files under `project/restructure/tripwire/` (one hash per file): two branches that change different files merge clean, but two lever briefs still conflict on the levers pin, which is the usual case. (3) Regenerate the baseline on main after a merge (the lane-plan pattern) and let a branch compare against the merge result: no conflicts, but the baseline then follows main and no longer alarms on an unintended change. I would build option (1); it needs the author's word because it changes what the tripwire pins.
- **Gotchas:** the 375c test (`tests/model/data/test_parameter_provenance.py`) used to fail on a branch that added a lever until the table was re-appended; it now reads generated rows, so the "no value has drifted from its file" test is true by construction and the generator itself is what checks the files. `provenance.yml` needs the Actions app as a bypass actor on main (the lane-plan workflow already relies on it).
- **Resume:** branch `code/407-generated-files`; S2 and S3 as in the stages.
- **Not run:** pytest and `standard-checks` (Actions); the two-branch merge test of the acceptance criteria (S2 and S3 first); `provenance.yml` on main. Locally: `check_agent_docs.py` and `build_lane_plan.py --check` (exit 0).
- **Checks:** `standard-checks` green on PR 208 (run 151257412531, read). It runs the changed lane-plan, provenance-generator and 375c tests.
- **State:** review (S1 stops for the guru at the tripwire proposal)
<!-- progress:end -->

## Change report
- S1 only. Changed `project/tools/build_lane_plan.py` (`--check` no longer compares; new `--stale`), `.github/workflows/lane-plan.yml` (runs `--stale`), new `.github/workflows/provenance.yml`, `tests/project/tools/test_build_lane_plan.py`, `tests/project/tools/test_parameter_provenance_generator.py`, `tests/model/data/test_parameter_provenance.py`, `.gitattributes`, `AGENTS.md` (one bullet). No change to any model file, default, tripwire content or study. The committed lane plan and provenance table are untouched; main's workflows keep them current. NEEDS THE GURU: the tripwire proposal, and the new workflow's push right.
