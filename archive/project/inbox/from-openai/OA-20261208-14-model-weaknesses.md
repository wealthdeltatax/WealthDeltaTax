---
id: OA-20261208-14
type: discussion
question: What are the material weaknesses in the current WDT model and what could make its outputs misleading?
in-reply-to: none
supersedes: none
repo-commit: 1fc8085
sources: project/STATUS.md (Where the project; Findings under review; Recently done); project/decisions.md (2026-12-06 and 2026-12-07 entries); research/model-audit/synthesis.md (sections 1-4); model-specs/lever-register.md (sections 1-4 and Evidence found); model-specs/phased-threshold-plan.md (What changes; What the first phase study reports); project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md (Decisions; Goal; Design; Out of scope)
verified: read-only
confidence: high
status: new
---

## Answer

The largest weakness is **the gap between a well-specified accounting/transition simulation and a model of the economy and institutions that would actually respond to WDT**. The model is useful for conditional questions such as “if these wealth paths, returns, policy choices and behavioural effects occur, what happens to receipts, burdens, reserves and tax retirement?” It is not yet a reliable forecast of what the UK economy or political system would do after adopting WDT.

The weaknesses rank as follows:

1. **Behavioural and general-equilibrium response is mostly outside the core.** The grounded point sets WDT effects to zero; non-zero effect levers are explicitly assumptions/sensitivities, not estimates. The register includes output, growth, productivity, efficiency, base growth, migration, shock absorption, spending and debt effects, but their ranges are not evidence-backed causal estimates. Important channels remain absent or coarse: avoidance and reclassification, timing, incorporation, valuation disputes/understatement, portfolio changes, saving/investment responses, labour supply, migration, entrepreneurship, asset-price feedback and interactions between these channels. A one-at-a-time sweep cannot capture interactions or adaptive responses.

2. **The wealth and household base is not sufficiently observed.** The lever register says there is no published joint income-by-wealth table; income and liquid assets by wealth band use an approximation. It also says there is no direct evidence for payers' wealth growth, only aggregate wealth/GDP anchors. The wealth tail and pension valuation break/Round 9 gap remain data limitations. This matters because the payer set, taxable gains, liquidity, burden and revenue all depend on the joint distribution, not separate marginal distributions.

3. **The model's macroeconomic risks are not yet compared symmetrically.** The 308c note in STATUS says WDT performs worse under asset shocks in situation (b) fixed and about equally in (a), while the current-system comparator's draws have no GDP or wage shock. The 314c GDP-history work adds GDP noise but no wage series/draw. The return/GDP correlation is represented, but a full joint process for wages, employment, profits, consumption, asset prices and tax receipts is not. Therefore the claim that WDT has the same downturn exposure as conventional taxes is not established.

4. **The refund guarantee is more demanding than ordinary fund solvency.** 310c only demonstrated cover to year 30; the standing whole-life coverage floor is still the subject of 313c. A reserve that covers expected or modelled refunds is not automatically a credible guarantee in a prolonged correlated drawdown, when asset values fall, refunds rise, levy receipts weaken and the fund may need liquidity at once. The model needs to distinguish liquid resources, market value, long-run solvency, a sovereign backstop and any explicit limit on the guarantee. The promise itself is a central institutional commitment, so this is not a peripheral detail.

5. **The political model is a proxy, not a political system.** The beneficiary bloc and maj50 are useful distributional indicators, but they do not model party competition, voter salience, lobbying, elite capture, trust, institutional legitimacy, media narratives, electoral cycles or strategic resistance. STATUS reports that maj50 can cross 50% and then fall back in 96–98% of paths that cross. That is a warning against treating a temporary majority-benefit reading as durable political consent. The phased-threshold plan explicitly assumes political support and turns the stall detector off for its first-phase map, so that study cannot establish political feasibility.

6. **The transition and baseline tax counterfactual remain simplified.** Tax retirement is phased, which is better than assuming all taxes disappear on day one, but the model still needs careful treatment of how tax liabilities and economic behaviour change when several taxes are removed and replaced. Decile incidence is improved by 315c for income tax, NICs and VAT, but proportional incidence remains the fallback/default and is not a full household-level incidence model. The corporate levy also has attribution and behavioural uncertainties, especially foreign and unidentified ownership. Comparing a modelled WDT burden with today's tax bill is not the same as modelling the whole post-reform tax system.

7. **Some model outputs are conditional ranges, not uncertainty intervals.** The lever register correctly labels policy/effect sweeps as a “range across the grid, not a probability”. P10/P50/P90 across stochastic paths are conditional on the selected data pack and rules. They do not automatically include uncertainty in the model structure, missing data, parameter estimates, policy choices or behavioural response. A reader could easily mistake a polished fan chart for a comprehensive confidence interval.

8. **The current model line is still being validated and the two model strands should not be conflated.** STATUS says the v3 household arm is built but the first official run still has remaining dependencies (135c, 138c, 139c, then 057c). It also records that 140c found no feasible schedule under the household arm, even on a constant path, due to six-phase death timing; 149c is to test that diagnosis. Separately, 288c is on hold pending its own refund and threshold work. The headline transition model and the newer v3 household/revenue model answer related but not identical questions. Their results should not be treated as if they are one fully validated integrated model.

## Evidence

- model-specs/lever-register.md, sections 1 and 3: no joint income-by-wealth table; payer wealth growth is not directly evidenced; effects are labelled assumptions and all grounded at zero; effect ranges have no data behind them.
- project/STATUS.md, “Recently done”: 308c comparator lacks GDP/wage shocks; 314c adds GDP noise but no wage draw; 140c found no feasible schedule under the household arm and 149c is pending.
- project/STATUS.md, 315c entry: ETB incidence moves the bloc only 0–2 points and changes few household verdicts; maj50 passes 50% at a point in time but 96–98% of paths that pass later fall back.
- model-specs/phased-threshold-plan.md, “What the first phase study reports”: the first phase assumes political support, with stall detection off; it maps fiscal/fund consequences, not political feasibility.
- model-specs/lever-register.md, “What 288c must produce”: ribbons are explicitly labelled ranges across the grid, not probabilities.
- project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md, “Run it as few times as possible” and “Out of scope”: 288c is a presentation data run, not a model change; 313c and 319c remain dependencies.

## What I could not check

This is a read-only assessment of the current main-branch documentation at commit 1fc8085. I did not run the model, inspect every code path, reproduce the studies or audit every input source. Some gaps may already be addressed in unmerged branches or briefs completed after the status board was last updated. In particular, I have not checked the current implementation details behind 140c/149c or the eventual 313c whole-life guarantee result.

## Suggested next step

Keep a live “model limitations and claim boundaries” register beside the lever register. For each headline claim, label whether it is (a) an accounting identity, (b) a conditional simulation result, (c) empirically calibrated, (d) a policy choice, or (e) an unmodelled institutional/economic hypothesis. Prioritise a joint income–wealth calibration, symmetric macro-risk comparator, whole-life refund stress test, and interaction tests for behavioural effects before upgrading headline results into forecasts or claims of political/economic feasibility.
