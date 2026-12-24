# Speed-ups: how one is proposed, measured and accepted

A speed-up changes how long the model takes and must not change what it says. Every speed-up brief follows this file (brief 176c). The measuring tool is `model/studies/run-cost/bench.py`.

## Before any code
1. **Profile first, then pick the lever.** Time the case the lever targets (`bench.py list` names them; `model/studies/run-cost/timing.py --quick` splits an evaluation by part). A lever that touches under 5% of the measured time is not worth a brief.
2. **One lever per brief.** Two levers in one change cannot be told apart in the ledger or reverted separately.
3. **Write the proof before measuring.** Either (a) byte-identical: `bench.py compare` says `identical: yes` on every case, and the `quick` output file is byte-equal (case `quick_full`, run date masked); or (b) a tolerance rule the author has signed off, with its adoption bar, written in the brief. A change that is not byte-identical lands only after 171c, and it moves the pins (legacy digest, `test_groups`, tripwire baseline) in its own commit.

## Measuring
4. Before and after come from `bench.py run` in one GitHub Actions job (never in the session; the brief names the workflow in `Touches`), on the same machine, the same numerics setting (`NPY_DISABLE_CPU_FEATURES=X86_V4`) and the same worker count. The default cases take two minutes (`bench.py list`); a lever that touches the tornado or level 1 adds `--cases tornado_1sched_20,level1_1sched_1000` (about 5 minutes more). Best of two (`quick_full` takes about an hour: best of one is allowed and is recorded as `reps: 1`). The header (CPU model, cores, memory, numpy, git SHA, workers) goes with the file.
5. `bench.py compare BEFORE AFTER` refuses files from a different CPU model, numpy version or numerics setting. `--force` overrides it; a forced comparison is not evidence of identity and is not reported as such.
6. Take the "before" file from the commit the branch started from, in the same job as the "after" file; never from a table in a note.

## Accepting
7. Report measured against the brief's estimate, case by case. If the gain is under the brief's bar, say so with the numbers and keep or revert as the brief says; do not retune the bar.
8. A slowdown on any case is a failure, even if another case got faster. The `quick` time budget (177c) is checked on Actions: the `timing-check` job (called `speed` before 245c; manual only since 225c: "Run workflow", `run_timing_check`, old name `run_speed`) fails if `quick` takes longer than `QUICK_BUDGET_S` in the workflow; the bench numbers it prints do not gate.
9. On merge, add one row to `results/192c-speedup/ledger.md`: brief, lever, before, after, ratio, identical, machine. The ledger is append-only; on a conflict take upstream and add your row again.

## What does not count as a proof
A passing test suite alone; a timing from another machine or numerics path; a hash of part of the result; a tolerance chosen after seeing the difference.

## Where the programme stands (2026-11-29; `results/192c-speedup/ledger.md` is the record)
On main and on by default (do not re-propose): the shared year loop (152c), pool dedupe by resolved spec (191c), the support group at full paths and every other group at one path while the arm reads no market paths (193c), headline-only evaluation (151c), the one-group map on 2 paths (186c, 197c), the tornado reusing the central run for the inert return rows (198c), the O1e short window (195c), the ten death phases as one book up to 150 paths (200c, `WDT_PHASE_BATCH=1|0` forces), and the split final run (183c). Sizes and parts: `run.py --size rough|quick|final`, `--parts`, `--unit`, `--merge`; `rough` is never accepted as final.
Closed with measured numbers (re-open only with new evidence): the compiled kernel, 1.1x (180c); fewer root evaluations, 1.44x (153c); array-pass rewrites, 1 to 4% (189c); the household arm at one path for every output, false for O7, OD1 and OW2 (192c); fewer paths for the support group, 500 holds and 200 does not, the author keeps 1,000 (196c); a larger or pinned runner, no gain worth the cost (199c); a different O1e batch layout, no gain (201c).
What is left is the array-bound loop at 1,000 paths (level 1 and the full-size points) and the O1e draws at 250 paths and up. Anything that adds a model feature (the SWF redesign, 207c to 209c) must report its time against the `quick` and `rough` budgets.

## Machines and clocks
A machine's clock drifts by up to 30% between sessions and the hosted runner's CPU model changes the same job by 1.8 to 2.5x: read ratios from paired runs in one job, never a time from another job or runner. Never time while a test suite runs on the same cores. The Actions summary of each model job carries its CPU, vCPU, RAM and seconds (202c).
