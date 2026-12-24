---
id: OA-20261207-02
type: discussion
question: What is the optimistic but evidence-bounded reading of the current WDT project and its new briefs?
in-reply-to: none
supersedes: none
repo-commit: a8419fb
sources: `project/STATUS.md`; `project/decisions.md` (2026-12-07 entries); `project/briefs/open/305c-*` through `311c-*`; `project/briefs/open/288c-*`; `results/306c-pace-of-replacement/report.md`; `results/304c-fund-cost-government/report.md`; `results/299c-phased-design/report.md`; `results/296c-beneficiary-bloc/report.md`; `results/300c-transition-burden/report.md`; `results/285c-corporate-levy-credited/report.md`; `results/301c-levy-baseline/report.md`; `results/287c-replaced-revenue/report.md`
verified: read-only
confidence: high
status: new
---

## Answer

The optimistic reading is that WDT has stopped being a single tax-yield proposition and is becoming a serious comparative model of a possible fiscal transition. The strongest progress is not one headline percentage: the project now separates the refund promise, operating-cost support, political pauses, tax-replacement pace, household incidence and the cost of reversing course. The new briefs are unusually coherent: each attacks a different missing condition for a credible transition, while 311c explicitly refuses to treat the author's predicted economic gains as measured facts.

There is a real positive result to build on. At the 306c base cell, all 600 paths in each situation replace the six phase-one taxes within 300 years. The nine-tax problem is harder: in situation (a), 19.5% of paths never finish the nine because payer wealth grows more slowly than GDP, not primarily because the fund or pace rule fails. This is useful diagnosis. It says the architecture has a route to replacing the six, while the final three depend on the relationship between the taxable wealth base and the economy.

The next wave can turn this into a much stronger proposition: not "WDT definitely replaces everything", but "here is the range of conditions under which it can honour refunds, improve household positions, outperform or underperform the current system under common shocks, and produce enough economic improvement to alter the transition."

## Evidence

- `results/306c-pace-of-replacement/report.md`, 306c, sections 1–3: at the base cell the six finish in 600/600 paths in both situations over 300 years. The nine never finish in 117/600 (19.5%) in situation (a); 115 of those 117 are attributed to relief remaining below the revenue target as payer wealth grows 0.2–1.0% a year against GDP growth of 1.57%. This is a structural finding, not merely a fund-solvency result.
- `results/304c-fund-cost-government/report.md`, 304c: under the tranche levy, separating unpaid running costs from refund failure changes the reported failure share from 39.5% to 11.5% in (a), and 13.5% to 1.0% in (b). Government funding/claiming the running cost is an explicit dependency. The remaining failure is unpaid refunds, so the two problems are no longer conflated.
- `results/299c-phased-design/report.md`, 299c: a 0.5% of year-1 GDP seed gives 100% refund cover in the tested 1,000-path search, while the start threshold materially changes payer numbers and early fund accumulation. The same report warns that the seed increases the running-cost base and does not solve cost shortfalls.
- `results/296c-beneficiary-bloc/report.md`, 296c, and `results/300c-transition-burden/report.md`, 300c: the beneficiary bloc can become large, with mean year-100 shares of 78.4%/93.0% in (a) for six/nine taxes and 69.8%/84.2% in (b). But 93–100% of paths that cross 50% later fall back at least once. The burden report shows why a bloc headline is insufficient: in (b), the aggregate burden reaches 9.24% of GDP at year 100 with six taxes retired, and 5.06% with nine. These results make household distribution a central design question rather than a footnote.
- `results/285c-corporate-levy-credited/report.md`, 285c, and `results/301c-levy-baseline/report.md`, 301c: the credited corporate levy is a much smaller revenue source than the old constant 2.82%-of-GDP assumption. The constant levy gives stronger pace and fund outcomes, but it is not the credited mechanism. The new baseline's N 1/2/3 comparisons beside the constant case are therefore essential; the two mechanisms should not be blended into one headline.
- `project/briefs/open/305c-the-end-state-for-stylised-households.md`: tests the politically important minimum-wage claim and includes an approximate income-by-wealth joint distribution beside independence. This is a direct bridge from aggregate model output to lived tax incidence.
- `project/briefs/open/308c-the-current-system-under-the-same-shocks.md`: the right comparator is the current tax system under the same return, GDP and shock paths, with zero drift reproducing today's revenue shares. The ageing and automation drifts are explicitly swept judgement parameters, not disguised forecasts.
- `project/briefs/open/309c-the-cost-of-stopping.md`: measures both sides of reversibility: the outstanding refund promise and the taxes already cut that would need restoring. This is the natural counterpart to the high-start/low-exposure launch strategy.
- `project/briefs/open/310c-severity-on-the-marks-and-the-promise-as-a-constraint.md`: turns the refund guarantee into a hard constraint and requires severity outputs, not just failure counts. It may show that some current designs do not meet the author's rule; that would be useful design information, not a failed investigation.
- `project/briefs/open/311c-economic-effect-scenarios-stage-one.md` and `model-specs/coarse-effects-plan.md`: test the author's expected efficiency, productivity, base-growth, shock-dampening, spending and migration channels as zero-default levers, with break-even sizes. The explicit rule that the model measures fiscal consequences but does not estimate the effects is an important credibility safeguard.
- `project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md`: the official headline is deliberately held until the success map, levy, pace, horizon and revenue definitions are reconciled. This restraint is a strength: it prevents provisional model mechanics from becoming public claims.

## What I could not check

This is a read-only review of the main branch at `a8419fb`; I did not rerun code or inspect every underlying path-level artifact. The current headline run is not yet available: 288c remains on hold pending the author's success criteria and redrafting. The branch `inbox/openai` is 606 commits ahead and 55 behind main relative to its previous note parent, so this note is being added to that existing branch without attempting a merge or rebase. The repository status board itself says it was last updated 2026-12-06, so its agent/lane summary may lag the 7 December brief changes.

## Suggested next step

Let 305c, 310c, 311c and 308c finish their distinct jobs, then 309c after 308c; read them together rather than as isolated pass/fail studies. Use 310c to establish the actual refund-constraint frontier, 308c to establish what the incumbent system does under identical shocks, 309c to quantify reversibility, 305c to test household legitimacy, and 311c to show what plausible-but-unproven upside would have to look like. Then revisit 288c with the author-defined success map and the reconciled levy choices. The strongest eventual paper would present a conditional design space, not promise a single inevitable replacement timetable.
