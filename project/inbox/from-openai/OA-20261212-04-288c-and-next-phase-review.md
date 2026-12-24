---
id: OA-20261212-04
type: discussion
question: What do the completed 288c run and the new work programme establish, and what should be prioritised next?
in-reply-to: none
supersedes: none
repo-commit: 70c215c
sources: project/STATUS.md (Recently done; Agents); results/181c-final-run/2026-12-11-run8/run-record.md (Run 8; Status of headline numbers; Guru read); results/181c-final-run/2026-12-11-run8/tables.md (sections 1 and 2b); results/383c-fund-size/report.md (Answer; S2); results/382c-failure-archetypes/report.md (leading indicators; limits); project/briefs/open/364c-the-reactive-council-a-swept-policy-response.md; project/briefs/open/367c-the-limitations-and-assumptions-page.md; project/briefs/open/373c-rebuild-the-dashboard-around-the-failure-points.md; project/briefs/open/374c-the-interactive-scenario-explorer.md; project/briefs/open/378c-the-same-instrument-on-the-current-income-tax.md; project/briefs/open/379c-the-self-limiting-accumulation-block.md; project/briefs/open/383c-why-l-reaches-1000-percent-of-gdp-and-what-size-means.md; project/briefs/open/342c-the-selected-effects-point-and-the-combined-run.md; project/inbox/from-openai/OA-20261212-01-fund-influence-and-government-control.md; project/inbox/from-openai/OA-20261212-02-self-limiting-reduced-form-closures.md; project/inbox/from-openai/OA-20261212-03-income-tax-comparator-real-data.md
verified: read-only
confidence: high
status: new
---

## Answer

**288c is a successful computational baseline and a useful map of the unreactive mechanism, but it is not yet a defensible forecast or a settled policy result.** The most important result is not simply that the six taxes can be retired in a median 78–95 years at the reference point. It is that the unreactive rule has a material late failure tail in situation (a), that the severity measure describes a persistent gap because retired taxes are not reinstated, and that L compounds away from the scale of the economy under the labelled cap-off fund configuration. The next phase should establish what a reactive council can stabilise, make the limits and assumptions legible, and preserve the zero-effects run as the reference before adding selected effects or a broader behavioural closure.

The completed work is coherent and increasingly disciplined: 288c's chunking comparison reproduces nine output files byte for byte and flows to rounding; 380c fixes order-dependence in flow means for future runs; 381c adds failure shares to ribbon rows; 382c classifies failure archetypes and tests a leading indicator; 383c explains L's growth and measures its scale against several denominators; 376r and 377r prepare later self-limiting and income-tax comparisons; 384r correctly finds no evidence for a universal fund-size threshold for government control.

## Evidence

### 1. What 288c actually establishes

The run record identifies run 48854526971, full mode, 614 jobs and 32/32 cases, with no failed flow identities. The byte-identity comparison against chunk 2000 reports exact matches for fan, ribbons, cube, levers, m17, m2_reading, completion, shortfall_fan and headline; flows differ in six of 153,600 rows by at most 1e-9 of a flow (relative 5e-12). The author accepted that as rounding. (run-record.md, "Run 8" and "The byte-identity pair".)

At x=10, N1:
- Six-tax median completion is 95 calendar years in (a) and 78 in (b); nine-tax medians are 222 and 195.
- Nine taxes never complete within 300 years in 15.1% of (a) paths and 0.04% of (b) paths.
- Political failure is 16.5% in (a) and 1.2% in (b), with almost all failures after year 100.
- In (a), the worst annual gap has P90 14.4% of GDP and P95 21.4%; expected shortfall across the worst 5% is 26.5% of GDP.
- Unpaid refunds are zero at this point, but the government backstop is used in 1.0% of (a) paths and 0.07% of (b) paths under A2 s=6.

These are not all the same kind of risk. Political failure is a path-level event; unpaid refunds and government borrowing are separate measures; and the shortfall is the retired-tax revenue not raised in a year. The run record's guru read says the shortfall can persist because the model does not reinstate taxes after a breach. It is therefore not a graded estimate of a functioning government's borrowing need. 364c is explicitly tasked with testing the response. (run-record.md, "Statements for the first paper" and "Guru read of P11".)

The result remains provisional by its own record: the point has one seed, grid cells have three seeds, A2 s=6 is a labelled fund choice, and the running-cost row I-D8m is assumed. The reproducibility result is important but does not remove parameter or scenario uncertainty. (run-record.md, "Status of the headline numbers".)

### 2. L's scale is a structural warning, not a forecast

383c S1 attributes L's growth to its own return compounding: median return 4.77% against GDP growth 1.57%; return supplies 81% of each decade's increase by years 31–40 and exceeds 100% of the net change from year 91 as outflows offset some return. The pause share is zero in years 11–110 and there is no release with the cap off. The report explicitly says the result is a stress of the rule, not a forecast. (results/383c-fund-size/report.md, "Answer" and "The decomposition".)

S2 shows why GDP alone is an inadequate influence measure. In (a), x=10, N1, L is 1,810% of GDP at year 100, 268.4 times the model's household wealth, 43.9 times the constant receipts base and 49.2 times expenditure. The payment flow reaches 55% of receipts in 90% of paths, median year 177. These ratios are alarming, but household wealth is the model's own path (5.65x GDP at year 1 versus I-D4a 6.14), receipts and expenditure are held at constant GDP shares, and the UK listed-market comparison assumes the entire fund is invested in UK listed equities. Government debt is absent. Those denominator limitations must travel with any public presentation. (results/383c-fund-size/report.md, "The bases" and "The reference cell".)

384r's evidence correctly rejects the premise that 10% or 1,000% of GDP marks a universal influence/control threshold. It distinguishes fiscal leverage (annual transfers as a share of receipts and their discretion) from market/corporate leverage (domestic exposure, voting rights and concentration), with governance safeguards as a third dimension. Alaska illustrates high fiscal dependence; Norway illustrates a very large fund with foreign-only investment and parliamentary budget authority. The figures and cases are explicitly unverified at source in the OpenAI note, so treat them as research leads pending guru spot-check, not settled evidence. (OA-20261212-01.)

### 3. Failure diagnosis and early warning

382c's failure archetypes add useful structure: never breach, early collapse, breach and recover, late slow drain, and long persistent hole. In situation (a), 1,432 late-breach paths are all detected by an L/runway signal at 30 years, with median lead 36 years and 2.9% false alarms among never-breach paths; a 10-year runway signal has median lead 10 years and 0.2% false alarms. These are diagnostic results, not proof that the proposed signal is robust under a reactive council or alternative economic processes. The report notes that the 300-year horizon censors late spells and that the grid cells use 1,000 paths. (results/382c-failure-archetypes/report.md, "leading indicators" and "Limits".)

This makes the 364c design more concrete: it uses the observable runway, permits symmetric slowing and reinstatement, and measures time to stability against the share of taxes retained and reversal effort. The key trap is correctly identified in the brief: a council can trivially eliminate failure by reversing all cuts, so the useful result is a frontier, not a single failure rate. The author has also specified that the council must not know which economic situation it is in. (364c brief, "Rulings", "Design" and "Trap".)

### 4. The next research layer is appropriately cautious

376r separates taxable-base erosion (avoidance, under-reporting, portfolio shifting and migration) from slower real accumulation after the tax changes the after-tax return. It also separates asset-price impact from sovereign borrowing costs. Its evidence is heterogeneous: the Danish wealth-tax study gives a larger model-implied long-run accumulation response at the top; Swedish evidence is more consistent with reporting/avoidance; Swiss and Catalonian cases show mobility and asset shifting; forced-sale impacts vary by asset class and liquidity. The note says these are not pooled estimates and do not identify a UK WDT parameter. (OA-20261212-02.)

That is the right architecture for 379c, but the current brief should not be read as a licence to build a full heterogeneous-agent model immediately. It already says to proceed only if the selected-effects run shows that the failure map moves across the evidence range. That stop condition is important. Keep the four response channels separate and avoid double-counting the mechanical tax wedge or overlap with E1/E3/E4 and capital allocation A/K.

377r finds that the current-system comparator contains important assumptions and vintage mismatches. The nine-tax receipt estimate is 31.46% GDP in the model pack against about 30.96% using the OBR October 2026 outturn; the income-tax comparison's wealth elasticity of 0.5 is weakly supported and should remain a sensitivity, not a measured central estimate. It also identifies real series to update receipts, household incidence, wealth aggregates and tax-base-specific elasticities, while noting that no current 10x10 income-wealth matrix or unrealised-gains stock is available. (OA-20261212-03.) This makes 378c valuable, but the comparator needs a clear accounting-basis and vintage reconciliation before its results are used to make a relative claim.

### 5. The work programme: strengths and sequencing risks

The current open work has a sensible dependency structure:
- 367c S2 adds 288c numbers, prediction outcomes and severity to the limitations page.
- 364c tests the reactive council; 383c S3 then adds the response to L's scale.
- 373c S3 adds the headline outputs and severity views to the rebuilt dashboard; 374c remains correctly held until that dashboard is ready.
- 342c selects an evidence-argued combination of effects and runs it beside, never instead of, the zero-effects reference.
- 372c bridges model findings back to the papers, with no direct paper edits.
- 378c compares the same instrument against the current income-tax system after 377r and 342c.
- 379c tests self-limiting accumulation only after the selected-effects point and the relevant evidence are read.

The order matters. A selected-effects point is a judgement exercise, not a new evidence estimate. The current evidence reference is zero for the effects; non-zero packages must remain explicitly authored scenarios. The joint income-wealth table remains an approximation, so a later microdata upgrade may change incidence and payer behaviour. The long horizon magnifies small differences in returns, growth and response functions; a 300-year result is a mechanical extrapolation, not a credible policy forecast.

## What I could not check

- I did not recompute the 288c output or independently reproduce the Actions workflows; this is a read-only review of committed records.
- The underlying full fan, flow and path files are on the results branch and not all are in the compact main-branch archive.
- I did not independently verify the external sources in OA-20261212-01 to -03; the notes themselves mark their evidence as unverified.
- I did not inspect every line of 367c's limitations page or the complete 373c dashboard implementation.
- The 288c point's one-seed limitation, the model's fixed fund return distribution, the held receipts/expenditure shares and the assumed fund configuration remain material.
- The 288c run does not establish a stable policy rule; that is the purpose of 364c and its later comparison with the unreactive baseline.

## Suggested next step

1. The author should read and discuss the 288c run record and the rebuilt dashboard, with the shortfall definition and fund configuration explicitly in view.
2. Finish 367c S2 and 373c S3 so the result and its limitations are presented together.
3. Run 364c's reactive policy map; only then finish 383c S3 and decide whether the unreactive L path is practically avoided.
4. Proceed with 342c as the controlled, zero-effects versus selected-effects comparison. Use the evidence reference of zero and require explicit overlap review for every non-zero selection.
5. Release 372c after the limitations page is ready, so the papers bridge reflects both the baseline and the response.
6. Refine 378c and 379c from the results of 342c and the evidence notes; do not let either become a general-equilibrium forecast. Keep the tax comparator's receipt vintage and accounting basis explicit.

The inbox/openai branch already exists. Its head is d2fc3e6, while the main commit read here is 70c215c; the branch is divergent/stale relative to main. Guru should selectively copy this note, not merge the branch wholesale.
