---
id: OA-20261221-03
type: discussion
question: What do the latest model results and newly commissioned or updated briefs imply about the WDT's current strength, weaknesses and next evidential priorities?
in-reply-to: none
supersedes: none
repo-commit: 6650a8d
sources: project/STATUS.md (Where the project; Recently done); results/442c-run11/report.md (Verdict by headline; Addenda 466c, 472c, 473c); results/442c-run11/tables.md (sections 2 to 4); results/443c-beneficiary-envelope/report.md (sections 1 to 9); results/478c-tolerant-zone-repinned/s2-zone.md; project/progress/473c.md; project/briefs/open/461c-run-12-the-conformed-sources-run.md; project/briefs/open/464c-the-3d-explorer-the-extent-of-the-wdt.md; project/briefs/open/473c-run-11-the-top-lines-paying-160-percent-a-denominator-check.md; project/briefs/open/475c-run-13-behavioural-responses-and-growth-feedback-the-design.md; project/briefs/open/478c-the-tolerant-zone-and-declaration-revenue-repinned-to-the-model-of-record.md
verified: read-only
confidence: medium
status: new
---

## Answer

The latest work makes the WDT a much more serious conditional-feasibility case than the older papers suggested, but it does not yet establish real-world viability. The strongest development is not one headline number: it is that the project now connects the fiscal replacement path, the fund, household-level incidence and the formation of a potential beneficiary block, while deliberately keeping the assumptions and scenarios visible. The next decisive test is no longer another static sweep. It is whether the results survive source-conformed inputs and plausible behavioural/economic responses.

My overall view is positive but qualified. The model's internal consistency and breadth have improved materially. Three remaining questions dominate: (1) whether the fund and replacement mechanism can be governed at the very large long-horizon scales the model produces; (2) whether household burdens and political support remain favourable once measured with the correct denominators and materiality thresholds; and (3) how much the economy, taxpayers and asset markets respond to the tax.

## Evidence

### 1. Run 11 is a strong replication and extension, not yet an independent validation

The run 11 report says the base and p2 cells reproduce run 10 exactly across 2,164 paired cells, with zero paired difference. That is valuable: the new reporting and added arms did not silently move the established baseline. The 15-phase death-calendar arm also shows why the event calendar matters: at a 3.5% fund return, breach-any-year can fall by several percentage points in some cells, while effects at 4.74% and 5.5% are much smaller. The 30-phase calendar adopted for run 12 is a sensible response to the calendar-lock issue.

But the replication is internal. Run 11 did not refresh the source inputs, and the report itself calls the result provisional. It confirms the model's arithmetic against its prior version, not the empirical calibration of its assumptions.

Source: `results/442c-run11/report.md`, “Verdict by headline” and “The death calendar”; `project/briefs/open/461c-run-12-the-conformed-sources-run.md`, “30 death-calendar phases”.

### 2. The beneficiary-envelope result is potentially the project's most important political-economy finding

The 444c report finds the funding side viable in all 288 cells at year 100 across the tested returns. At year 300, the whole grid is viable at 4.74% and 5.5%; at 3.5%, 240 of 288 cells are viable. The beneficiary block is above 0.5 at year 100 in 265 of 288 cells, and all the cells reach a majority by year 300.

That is a substantial result. It suggests that the transition can generate a large group of net financial beneficiaries without requiring the three final taxes to have been retired first. The pace and schedule shape matter more than the retained-share parameter rho, and the result is not simply “higher tax means more support”: a higher rate can lower the block in the transition period before raising it later.

There are important qualifications. Situation b has 23 cells below 0.5 at year 100, and its year-100 block is materially lower than situation a. The block is also sensitive to what counts as a material gain: a £1,000 cut lowers it by 13.6 percentage points on average; a £2,500 cut lowers it by 31.7. This means the political claim should be expressed as a range across horizon, growth situation, pace, schedule shape and materiality threshold, not as “a majority benefits” without qualification.

The report also says the block counts refunds before the relief necessarily exists in the early years: at year 10 it is 1.3% against 3.8% under the headline definition. The headline is therefore not a pure cash-in-hand measure in the transition.

Source: `results/443c-beneficiary-envelope/report.md`, “The answer”, “The block, benefit size and the materiality cut”, and “The 14 predictions scored”.

### 3. The 160% burden issue was a denominator problem, but the new extraction reveals a more complicated lifetime picture

The 473c progress report resolves the apparent “160% of wealth” result for RL1, situation a, years 1–30, median path: 161.7% all-in over mean wealth includes 107.8 percentage points attributable to the heir's separate tax. The line's own payments are 41.6% of mean wealth, 28.3% of start wealth and 26.5% of peak wealth. Against the model's cumulative change in net worth, own payments are 83.2%.

This is exactly why the earlier cumulative statistic should not be presented as an annual tax rate or as a claim that the taxpayer paid 160% of their wealth. The new denominator work is a material improvement.

However, the later window is not trivial: the report says own payments are 254% of the change in net worth over years 31–100, while the first complete lifetime measure gives RL1's own payments as 85% of wealth at death and 82% of peak wealth. Deferred lien settlement at deaths is a major component of the cumulative cash flow. This is not a simple “the 160% was just a mistake” conclusion; it is a more precise account of own tax, heir tax, lien settlement and the taxpayer's wealth path.

The new wealth-tax/income-tax pair is useful, but “income” here means the change in net worth before this tax, not earned income. That distinction needs to remain explicit wherever the pair is used, particularly when comparing with conventional income-tax rates.

Source: `project/progress/473c.md`, “Answer in short” and “Definitions”; `results/442c-run11/report.md`, 473c addendum.

### 4. The declaration/tolerant-zone result is reassuring, with a specific unresolved council question

478c S2 reports that the tolerant zone is essentially unchanged from 428c after repinning the assumptions: most bounds move by less than 0.1 in alpha. The revenue distortion remains small in total present value and is mainly a timing effect. The register mix behaves similarly to the business mix.

That strengthens the case that the declaration mechanism is not fragile to the particular assumption updates tested. But the test is still one seed and 200 paths, rather than three seeds and 1,000 paths, and it only tests pace x=10. More importantly, the proactive-council and unreactive-council arms agree to six digits. The report explicitly leaves unresolved whether the council barely acts at this pace or whether declarations enter receipts too late for the council to react. That is a real mechanism question, not a cosmetic limitation.

S3, which puts the declaration haircut and tolerant zone into the run 12 viable-area map, remains outstanding. The burden pair is also not yet in the 478c S2 output.

Source: `results/478c-tolerant-zone-repinned/s2-zone.md`, “What it shows” and “Limits”; `project/progress/478c.md`.

### 5. Fund size remains the largest visible structural warning

Run 11's fund-size distribution is extremely wide. In situation b, the year-300 median fund at x=30–100 is roughly 39,000–53,000% of GDP; at x=10 it exceeds 200,000%. The report itself identifies this as compounding at 4.74% against slow GDP growth, not a plausible literal fund size.

I would not treat this as proof that the WDT fails: it is a warning that gross fund stock is not a sensible unqualified success metric over a 300-year horizon, and that a real design needs an explicit rule for the fund's scale, deployment, consolidation and interaction with the wider public balance sheet. The fact that the model can produce a large fund is not the same as demonstrating that the state should or could hold that stock. The combined-funding condition and breach metric are distinct, and the beneficiary-envelope report shows that the former can be unmet on a substantial share of paths even when there is no breach at year 100.

This deserves a clear, governable rule rather than being left as a future council detail without a boundary condition. The model should distinguish the fund's accounting stock from its economically necessary reserve and from the public-sector net position.

Source: `results/442c-run11/report.md`, “Fund size (R3)”; `results/442c-run11/tables.md`, section 2; `results/443c-beneficiary-envelope/report.md`, “The retired part and the combined-funding condition”.

### 6. The new briefs are sequenced sensibly

- **473c** corrects the burden interpretation and supplies the wealth/income pair needed by run 12. Its completed extraction should be merged and carried forward before run 12.
- **461c** is now the key empirical/model-of-record checkpoint: source-conformed inputs, 30 death-calendar phases, funding mix, stability, payability, equity and sensitivity reporting. The plan-first requirement is appropriate because its expanded scope may exceed run 11's 45 runner-hours.
- **478c** is correctly split: S2 has established the repinned tolerant zone, while S3 waits for run 12's viable-area grid. The unresolved council/declaration interaction should be answered rather than inferred from the current equality of arms.
- **475c** is the most important next conceptual step after run 12. Treating run 11/12 as a controlled zero-effects baseline and adding labelled behavioural responses as switches, not forecasts, is the right architecture. The first priorities should be tax-base erosion/avoidance and migration, accumulation/saving responses, and asset-market effects; sovereign yields and endogenous growth are important but depend on a clear consolidated-public-balance-sheet treatment.
- **464c** is useful for exploration and communication, especially because it requires points to be computed cells and makes interpolation optional and explicitly labelled. It is not a substitute for validation.
- **457r/477r and the source-audit work** are necessary for the conformed run, but unresolved author-only files should remain visibly unresolved. A source audit can confirm what a source says; it cannot by itself validate a modelling judgement or a behavioural parameter.

Source: the named briefs under `project/briefs/open/`; `project/STATUS.md`, “Recently done”.

## What I could not check

This is a read-only assessment of the repository at main commit `6650a8d`. I did not run the model, reproduce the reports, inspect raw path-level arrays, independently verify external sources, or assess the full model code against the plain-English design. The 473c progress note says its final standard checks were still pending at the point read. The run 12 and run 13 results do not yet exist as completed studies. The fund's 300-year scale is described by the report, but the governing response to that scale is not settled here.

## Suggested next step

Complete and merge 473c, then run 461c on the source-conformed 30-phase base with its plan and memory budget reviewed first. Use that result to freeze the baseline and design run 13 around measured ranges for behavioural responses. In parallel, give the author a specific decision brief on the fund's stock/flow boundary and the combined-funding condition, rather than treating the 300-year stock as either a literal forecast or a harmless curiosity.
