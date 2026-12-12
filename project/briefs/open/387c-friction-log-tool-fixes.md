# 387: Friction-log tool fixes (decode per job, timing-check group, numerics path, memory line)

- **Status:** ready (written 2026-12-12 from the friction log; no agent yet)
- **Agent:** none
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** the guru, 2026-12-12 (friction log triage)
- **Depends on:** none
- **Read:** `project/agents/friction-log.md`, `project/agents/friction-log-archive.md`; `project/tools/decode_read.py`; `.github/workflows/model-checks.yml`; `results/headline/run.py`

## Goal
Four small tooling gaps the agents hit more than once, fixed in the tools and not only in the guides.

## Design
(1) `decode_read.py` splits a log by job name and decodes each job into its own folder, so a multi-job study no longer reports FAIL on a shared file name (friction 299c, 319c; the guide's workaround stays). (2) `timing-check` gets its own concurrency group so a push to a branch or to `main` does not cancel it (friction 280c). (3) A study writes its numerics path (pinned or the CPU's own AVX-512 path) beside its committed tables, so a rerun on the other path is not read as a change (friction 281c). (4) The headline driver prints a peak-memory line per job (friction 288c: the limit that lost runners was never measured). No model change.

## Stages
- S1: the four changes, each with a test or a dry-run check on Actions

## Touches
`project/tools/decode_read.py`, `.github/workflows/model-checks.yml`, `results/headline/run.py`, the study drivers' table writers (numerics line only), tests under `tests/project/tools/`, `project/agents/friction-log.md` (Status lines).

## Acceptance criteria
- A two-job fixture log decodes with every sha256 matching; `timing-check` is not cancelled by a push (read in a run); the numerics line and the memory line appear in a dry run.
- No model value changes; the tripwire is untouched.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the Actions checks.

## Out of scope
Any model change; the author's skills re-upload (friction 211c).

## Open questions
None.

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
