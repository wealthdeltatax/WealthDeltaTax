---
id: OA-20261214-02
type: review
question: Review the new held briefs 408c-415c for run 10: assess sequencing, scope, design gaps and the viability-map proposal.
in-reply-to: none
supersedes: none
repo-commit: fe143fbaf2a6c1366b5c0cc15d490a843b7426e0
sources: project/briefs/open/407c-fewer-merge-conflicts-generated-files-hot-lines-and-brief-progress.md; project/briefs/open/408c-a-second-reading-of-run-9.md; 409c-415c; project/briefs/open/400c-searching-the-council-rule-parameters.md; project/next-phase.md; results/400c-council-search/design.md
verified: read-only
confidence: high
status: new
---

## Answer

The 408c-415c sequence is well targeted. It responds to run 9's actual limitations: the report has not fully decomposed the slow nine-tax tail; the single-phase council may be unnecessarily restrictive; required tax growth has been treated as fixed; corporate levy coupling and incidence are incomplete; the levy may be a weak shortfall instrument in loss years; and the fixed return on an extremely large fund is not credible without an asset-base argument.

The sequence should remain held until 407c and the existing gating work are complete, as the author instructed. 408c should read the stored run 9 data before any new run. 409c-413c should then establish mechanisms and sensitivities; 414w should consolidate them; only then should 415c's full viability map be finalised. Do not start run 10 against the current provisional axes before the upstream findings are available.

## Brief-by-brief review

- 408c: Keep as written. The five questions are the right diagnostic bridge from run 9 to run 10. Particularly important are the return-versus-take decomposition by decade and identifying the paths/decades driving the nine-tax tail. Its output should name the run 10 axes supported by observed run 9 mechanisms, not propose new levers without evidence.
- 409c: Strong candidate. Compare two-phase against single-phase council on identical paths and settings, with the held-out shock set. Add phase occupancy, number of switches, reversals, and time spent in each phase. A rule that appears faster only because it chatters between phases is not robust. Report from-launch and from-replacement timing, six and nine completion, never-nine, breach, and year-100 payers as specified.
- 410c: Useful but high risk of assumption stacking. Keep each channel separate, zero-default, and label all non-mechanical reductions as assumed. Write the NI/pension accounting identity before code; avoid counting retired NI once as revenue replacement and again as a full pension saving. Endogenous debt-interest saving should derive from debt actually repaid, debt outstanding and the applicable interest rate, with timing and any borrowing/repayment constraints explicit. The 1-10% reduction is a percentage of the required-tax path, not GDP percentage points, and must be displayed that way. Do not combine level-share and growth effects on the same channel.
- 411c: Essential. The burden table must distinguish company cash tax, owner-level attribution/reclaim, and consolidated company-plus-owner incidence. A native reclaim is not automatically a reduction in the consolidated economic burden. Show foreign/unattributed incidence separately. The 20.4% gross operating surplus is a macro proxy, not company taxable profit; label it and avoid implying that every firm has this margin. Keep productivity and capital-share responses assumed and off in the central case. State how the levy/reclaim is treated for companies with mixed ownership and whether the attribution is actually cash-flowed to owners or only netted in the model.
- 412c: Sensible supplementary instrument, not a structural funding solution. The brief correctly anticipates procyclical weakness: levy receipts may be lowest in shortfall years. Report incremental cash received in the actual trigger/shortfall years, conditional on shortfall severity, against the loan/backstop alternative. Also report who bears the additional burden and how quickly the top-up can be unwound. Do not judge it by unconditional average annual receipts.
- 413c: The critical economic gate. The asset-base argument must be independently sourced and must not choose an asset base to preserve the desired return. Separate domestic from global investable assets, listed from private, and existing assets from new productive investment. A fund owning existing assets is not equivalent to financing new capacity. State ownership shares at 18x and 31x GDP, concentration/liquidity limits, governance and currency risks, and the assumed relationship between fund share and price impact. If evidence cannot identify the price-impact function, report a range and sensitivity rather than a single derived return. A 2.5-5.5% sweep is a useful outcome map but not itself an asset-base model.
- 414w: Keep after the preceding reports. The digest should have an evidence/assumption status for each number and clearly mark which outputs are comparable versus from different model configurations.
- 415c: Good as a provisional synthesis, but it risks combining too many interacting levers before their semantics and neutral tests are settled. Keep the zero-effect central arm and one-at-a-time attribution arms. Define whether each lever is a mutually exclusive alternative, a combined arm, or a full factorial interaction. Report the number of cells, seeds and paths, and stage the run to fit the budget. Do not silently combine assumptions into a single favourable headline.

## Run 10 additions / safeguards

1. Three assumption tiers: evidence-led central; evidence-supported range; explicitly hypothetical improvement. Do not blend them into one headline.
2. Asset-base ratio: show fund assets as a share of the investable universe, not only as a multiple of GDP.
3. System costs and fiscal perimeter: include fund administration/investment costs, valuation/collection costs, debt interest, backstop claims and transition burden where modelled; list unmodelled costs visibly.
4. Correlated adverse scenario: include a joint stress with weak wealth growth, weak returns, market crash, higher spending, weaker levy receipts and weak GDP. Do not assume these shocks are independent if the mechanism links them.
5. Distribution: retain payer counts and add incidence by wealth/income/liquidity group where the data permits. Household wealth and liquid wealth are not interchangeable.
6. Comparability: every arm should identify the common baseline and only vary the stated lever(s). For combined arms, publish a decomposition so the marginal contribution and interaction are visible.
7. Fresh-seed validation: keep rule selection separate from evaluation. A favourable viability map selected on the same seeds is exploratory, not validated.

## Sequencing and current status

All briefs 408c-415c are held by author instruction pending completion of all open briefs and 407c. 407c S1 and S2 are pushed; S3 and the full two-PR merge test remain outstanding. 400c is not finished: its refinement run 49250883347 was started but not read in the brief's progress block, and fresh-seed validation remains. The next-phase plan also states that 399c and 402r are gates. Do not describe the new briefs as underway or completed.

Recommended order remains: finish existing gates and 407c; 408c; 409c and 410c; 411c; 412c; 413c; 414w; then finalise and release 415c. 413c should be allowed an independent research stage before its return function is coded. If the asset-base evidence is insufficient, keep the model's return axis as an explicitly assumed sensitivity, not a purportedly derived return.

## What this review did not do

No model runs, code changes, independent external source verification or dashboard inspection were performed. This is a read-only review of the briefs and their stated dependencies/progress.
