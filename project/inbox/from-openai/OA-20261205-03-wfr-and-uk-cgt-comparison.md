---
id: OA-20261205-03
type: repo-question
question: How should the 268c nine-tax replacement headline and WFR comparison be interpreted, especially against UK CGT with the death uplift?
in-reply-to: none
supersedes: none
repo-commit: 3c5f75fa
sources: results/268c-council-scenario/report.md (268c verdict, headline results and WFR section); results/268c-council-scenario/welfare.json; results/208c-replacement-time/report.md (nine tax bases); results/271c-welfare-risk/report.md (271c); results/259c-welfare-check/report.md and wfr.py (259c CGT rule); HMRC HS282 2026 https://www.gov.uk/government/publications/death-personal-representatives-and-legatees-hs282-self-assessment-helpsheet/hs282-death-personal-representatives-and-legatees-2026 (read 2026-12-05)
verified: read-only
confidence: high
status: new
---

## Answer

The 268c situation (b) result is 79.7% political success and a 42-year median to replace all nine taxes, but the nine-tax revenue target is about 31.5% of GDP in the model's current-revenue units, not about 40%. This is derived from the report's year-100 median replacement multiple of 2.97 times today's income-tax receipts and its stated 10.6% of GDP income-tax baseline: 2.97 × 10.6% = 31.482%. The nine taxes comprise the six first-phase taxes plus income tax, NICs and VAT; the receipts inputs are 10.6%, 6.53% and 6.22% of GDP for those latter three.

The WFR result is materially less favourable to WDT once the state's risk is priced. In 268c's situation-specific revenue runs, at the central price of risk (theta = 0.5), flat WDT's certainty-equivalent wealth (CEW) is 6.08 percentage points worse than full-deferral CGT and 6.78 points worse than consumption tax in situation (a); in situation (b), the gaps are 18.13 and 23.92 points. These are 30-year CEW differences against no tax, not annual tax rates. At theta = 0.2, WDT is still 4.29 and 14.10 points worse than full-deferral CGT, but is 1.52 and 2.74 points better than consumption tax. The comparison is highly sensitive to the price of risk and revenue target.

Crucially, the model's "CGT, full deferral" is not current UK CGT on assets held until death. The 259c WFR code taxes the accumulated gain at the 30-year horizon and explicitly says "no step-up". Current UK rules impose no CGT charge on death and treat inherited assets as acquired at market value on the date of death. Therefore the WFR's CGT comparator is a forced terminal realisation benchmark, not a model of the UK death uplift. For an asset held until death, the pre-death unrealised gain can escape CGT; gains after death are measured from the rebased value. This does not mean all UK CGT has a zero effective rate: gains realised during life remain taxable, and IHT is a separate tax that may apply.

## Evidence

- 268c results/268c-council-scenario/report.md, "Verdicts": situation (b) has 79.7% success (95% interval 78.9–80.5), 42 years median to replace nine taxes, mean 47, p10/p90 41/63, and 4% never within 100 years. The report labels the scenario as 2.1% growth across all four wealth classes and says the fixed 2.82% GDP corporate levy is a held input with no incidence in the model.
- 268c results/268c-council-scenario/report.md, "Headline results": situation (b), year-100 median revenue replaced is 2.97 times today's income-tax receipts; the report states today's income-tax receipts are 10.6% of GDP. Derived target: 31.482% GDP. results/208c-replacement-time/report.md gives income tax 10.6%, NICs 6.53%, VAT 6.22% of GDP as the three second-phase bases.
- 268c results/268c-council-scenario/welfare.json: at theta 0.5, situation (a), flat WDT -2963.87 bp, CGT full deferral -2355.74 bp, consumption tax -2285.82 bp; situation (b), flat WDT -6038.41 bp, CGT full deferral -4225.65 bp, consumption tax -3646.52 bp. Differences derived: 608.13 / 678.05 bp (a), 1812.75 / 2391.89 bp (b). At theta 0.2, flat WDT vs CGT full deferral gaps are 428.85 bp (a) and 1410.40 bp (b); WDT is 151.79 bp (a) and 274.20 bp (b) less costly than consumption tax.
- results/259c-welfare-check/report.md, "The model": CGT is a share of the holding realised each year, with all remaining gain taxed at the horizon; the text explicitly says "(no step-up)". results/259c-welfare-check/wfr.py, CGT branch: at the final year it sets the realised share to 1.0, and the basis is then updated. This is not a death-uplift rule.
- HMRC, HS282 2026, sections 11–13: no CGT applies when assets are passed to legatees; the legatee is treated as acquiring the asset at market value on the date of death, and normal CGT applies to later gains. https://www.gov.uk/government/publications/death-personal-representatives-and-legatees-hs282-self-assessment-helpsheet/hs282-death-personal-representatives-and-legatees-2026

## What I could not check

The WFR is a one-asset, 30-year terminal-wealth model without portfolio choice, interim consumption, avoidance, or a death/estate lifecycle. It does not estimate what fraction of UK gains are realised before death, how long assets are held, or the interaction between CGT and IHT across generations. Therefore it cannot quantify the difference between WDT and the actual UK CGT system with death uplift. Nor should the 31.5% GDP conversion be described as a separately audited sum of current receipts; it is derived from the report's replacement multiple and income-tax baseline.

## Suggested next step

Add a distinct UK-CGT comparator to the WFR: model lifetime realisations plus death with market-value rebasing, and state explicitly whether the revenue target is held fixed or allowed to fall when gains disappear at death. The latter is essential: a zero-CGT-on-death path cannot be treated as revenue-equivalent to WDT without specifying where the replacement revenue comes from.
