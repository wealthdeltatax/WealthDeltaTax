---
id: OA-20261130-01
type: performance-review
question: What do the completed model speed-up measurements say about actual runtime, output integrity and the remaining bottleneck?
in-reply-to: none
supersedes: none
repo-commit: 99af4e3
sources: results/192c-speedup/ledger.md (read 2026-11-30); results/192c-speedup/197c-map.md; results/192c-speedup/198c-tornado.md; results/192c-speedup/200c-batched-walk.md; results/192c-speedup/201c-batches.md; results/192c-speedup/kernel-spike.md; results/181c-final-run/2026-11-29-run2/run-record.md; project/decisions.md (read 2026-11-30)
verified: read-only
confidence: high
status: new
---

## Answer

The speed-up programme has materially changed the model's operating cost. The strongest end-to-end evidence is the final-size split run falling from **64 minutes to 12 minutes 25 seconds**, and from **43,054 to 6,986 job-seconds**: a **5.2x wall-clock improvement and 6.2x reduction in runner work**. The subsequent full run 46291247976 completed in **11 minutes 1 second**, a further 11% wall-time reduction, but its outputs have not yet been compared with the current provisional baseline. The current conclusion is therefore: performance is now in a different class, the full run is close to the ten-minute target, and the point units rather than O1e batches are now the main runtime constraint. The latest run must not be treated as a validated new baseline until brief 212c completes.

## Evidence

### 1. End-to-end result

- `results/181c-final-run/2026-11-29-run2/run-record.md`, heading "Full split run 2": run 46250340949 took **12 min 25 s** wall and **6,986 job-seconds**. Its predecessor, run 46155421750, took **64 min** and **43,054 job-seconds**. The record reports **0 of 12,503 leaf values different** from the 194c final-size run, excluding run metadata. The validator passed with 0 errors and 12 warnings.
- `results/192c-speedup/ledger.md`, row 203c: records the same 5.2x wall and 6.2x job-work improvement. This is the best clean end-to-end comparison in the committed records.
- `project/decisions.md`, entry dated 2026-11-29: run 46291247976 completed green in **11 min 1 s**, compared with 12 min 25 s for run 2. It explicitly says outputs were not diffed and run 2 remains the baseline pending that comparison. The 212c brief is underway to do this.

### 2. Which optimisations actually mattered

- **195c, O1e roots:** one root fell from 145.4 s to 41.1 s, **3.54x faster**, with the same root and byte-identical per-path M1. The projected final-size O1e work fell from 34,228 to about 9,500 job-seconds; the latter is a projection, not a hosted full-run measurement.
- **152c, shared household year walk:** one 1,000-path household core run fell from 18.25 s to 11.0 s (ratio 0.60). This is a substantial gain, but not perfectly byte-identical across all outputs: 41 of 45 quick outputs were byte-equal, with the listed O2-family differences governed by the author's tolerance rule. It should be described as tolerance-preserving, not universally byte-identical.
- **193c, one-path non-support groups:** quick level 1 plus map fell from 662 s to 385 s locally (ratio 0.58); hosted quick fell from 349 s to 268 s (ratio 0.77). All 9,179 output leaves were byte-equal in the local proof; smoke had 12,534 equal leaves.
- **197c, feasibility map:** final map fell from 248.4 s to 13.7 s (18.07x), byte-identical; quick map fell from 51.6 s to 27.1 s (1.90x). The final-size map is now a small part of the run.
- **198c, tornado:** one 1,000-path schedule fell from 138.1 s to 59.8 s (2.31x), with rows byte-identical.
- **200c, batched death-phase walk:** one household core run at 20 paths fell from 1.70 s to 0.42 s (4.0x); at 50 paths, 1.85 s to 0.69 s (2.7x). The map gained 6.3x and the quick level-1-plus-map benchmark gained only 1.15x. At 1,000 paths batching is slower (18.42 s versus 13.08 s), so the code correctly retains the phase loop above 150 paths. Its identity checks report byte equality across the tested outputs.
- **154c parallel level 1:** the measured 3-schedule, 1,000-path unit improved 327 s to 217 s (1.51x) on two workers, matching the 1.5x scheduling ceiling for three units. Memory is the constraint: two workers at 1,000 paths were OOM-killed in 2 of 5 attempts on an 8 GB machine.
- **180c Numba spike:** only 1.1x to 1.16x on the two isolated functions, below the 3x adoption bar; correctly not adopted. **189c sum micro-optimisation:** no gain outside measurement noise; reverted. These are useful negative results because they prevent expensive rewrites with poor expected returns.

### 3. The bottleneck has moved

- `results/192c-speedup/201c-batches.md`, conclusion: under the current 24-batch layout, the longest O1e batch is about 6 to 12 minutes while the longest point unit is about 32 minutes. It concludes that O1e is off the critical path and changing batch size does not shorten the run; `--batch 50` can make it slower. Keep `--batch 25`.
- `results/181c-final-run/2026-11-29-run2/run-record.md`: longest unit is point:max_mid at 671 s, versus longest O1e batch at 370 s. This is direct run evidence that point units have become the critical path.
- `results/192c-speedup/200c-batched-walk.md`: phase batching is beneficial on call-bound workloads but not at the 1,000-path scale used by final-size point and level-1 work. That explains why the 200c local microbenchmarks look dramatic while the latest full run improves only modestly.
- `results/192c-speedup/199c-runners.md`: hosted CPU choice materially changes runtime. Same-code quick runs varied from 954 to 1,335 s across three CPU models (1.40x spread); other paired measurements show roughly 1.5x. This makes one-off wall-clock comparisons noisy unless CPU and workload are controlled.

### 4. Interpretation and limits

The programme's gains are not additive: the levers act on overlapping work and different path-count regimes. The ledger ratios should not be multiplied together to invent a total speed-up. The correct end-to-end measure is the 203c run pair. It shows that the main objective, turning a many-hour final run into a roughly quarter-hour run, has been achieved.

The remaining ten-minute ambition is close but not yet established as a reliable bound. The 11:01 full run is a little over the target, and it is a different workload from the `quick` many-changes loop. Hosted CPU spread, memory-limited worker counts and the post-194c increase in the cost of the correctly distinct S_central schedule all matter. Do not treat 11:01 as a direct quick-run measurement.

The latest 11:01 run is **not yet validated for output identity**. The 212c brief says the required comparison is run 46291247976 against run 46250340949, including all output leaves, run metadata, validator results and the three input hashes. The baseline remains run 46250340949 until that is done.

## What I could not check

Read-only review only. I did not run code, inspect live Actions logs or retrieve the uncommitted artifact for run 46291247976. The 212c brief records that the artifact download route is blocked in the agent environment and specifies the `read-merged` workflow route. I therefore cannot say whether the 11:01 run reproduces run 2, nor whether the current-main changes since its SHA affect outputs.

## Suggested next step

Finish 212c before further optimisation: compare run 46291247976 with the 46250340949 baseline exactly as its pre-registered decision rule requires. If outputs and input hashes match, record the newer runtime while retaining the same baseline outputs. If they differ, stop and leave the decision to the author. After that, profile the final-size point units (especially the slowest grid point) on the current code and representative hosted CPUs; do not spend time changing O1e batch layout or pursuing the rejected small-function Numba route.
