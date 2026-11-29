# 202: Record the CPU of every Actions job in its summary

- **Status:** done, merged 2026-11-29
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** 199c (merged: the run record has the CPU for single jobs but not for the 24 batches)
- **Read:** `results/speedup/199c-runners.md` section 4 item 3; `.github/workflows/model-checks.yml` (every job that runs the model)

## Goal
Each model job writes one line to `$GITHUB_STEP_SUMMARY`: job name, matrix unit, CPU model name (`lscpu`), vCPU and RAM, and seconds taken. The next run record can then separate chip from work.

## Method
1. Add one shared step (or a small script under `.github/` or `project/tools/`) used by the `speed`, `rough`, `converge`, `noise`, split-run jobs and the merge.
2. Do not change any model command, the numerics pin, or the budgets.
3. Check on one `rough` job on Actions that the line appears.

## Acceptance criteria
- The line is in the summary of every model job; `fast` green; one hosted job read back.

## Out of scope
Any runner change (199c: none recommended); changing timings or budgets.

## Implementation notes
<!-- progress:start -->
- **Done:** `.github/job-line.sh`, called from the "Wall time and the machine" step of all 12 jobs that had a Wall time step, plus a new step (and `START`) in `speed`. Read back on hosted jobs of run 46242229378.
- **Next:** none.
- **Resume:** none.
- **State:** merged
<!-- progress:end -->

Change report
- Task: 202c record the CPU of every Actions job in its summary
- Files changed: `.github/job-line.sh` (new: one line to the log and `$GITHUB_STEP_SUMMARY`: `job; unit; CPU; vCPU; RAM; seconds`); `.github/workflows/model-checks.yml` (the 12 "Wall time" steps now call it with `UNIT: ${{ matrix.unit }}`; `speed` gets `START` and the step).
- What is different now: each model job (fast, smoke, converge, speed, rough, noise, accept, split plan, points, o1e batches, merge, unsplit, proof) ends with one line, e.g. `job: split-points; unit: point:median_low; CPU: AMD EPYC 9V74 80-Core Processor; vCPU: 4; RAM: 15 GB; seconds: 98`. The existing "wall time N s" line is still printed. `split-compare` and `read-merged` (no model) have none.
- New or changed interfaces: none (no input, no model command, numerics pin or budget touched).
- Acceptance criteria: the line in every model job: met by construction (one shared step in each job, `if: always()`), read back on hosted `rough`, `split-plan`, `split-points`, `split-merge` and `fast` (run 46242229378, success; the other jobs use the same step). `fast` green: met. One hosted job read back: met. The GitHub summary page itself is not readable through the API; the line is also echoed to the log, which is what I read.
- Deviations from the brief: none.
- Risks / follow-ups: none. RAM is `free -g` total (15 GB on a 16 GB runner).
- Instruction friction: none.
- Verification: `test_split.py` (guards `--final` and the job list) 32 passed; the workflow parses; Actions run 46242229378 (rough, split quick, fast) green.
- Overview sections likely needing an update: none.
- Commit / branch: `brief/202-record-cpu`; brief 202 merged, ready to retire.

