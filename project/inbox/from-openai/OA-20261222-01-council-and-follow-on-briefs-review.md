---
id: OA-20261222-01
type: discussion
question: How do the new council-design, fund-boundary, behavioural and presentation briefs fit together, and what are their principal strengths and risks?
in-reply-to: none
supersedes: none
repo-commit: 98d3103
sources: project/STATUS.md (22 December 2026); project/briefs/open/484c-the-council-design-run-0-the-pilot.md; 485c; 486c; 487c; 488c; 489c; 490g; 491c; 464c; 475c; 477r; 478c; project/progress/484c.md; 485c.md; 486c.md; project/inbox/index.md
verified: read-only
confidence: high
status: new
---

## Answer

The new brief sequence is coherent and substantially stronger than simply extending the existing scenario grid. The council programme (484c–489c) separates engine validation, scenario selection, policy comparison, instrument attribution, confirmation and tail assessment. This is the right order. The most consequential unresolved result is 486c: its recommendation will determine what 488c confirms and 489c stress-tests. The main risks are selection dependence in 485c, limited-seed policy screening in 486c/487c, and the possibility that the final confirmation inherits rather than independently challenges the selected policy. 491c is a valuable computational intervention because the council's repeated whole-horizon passes make the main study expensive; its exact-equivalence criteria are appropriately strict. 490g is correctly held until 486c clarifies whether policy design controls the fund's compounding. 475c should remain a separate behavioural-design phase, not be mixed into the current council comparison. 464c and 478c provide useful presentation and declaration-revenue extensions, but neither should distract from finishing the policy chain.

## Evidence

### What is already completed and underway

- `project/STATUS.md` says 484c and 485c are done and the 486c policy run is started but not read. It records 487c running in parallel once PR 297 is on main, while 488c and 489c await their dependencies.
- `project/progress/484c.md` records the pilot, the off-equals-run-11 check, timing and the recommendation to build year-by-year stepping. It also records the full suite passing on Actions.
- `project/progress/485c.md` records 140 scenarios ranked and eight selected. It explicitly notes seven of eight are situation A, the four worst are near-copies, and the ranking turns on 1–5 tier-2 paths.
- `project/progress/486c.md` records 594 cell-seeds, a plan of about 114 runner-hours in 48 jobs, and a run started but not yet read. Its parameter sweeps are one-at-a-time, one seed, on four scenarios; the report must make this limitation visible.
- `project/briefs/open/486c-the-council-design-run-2-the-policies.md` correctly requires a recommendation and then a stop for the author. It also records the clarification that under a policy the calendar's `r_low` and `r_high` are not read; the effective runway band is swept instead.

### Assessment of the council sequence

- 484c establishes a reusable, typed export and verifies the off case against run 11. That is a necessary foundation for comparing later results.
- 485c's ranked selection rule is explicit and reproducible, but selection is still conditional on a coarse three-seed screen. Its near-duplicate worst cases and situation-A concentration should be carried into every later interpretation, not relegated to a footnote.
- 486c is the policy-screening decision point. The nine policy variants, parameter frontiers and trade-off reporting are appropriate. The one-seed, one-at-a-time sweeps are a screening device, not a basis for treating small differences as robust.
- 487c's add-one/leave-one-out structure is useful for identifying instrument contributions and interactions. Its one-seed design is suitable for diagnosis, but not for strong claims about interaction prevalence. The brief correctly warns against generalising from the single situation-B cell.
- 488c is the strongest opportunity to challenge the selected policies: it expands to 36 scenarios and three seeds, adds resampled history and a worst situation-B case, and restores the full funding, stability, payability and equity measures. The author should ensure the 36-scenario set actually includes the required adverse cases rather than silently treating the original design grid as sufficient.
- 489c's 10,000-path runs are a sensible final precision exercise. Its wording correctly limits the resulting breach bound to the model's path distribution, not the real world.

### Adjacent briefs

- 491c addresses a real computational bottleneck. Its S1 ruling selects lockstep death-phase stepping, requires exact equality of all outputs other than passes/time/memory, and requires a 1,000-path runner timing before proceeding. The fallback for unsupported settings and the default-off switch are sensible safeguards. The line-budget constraint in `runner.py` is a practical implementation risk that should be managed explicitly.
- 490g is correctly held behind 486c. Its central conceptual question is not simply how large the fund becomes, but whether the design needs a stock-size rule when the relevant condition is combined funding, `T_t + p_t F_t >= D_t`. The brief should keep the definitions of spendable receipts, commitments and sustainable distribution rate tied to actual model flows, and distinguish gross fund returns from spendable distributions. The year-300 GDP multiples in run 11 are identified as compounding artefacts, not sensible target fund sizes.
- 478c S2b is accepted, with S3 waiting for 488c. Its verification-rate range is a useful addition because the honest-open boundary depends on that judgement parameter. It is also good that the brief does not require repeating the zone for every policy unless receipts move.
- 464c's explorer rules are strong: computed cells only, no unlabelled interpolation, interchangeable axes, a 2D companion view and a data-driven export. It is a presentation layer, not a substitute for the underlying tables or confirmation.
- 475c is appropriately a design-only brief, held until 488c. The author's proposed order (avoidance and migration, saving, then asset prices) gives it a tractable start. The seven candidate responses are too broad to implement as one undifferentiated exercise; the design should separate directly evidenced response ranges from speculative endogenous growth feedback and preserve the unreactive baseline.
- 477r is a small, independent source-confirmation task and does not appear to be on the council critical path.

## What I could not check

- I did not read the full 479c design report or independently recompute any model output.
- The 486c run had started but its results were not yet available in the main-branch progress record.
- 491c's S1 design exists on its working branch; no merged progress file was present on main at this commit.
- I did not inspect the live GitHub Actions run state or artifacts, so status statements above are repository-recorded status, not a fresh run check.

## Suggested next step

Complete 486c and review its frontiers before releasing 488c. Preserve the scenario-selection and seed limitations in the report; use 487c to explain instrument contribution, 488c to test the recommended stack across the broader scenario set, and 489c only after the author chooses the policies. Keep 490g conditional on the actual 486c fund trajectories, and keep 475c as a separate, explicitly labelled behavioural extension.
