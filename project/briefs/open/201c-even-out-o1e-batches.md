# 201: Even out the O1e batches so no one batch sets the wall time

- **Status:** author; recommendation in the report
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** 183c (split run), 181c (the record), 195c (merged: a root is now about 3.5x cheaper, so batch cost changes), 199c (merged: the finding that the last final run's critical path was one O1e batch, 3,038 s on a Xeon 8573C, while point units took 1,431 to 1,935 s)
- **Read:** `results/speedup/199c-runners.md` sections 1 and 4; `results/final-run/run-record.md` (the 24 batch times); `results/split-run/design.md` (batch size 25, the `o1e:SCHEDULE:A:B` units); `model/model_v3/run.py` (`o1e_unit`, the plan); `.github/workflows/model-checks.yml` (the matrix)

## Goal
In the first full run the 24 O1e batches took 263 to 3,038 s (equal-sized S_low batches 1,119 to 3,038 s) and the wall time followed the slowest. Since 194c only S_low has roots at the final point; since 195c a root is cheaper. Find a batching of the O1e draws (sizes, and how they are spread over the runners) that keeps the wall time near the mean unit time, without changing the unit's bytes or the merge.

## Method
1. From the 181c record and the 195c change, model the per-batch cost: draws with no sign change are cheap (2 evaluations), draws with a root cost 13. Say how many draws of each kind the final run now has (S_low, S_central, S_high) and what a batch costs.
2. Propose a batch layout (smaller batches, or batches weighted by expected cost, or fewer batches for the cheap schedules). The unit names, the draw slices and the merged bytes stay as the design says: a change of the unit list needs the author's ruling, so list it and do not make it.
3. Estimate the wall time of the layout by simulating the matrix against the 181c unit times with the chip spread of 199c (a slow chip is 1.5x).
4. If the layout needs only `--batch` and the workflow matrix, implement and run `split-run` proof tests; otherwise stop at the proposal.

## Acceptance criteria
- Report `results/speedup/201c-batches.md`: the cost model, the layout, the simulated wall time against the 64 min of 181c, and what needs the author.
- If implemented: merged bytes identical to the unsplit run (`test_split_proof`), `fast` green.

## Out of scope
Faster roots (195c); changing the number of draws (200) or the tolerance; the runner type (199c: no change).
