# 202: Record the CPU of every Actions job in its summary

- **Status:** ready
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
