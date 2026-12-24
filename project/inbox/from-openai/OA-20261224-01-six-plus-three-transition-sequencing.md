---
id: OA-20261224-01
type: discussion
question: Does the six-plus-three retirement sequence support a supply-first transition and give businesses credible notice of later demand growth?
in-reply-to: none
supersedes: none
repo-commit: b21b95c
sources: model-specs/swf-redesign.md section 6 (main, b21b95c); results/retirement-order/report.md sections 1-3 (main, b21b95c); results/phase-two-pace/report.md (main, b21b95c); results/council-scenario/report.md section The retirement order (main, b21b95c); results/479c-council-design/design.md sections 2 and 5 (main, b21b95c); results/479c-council-design/wiring.md (main, b21b95c)
verified: read-only
confidence: high
status: new
---

## Answer

The WDT's six-plus-three structure gives a plausible supply-first transition, followed by a more direct household-demand stimulus, and the published retirement path could let businesses invest in anticipation of that later demand. The distinction is useful but should be described as a sequencing bias, not a clean separation: several phase-one cuts also stimulate demand, and the current phase-two rule retires income tax, NI and VAT in parallel rather than in a selected serial order. Business confidence depends on the credibility and communication of the conditional schedule, because the council can pause or reverse retirement.

## Evidence

### What the current specification actually does

model-specs/swf-redesign.md, section 6, defines phase one as six taxes: corporation tax, council tax, business rates, capital gains tax, inheritance tax and stamp duties (two receipt lines summed). Phase two is income tax, NI and VAT. Phase two opens when the receipts-weighted share of the six has been replaced reaches theta = 1.0 (with 0.9 as a modelled alternative).

The one-at-a-time order tested in results/retirement-order/report.md is ascending by original receipts:
1. inheritance tax;
2. stamp duties;
3. capital gains tax;
4. business rates;
5. council tax;
6. corporation tax.

The study's reported receipt bases are 0.27, 0.66, 0.77, 1.29, 1.75 and 3.37% of GDP respectively. At equal pound pace, order does not change the fund path or success. At a fixed one-tax-at-a-time share step, ascending order back-loads replacement expenditure and gives the best early D profile among the five orders tested. The report also warns that the one-at-a-time versus parallel comparison with phase two active is pace-confounded.

results/phase-two-pace/report.md separates the phase-two pace effect from the order effect. At matched phase-two pace, ascending is better than or equal to parallel in the tested scenarios. The fast phase-two variant accounts for the earlier apparent disadvantage. The slower matched/parallel phase-two cases often do not complete all nine taxes within the 100-year horizon. The phase-two order (VAT first versus income tax first) was tested in 266c only as a limited comparator; it was not adopted as the current rule. Current phase two is parallel.

results/council-scenario/report.md explicitly records the fixed phase-one order as inheritance tax, stamp duties, CGT, business rates, council tax, corporation tax. results/479c-council-design/design.md says the retirement order is fixed, while the council can alter pace, including pauses and reversals. results/479c-council-design/wiring.md says the council reads past and present signals; the council's own published schedule is allowed as its plan, not as a forecast.

### Interpretation: supply-first, then demand

The first six have plausible supply-side channels:
- corporation tax affects after-tax returns to investment;
- CGT and IHT can affect asset realisation, transfers and lock-in;
- stamp duties affect transaction costs and asset mobility;
- business rates affect the cost of occupying/using business premises;
- council tax affects household property costs and housing decisions.

This is not a pure supply phase. Lower council tax can increase household disposable income; stamp-duty removal can increase transactions and housing demand; CGT/IHT changes affect portfolio and estate decisions as well as investment. The better claim is that phase one removes several taxes affecting investment, transactions, capital allocation and business costs before the three large broad-based household taxes are retired.

The second three have more direct and visible channels into household purchasing power: income tax and NI affect take-home pay and the return to work; VAT affects consumer prices and real purchasing power. Their staged reduction can therefore create a foreseeable later demand expansion.

If businesses trust the published transition, they need not wait for the demand increase to arrive before responding. They can bring forward investment, capacity expansion, hiring, automation and supply-chain decisions. This is a genuine anticipatory channel: the schedule can coordinate private investment around an expected future market, not merely react to realised demand.

### Credibility condition

The schedule is not an unconditional promise that every scheduled tax reduction will occur on a fixed date. The council's mandate includes changing pace, pausing and reversing cuts in response to observed fund/runway conditions. That flexibility protects the refund guarantee and fund, but weakens the certainty of a calendar-only business promise.

The strongest credible commitment is therefore a transparent, pre-published conditional schedule:
- show the expected phase-one and phase-two path and the conditions for each step;
- publish the observable fund/runway thresholds and decision lag that govern acceleration, pauses and reversals;
- distinguish the planned path from a guaranteed date;
- report progress and any deviation promptly;
- make clear that phase two opens only when the six are fully replaced (or the chosen threshold is met).

This gives firms a basis for investment planning while preserving the council's stabilisation role. It should not be sold as a guaranteed demand forecast.

## What I could not check

I did not inspect the website's public-facing explanation or a specific business-facing transition document. I did not find a modelled business investment/expectations response to a published future tax-retirement schedule. The current model studies retirement, fund resilience and household incidence; it does not appear to estimate the anticipatory supply response described here. I also did not establish the pass-through of each retired tax into business costs or consumer prices.

## Suggested next step

Ask the guru to add a short transition-logic section to the economic case, explicitly labelling the sequence as a supply-first bias followed by stronger household-demand relief, and consider a small scenario study of anticipatory investment under (a) a credible conditional published schedule and (b) an uncertain or frequently revised schedule. Keep the schedule conditional on the council's fund/runway rules rather than promising fixed dates.