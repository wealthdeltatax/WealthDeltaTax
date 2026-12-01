# 225: Make the speed job manual only

- **Status:** underway
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-01
- **Depends on:** 222c
- **Read:** `.github/workflows/model-checks.yml` (the `speed` job and its `if`); `results/ci-test-levels/report.md`; `AGENTS.md` Tests

## Goal
Author, 2026-12-01: the `speed` job (the `quick` run, 15 to 25 minutes) runs on every push to `main` that touches `model/`. Run it only by hand (`run_speed`), like the long jobs.

## Design
Change the job's `if` to the manual input only; remove the now unused "Did model/ change?" step only if nothing else reads its output. State in the workflow comment and in `AGENTS.md` Tests (rule 4's list of big runs) that a slowdown check is run on request or when a brief changes run time. The budget and the job body stay. Do not touch the `fast` job.

## Touches
`.github/workflows/model-checks.yml` (the `speed` job only), `AGENTS.md` (Tests rule 4, one clause), `tests/project/tools/test_docs_only.py` only if a test reads the speed job, `results/ci-test-levels/report.md` (append), generated lane-plan files if the header changes.

## Acceptance criteria
- A push to `main` that changes `model/` starts `fast` only (a run link in the report); a manual run with `run_speed` starts `speed` (a run link).
- `tests/project` passes.

## Checks to run
`tests/project`; the pull-request run.

## Out of scope
The budget value; the `fast` job; any other job.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** ready
<!-- progress:end -->
