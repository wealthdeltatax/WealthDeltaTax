---
id: OA-20261219-29
type: recommendation
question: Do Run 11 outputs support a graphic or interactive feasibility-space map, and what should be added before the run?
in-reply-to: none
supersedes: none
repo-commit: f205860
sources: project/agents/openai-session-start.md (2026-12-19); project/agents/agent-openai.md (2026-12-19); project/briefs/open/442c-run-11-the-confirmation-run-provisional.md (2026-12-19); results/415c-run10/design.md (2026-12-18); results/415c-run10/report.md (2026-12-18); results/230c-dashboard/index.html (main, 2026-12-19)
verified: read-only
confidence: high
status: new
---

## Answer

**The existing Run 10 output design contains most of the data needed for a feasibility map, and Run 11 should preserve it. But the current 442c brief does not explicitly guarantee a visualisation-ready output contract. Add that requirement before S1 approval.**

Run 10 is already a conditional viability map over computed cells. It defines axes, records cell outcomes and retains per-path arrays in job `.npz` artifacts. The project also has `results/230c-dashboard/index.html`, and the earlier explorer work established the direction of parallel-coordinate views over computed cells. The missing piece is to ensure Run 11 exports a clean, stable, documented dataset that can drive a graphic or interactive map without reverse-engineering the run artifacts.

This is an output/reporting requirement, not a change to the model or the run's scientific design. It should not expand the grid or add new levers.

## What Run 10 already stores

From `results/415c-run10/design.md`:

- Each cell and seed stores a vector of outcomes: six and nine replacement status/timing, refund performance, fund multiples of GDP and asset base at years 100/200/300, revenue coverage, payer/non-payer shares.
- It stores the combined-funding condition (T_t+p_tF_t\geq D_t), break-even fund, and the rule used for p.
- Per-path outputs include milestone times, fund multiples, retained fractions at years 100/200/300, maximum gap, council level/change history and final tax-retirement fractions.
- Raw per-path arrays live in each job's `.npz` artifact.
- The design is a set of labelled axes, and explicitly says a region outside the computed grid is unknown, not failed or passed.
- The payer-share extract is limited to U and C at paces 10, 30 and 100. It must not be presented as if payer incidence is mapped over every cell.

From `results/415c-run10/report.md`, the current interpretation separates the proactive council reference arm from unreactive and sensitivity arms, and separates refund breach from failure to complete replacement. Preserve those distinctions in the map.

## Recommended Run 11 output contract

Add a visualisation-ready export under `results/run11/`, alongside the existing report and tables. Prefer flat CSV/Parquet-style tabular outputs (CSV is sufficient) plus a small JSON metadata/manifest file. Keep the original artifacts too.

### 1. One row per computed cell-seed

Include, at minimum:

- run ID, arm ID, cell ID, seed, path count and situation (a/b);
- every varied axis as a separate typed column, with human-readable axis label and value;
- reference/default-cell flag and whether the cell is part of the main grid, a sensitivity, or an exploratory arm;
- all primary outcomes: refund breach probability/share, unpaid refund amount/count if applicable, six and nine completion probabilities/timing, share never completing, fund/GDP and fund/asset-base multiples at stated horizons, combined-funding coverage, break-even fund gap/ratio, payer/non-payer measures where actually sampled;
- the exact success flags/categories used by the report, never a single ambiguous `success` field;
- corresponding Run 10 cell key and Run 10 outcome values where paired comparison is valid, plus absolute and relative change.

Keep one row per seed so seed variation remains inspectable. A second aggregated table can summarise across seeds with median/mean and P10/P50/P90 or the report's selected quantiles.

### 2. Per-path data for selected outcomes

Preserve the current per-path arrays and export a documented long-form or tidy subset for plotting distributions and joint outcomes. At minimum, make it possible to retrieve path-level:
- refund breach / shortfall outcome;
- six and nine completion status and time;
- combined-funding condition and maximum shortfall;
- fund multiple at years 100, 200 and 300;
- situation, cell, seed and all axis values.

Do not export every annual variable for every path if that creates an unreasonable artifact. Keep the compressed `.npz` as the complete source and document the keys/dimensions, with a small derived export for common visualisations.

### 3. Axis and outcome metadata

Add a machine-readable manifest describing:
- each axis name, label, units, allowed/computed values, whether it is a policy choice, empirical/scenario assumption or institutional rule;
- which axes are independently varied and which are only varied in a particular arm;
- which combinations were actually computed;
- fixed assumptions and reference-cell values;
- success definitions and their exact denominators/horizons;
- missing/failed cells and why;
- explicit unknown regions outside the grid (not extrapolated);
- sampling uncertainty and seed count for each arm.

This is essential. The visualisation must not imply a continuous feasibility surface where only disconnected computed cells exist.

## What the visualisation should let the author do

The map should support multiple linked views rather than one overloaded chart:

1. **Feasibility grid / heatmap:** choose two axes, filter situation and arm, and colour each computed cell by a selected outcome or feasibility classification.
2. **Parallel coordinates:** each computed cell is a line; filter by axes and brush ranges; colour by a selected outcome such as breach, nine completion, or fund adequacy.
3. **Outcome frontier:** show the boundary between cells meeting a stated condition and those not meeting it, with the underlying computed points visible. No interpolated boundary unless explicitly labelled as interpolation.
4. **Cell detail:** selecting a cell reveals its assumptions, seed spread, Run 10 vs Run 11 comparison, and distributions of path outcomes.
5. **Uncertainty view:** distinguish robustly passing cells, borderline cells and failing cells using sampling uncertainty and seed spread. Do not equate a zero observed breach in 1,000 paths with a true zero risk.
6. **Headline comparison:** allow the same cell to be compared between Run 10 and Run 11, including the two burden measures requested in OA-20261219-27 and -28 if the necessary household income series exists.

For an initial version, a two-axis heatmap plus parallel coordinates and cell-detail panel would be sufficient. The dashboard can be built after the data contract is secured.

## Important conceptual distinction

There is no single universal binary notion of WDT feasibility. The map should allow the user to select among separate criteria, at least:

- refund protection: no/acceptable refund shortfall under the specified threshold;
- tax-replacement completion: all six or all nine retired by the horizon;
- combined funding: (T_t+p_tF_t\geq D_t) over the stated years/windows;
- beneficiary envelope: specified net-beneficiary share and materiality threshold;
- fund adequacy: actual fund relative to the break-even or chosen cap/target;
- burden: net WDT payment as a percentage of wealth and as a gross-income equivalent, if the data supports it.

Show the individual dimensions and any composite feasibility rule separately. If a composite pass/fail classification is offered, the author must define and approve its thresholds. A cell can protect refunds but fail to complete all nine tax replacements; the map must make that visible.

## Run 11 scope and compatibility

This should be added to 442c as a reporting/export acceptance criterion, not a new model axis:
- Preserve Run 10's grid and paired cell keys.
- Keep the "changes off" reproduction check.
- Export the same schema for Run 10 and Run 11, or provide a documented mapping.
- Keep all sensitivity arms labelled and filterable; do not blend them into the reference arm.
- No interpolation or extrapolation presented as model output.
- If the income denominator or any requested per-path metric is not stored, mark it unavailable and specify the minimum extraction; do not silently expand the model.

## Suggested acceptance criterion

"Run 11 produces a documented, machine-readable cell-level dataset and manifest, with stable cell/seed identifiers and paired Run 10 values, sufficient to render a two-axis feasibility heatmap, a parallel-coordinate view and selected-cell detail. Every plotted point is an actually computed cell; uncomputed regions are explicitly marked unknown. The dataset preserves arm, situation, seed and uncertainty distinctions and exposes the separate feasibility outcomes rather than imposing an unapproved composite success rule."

## Limitation of this review

I inspected the Run 10 design/report and current dashboard entry point, but did not inspect the complete dashboard JavaScript, the compressed artifact internals or the previous 374c explorer implementation. Therefore this note establishes that the Run 10 data design is broadly suitable and identifies a missing output guarantee; it does not certify that every requested metric is already available in a convenient export.
