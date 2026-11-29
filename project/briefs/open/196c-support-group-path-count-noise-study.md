# 196: Option C: how few paths can the support group (O7, OD1, OW2) use?

- **Status:** author; recommendation in the report
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** 193c (merged: the support group runs at n paths, everything else at 1); 187c (the data-derived C1 limits and the method)
- **Read:** `results/speedup/192c-deterministic-paths.md`; `results/speedup/193c-support-paths.md`; `results/speedup/190c-rough/rough-study.md`; `model/model_v3/runner/runner.py` (`one_path_ok`, `level1`); `tests/model/model_v3/c1_limits.json`; `model/tools/c1_noise.py`

## Goal
After 193c the support group is most of level 1 (about 31.6 s of about 62 s per 1,000-path unit at final size; about 45 s per `quick` point at 200 paths against about 110 s). Measure how O7, OD1 and OW2 change with the path count across seeds (50, 100, 200, 500, 1,000), against the same draw noise the C1 limits already accept, and say which count, if any, stays inside it. A lower count changes these three outputs by sampling noise, so this brief only measures and recommends.

## Method
1. For each count and at least 5 seeds, at the `quick` grid points and the central final point, record O7 (reserve and M7), OD1 (the declaration curve) and OW2 (M14) leaves.
2. Compare the spread at each count with the spread at 1,000 paths and with the C1 limit rule (q times sd, 187c).
3. Recommend per output: a count that holds, or none. Give the time saved at `quick` and the final-size level 1 projection.
4. Do not change the model or the default count.

## Acceptance criteria
- A report `results/speedup/196c-support-noise.md` with the table by count, seed and output, the recommendation and the time saving.
- No change to `main` outside the report and the study script under `model/studies/run-cost/`.

## Out of scope
Adopting the lower count (a follow-up code brief after the author rules); the other groups.
