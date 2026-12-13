# 407: Fewer merge conflicts: generated files out of branches, one item to a line, progress out of the brief

- **Status:** ready
- **Agent:** 2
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
After S3: 374c S2 when the author has ruled on the explorer design (PR 203).

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** S1.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** ready
<!-- progress:end -->
