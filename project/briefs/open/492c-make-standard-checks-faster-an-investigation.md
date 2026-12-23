# 492: Make standard-checks faster: an investigation

- **Status:** ready; agent 5 (author, 2026-12-23: commissioned); no model change; mode as the session prompt names it
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-23
- **Depends on:** none
- **Read:** `.github/workflows/model-checks.yml` (job `standard-checks`); `project/tools/docs_only.py`; `model/tools/lever_smoke.py`; `tests/model/model_v3/conftest.py`; `AGENTS.md` (Tests)

## Goal
`standard-checks` is the run started most often, so time saved there adds up and agents wait less. Find where the time goes, measure the ways to cut it, and recommend. The author chooses before anything changes on `main`.

## Decisions (author, 2026-12-23)
An investigation first. No check is dropped or weakened without the author's word.

## Starting point (run on `main` at 8e6ccd68, about 18 minutes end to end)
| step | seconds |
|---|---|
| model suite (1,000 tests, one process) | 412 |
| lever smoke (75 entries, one after another) | 388 |
| other suites | 161 |
| checkout, install and the rest | about 40 |

One run, so take at least three before quoting a figure.

## Design
1. **Measure.** The slowest tests (`--durations`), seconds per smoke entry (the step summary has them), and how runs split between pull requests, pushes to `main` and documents-only skips over the last two weeks.
2. **Trial, on the branch.** At least: smoke entries run several at a time; the model suite under `pytest-xdist` (check peak memory and that tests sharing files still pass); the three big steps as parallel jobs. Also look at: what `main` reruns that the pull request already proved, and the few slowest tests.
3. **Report** for each: wall time saved, runner minutes added, what could go wrong, lines changed. Recommend a set.

Any recommended shape keeps one check named `standard-checks` that passes only if every part passes (ops and `docs_only.py` read it by name, the latter from the run history), keeps the documents-only skip, and keeps runs on `main` uncancelled.

## Touches
`results/492c-standard-checks/report.md`; a trial workflow `.github/workflows/492c-timing.yml` (name starting `492c`, run by push to the branch, deleted before the pull request). `model-checks.yml` is not changed in this brief.

## Stages and session budget
- S1: measure and trial on Actions. Checkpoint: the branch with the trial runs' ids; check: the runs' timings.
- S2: the report and the recommendation; open the pull request and stop for the author.

## Acceptance criteria
Each option has a measured time (three runs, or say fewer) against today's, with run ids. The recommended set shows the same tests collected and the same smoke entries run as today. `check_agent_docs.py` and `build_lane_plan.py --check` pass.

## Out of scope
Changing what is tested; the model; 491c's speed-up (it barely touches this job); paid runners.

## Implementation notes
Progress and change reports: `project/progress/492c.md`.
