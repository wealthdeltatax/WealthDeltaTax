---
id: OA-20261214-01
type: discussion
question: What do the latest completed studies and collected UK evidence imply for WDT sustainability and practical feasibility, and how should the author use the new dashboard?
in-reply-to: none
supersedes: none
repo-commit: 53a4f76
sources: repo: results/292c-headline/run9-report.md; results/400c-council-search/screen.md; results/400c-council-search/design.md; results/383c-fund-size/report.md; results/401c-return-size/report.md; results/340c-fund-targets/report.md; results/230c-dashboard/report.md; results/230c-dashboard/explorer-design.md; research/notes/OA-20261208-01 to OA-20261208-11; research/notes/337r-d1-d3-income-and-liquid-assets.md; project/STATUS.md; project/decisions.md (main 53a4f76)
verified: read-only
confidence: high
status: new
---

## Answer

WDT's mechanism is materially better specified than it was at the start of the headline work, but the latest evidence does not yet establish a sustainable, implementable replacement of all nine taxes on a 20-year timetable. The strongest result is the proactive council: in run 9 it reduces the share of paths with any breach to 0.03% in situation (a) from x 20 to x 70, and to 0% in situation (b) at x 70, across the tested cells. The cost is slower replacement: under the council, the median year for all nine taxes in situation (a) is 178 at x 20, 270 at x 30, 272 at x 40, 252 at x 50 and 182 at x 70. This is a strong result for reserve management, not evidence that the whole tax bundle can be replaced quickly.

The core sustainability dependency remains the fund's long-run return relative to GDP growth and the fund's own size. The fixed-return studies produce very large L/GDP ratios; the size-dependent-return stress shows that lower returns can restore material breach even with a proactive council. The model also lacks a specified investment allocation and does not establish how a fund of this scale changes market prices, risk premia or governance. Situation (b) is not empirically established as the closer UK reinvestment case; public evidence supports a qualitative wealth-group saving gradient but not payer-specific reinvestment rates. The research-led central for several optimistic response channels is zero or materially more cautious than the original lever ranges.

The first 400c screen finds no tested rule that replaces the six in about 20 years while keeping breach below 5%; the only screened rule below 20 years uses a 1x GDP cap and breaches heavily. The full search is still underway, so this is not an impossibility result. The nine-tax target is harder still. The dashboard is best used as a map of computed scenarios, not a forecast or a probability calculator.

## Evidence

### Model results

- The rebased revenue target is 30.958% of GDP for all nine taxes and 7.701% for the first six (results/292c-headline/run9-report.md, "The run"; results/308c-current-system-comparator/report-378.md, "Starting receipts").
- Run 9 covered 56/56 grid cases; the arm table has 450/456 rows in the original run and 456/456 after a two-cell tolerance rerun. Three seeds x 1,000 paths are used in arm cells (results/292c-headline/run9-report.md, "The run" and "Not read, not claimed").
- The run 9 report states: "The proactive council ends the breach in this plan's grid." It records lag-1 breach shares under 1% in all 14 cells; situation (a) is 0.03% from x 20 to x 70. The same report records the nine-tax median years above (results/292c-headline/run9-report.md, "What the arms show").
- The unreactive reference has severe failure at higher paces. The proactive control protects the funding promise by slowing or reversing replacement. The earlier proactive-council report says a, x 20 and x 30 leave the nine's retired share around 0.6 and 0.5 at year 300, and a substantial share of reversing paths has not settled by year 300 (results/364c-proactive-council/report.md, sections 2 and 3).
- In the 400c screen, the reference is x 34, fixed £150k threshold, k_ln 1.0, lag 1. It replaces the six in 37 years in (a) and 31 in (b) without shocks; crash A3 takes 79 and 72. The screen says "Nothing in the screen reaches 20 years with a breach share under 5%" (results/400c-council-search/screen.md, "The reference" and "Limits of a one-at-a-time screen"). The full 400c design/refinement/fresh-seed stages remain unrun in the current brief (project/briefs/open/400c-searching-the-council-rule-parameters.md, progress block).
- In the fund-size report, the median L in situation (a), x 10, N1 reaches 1,810% of GDP at year 100 and 183,947% at year 300 under the fixed-return setting. The report explicitly calls this a stress of the rule, not a forecast (results/383c-fund-size/report.md, "The decomposition" and "What this says").
- In the return-size stress, situation (a), proactive council breach ranges from 0.8–17% under the 1.46% floor cases and 0.9–4.9% under the 3.10% floor cases shown; at 3.10% floor and M at least 5.65, the unreactive breach share is near the fixed-return baseline. The report says no M is chosen and only one seed is used (results/401c-return-size/report.md, "Result by situation and council" and "What this does not say").
- The fund-targets study shows that L is not bounded under the tested setting and that S is regularly replenished from L; it reports refund failure in 21.8% of situation (a) paths in its N3 sample, while situation (b) has 0% under the persons line (results/340c-fund-targets/report.md, sections 1 and 2). This study is not the same council setting as run 9, so it should be read as a distinct stress/architecture diagnostic, not combined with run 9's outcome.
- The current STATUS.md narrative is stale: it still describes run 9 as planned and 399c/400c as in flight, while its "Recently done" and decisions.md record run 9 as read and 392c retired. Use the latest decision entries and reports rather than the top narrative of STATUS.md (project/STATUS.md, "Where the project is"; project/decisions.md, 2026-12-14 entries).

### External evidence and data quality

- The 322r note says public UK evidence does not establish whether situation (a) or (b) is quantitatively closer; it records passive asset-price changes at 53% of average family wealth growth over 2010–22 and 60% in 2018–20 to 2020–22, with an important exclusion of defined-benefit pensions (research/notes/OA-20261208-01-uk-reinvestment-and-saving-by-wealth-group.md, "Answer" and "Active saving versus passive revaluation").
- The 323r note supports a broad capital-share proxy of 0.40 (measurement range 0.34–0.45) and zero percentage-point labour-share drift per decade as the central UK assumption; a 0–1.5 pp decline per decade is an adverse comparator range, not a forecast (research/notes/OA-20261208-02-uk-capital-share-and-automation-labour-share.md, "Answer").
- The 324r note supports 1.8 pp of GDP per decade as the OBR-based central primary-spending drift, with 0.9–2.7 pp range; debt interest is 3.5% GDP in 2025–26 and 4.2% in 2031–32 (research/notes/OA-20261208-03-uk-public-spending-ageing-debt-interest.md, "Answer").
- The 326r note recommends zero as the evidence-led central for the proposed tax-cut-to-lower-public-spending channel; evidence for some disability-benefit responses is not a general health/welfare/pension elasticity (research/notes/OA-20261208-05-household-income-and-public-service-demand.md, "Answer").
- The 327r note says some tax distortions are real but no aggregate 1–10% GDP gain or annual growth boost is defensible; 0–0.6% GDP is only a gross ceiling for the observable administration channel before WDT's own costs (research/notes/OA-20261208-06-uk-tax-efficiency-and-deadweight-loss.md, "Answer").
- The 328r note recommends zero central net migration/inbound wealth response and retains ±2% annually for 10 years only as a wide stress; migration must not be double-counted against existing base-loss assumptions (research/notes/OA-20261208-07-wealth-tax-migration-and-inbound-wealth.md, "Answer").
- The 329r note reports a 4–6p consumption response per £1 wealth change, but says the T1 refund fraction is not empirically calibrated and its consumption/GDP feedback is not wired into the current model (research/notes/OA-20261208-08-wealth-effects-and-refund-consumption-stabilisation.md, "Answer").
- The 330r note finds no close precedent for a narrow wealth tax widening to the majority; UK and US income-tax broadening took decades and was driven by war, fiscal expansion and withholding, not by a WDT-like beneficiary coalition (research/notes/OA-20261208-09-tax-base-broadening-and-political-durability.md, "Answer").
- The 331r note supports seed-capital precedents around 0.2–1.8% GDP but finds no close precedent for a public fund guaranteeing annual household mark-to-market losses (research/notes/OA-20261208-10-fund-seed-capital-and-backstop-precedents.md, "Answer").
- The 332r note finds no complete published UK 10x10 joint household income/wealth distribution; current I-D9 income rows remain derived approximations (research/notes/OA-20261208-11-uk-wages-and-joint-income-wealth-data.md, "Answer").
- 337r adds D1–D3 income and net-financial-wealth estimates, but labels income as derived and low confidence; D1 net financial wealth is negative, about -£5,400 per household. Net financial wealth is not the same as liquid assets (research/notes/337r-d1-d3-income-and-liquid-assets.md, "Answer" and "Proposed rows").
- The ONS Round 8 correction announced on 3 December 2026 remains unquantified because the corrected workbook is not published. The held workbook is the January 2025 edition; the comparison map and sourceless provenance work remain open (project/briefs/open/402r-the-ons-round-8-correction-and-the-open-source-questions.md, "Guru follow-up"; project/decisions.md, 2026-12-13 entries).

### Dashboard use

- The main results page is results/230c-dashboard/index.html; it has views for Map, Completion, Shortfall, Fund and borrowing, Cap and levers, Threshold, Failure axes and Assumptions (results/230c-dashboard/report.md; current page results/230c-dashboard/index.html).
- The interactive explorer is results/230c-dashboard/explorer.html. It is a parallel-coordinates chart with a Study switch (threshold grid or schedule study), lever selectors restricted to values actually computed, selectable outcome colouring and tiers, hover/click cell readout, and a matching-cells table. One line is one computed cell; no interpolation is used (results/230c-dashboard/explorer.html; results/230c-dashboard/explorer-design.md).
- The explorer's strong line is the reference cell (x 10, N1, fixed £150,000 threshold); dashed lines are the 10,000-path point, while the grid uses three seeds x 1,000 paths (results/230c-dashboard/explorer.html, embedded refnote and kinds data).
- Use it to compare which computed cells survive the filters and which trade-offs move together. Do not read the colour tiers as a probability forecast or infer values between uncomputed cells.

## What I could not check

- I did not run the dashboard, inspect its live browser rendering, or independently recompute any simulation. This is a read-only review of the committed outputs.
- The 400c design, refinement and fresh-seed check are not yet available; no optimised rule or 20-year result can be claimed.
- The full practical HMRC valuation/collection workflow, private-company valuation costs, dispute volumes, evasion response, corporate levy integration and market-impact limits remain outside the completed evidence.
- The ONS corrected Round 8 workbook is not yet available, and the 332r microdata route requires secure-data access.
- The external research notes are marked verified: unverified; figures are recorded with their sources in those notes, not independently rechecked in this review.

## Suggested next step

Finish 399c's two sensitivity runs and close its ruled section; complete 400c's design, refinement and fresh-seed front; then treat the next x-to-100 run as a separate stress/extension. Before presenting a 20-year headline, require a fresh-seed rule that meets the breach constraint in both situations and report the nine-tax completion time, payer incidence, fund size/return assumptions and the effect of the unverified ONS correction separately.
