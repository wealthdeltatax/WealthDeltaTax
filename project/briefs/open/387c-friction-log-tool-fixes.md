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
- **Done:** S1, all four. (1) `decode_read.py` reads the job name from the first column of `gh run view --log` lines; with files from more than one job each job decodes into `OUTDIR/<job>/` against its own sha256 lines (one job or a zipped log: flat, as before); two new tests, a two-job fixture with equal file names decodes with every sha matching, and a wrong sha still fails. (2) `timing-check` has `concurrency: group: model-checks-timing, cancel-in-progress: false`. (3) `study-reusable.yml` writes `numerics.txt` (pinned or the CPU's own path, cpu model, avx512f, numpy version) into every study's out_dir and prints it first in the log (every study that uses the reusable workflow; no table writer changed). (4) the headline driver's `done` line ends with `peak N MB` (`ru_maxrss`, a fresh process per job); test in `test_decode_read.py`.
- **Next:** review.
- **Decisions:** the numerics line is one file written by the shared workflow, not by each study driver, so every study gets it; it is a new file and no committed table changes. Friction entries 280c and 281c set to fixed; 299c/319c were already fixed by the guide workaround and now by the tool.
- **Gotchas:** the memory figure of a forked worker includes what the parent held at the fork (an upper bound for the job).
- **Resume:** none.
- **Not run:** no full-size run; no `[run]`.
- **State:** review
<!-- progress:end -->
