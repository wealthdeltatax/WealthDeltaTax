# CI test levels (brief 220c)

## What changed
- `slow` marker registered in `tests/model/model_v3/conftest.py`; 13 tests marked (list below). `-m "not slow"` is the local wider check.
- `project/tools/docs_only.py` (+ `tests/project/tools/test_docs_only.py`, 11 tests) decides documents-only from the changed paths, using the list in AGENTS.md Tests rule 1. Unknown base, zero base or a failed diff means "all".
- `model-checks.yml`, fast job: change-detection step sets `DOCS_ONLY`; when true only `tests/project` runs, otherwise nothing is skipped. The fast job still uses `-m "not converge and not split"` (no `not slow`). `deploy.yml` unchanged.
- AGENTS.md Tests rule 5 and `agent-code.md` (levels table, pre-merge row) now state the live rule.

## The 13 slow tests (seconds, about 422 of 614 s)
heads_only headline-equals-full (both params) 71.0 and 52.1; legacy_digest same-process-and-fresh 61.0; legacy_digest equals fixture 42.4; runner n7 38.8; shared_walk lever grid 37.9; pool level 1 workers 25.1; support_paths split 22.6; runner tornado 18.8; runner n1 17.4; of1 strict rule 12.8; saving_shape floor 12.1; runner n2 11.3.

## Timings
- Full model command (before): about 10:13. Not slow: 3:15 (513 passed). Slow only: 7:21 (13 passed).

## Route test (throwaway PRs, closed unmerged; local branches deleted, the two remote branches `throwaway/220c-docs-only` and `throwaway/220c-model-test` could not be deleted from this session (proxy refuses ref deletion), the author can delete them)
- Documents-only PR (#5, adds `project/inbox/` file): 37 s, heavy steps skipped, `tests/project` ran, check reported on the PR.
- One-line model-test PR (#6): the first run was cancelled by my own push to the branch (concurrency). Rerun on the branch merged with the fixed base: success, fast job 15:51, every step ran (suites, model suite, agent documents, lane plan, tripwire); the project-only step was skipped.

## Deviations and notes
- `model-specs/architecture.md` (not in Touches): budget rows raised, `runner/runner.py` tests 150 to 154, rules and budget tests 150 to 151, tests total 5,303. Cause: the decorators and `import pytest` lines.
- `gh pr create` fails here (GraphQL 403); the REST call `gh api repos/wealthdeltatax/wealthdeltatax/pulls -f title= -f head= -f base= -f body=` works. Recorded in AGENTS.md rule 5.
- The CI model suite is not faster per run: the full fast job is still about 15 min because the slow tests run there. The gain is local (about 3 min) and for documents-only changes (under 1 min).

## 222c: skip only what has already passed
- The change detection no longer diffs against the commit before the push or the pull request's base. `docs_only.py` reads the run history of `model-checks.yml` (REST API, `actions: read` on the `fast` job) and skips the suites loop, the model suite and the tripwire only if an earlier commit passed a full run and differs from HEAD only in documents, or not at all. The job summary names that run.
- A run counts only if it concluded `success`, came from this repository, and its `fast` job has all three heavy steps `success` (a skipped step is not a pass). A pull-request run counts only if its base is an ancestor of the commit it tested (then the fast-forward commit on `main` equals it). A fork's run, a manual run as the current run, any API or git error, and no proof found: everything runs. At most 40 job lists are read per decision.
- Faults 1 and 2 (a docs push cancelling a code run; a docs push after a failed code run) are closed by one unit test each; fault 3 by the pull-request rule above; fault 4 by adding `project/lane-plan-lanes.json` and `project/brief-suggestions.md` to the list (`docs_only.py`, `AGENTS.md` Tests rule 1).
- `run_accept` defaults to false.

### 222c review 1
- A moved file: `changed` runs `git diff --name-only --no-renames`, so a code file moved into a document folder lists both paths and the verdict is `all` (test added; it fails without the flag).
- The fast-forward case: a pull-request run now checks out its head commit (the step is named "Checkout (full history; a pull request checks out its head commit, 222c)"), and a pull-request run counts as proof only if its job has that step. Older pull-request runs tested a merge commit and never count; push and manual runs tested their own commit and count as before. No base is needed, so merged pull requests keep their proof.
- Shown on GitHub, unchanged pull request into `main` with one full run:
  - Pull request #11, commit 14fbe82, full run (suites, model suite, tripwire all ran, green): https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/46655679569 (verdict: everything runs, no earlier proof).
  - The same commit pushed to `main` without change (fast-forward, PR #11 shows merged): https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/46658627303. It skipped the three heavy steps and named run 46655679569 ("no changed path").
- PR #9 (the first pull request, its run tested a merge commit) is closed.
- Runs of the first version, for the record: PR #9 https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/46648706747; `main` runs 46651091422 and 46651669589.

## 225c: the speed job is manual only
- The `speed` job's `if` is `github.event_name == 'workflow_dispatch' && inputs.run_speed`; no push or pull request starts it. The "Did model/ change?" step and the conditions reading its output are removed (nothing else read them). Budget and job body unchanged; the `fast` job untouched. `AGENTS.md` Tests rule 4 states that `speed` runs on request or when a brief changes run time. No test read the speed job.
- Pull request #15 (445e1d6), full run green, `speed` skipped: https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/46753163001
- Push to `main`, `fast` only, `speed` job skipped (not even started; before this change it started on every push): https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/46755234171 (4cc4c5e; heavy steps skipped, proven by the PR run above). The run of my own commit fbc6669 (https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/46755194873) was cancelled by the next push. No push that changes `model/` was available; the skip is on the job, not on paths.
- Manual run with `run_speed`: https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/46755484714 started `speed` and `fast`; I cancelled it after both had started, so there is no budget result from it.
