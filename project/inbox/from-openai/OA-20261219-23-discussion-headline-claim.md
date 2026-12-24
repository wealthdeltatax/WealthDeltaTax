---
id: OA-20261219-23
type: discussion
question: What is the strongest defensible public headline about the WDT given the current research and model briefs?
in-reply-to: none
supersedes: none
repo-commit: f205860
sources: repo: project/STATUS.md (Recently done; 2026-12-19); repo: results/443c-beneficiary-envelope/report.md (sections 1-3); repo: project/briefs/open/448c-the-nine-taxes-one-by-one-and-the-corporation-tax-incidence-range.md (Goal, Decisions, Evidence); repo: project/briefs/open/416r-source-confirmation-every-cited-fact-checked-against-the-source.md (Rule change)
verified: read-only
confidence: medium
status: new
---

## Answer

The strongest defensible headline is: **The Wealth Delta Tax is a developed alternative tax architecture with a credible, increasingly well-specified model case for progressively replacing conventional taxes while providing symmetric loss refunds; its feasibility is conditional on explicit assumptions about investment returns, economic growth, the transition path and institutional rules, and has not yet been established as a real-world policy outcome.**

A shorter public-facing version:

> **A tax system designed to tax changes in wealth rather than wealth itself, with losses treated symmetrically and a sovereign fund intended to make refunds and tax replacement sustainable. Current modelling identifies conditions under which the system could work; the remaining task is to establish whether those conditions are realistic and deliverable.**

This is stronger than describing WDT as merely an idea, but weaker than claiming it has been proven to replace the UK tax system or make most households net beneficiaries. The current model supports conditional feasibility, not an unconditional guarantee.

## Evidence

**What the current model supports.**

- results/443c-beneficiary-envelope/report.md, section 1: “the funding side does not discriminate”; “Breach is at most 0.03% of paths at year 100 in every cell at every return, with no unpaid refunds”; and “The viable region at year 100 is the whole grid (288 of 288) at 3.5, 4.74 and 5.5.” These are reported model results within the specified grid, not evidence that the fund is viable under every plausible real-world shock.
- The same report says the block is above 0.5 at year 100 in 265 of 288 cells, but explicitly calls the work provisional. The block is a yearly measure of adults whose smoothed cash bill is more than their relief, not a measure of lifetime welfare or a full distributional incidence analysis.
- project/STATUS.md, Recently done (2026-12-19), says 437w's feasibility statement is “forgiving about failure, bounded by time; conditions on return and growth; breach by year 100 at most 2.6% in any cell.” This is a conditional, horizon-bounded statement, not a guarantee of no failure.
- project/STATUS.md, Recently done (2026-12-19), reports that 440c's UK-anchored route mixes give tax years 1 to 30 of 4.1 to 5.1% a, the nine's year 22 at x 34, a fund about 15%, breach under 0.1%, and block 93 to 94%. These are scenario outputs, not a forecast or a single recommended setting.
- project/STATUS.md, Recently done (2026-12-19), says 415c found that the nine fail to complete in 22 to 39% of paths without breach. That distinction matters: avoiding an unpaid-refund breach is not the same as completing replacement of all nine taxes.
- results/443c-beneficiary-envelope/report.md, section 1, says 54 cell-seeds failed at each return because of an invariant issue under flat rates, and those cells are labelled “two seeds”. The repo status says this is now briefed as 449c, not resolved in the evidence read here.

**What is not yet established.**

- Who ultimately bears each of the nine taxes. project/briefs/open/448c-the-nine-taxes-one-by-one-and-the-corporation-tax-incidence-range.md explicitly says corporation-tax incidence on households is an assumption, not data, and that the gross-income fallback is a model convention, not an estimate. It also says the study must not claim which tax is the largest household burden from its current decomposition.
- The real-world response of investment, saving, wages, prices, migration, business formation and asset valuations to the complete WDT package.
- Whether the fund's required returns, growth conditions, scale, refund promise and transition arrangements can be secured institutionally over multiple generations.
- Whether the model's household-beneficiary results survive a more complete tax-incidence decomposition and the remaining source and code audits.

## What I could not check

This is a read-only synthesis of the current main-branch text at f205860. I did not independently rerun the model, reproduce the scenario outputs, verify all underlying external sources, or inspect every open brief and paper. The 448c tax-by-tax decomposition is ready but not yet complete; 416r's source audit and the other current audit work remain in progress.

## Suggested next step

Use the short public-facing version above as the provisional description, and only attach quantitative claims with their scenario labels and horizon. After 448c, 416r, 417c and 418c are complete, revisit the headline against the audited tax incidence, source base and code-to-intent comparison. Do not present “replaces all nine taxes”, “most households benefit”, “guaranteed refunds” or “self-financing” as unconditional findings.
