# 245: Rename the runs, jobs and sizes so each name says what it does

- **Status:** done; retired 2026-12-03 (jobs, inputs and the full size renamed, old inputs kept as aliases; merged PR 36, run ids 47093657790 and 47093899040)
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** none (best done while no other agent is changing `.github/workflows/model-checks.yml`)
- **Read:** `.github/workflows/model-checks.yml` (jobs and `workflow_dispatch` inputs); `model/model_v3/run.py` (`SIZES`, `--size`, `--final`); `model/tools/run_suites.py`; `tests/model/` layout and the `slow` and `converge` markers; `AGENTS.md` Tests; `project/agents/agent-code.md` (Running tests); `results/final-run/how-to-run.md`; `project/briefs/done/190c-*`, `225c-*`, `183c-*` for what each was meant to do

## Goal
The names grew one brief at a time and several mislead: the `fast` job takes about 17 minutes, `quick` is a 1,000-path run that takes 20 to 30 minutes, the size called `final` is not the final (official) run (`--final` is), `speed` is a timing check, `split-proof` and `split-unsplit` do not say what they prove. Agents and the author pick runs by name, so a wrong name costs a wrong run. Rename them so each says what it does and roughly how long it takes, without breaking any agent in flight.

## Design
1. **Inventory first.** In `results/naming/inventory.md`, one table row per run size (`smoke`, `rough`, `quick`, `final`), per job in `model-checks.yml` (fast, smoke, converge, speed, rough, noise, accept, split-plan, split-points, split-merge, split-unsplit, split-compare, split-proof, read-merged), per dispatch input, and per test group in `run_suites.py --list` and the pytest markers: its current name, what it actually runs (paths, points, tests), what it is for, how long it takes (from the ledger or a recent run), whether it gates a merge, who starts it. Read the code and a recent run for each; do not copy the descriptions.
2. **Propose names.** Guru's proposal, to be corrected by the evidence from step 1 and by the author in the progress block if it disagrees; keep a name that is already accurate:
   - size `final` becomes `full` (a full-size run; `--final` stays the flag for the official run, so the two stop colliding); size `quick`, `rough`, `smoke` keep their names if step 1 shows they are accurate, otherwise propose.
   - job `fast` is the standard checks that run on every push and pull request: name it `standard-checks`, keep "fast" in prose only if its time is cut below 10 minutes (it is not now).
   - `speed` becomes `timing-check`; `accept` becomes `acceptance-run`; `converge` `convergence-test`; `noise` `seed-noise-measurement`; `split-proof` `split-equivalence-test`; `split-unsplit` plus `split-compare` `split-matches-unsplit-check`; `read-merged` `read-merged-output`; the split run at full size `full-run` (`run_final_size` becomes `run_full`).
   - dispatch inputs follow their jobs (`run_speed` becomes `run_timing_check`, and so on).
3. **No breakage.** For every renamed dispatch input keep the old name working as a deprecated alias for the same step (an `||` in the job's `if`; a one-line description saying "old name of run_x"), so `gh workflow run ... -f run_speed=true` in an agent's notes still works. `--size final` stays accepted as an alias of `--size full` and prints a one-line deprecation; the default size (`final` today) becomes `full` with the same behaviour. Nothing in `data/`, the input register or the output files changes: the size name appears in the file (`run.size`), so say what it does to the validator and to old files (`final` and `full` accepted, and `final` kept for the committed run records).
4. **Update every mention**: `AGENTS.md`, `project/agents/*.md`, `results/final-run/how-to-run.md`, `model-specs/` and `README`s that name a job, input or size; `project/STATUS.md` and old briefs keep history as written (do not edit `project/briefs/done/`). Add a short "Run and check names" table to `project/agents/agent-code.md` that replaces the scattered descriptions (name, what it runs, time, who starts it, gates a merge or not).
5. **Prove it.** The renamed workflow runs once by pull request (the standard checks under the new name) and one dispatch with one old input name (the alias) and one new input name, on a cheap job (`rough-run`); the tests in `tests/project` and `tests/model/model_v3` that read size names or the workflow pass.

## Touches
`.github/workflows/model-checks.yml`, `model/model_v3/run.py` (size names and alias only), `model/tools/run_suites.py` (names), `tests/` where they name a size or a job, `AGENTS.md`, `project/agents/*.md`, `results/final-run/how-to-run.md`, `results/naming/` (inventory). Not the model's numerics, outputs or register.

## Acceptance criteria
- Inventory of every size, job, input and test group with what it runs and its time.
- A renamed workflow whose old dispatch inputs still work (one shown by a dispatch, run id given) and a `--size final` call that still runs and warns.
- No output of a `rough` run differs from before the rename (a `cmp` of `outputs.json`, same seed).
- Every mention in the live docs updated; a `grep` for each old name in live docs returns only the alias lines and history files.
- A "Run and check names" table in `agent-code.md`.

## Checks to run
`tests/project`; the model suite once (`-m "not slow"`); CI by pull request; one `rough` run before and after, compared.

## Out of scope
Changing what any run does or how long it takes; new checks; the input register; renaming briefs or paths under `results/`.

## Open questions
Whether to keep the word "fast" for the standard checks if a later brief cuts them below 10 minutes (the author's call then).

## Implementation notes
<!-- progress:start -->
- **Done:** all blocks: inventory, renames (workflow, `run.py`, `docs_only.py`, tests), live docs and the "Run and check names" table, proof runs.
- **Next:** merge when `standard-checks` has passed on the head (it has: run 47093899040); guru review.
- **Decisions:** (author, 2026-12-03) `project/tools/docs_only.py` edited to accept both job names: a Touches extension the author approved. Sizes `rough`, `smoke`, `quick` and the split stage jobs keep their names. `run.size` reaches no file except `rough`. Artifact names unchanged.
- **Gotchas:** `standard-checks` also runs on every dispatch and cancels an earlier one on the same ref. `run.py` is at its 240-line budget.
- **Resume:** n/a.
- **Not run:** `converge`, `smoke`, `accept`, `full-run` (nothing they run changed; author-only runs).
- **State:** done, merged after CI
<!-- progress:end -->

```
Change report
- Task: 245c, rename the runs, jobs, inputs and checks to say what they do
- Files changed: .github/workflows/model-checks.yml (job ids and names, 17 dispatch inputs: 10 renamed or kept plus 7 deprecated aliases); model/model_v3/run.py (size final -> full, SIZE_ALIASES, one stderr line; still 240 lines); project/tools/docs_only.py (accepts the old and the new job name; author approved, outside Touches); tests/project/tools/test_docs_only.py (new-name and old-name tests); tests/model/model_v3/test_split.py, test_split_proof.py (job id, docstring); AGENTS.md, project/agents/agent-code.md (new "Run and check names" table), agent-guru.md, reference/code/conventions.md, speedup.md; results/final-run/how-to-run.md; results/naming/inventory.md (new); this brief
- What is different now: jobs fast -> standard-checks, converge -> convergence-test, speed -> timing-check, rough -> rough-run, noise -> seed-noise-measurement, accept -> acceptance-run, split-unsplit and split-compare -> split-matches-unsplit-check, split-proof -> split-equivalence-test, read-merged -> read-merged-output; the split run at final size is the full-run; size final -> full. Every old input name still starts the same job (alias); --size final still runs and prints one line
- New or changed interfaces: dispatch inputs run_convergence_test, run_acceptance, run_timing_check, run_seed_noise, run_full, run_split_matches_unsplit, run_split_equivalence (old names kept as aliases); --size full
- Acceptance criteria: inventory with measured times MET (results/naming/inventory.md); names table in agent-code.md MET; old input works MET (run 47093657790: -f run_speed=true started timing-check, which passed); new input works MET (run 47093899040: -f run_rough=true -f run_timing_check=true, rough-run and timing-check passed); rough outputs.json byte-identical before and after (sha256 5b9ae4e4...b014) MET; no old name left in live docs except alias and "was" lines MET (grep); standard-checks passed on the head 62cb6ea (pull-request run 47093636931 and run 47093899040, 16.9 min) MET
- Deviations from the brief: docs_only.py edited (Touches extension, author approved 2026-12-03); quick, rough, smoke kept (accurate; the brief's "20 to 30 minutes" for quick is not what was measured: 13 to 19 min on one core, 6 to 10 min in the timing job); standard-checks passed on the head 62cb6ea twice: the pull-request run 47093636931 and the dispatch run 47093899040 (the first dispatch's own standard-checks was cancelled by the second, same concurrency group)
- Risks / follow-ups: the workflow description of run_timing_check says "about 6 min measured once"; the second run took 9.6 min; branch protection could not be read (403), a required check named "fast (suites, checks, tripwire)" would need updating by the author if one exists; history files (run records, ci-test-levels report, split-run design, decisions, friction log) keep the old names on purpose
- Instruction friction: none
- Verification: rough cmp: sha256 identical before and after; tests/project 103 passed; model suite -m "not slow and not converge and not split" without smoke 578 passed; test_budget 3 passed; check_agent_docs and build_lane_plan --check clean; --size final --unit plan prints the warning and writes size full; CI runs 47093657790 (timing-check passed) and 47093899040 (standard-checks, rough-run, timing-check passed)
- Overview sections likely needing an update: any that name the fast job or run_final_size (guru to check)
- Commit / branch: brief/245c-rename-runs, PR 36
```
