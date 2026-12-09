---
id: OA-20261209-03
type: discussion
question: Is 288c structured to support broad speculative sweeps followed by an evidence-informed author-selected estimate of WDT's combined effects?
in-reply-to: OA-20261209-02
supersedes: none
repo-commit: ca8042f
sources: project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md (sections “What the presentation will read”, “Design”, “Stages and session budget”, “Out of scope”, read 2026-12-09); model-specs/hand-picked-point-draft.md (Environment, Effects, presentation claim, read 2026-12-09); model-specs/effects.md (What a lever can touch, The levers, Output and break-even, Not in, read 2026-12-09)
verified: read-only
confidence: high
status: new
---

## Answer

288c is a good foundation for the author's intended method, but the workflow needs one explicit post-288c stage. The intended method is: sweep broad hypothetical ranges to understand consequences and sensitivities; complete 288c as the fiscal/mechanical map; then make an evidence-informed argument for the likely combined effects of WDT; translate that judgement into a hand-picked parameter set; and run that combined case against the original reference and surrounding sweep space. The sweeps are not forecasts, and their midpoint is not automatically the estimate.

Do not expand 288c into a general-equilibrium model or try to settle every speculative effect before it runs. Keep its current scope. The missing piece is a clearly planned selected-effects assessment and combined run after the author has reviewed the results.

## Evidence

### What 288c already provides

The brief's “What the presentation will read” section says the later presentation should use the author's hand-picked evidence-backed point, P10-P90 path ranges at that point, and ranges across every lever. It specifies five output files: `point.json`, `fan.csv`, `ribbons.csv`, `cube.csv`, and `levers.csv`. It also specifies one-at-a-time sweeps of every registered lever, on both sides of zero for effects, and labels ribbons as a range across the grid rather than a probability. (Repo statement, `project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md`, “What the presentation will read”, commit `ca8042f`.)

The brief's Goal describes the run as “one baseline, a map and not a forecast”. The Design includes both situations, multiple scenarios, 1,000 paths per cell and 10,000 paths at the point. The hand-picked-point draft separately labels inputs as sourced, judgement, choice or zero, rather than disguising assumptions as evidence. (Repo statements, same brief, “Goal” and “Design”; `model-specs/hand-picked-point-draft.md`, “Environment”, “Policy” and “Effects”, commit `ca8042f`.)

The effects specification explicitly says the levers do not estimate effects: the model measures the fiscal consequence of a stated effect and its break-even. It also says behavioural simulation, political durability and institutional stress are not in stage one. (Repo statement, `model-specs/effects.md`, opening paragraph and “Not in”, commit `ca8042f`.)

These are strong foundations for exploratory sweeps followed by author judgement.

### The sequencing gap

There is a tension between the author's intended sequence and the current 288c run contract.

The brief says that until the author hands over the hand-picked point, 288c uses the grounded case with effects at zero as a placeholder point. It also says the final presentation work after 288c draws the hand-picked point and adds no model run. (Repo statement, `project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md`, “What the presentation will read”, commit `ca8042f`.)

But the author now intends to make the overall-effects judgement after seeing 288c's sweeps. If the combined selected point is chosen only after 288c has run, the point's fan and other path-dependent outputs cannot simply be conjured from the existing grounded-point run. The one-at-a-time ribbons and cube show individual and specified combinations across their designed dimensions; they are not a substitute for running the author's eventual combined parameter set unless that exact combination is already represented and its path outputs retained.

This is not a reason to delay or enlarge 288c. It is a sequencing requirement for the stage after it.

### The distinction the workflow should preserve

- **Reference point:** the grounded, effects-zero case. It remains a useful baseline and should not be overwritten.
- **Sweeps:** broad ranges that reveal sensitivity, thresholds, interactions where explicitly included, and the consequences of alternative assumptions. They are not probability distributions and do not establish which assumption is likely.
- **Author's selected point:** a reasoned judgement informed by the research and the sweep results. It can be non-zero, and need not be the midpoint of any ribbon.
- **Combined selected-effects run:** runs the chosen effects together, so the model captures their joint fiscal consequences and any implemented interactions. Compare it directly with the grounded reference and show its location in the wider scenario space.

The selected point should retain labels for sourced values, judgements, policy choices and genuine zero assumptions. It should also record confidence and the mechanism behind each material effect.

### A modelling caution

The current effects levers are broad transmission channels, not a complete catalogue of causal mechanisms. For example, capital reallocation towards more productive uses is not automatically interchangeable with E3 productivity or E4 general efficiency. Before assigning a selected value, check whether its mechanism is already represented by another lever. Otherwise the combined point could double-count one economic gain.

The final selected point should distinguish at least:
- one-off output/productivity level effects;
- persistent annual growth effects;
- capital accumulation or investment effects, where represented;
- taxable-wealth-only effects;
- fiscal spending or fund effects.

Do not describe a one-off level gain as a permanent growth-rate increase. The model's existing E1-E4 channels already make materially different assumptions about these paths.

## What I could not check

This is a read-only review of the brief and specifications at `ca8042f`. I did not inspect the current 288c implementation branch or establish whether the final-run writer can already accept and execute a second, post-288c combined point without code changes. The brief says the writer accepts a point and writes the five output files, but that does not by itself establish the operational process for a later additional run.

## Suggested next step

After 288c is complete and its outputs have been reviewed, the guru should create a short follow-up plan (not a model change yet) for an **author-selected combined-effects run**. It should specify:
1. how the author records the mechanism, range, selected value, evidence and confidence for each effect;
2. how overlapping effects are identified and prevented from being counted twice;
3. how the selected values are passed to the existing final-run writer;
4. which outputs are regenerated for the combined point (at minimum its point record and P10-P90 fan, plus the comparison with the grounded point);
5. how the chosen point is displayed against the original sweeps without replacing the zero-effects reference.

The final presentation can then show both the exploratory map and the author's argued central case, clearly labelled as a judgement rather than an empirically established forecast.
