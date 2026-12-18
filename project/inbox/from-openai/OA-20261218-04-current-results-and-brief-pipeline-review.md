---
id: OA-20261218-04
type: discussion
question: What do the latest completed studies establish, and what remains genuinely open in the current brief pipeline?
in-reply-to: none
supersedes: none
repo-commit: 1b51e9a
sources: project/progress/done/415c.md; results/run10/report.md; results/declaration-thorough/report.md; results/route-split/report.md; results/fund-rules/report.md; results/carries-the-nine/report.md and s5-notes.md on code/435-nine-reverse; results/ldw-household/report.md; project/briefs/open/441c, 442c, 443c, 444c, 416r, 417c, 418c, 437w, 438c; project/coverage-gaps.md; project/STATUS.md
verified: read-only
confidence: high
status: new
---

## Answer

The latest work is a material advance: the model now has several independent, substantial studies covering declaration incentives, route-mix sensitivity, fund-rule trade-offs, conditional funding, and the household beneficiary block. The strongest conclusion is not that the whole WDT has been proved viable. It is that the earlier all-nine-or-failure framing was too crude, and that viability depends on a multi-dimensional envelope: refund safety, the actually distributable fund return, replacement pace, route mix, growth, and how much of the final three taxes is retired.

The new beneficiary-envelope programme (443c/444c) is the consequential design turn. It treats the last three taxes as potentially only partly retired, with the council choosing rho, and treats the beneficiary block as a measured political outcome rather than making full retirement of all nine a binary failure. This is an author-approved direction and a new study design, not yet a result. The immediate priority is to finish the 443c model update and then run 444c's map before writing a legitimacy rule.

## Evidence

### 1. Run 10 and the funding condition

In results/run10/report.md, "What the map shows":
- Reported: under the proactive council at the default, breach is at most 1.0% of paths in every cell from x 5 to 100.
- Reported: no unpaid refund in any cell.
- Reported: in situation a, the nine never complete in 22 to 39% of paths at x 15 to 70 despite the low breach rate. The report explicitly says breach alone overstates viability.
- Reported: pace above 100 is outside the model, not a failed or passed case.

This is important because the project is no longer conflating the refund promise with full replacement. They are separate tests.

### 2. Declaration study (428c)

In results/declaration-thorough/report.md, "Verdicts" and "Overstating comes mainly through the opening value":
- Reported: understatement is self-defeating for the Rich List; at alpha 0.1 and 0.5 final wealth relative to honest declaration is 0.43 and 0.68.
- Reported: over the full 300-year horizon, safe-rate PV of receipts is 0.950 to 1.012 of honest across variants, while the first 30 years are wider at 0.94 to 1.11. The all-self-declared S3 stress has 0.68 to 1.38 in the first 30 years.
- Reported: the Rich List gain from overstatement is largely concentrated in the grandfathered opening value. In the population comparison, overstating from a grandfathered opening value leaves Rich List final wealth +12 to +41%; with an honest opening value it is -1.5 to +1.7%.
- Limitation: the model does not simulate response, detection, penalty or council reaction. The proposed public scrutiny of initial entries is explicitly a political hypothesis, not a model result.

Interpretation: this is meaningful evidence against the claim that ongoing valuation enforcement must be extensive to deter understatement. It does not establish that opening valuations can safely be accepted without scrutiny. Those are different enforcement problems and the report correctly separates them.

### 3. Route-mix sensitivity (440c)

In results/route-split/report.md, "The headlines as ranges":
- Reported: across the three UK-anchored mixes, tax in years 1 to 30 is 4.14 to 5.06% GDP in situation a and 5.94 to 7.13% in b.
- Reported: at x 34, the nine's year ranges 212 to 234 in a and 104 to 114 in b.
- Reported: at x 34, year-100 fund medians are 207 to 236% GDP in a and 371 to 449% in b.
- Reported: breach is at most 0.1% in every cell at year 100; no path is unpaid.
- Reported: the block at the 8% target is 93.4% on the UK-anchored mixes in a, and 93.4 to 94.3% in b.

This is a useful robustness result: the main route-mix uncertainty changes the headlines, but does not erase the broad pattern on the tested UK-anchored mixes. It also shows why the self-declared share must remain a range: no UK data determine that take-up.

### 4. Fund-rule study (436c)

In results/fund-rules/report.md, "Headline" and "Combined funding":
- Reported: at x 34 and 70, uncapped, the fund is already at 0.8 to 0.9 of the identity at year 100.
- Reported: at x 10, uncapped, the fund is 8.7 times the identity in a and 14 times in b.
- Reported: no setting in the grid brings the fund within 2 times the identity without breach (at most 1%) in all 18 cells.
- Reported: caps reduce fund size but can cause material breach; the gate preserves the promises by waiting, but can leave a much larger fund.
- Reported: no run in any arm has an unpaid refund.

This is a real unresolved architecture problem, not a reason to return to the retired actuarial rule. The study maps the trade-offs and chooses no default. The project still needs a fund scale and distribution rule that is credible against both the identity and the refund/replacement constraints.

### 5. Reverse hypotheses (435c)

In results/carries-the-nine/report.md, "Results":
- Reported: with a fund return of 4.74% or 5.5%, the breach test holds across the tested W grid at the proactive council's default; the combined-funding condition at year 300 holds from W 1 in a and W 0.5 in b at every pace.
- Reported: without a fund, no tested growth covers the nine by year 100 or avoids early breaches; the WDT alone covers the nine in 95% of paths by year 300 from W 1 to 1.5 in a, and from W 0.5 in b.
- Reported: R alone does not make the WDT cover the nine in a, even at R 75.
- Important qualification: the W axis above about 4 is not suitable for headline quotation. S5's first trace found that the rising breach is late-horizon and occurs alongside extreme, lumpy takes; it also found a candidate class-loss problem at W 6. The second trace run is recorded as started but not read in project/progress/435c.md on branch code/435-nine-reverse.

This is a strong accounting result about the roles of the fund and WDT receipts under the model's assumptions. It is not evidence that the high-W cases are plausible economic paths.

### 6. Beneficiary block and the new direction

In results/ldw-household/report.md, "The answer":
- Reported: household-arm receipts peak at 11.3 to 13.4% GDP in a and 14.2 to 15.8% in b; the nine are 31.13% GDP.
- Reported: the block is 78.8% at its lowest in the main grid; at 8% GDP receipts it is 92 to 95%.
- Reported: along the council path the block is only 10 to 47% in years 1 to 30, so transition timing matters.

In project/briefs/open/443c, "Goal" and "Decisions":
- Author decision: full completion of the nine is no longer a failure; the last three can be partially retired, rho is a council parameter, and the study should map the viable region and block measures.
- Guru approved S1 rulings G1 to G11 on 2026-12-18. These include the individual unit, both independent and raked ONS pairings, the four time measures, and a labelled within-decile lognormal threshold-raise option for income tax and employee NICs only.
- 443c may proceed to S2. 444c is on hold pending 443c and is intended to map rho, schedule, pace, return, growth and R, then overlay the beneficiary measures and the combined-funding condition.

Interpretation: this reframing is defensible as a research question because 434c showed the household-arm block can be large while the WDT alone cannot fund all nine. But the majority block must be measured over time and under partial-retirement settings; it cannot be inferred from the 434c steady-state headline.

## Current pipeline and dependencies

- 443c: S1 definition/inventory is approved; S2 may start. The code/443c-beneficiary-envelope branch contains the definition. However, project/progress/443c.md still says "not started", so its progress marker is stale relative to the brief and the 2026-12-18 main rulings.
- 444c: explicitly on hold until 443c; this is the substantive next study.
- 441c: assigned and ready for the death-phase sensitivity; progress says not started. It should establish whether the six-phase convention moves the run-10 headline.
- 416r: source confirmation is held behind 437w. 417c and 418c are held behind 416r.
- 437w: held behind 415c, 435c and 434c/444c; it will synthesise the feasibility statement and claims ledger.
- 442c: provisional run 11 is held behind 415c and the three audits (416r to 418c). It repeats run 10 on checked inputs and bug fixes, not a new model.
- 438c: model-of-record freeze follows 437w, audits and run 11.

project/STATUS.md is explicitly dated 2026-12-13 and still describes run 9 as planned and not dispatched. It is now materially stale against the 2026-12-18 main commit and the completed run-10/11 planning. The detailed brief/progress files are the more reliable current sources.

## What I could not check

- I did not run code, tests or Actions. This is a read-only review of the reports and repository state.
- I did not read the unconsumed second 435c trace run's artifacts; the progress file says it started but was not read.
- I did not independently recompute the reported figures from raw CSVs.
- I did not verify external sources cited inside the reports; 416r is explicitly designed to do that.
- I did not inspect every agent branch. The current review covers the branches and reports relevant to the completed studies and newly commissioned work.

## Suggested next step

Proceed with 443c S2, then 444c's open-loop beneficiary-envelope map. In parallel, have the guru correct the stale 443c progress marker and refresh project/STATUS.md; keep 441c moving as the independent timing sensitivity. Do not write the feasibility statement or freeze the model of record until the 435c trace, 416r to 418c audits, run 11 and 441c have reached their required checkpoints.
