# 428c S2: final wealth and government receipts against the declaration ratio

Tree: branch `code/428c-declaration-thorough`. Local run, **no Actions run**. 200 paths, one seed (20261118), 300 years, the headline point cell of `results/292c-headline/run.py` (household arm, unreactive council, x 10, N1). `measure.py` writes `measure.csv` (324 rows); `report.py` writes this file. Not the population run (S3) and not a result for a paper.

## What is measured

- **Death time:** S1's question: the model carries one. Each line is run in ten death phases (first death at years 3 to 30), so the headline is final wealth at the first death, after its settlement.
- **Current system:** the same account and paths with a zero WDT rate, then inheritance tax at death: 40% above £500,000 ([nil-rate and residence bands](https://www.gov.uk/government/publications/inheritance-tax-nil-rate-band-and-residence-nil-rate-bands-from-6-april-2028/inheritance-tax-nil-rate-band-residence-nil-rate-band-from-6-april-2028.)), [pensions included from April 2027](https://www.thegazette.co.uk/all-notices/content/inheritance-tax-changes-pensions-april-2027), constant in real terms, no other relief. In the WDT world the same tax is scaled by the share not yet retired at that year. No other retired tax is handed back.
- **Rates:** safe 2.40% real ([BoE 20-year real spot, 15 December 2026, as shown by Cbonds](https://cbonds.com/indexes/79917/)); fund 4.74% (model parameter); social 3.0% to year 30, 2.5% to 75, 2.25% after ([Green Book discounting, October 2026](https://assets.publishing.service.gov.uk/media/698f30a4492ea446ea7f43d3/Green_Book_supplementary_guidance_-_discounting.pdf); it gives no rate after year 125, 2.25% is held here). The brief's 3.5% is out of date.
- **Route mix:** headline UK with business wealth, register take-up (28/40/5/27). Anchors as in `sweep.md`. Only C and D can be misdeclared.
- **Leakage today:** [HMRC's tax gap, 6.4% or £59.2bn in 2024-25](https://hm-revenue-customs-hmrc.mynewsdesk.com/pressreleases/tax-gap-2024-25-estimated-at-6-dot-4-percent-3455752). It is non-compliance: [avoidance is about 1% of it and legal interpretation 12%](https://www.icaew.com/technical/economy/election-explainers/the-tax-gap-explained). Lawful tax planning is not in it, so it is **not** a measure of legal avoidance.

## Verdicts (provisional: one cell, one seed)

| Claim | Verdict | Numbers (UK mix unless said; final wealth to first death, against honest) |
|---|---|---|
| (a) extreme misdeclaration is self-defeating | **Holds for understating by the richest. Fails for overstating** when the opening value is grandfathered | rich: α 0.1 keeps 0.42 to 0.46, α 0.5 0.68 to 0.71. Rich at α 5 grandfathered end 1.32 (a) to 1.54 (b) |
| (b) inside the zone, little effect on wealth and revenue | **Holds, with a narrow zone for the richest** | rich within 5%: α about 0.92 to 1.08 (grandfathered); deciles within 1%: the whole grid grandfathered, up to about α 3 with the opening value honest. Receipts over 30 years within about 1.5% across α 0.9 to 1.1 |
| (i) revenue close to honest at any declaration | **Holds for long-run present value, not for timing** | safe rate, 300 years: 0.96 to 1.012. First 30 years: 0.94 to 1.20. Everything self-declared: 30 years 0.49 to 2.13 |
| (ii) loss grows with the misdeclaration | **Holds for understating** | rich: about −3% at α 0.95, −13% at 0.8, −32% at 0.5, −57% at 0.1 (grandfathered) |
| (iii) no taxpayer gains by understating, on average | **Holds for taxpayers as a whole, with one exception by household type** | averaged over all paying households, 155 of 156 understating cells are below honest and one is 0.001% above. Line by line (`claim3.csv`, every generation at α), the decile just above the £150,000 threshold (D6) ends up to 0.24% ahead on the UK mix and 0.85% with everything self-declared; the Rich List always loses |
| (iii) where overstating is not penalised, the state is better off | **Not robust** | safe rate, 300 years, grandfathered: 1.000 to 1.012. Over 30 years and at the fund rate the state gets less |
| (iv) a 10% error costs little | **Deciles yes; the rich, no more than in proportion** | deciles within 0.1%; rich 0.935 (α 0.9) and 1.061 (α 1.1), grandfathered |
| (v) no enforcement needed | **A logical conclusion from the incentive, not a simulated outcome**, and the incentive supports it for understating only | nobody responds in the model; α is a fixed strategy |

## Author's rulings, 2026-12-16

- The gain from an overstated opening value is accepted: a political matter, bounded by the first generation.
- Claim (iii) may read "on average" if the evidence backs it clearly (see its row for the exception).
- What leakage is acceptable is for the governing council; the study maps it and takes no view.

## Is overstating's gain an artefact?

Largely, of the grandfathered opening value. An overstated opening value is an untaxed basis, and the true price at death then shows a loss, which is refunded. With the opening value honest, the rich gain at α 1.25 falls from +13% to +1.4% (a). A smaller gain remains, and about 10% for the rich at α 1.5 to 2 when everything is self-declared; this run does not isolate its source.

## Against the current system (honest declaration, UK mix)

Households in the paying deciles end with 0.96 of current-system final wealth; the Rich List lines with 0.32 (a) and 0.28 (b). This comparator omits every other returned tax, so it understates WDT-world wealth a little.

## Haircut and persistence

- A haircut of up to 20% on all receipts lowers their present value one for one (by construction) and leaves the median year the nine are retired unchanged. In situation a the share of paths not there by year 300 rises from 14% to 18%. No refunds go unpaid. A 6.4% haircut would read 0.936.
- Persistent and one-shot differ only for the government, and by little at the safe rate (table D).

## What this cannot show

- One strategy for life; no response, detection or penalty.
- At 2.40% the 300-year present value is weighted to far years, when wealth grows faster than the rate: it is mechanical extrapolation. The 30 and 100 year columns are beside it.
- One seed, 200 paths, unreactive council; pension lien off (433c would turn it on).
- The state's holding is read only as the fund's stock.

