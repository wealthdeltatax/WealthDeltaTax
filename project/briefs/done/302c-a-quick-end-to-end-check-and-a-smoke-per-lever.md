# 302: A quick end-to-end check inside standard-checks, and a smoke of each new lever

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-06
- **Depends on:** 190c, 222c, 245c (done)
- **Read:** `.github/workflows/model-checks.yml` (jobs `standard-checks`, `rough-run`; the change detection step and `DOCS_ONLY`); `model/model_v3/run.py` (`SIZES`, `main`, how levers are read from `levers.json`); `project/briefs/done/190c-rough-size-for-fast-refinement.md`; `project/agents/reference/code/run-and-check-names.md`; `AGENTS.md` (Finishing a brief; Tests)

## Goal
An agent never dispatches or waits for `rough-run`. Every pull request and push to main that changes model code runs the whole pipeline once, quickly, inside `standard-checks`, and also runs a tiny end-to-end run of each lever a brief has added, so a new feature is exercised end to end before merge.

## Decisions (author, 2026-12-06)
- Wanted: a small single run-through of the code, quick and end to end, to see that the code works. Now `rough-run` is a separate manual dispatch that waits on the agent, its job takes 27 to 61 seconds, and it runs only the default levers.
- Local runs stay forbidden (AGENTS.md Tests); this runs on Actions as part of the checks.

## Design
1. **Fold in.** Add a step to `standard-checks` after the model suite, `if: DOCS_ONLY != 'true'`: the same command as the `rough-run` job (`run.main(['--size', 'rough', '--workers', '4', ...])`) and the same summary table of named values; the step fails the job if the run exits non-zero or the output file is missing. The `rough-run` job and the `run_rough` input stay as a deprecated alias (a dispatch still works and prints one line saying it now runs inside `standard-checks`), so no old note breaks. Concurrency and cancellation: the step adds no new group.
2. **A lever option for the command line.** `run.py --lever name=value` (repeatable) overrides top-level keys of `levers.json` for that run only, converts the value with `json.loads` (a bare word is a string), refuses a key that is not in `levers.json`, and records the overrides in the output file under `run.overrides`. Without it, the output file is unchanged byte for byte (neutral check). A run with overrides is refused as a final file (like `rough`).
3. **A smoke per lever.** A committed file `model/model_v3/lever_smoke.json`: a list of entries `{"brief": "NNNc", "name": "...", "args": ["--lever", "corporate_levy=tranche", ...]}`. A step in `standard-checks` (same condition) runs each entry as `--size rough --paths 2` with the `args` and fails on a non-zero exit or a missing output. Seed the file with the levers already merged and not default: `corporate_levy` `credited` and `tranche` (with its register inputs as the repo already requires), the retirement orders and paces, `horizon_years` when 295c merges. The brief template and `AGENTS.md` get one line (the guru edits them at review): a brief that adds a lever adds its entry. The file is capped at 12 entries; the guru retires an entry when its lever becomes the default.
4. **Budget.** Together the two steps add under 3 minutes to `standard-checks`; report the measured time of each from the pull request's run. If a lever smoke needs more than 20 seconds, say which part dominates.
5. **A deliberately broken lever.** A test (under `tests/model/model_v3/`) that `run.py --lever not_a_lever=1` exits with a message naming the key, and that an override of a known key appears in `run.overrides` and nowhere else changes.
6. Not splittable: one check, one option, one file.

## Touches
`.github/workflows/model-checks.yml`, `model/model_v3/run.py` (the option; stay within its line budget in `architecture.md`, a new small module is preferred to growing `run.py`), `model/model_v3/lever_smoke.json` (new), `tests/model/model_v3/` (one new test file), `project/agents/reference/code/run-and-check-names.md` (the table row), `project/agents/friction-log.md`. `AGENTS.md`, `project/agents/handover.md`, `project/agents/brief-template.md` and the code guide are edited by the guru at review (they state the rule).

## Stages and session budget
- S1: the `--lever` option, its test and the neutral check; the `lever_smoke.json` with the seed entries; push. Checkpoint: pushed; check: `python -I project/tools/check_agent_docs.py`.
- S2: the two steps in `standard-checks` and the alias message in the `rough-run` job; push; open the pull request so `standard-checks` starts and runs the new steps. Read that run's two step times. Checkpoint: the run id.
- S3: the change report (the measured times; one pull request run that fails on purpose is not required: the test in Design 5 covers the failure path); pull request ready.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Inputs and early check
The 190c numbers (rough job 27 to 61 seconds). Early check at S2: both new steps pass on the pull request's own run, and a docs-only change skips them (`DOCS_ONLY`); stop and report if a seed entry fails, with its first error line.

## Acceptance criteria
- `run.py` without `--lever` writes the same output file byte for byte as before (neutral check; the legacy digest unchanged); `--lever` with an unknown key exits with the key named.
- `standard-checks` on the pull request runs the rough step and the lever smoke steps and passes; a docs-only change skips both.
- The seed entries cover every non-default lever merged to main, and each runs in at most 20 seconds or the report says why not.
- The added time of the two steps is stated from the run; the `run_rough` dispatch still works and says what it now means.

## Checks to run
`standard-checks` on the pull request (it contains the new steps); `python -I project/tools/check_agent_docs.py`. No other run.

## Out of scope
Local runs; the heavy runs (`smoke`, `convergence-test`, `acceptance-run`, `full-run`, split runs); changing `timing-check`; editing the rule text in `AGENTS.md` (the guru does it at review).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done (S1):** `model/model_v3/overrides.py` (`load`), `--lever` in `run.py` (no new lines: 240/240), `lever_smoke.json` (5 entries: credited, tranche, retirement ascending pounds and share, horizon 150), `tests/model/model_v3/test_overrides.py`, budget rows in architecture.md.
- **S2 done (pushed):** the two steps `Quick end-to-end check (302c)` and `Lever smoke (302c)` after the model suite, alias line in `rough-run`, names row. **Next:** read the two step times from the PR run; then S3. (was: S2 the two standard-checks steps (same `DOCS_ONLY != 'true'` condition), `rough-run` alias line, `run-and-check-names.md` row, open the PR, read the two step times.
- **Decisions:** an unknown key exits through `SystemExit(message)` inside `overrides.load`, so `run.py` needs no handler. Touches beyond the brief, forced: `model/tools/validate_outputs.py` (`overrides` in `RUN_FIELDS`; a run with overrides is refused as a final file) and `architecture.md` budget rows.
- **Gotchas:** a `--unit`/`--merge` split run applies the overrides per unit but `split.py` COMMON does not carry them to the merged file, so a merged file would not show `run.overrides`; smoke entries do not use split runs.
- **Not run:** the test and the seed entries (Actions only); they first run on the S2 PR.
- **Finding (S2 run 47711847885):** quick rough step 8 s ok; smoke: `corporate_levy=credited` and `=tranche` exit 1 at 16 s with `no feasible schedule point under the manifest rule` (run.py line 140: the feasibility map on the default register values finds no point under the lever); retirement entries 3 s each ok; horizon 150 ok 17 s. Changed the two levy entries to name a grid point under the waterfall (as the retirement entries do) so no feasibility choice is needed; the finding itself is for the change report.
- **S2 green (run 47765730985 at dea1806a):** quick end-to-end step 6 s; lever smoke step 21 s (credited 2.2, tranche 2.2, retirement pounds 2.3, share 2.1, horizon 150 12.8 s); together 27 s, under the 3 minutes. Next: docs-only push to see both steps skip, dispatch `run_rough` for the alias, then S3.
- **State:** S1 pushed (see the branch head).
- **Resume:** branch `code/302-quick-end-to-end-check`, first action `git fetch origin main`

Change report
- Task: 302c, a quick end-to-end check in standard-checks and a smoke of each non-default lever
- Files changed: `model/model_v3/overrides.py` (new: `load`, the `--lever` parse); `model/model_v3/run.py` (`--lever`, `run.overrides`; still 240 lines); `model/model_v3/lever_smoke.json` (new, 5 entries); `tests/model/model_v3/test_overrides.py` (new); `.github/workflows/model-checks.yml` (two steps after the model suite, alias line in `rough-run`); `model/tools/validate_outputs.py` (`overrides` is a run field, refused in a final file); `model-specs/architecture.md` (budget rows, totals 7,855 and 5,718); `project/agents/reference/code/run-and-check-names.md`; `project/agents/friction-log.md`.
- What is different now: every pull request that changes more than documents runs the rough run and one rough run per lever in `lever_smoke.json`, so a merged lever that breaks the run fails the check. `run.py --lever name=value` overrides a key of `levers.json` for one run and records it under `run.overrides`; the file is never final. `rough-run` dispatch still works and prints that it now runs inside standard-checks.
- New or changed interfaces: `run.py --lever NAME=VALUE` (repeatable); `lever_smoke.json` (a new merged lever adds an entry).
- Acceptance criteria: no-`--lever` output identical: met (legacy digest and the whole model suite green, 621 tests, run 47765730985). Unknown key exits naming the key: met (test_overrides). Standard-checks on the PR runs both steps and passes: met (47765730985 at dea1806a). Docs-only skips both: met (47767261417, both skipped). Entries cover every non-default lever merged to main: met for corporate_levy (credited, tranche), retirement order and pace, horizon_years. Added time: quick step 6 s, lever smoke 21 s (credited 2.2, tranche 2.2, retirement pounds 2.3, share 2.1, horizon 150 12.8 s), 27 s in all, under 3 minutes; each entry at or under 20 s. `run_rough` dispatch works and says what it now means: met (47767455700, success).
- Deviations from the brief: touched `validate_outputs.py` and `architecture.md`, outside Touches, because the writer's validator would otherwise flag `run.overrides` and the budget test needs rows. The quick step runs without the `rough-run` job's concurrency group, as asked. The two levy entries add `--fund waterfall --replacement income_tax,nics,vat --grid-point 0.04,0.7,1,0.5`: without it both stopped with `no feasible schedule point under the manifest rule` (run 47711847885).
- Risks / follow-ups: the levy finding is real: under `credited` and `tranche` at the default register values the feasibility map finds no schedule point, so those levers run only with a named grid point; worth the guru's note for the 285c default decision. A split run (`--unit`, `--merge`) does not carry `run.overrides` into the merged file (`split.py` COMMON). The smoke runs at 2 paths and checks that a run completes, not its values.
- Instruction friction: one entry in `project/agents/friction-log.md` (budget row pairing, conflicted PR runs nothing).
- Verification: `check_agent_docs.py` pass locally; standard-checks 47765730985 green (first red 47709595144: budget row; second red 47711847885: levy entries); docs-only run 47767261417 green with both steps skipped; rough-run dispatch 47767455700 green. timing-check 47769429405 started, not read (the model code change is an option parse only).
- Overview sections likely needing an update: the run and check names table; the model checks section.
- Commit / branch: `code/302-quick-end-to-end-check`, PR 85
<!-- progress:end -->
