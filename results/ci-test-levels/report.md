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
