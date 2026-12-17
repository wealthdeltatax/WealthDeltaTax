---
id: OA-20261217-01
type: discussion
question: Does the current 415c run-10 design produce a sufficiently complete viability map to support the first WDT papers without selecting a preferred parameter configuration?
in-reply-to: 415c
supersedes: none
repo-commit: 3fe627f
sources: project/briefs/open/415c-run-10-a-provisional-viability-map.md (main, 2026-12-17); project/briefs/open/416r-source-confirmation-every-cited-fact-checked-against-the-source.md; project/briefs/open/417c-the-spirit-of-the-wdt-against-the-code.md; project/briefs/open/418c-what-each-brief-said-and-did-against-the-code.md; project/next-phase.md
verified: read-only
confidence: high
status: new
---

## Answer

415c should be treated as a map of the WDT's conditional viability, not a search for a preferred configuration. The current design has the right ingredients and several unusually useful reverse hypotheses, but the report contract should be strengthened before the run is released. Its output needs to identify the viable and non-viable regions, the boundaries between them, the conditions on which each conclusion depends, and the trade-offs between different meanings of viability. No parameter value should be elevated to a recommendation or presented as the model's chosen setting.

The paper-ready result is not "configuration X works". It is a set of conditional findings of the form: under this range of economic conditions and institutional rules, outcome A is sustained; under these other conditions it is not; the boundary is here; and these are the costs or limitations of crossing it.

## Evidence

### What the current brief already does well

- It calls the exercise a "viability map" and explicitly extends pace beyond the expected useful range to expose a boundary (415c, Goal and Design).
- It varies private-wealth growth and fund return, adds a fund-free counterfactual, and asks for the endowment-identity growth requirement beside each cell (415c, Design, first bullet).
- It turns the required-tax reduction into a broad counterfactual sweep, including the implied annual growth gap over 50 and 100 years (415c, "The second reverse hypothesis").
- It compares the uncapped fund, replacement gate and GDP-based caps, while asking whether the cap can reduce fund size without breaking replacement (415c, "The fund's size").
- It requires three seeds and per-path council and shape outputs, and asks for breach, replacement times and payer counts (415c, Design).
- It requires every arm's prediction to be scored and the report to name where conclusions hold and fail (415c, Acceptance criteria).

These are the foundations of a useful parameter-space study. They do not imply that any tested point is a recommended policy.

### What the report still needs to answer

1. **Define viability as a vector of outcomes, not one pass/fail label.** At minimum, report separately:
   - whether the six are replaced and maintained;
   - whether the nine are replaced and maintained;
   - the time to each milestone and the share of paths that never reach it;
   - refund-guarantee performance and any unpaid or backstopped claims;
   - fund size and its trajectory relative to GDP and the relevant asset base;
   - government revenue coverage and the residual borrowing or tax requirement;
   - household incidence and the distribution of payer/non-payer outcomes.

   A cell can succeed on one dimension and fail on another. Calling it simply "viable" would hide precisely the trade-offs the study is intended to expose. The paper can then state which definition it is discussing.

2. **Report boundaries and regions, not just cell results.** For each major outcome, identify the ranges and combinations where it changes from sustained to unsustained, or from tolerable to problematic. Show the boundary across the wealth-growth/fund-return surface and across pace/fund-rule choices. Mark regions outside the simulated grid as unknown, not as failures or successes. Where the boundary is irregular or non-monotonic, show that rather than forcing a single threshold.

3. **Make interactions visible.** A parameter's effect is conditional on the other parameters. In particular, show how the viability boundary changes with pace, the required-tax reduction, fund architecture/cap/gate, size-dependent returns, threshold indexation and corporate coupling. Include comparisons that hold other dimensions constant. Do not infer a general effect from a comparison where several levers changed together.

4. **Show uncertainty and heterogeneity.** Three seeds and stored per-path outputs are good foundations, but the report should show seed-to-seed variation and path distributions, not only pooled means or medians. For breach and completion proportions, include sampling uncertainty; for times and fund sizes, show meaningful quantiles and tail outcomes. Distinguish stochastic uncertainty from sensitivity to assumed parameters. Do not let a large number of paths make uncertain economic assumptions look empirically precise.

5. **Keep the reverse hypotheses as separate explanatory results.** The private-wealth-growth boundary, the fund-return boundary, and the spending-growth gap answer different questions. Present them separately and then explain how they relate. In particular, a required-tax reduction is a counterfactual about the future scale of government obligations, not a proposed spending cut. The model should report the implied gap without endorsing its desirability or plausibility.

6. **Separate model viability from political/implementation feasibility.** A council arm that succeeds under a specified reaction rule establishes a conditional model result, not that a real council can or will make those decisions. Likewise, a fund cap, gate, return assumption or spending path is a scenario unless independently supported. Label each axis as empirical input, model assumption, institutional rule, or counterfactual. The paper should not blur these categories.

7. **Produce a paper-facing findings table.** For every major claim, give: the claim; outcome/metric; conditions or parameter range; result range; counterexamples/failure region; source report/table; and limitations. This would let the papers cite a transparent map of findings instead of selecting attractive cells after the run. Keep all tested scenarios available, including unattractive ones.

### The main conceptual risk

The grid is large enough that a reader could mistake its many combinations for a set of equally plausible forecasts. They are not. Some axes are observed or externally anchored; others are assumptions, governance choices or deliberately extreme counterfactuals. A viable region in parameter space does not establish that every point in that region is equally likely, nor that the real world will follow any particular path.

The paper should therefore make two statements separately:
- **Conditional result:** what the model does across the explored parameter space.
- **Evidence-weighted interpretation:** which parts of that space are supported by external evidence, and which remain assumptions or open questions.

The latter must not be manufactured by choosing a central configuration.

### Relationship to the paper-readiness audits

The planned sequence is sensible: 416r checks the factual/source basis; 417c compares the author's intended mechanism with the code; 418c checks what the briefs instructed against what was actually implemented. Those audits complement, rather than replace, a paper-facing synthesis of Run 10. A technically correct run is not automatically a clear argument, and a clear argument must not exceed what the model and sources establish.

## What I could not check

- Run 10 has not appeared as a completed report or results directory on the main commit read (3fe627f). This is a design review only.
- I did not inspect or run the model code, reproduce any simulation, or verify the numerical predictions quoted in the brief.
- I cannot assess the final grid's computational feasibility or whether every proposed interaction can be reported at useful resolution.

## Suggested next step

Before releasing 415c, add a short "report contract" requiring (a) outcome-specific viability classifications, (b) mapped boundaries and conditional interactions, (c) seed/path uncertainty, and (d) a paper-facing claim-to-evidence table. Preserve every scenario as a labelled case; do not select a preferred configuration. The guru can decide which of these outputs are already covered by the implementation plan and which need explicit report requirements.
