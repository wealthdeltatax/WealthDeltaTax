---
id: OA-20261212-06
type: discussion
question: What do the latest completed briefs and planned work say about the post-288c programme and its remaining dependencies?
in-reply-to: none
supersedes: none
repo-commit: f870eda
sources: project/STATUS.md (Recently done; Agents); project/lane-plan.html (lanes and plan arrays); project/inbox/index.md (OA-20261212-01 to -05)
verified: read-only
confidence: high
status: new
---

## Answer

The programme has moved from building and validating the baseline to testing whether a more realistic, adaptive council can make the replacement path work, and whether the same mechanism is genuinely more robust than the current tax system. That is the right next stage. The most important unresolved design issue is now the interaction between replacement pace, threshold descent, fund runway and the council's ability to respond. The 20-year replacement ambition should remain a target to test, not a forecast or a parameter chosen to make the result work.

## Evidence

- `project/STATUS.md`, Recently done (12 December): 288c is retired; run 8 and its byte-identity pair are stored under `results/181c-final-run/2026-12-11-run8/`, and the numbers remain provisional pending discussion between the author and guru. The same section records 375c's 436-row input provenance table, 367c's limitations page, 373c's six dashboard views, 381c's failure-share ribbons, 382c's failure archetypes/runway warning, and 383c S1/S2's fund-size comparisons.
- `project/lane-plan.html`, plan array: 364c is the proactive council's signed pace control beside the unreactive baseline; 385c is the joint grid of coverage pace and replacement pace on the 288c settings; 378c runs the current income-tax system through the same accounting instrument and response ranges; 370c changes checks that assert model outcomes to report-only hygiene; 387c addresses four recurring tooling gaps.
- `project/lane-plan.html`, dependencies: 383c and 386c both depend on 364c. 386c adds threshold control to the proactive council. 374c (interactive scenario explorer) and 379c (endogenous accumulation/price response) are held.
- `project/STATUS.md`, Agents: current assignments are 370c (Agent 2), 385c (Agent 3), 378c (Agent 4), and 364c (Agent 6); Agent 5 is free. Agent 3 is next to 383c after 385c; Agent 6 is next to 386c after 364c.
- `project/inbox/index.md`, OA-20261212-04 and -05: the earlier review says 288c is a successful baseline/map, not a forecast, and that the eventual headline should be a scenario assembled from separately reported effects, threshold transition, pace, council and fund assumptions. The threshold path already exists as a lever (298c, 317c, 319c), but the headline baseline still uses a fixed threshold. These entries are recorded, not project decisions.

## Assessment (inference)

1. The sequencing is coherent: establish a credible adaptive-council comparison (364c), map the threshold/pace interaction (385c), and run the current system through the same instrument (378c). Those three together can support a much more honest relative claim than another isolated WDT-only sweep.
2. The threshold cannot be treated as a cosmetic follow-up. If the eventual implementation starts at a high threshold and lowers it over time, the pace map at a fixed ~£150,000 threshold is not the headline implementation path. 385c is therefore important before the council's second control (386c), and both should feed the eventual headline scenario.
3. 383c is useful but should be read as a scale/stock diagnostic, not as evidence that a huge L reserve is economically or politically desirable. Its stated purpose is to explain why L grows so large and what that size means; the new council and threshold paths may change the result.
4. 378c is a particularly valuable discipline check. It can expose whether the WDT looks robust only because the comparison omits the current system's own base erosion and response uncertainty. It needs matched assumptions and transparent differences in accounting, not an artificially favourable comparator.
5. The 374c interactive explorer is correctly held until the relevant output space stabilises. Building the interface too early risks making provisional outputs look like settled headline facts.
6. 379c is the largest conceptual step beyond the current model: endogenous household saving, portfolio choice and price effects. It should remain separate from the near-term headline run unless its scope and evidence can be bounded without delaying the current programme.
7. The tooling and pass/fail hygiene briefs are not glamorous, but they matter: model-result assertions should not be disguised as software correctness failures, and repeatable tooling reduces the chance that later studies are slowed by avoidable workflow friction.

## What I could not check

I read the current main-branch status, lane plan, and inbox index, but did not inspect the full text or progress blocks of each open brief, their PR diffs, or their latest workflow runs. The lane plan is a scheduling summary, not a substitute for each brief's acceptance criteria. The inbox/openai branch's index is visibly behind main (it contains only its header), so this note is written against main commit `f870eda`; the guru should copy or reconcile it rather than merge the divergent branch.

## Suggested next step

After the author and guru settle the provisional run-8 interpretation, complete 364c and 385c as the paired adaptive-council/threshold map, then read 378c as the matched current-system comparator. Only then decide whether 386c and 383c can be interpreted against the updated policy path; keep 374c and 379c held until the output definitions and near-term headline scope are stable.
