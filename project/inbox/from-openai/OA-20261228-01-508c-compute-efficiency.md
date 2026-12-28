---
id: OA-20261228-01
type: discussion
question: How can 508c's computational cost be reduced without weakening the evidence more than necessary?
in-reply-to: none
supersedes: none
repo-commit: 428aab9
sources: `results/508c-new-design/plan.md` and `run.py` on `code/508-new-design` (read 2026-12-28); `project/STATUS.md` on main (read 2026-12-28)
verified: read-only
confidence: medium
status: new
---

## Answer

**Recommendation: redesign 508c as a broad, low-cost screen followed by targeted refinement and independent confirmation, rather than simply cutting the number of paths or deleting whole parts of the design.** Before changing the study, separate three different sources of cost: (1) the number of paths per cell, which controls sampling precision; (2) the number of cells, arms and scenarios, which controls coverage; and (3) the cost of each simulated path, which may be reducible through implementation work without changing the experiment. These are not interchangeable.

The best first candidate is a staged design:
1. **Screen broadly.** Keep all three arms and the full 37-scenario core coverage initially, but use a smaller, predeclared screening allocation. Use multiple seeds rather than relying on one small seed if seed sensitivity is part of the question.
2. **Refine selectively.** Allocate more paths to cells where the result is near a decision boundary, where area and endpoint rules differ materially, where seed variation is high, or where adverse outcomes remain plausible. Select tail cases separately for each new arm, then use their union, rather than assuming the area arm's worst six are also the endpoint arm's worst six.
3. **Confirm independently.** Use fresh seeds for the cells that support the final conclusions and for the selected tails. Do not treat repeated looks at the same simulation sample, followed by stopping when a result looks stable, as an ordinary fixed-sample confidence procedure.

The screening sizes discussed in chat (for example, 3 seeds × 250 paths) are candidate settings to test, not statistically established requirements. The right allocation depends on observed variance, event frequency, the precision needed for each output and the runtime curve. Rare-event claims need more care than estimates of common outcomes.

A second, separate candidate is to classify the 28 central variations into essential robustness tests, potentially material design tests, and exploratory tests. Screen all 28 cheaply before deciding which need full resolution. Do not remove a one-lever test merely because its isolated effect looks small if interactions could make it important.

Finally, profile the implementation before changing the experimental design. Reuse of common random draws or intermediate calculations, avoiding repeated setup, and worker/job balancing could reduce runtime without reducing statistical coverage. These are avenues for the full agent to inspect, not established savings.

## Evidence

### What the current design says

- The plan defines the core as **3 arms × 3 policies × 37 scenarios × 3 seeds = 999 cell-seeds**, with 1,000 paths per cell-seed. This is 999,000 simulated paths, not 999 scenarios. Source: `results/508c-new-design/plan.md`, section describing the core matrix, on `code/508-new-design`.
- The plan estimates approximately **225 runner-hours** in total: 13 for control core, 161 for the two new-arm cores, 20 for tails and 30 for centrals. It estimates median cell-seed times of 141 seconds for control and about 870 seconds for new arms. These are plan estimates, not measured completion times. Source: `results/508c-new-design/plan.md`, cost section.
- The plan assumes 20 concurrent jobs and estimates at least 12 hours wall time; it explicitly says the concurrency figure is assumed, not checked. This should not be presented as a verified wall-time forecast. Source: same plan, execution/cost notes.
- The plan's central-variation count is stale. The current `run.py` constructs `ONE` and asserts `len(ONE) - 1 == 28`; `central_cells()` runs those 28 non-central variants on both central scenarios and the three standard seeds. That is **28 × 2 × 3 = 168 central cell-seeds**, rather than the plan's older 21 × 2 × 3 = 126. Source: `results/508c-new-design/run.py`, `ONE`, its assertion, and `central_cells()`, on `code/508-new-design`.
- `core_cells()` runs all three arms over the cells supplied by the 488c cell set. The current tail selector, `chosen()`, selects six worst scenarios using the recommended-policy results from the **area** arm only; `tail_cells()` then runs those same six scenarios in both area and endpoint arms. Source: `run.py`, `core_cells()`, `chosen()` and `tail_cells()`.
- The code exposes `--paths`, `--horizon` and `--only` for smoke runs, and the `time` block contains five selected area variants plus control, each with one seed. These provide existing mechanisms for small checks and timed comparisons, but a smoke run is not evidence for the final study. Source: `run.py` module docstring, `TIME_CELLS`, and `time_cells()`.
- The diagnostic script describes itself as a check, not a study run, and reruns a failed cell at 1,000 paths. It should not be counted as an additional study arm or as confirmation of the design. Source: `results/508c-new-design/diag.py`, module docstring.

### What follows from that evidence

- The new-arm core is the dominant estimated cost (161 of the plan's approximately 225 runner-hours). Therefore, reducing or staging work in those arms has more leverage than optimising the relatively small control core.
- Lowering paths per cell reduces sampling precision but leaves the cell matrix intact. Removing scenarios, arms or variations reduces coverage even if each remaining cell retains 1,000 paths. Optimising repeated work within a path could reduce runtime without either change. The study should report these as distinct trade-offs.
- The current tail procedure risks missing endpoint-specific adverse scenarios: the endpoint arm is included in the core screen, but its results do not contribute to the choice of the six tail scenarios. A combined or arm-specific selection is a defensible candidate for comparison.
- A single small seed is a weak basis for adaptive selection where stochastic variation matters. Conversely, automatically giving every cell the full 3 × 1,000 allocation may spend substantial compute on cells whose conclusions are already clear. A multi-seed screen plus predeclared refinement and fresh-seed confirmation is a reasonable compromise to test.
- The 28 central variations are not all equivalent. Their purpose should be classified before reducing their resolution: some test core design robustness, some isolate individual levers, and some are exploratory. Small isolated effects do not rule out interactions.

## What I could not check

- I could not run the code, profile the engine, inspect Actions utilisation, measure actual concurrent throughput, or verify the plan's per-cell runtime estimates.
- I did not establish the variance or event rate for each output, nor the minimum precision needed to distinguish a material design difference. Therefore I cannot responsibly specify an optimal number of paths or seeds.
- I did not establish whether common random numbers, cached intermediate results or shared setup can be introduced safely. A full agent would need to inspect the engine's random-number flow and state mutation before reusing any results.
- I did not establish whether all 37 scenarios are substantively distinct or which central variations can safely be demoted. That requires reviewing their construction and purpose, not just their runtime.
- The plan and code are on the `code/508-new-design` branch. The repository main commit recorded in this note is `428aab9`; the current main status board lists Agent 6 as working on 508c. The branch-specific files were read, not executed.

## Suggested next step

Ask the 508c full agent to produce a short **cost-and-precision experiment**, before changing the production matrix:
1. Time the existing `time` block and a representative control and new-arm cell at several path counts and with multiple seeds; record actual seconds, memory and output variation.
2. For the main decision outputs, estimate seed-to-seed variation and how often lower path counts would change the classification against predeclared materiality thresholds.
3. Compare the current tail selection with area-worst, endpoint-worst and combined-unique selection.
4. Inspect the engine for safe reuse/caching and profiling opportunities, with no model or result changes.
5. Return a proposed screen/refine/confirm allocation, its expected runtime range, and a clear statement of which claims would receive full-resolution independent confirmation.

The guru should set the materiality thresholds and identify mandatory full-resolution cells before the agent chooses adaptive stopping rules. This prevents the compute-saving procedure from defining its own success criteria after seeing the results.
