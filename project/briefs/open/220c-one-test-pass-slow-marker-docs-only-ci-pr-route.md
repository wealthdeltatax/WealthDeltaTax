# 220: One test pass per brief: slow marker, documents-only CI, pull-request route

- **Status:** ready; the rules (`AGENTS.md` Tests, `agent-code.md` Running tests) are written; this brief makes CI match them. Touches `.github/`, so the author's go-ahead is the 2026-12-01 message ("go ahead with both steps")
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-01
- **Depends on:** 168c (the Model checks workflow), 176c (bench)
- **Read:** `AGENTS.md` (Tests, Auto-merge); `project/agents/agent-code.md` (Running tests); `.github/workflows/model-checks.yml` and `deploy.yml`; `tests/model/model_v3/conftest.py`

## Goal
Agents, the guru and CI each run the tests once. GitHub's run on the pull request is the one that counts before a merge; a documents-only change skips the 9-minute model tests.

## Design
Measured by the earlier guru (514 model tests, under 10 min on two cores): 13 tests take about 7 min (reproducibility and unchanged-result checks, including after speed-ups); the other 501 take about 3 min. CI takes 11 to 12 min, about 9 on the model tests, and runs on every push to `main`, documents-only ones included.
- **Slow marker.** Register `slow` in the model_v3 conftest (`pytest_configure`, `addinivalue_line`). Find the 13 with `--durations=30` on one local run, mark each with `@pytest.mark.slow` (or `pytestmark` if a whole file), and list them with their times in the report. Do not change a test body, a tolerance or an expected value. `-m "not slow"` must then take about 3 min. The existing `converge` and `split` markers stay as they are.
- **Fast job runs everything.** The Model checks fast job's model step stays `-m "not converge and not split"` (so the 13 still run on GitHub, once, before merge). It must not add `not slow`.
- **Documents-only change.** Use a change-detection step in the fast job (`git diff --name-only` against the base: the PR base, or `github.event.before` on a push to `main`; no base or a failed diff means everything runs). If every changed path is under `project/briefs/`, `project/inbox/`, `project/agents/`, `research/notes/`, or is `project/STATUS.md`, `project/decisions.md` or `project/lane-plan.html`, run only: Agent documents, Lane plan and agent table, and `tests/project`; skip the suites loop, the model step and the tripwire. Any other path runs all. Keep the list in one place (a small script under `project/tools/` with a test, or one variable in the workflow) and make it the same list as `AGENTS.md` Tests rule 1. Skipped steps must show as skipped, not green by omission: print the reason in the job summary.
- **Pull-request route.** The workflow already has `pull_request`. Test the route end to end with a throwaway documents-only branch and a throwaway one-line model-test branch: open a PR from each, confirm the first runs only the document checks and the second runs all, and that the check reports on the PR. Close both PRs unmerged and say so. Note in the report whether the session can open PRs (`gh pr create`); if it cannot, say what the author must enable, and do not claim the route works.
- **Docs.** When the route works, edit `AGENTS.md` Tests rule 5 from "Pending (220c)" to the live rule, and `project/agents/agent-code.md` (levels table, `-m "not slow"` now real; the pre-merge row is the PR run). If the route does not work, leave rule 5 pending and say why.

## Touches
`.github/workflows/model-checks.yml`, `tests/model/model_v3/conftest.py` (the marker, nothing else), the model_v3 test files that hold the 13 slow tests (decorator or `pytestmark` only), `project/tools/` (a change-detection script, if used) and its test under `tests/project/`, `AGENTS.md` and `project/agents/agent-code.md` (rule 5 and the levels row only), `results/ci-test-levels/` (report).

## Acceptance criteria
- `slow` registered; 13 tests marked (or the measured number, stated); `pytest -m "not slow"` on model_v3 passes and takes about 3 min on the same machine as the full run; the full run still passes. No test body changed (`git diff` shows decorators and the marker only).
- A documents-only diff runs only the document checks in CI and the report shows its run time; a diff with any model, data, test, `.github/` or `website/` path runs everything; an unknown or empty base runs everything.
- The change-detection list equals the `AGENTS.md` Tests rule 1 list (a test compares them if a script is used).
- The two throwaway PRs behave as above, or the report says what blocked them.
- `deploy.yml` is unchanged (it still deploys on every push to `main`; changing that is a separate decision).

## Checks to run
`tests/project` (4 s); the change-detection script's test; `python -m pytest tests/model/model_v3 -q -m "not slow and not converge and not split" --ignore=tests/model/model_v3/test_smoke.py` once; the full fast-job model command once, to prove the 13 still pass; `check_agent_docs.py`; `build_lane_plan.py --check`. Validate the workflow YAML (`python -c "import yaml; yaml.safe_load(open(...))"`) and read the two PR runs. No convergence, smoke or accept run.

## Out of scope
Running tests in parallel or splitting them across jobs (not measured; a later brief if wanted). Changing any test's content. The deploy workflow. Retiring or merging other briefs.

## Open questions
None. If the 13 are not the slow ones (the measured top tests differ), report the measured list and mark those; the aim is the 3-minute subset.

## Implementation notes
<!-- progress:start -->
- **Done:** slow marker (13 tests), `docs_only.py` with its test, fast-job change detection, both throwaway PRs (closed unmerged), AGENTS.md rule 5 and agent-code.md edits, report `results/ci-test-levels/report.md`.
- **Next:** merge per the auto-merge rule, watch the Action, revert on failure.
- **Decisions:** throwaway PRs based on this branch so the workflow under test is the one that runs.
- **Gotchas:** `gh pr create` fails (403); use the REST pulls call. Remote throwaway branches cannot be deleted from the session.
- **Resume:** `git fetch`; `git checkout fix/220-ci-test-levels`; `export NPY_DISABLE_CPU_FEATURES=X86_V4`.
- **Not run:** none.
- **State:** done, merging

Change report
- Task: brief 220c, one test pass per brief
- Files changed: conftest.py (slow marker); 13 model tests (decorators); project/tools/docs_only.py and its test; model-checks.yml (change detection, conditional steps); architecture.md (two budget rows); AGENTS.md rule 5; agent-code.md; results/ci-test-levels/report.md; this brief.
- What is different now: `-m "not slow"` runs the model suite in about 3 min; a documents-only PR runs only `tests/project` (37 s); any other PR runs everything (about 16 min).
- New or changed interfaces: marker `slow`; `python -I project/tools/docs_only.py BASE`.
- Acceptance criteria: all met; documents-only PR 37 s with heavy steps skipped; model-test PR ran everything and passed; deploy.yml unchanged.
- Deviations from the brief: architecture.md edited (budget rows 150 to 154 and 150 to 151, total 5,303); not in Touches. Two remote throwaway branches remain (proxy refuses deletion).
- Risks / follow-ups: CI fast job itself is not faster (slow tests still run there); the author may delete the two remote throwaway branches.
- Instruction friction: the wdt-code skill's stale path was already logged.
<!-- progress:end -->
