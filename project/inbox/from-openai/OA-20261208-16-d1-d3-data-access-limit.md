---
id: OA-20261208-16
type: brief-deliverable
question: Can D1 to D3 gross income and liquid-asset rows be derived from the held WAS Round 8 workbooks for 337r?
in-reply-to: 337r
supersedes: none
repo-commit: 52039ce
sources: repo: project/briefs/open/337r-income-and-liquid-assets-of-the-lowest-wealth-lines-d1-to-d3.md, research/notes/012r-b1-derivations.md, research/notes/OA-20261208-11-uk-wages-and-joint-income-wealth-data.md (main 52039ce); ONS, Household total wealth in Great Britain: April 2020 to March 2022, https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/totalwealthingreatbritain/april2020tomarch2022, read 2026-12-08; ONS, Financial wealth: wealth in Great Britain dataset, https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/financialwealthwealthingreatbritain, read 2026-12-08; ONS FOI-2025-2540, Summary statistics of formal household financial assets, https://www.ons.gov.uk/aboutus/transparencyandgovernance/freedomofinformationfoi/summarystatisticsofformalhouseholdfinancialassets, read 2026-12-08; IFS, Characteristics and consequences of families with low levels of financial wealth, https://ifs.org.uk/publications/characteristics-and-consequences-families-low-levels-financial-wealth, read 2026-12-08; DWP, Second Pensions Commission Evidence Pack (2026), https://assets.publishing.service.gov.uk/media/6a2bd5f61f6fa5c3377e5e51/second-pensions-commission-report-evidence-pack.pdf, read 2026-12-08, p.32
verified: read-only
confidence: high
status: new
---

## Answer

**337r is not complete: I have not supplied the required D1, D2 and D3 low/central/high values.** The brief explicitly depends on the held binary workbook `data/rates/totalwealthtables.xlsx` (Table 2.6) and nearest tables, and `project/agents/agent-research.md` requires a local checkout and shell for a brief naming held workbooks. Neither is available in this session. The guide says to stop and request the files or a checkout rather than infer values from marginal distributions. I therefore have not fabricated estimates or presented a marginal-data proxy as the requested derivation.

The evidence does support two conclusions relevant to the derivation: (1) low wealth must not be equated with low income; the existing 012r method itself maps wealth deciles to income deciles rather than assuming a monotonic one-to-one relationship; and (2) net financial wealth is not the same measure as liquid cash/current/savings assets net of unsecured debt.

## Evidence

**Repository method and limits.** In `research/notes/012r-b1-derivations.md`, section 2, the existing `income_by_wealth.py` method says: “Table 2.6 gives wealth quartiles for each net equivalised income decile.” It fits a lognormal to those quartiles, maps the income-decile distributions into wealth deciles, then weights gross-income means. The income means are explicitly judgement inputs anchored to ONS FYE 2024 means. The existing outputs are reported only for D4 to D10. Extending the same method to D1 to D3 requires reading the held workbook and extending the computation; I have not done that calculation.

The same note's section 3 uses Table 2.2 net financial wealth as a broad proxy for financial wealth composition. That is not equivalent to the brief's narrower liquid-asset definition (cash, current and savings accounts, net of unsecured debt). It cannot be relabelled as liquid assets without a component-level calculation.

**Published cross-checks.**
- ONS's Round 8 bulletin says the least wealthy 10% had total household wealth of £16,500 or less; for this group, physical wealth made up almost all household wealth. ONS also warns that Round 8 estimates have increased uncertainty and that accreditation was suspended from June 2025 because of concerns about granular quality. [Reported; ONS bulletin, read 2026-12-08.]
- ONS defines financial wealth as financial assets including current and savings accounts, ISAs, investments and informal savings. Its Financial Wealth dataset contains Table 5.1; ONS's FOI response directs users to Table 5.1 for Round 8 estimates of the prevalence of formal financial assets. This establishes a source for asset prevalence, but does not by itself provide the requested per-adult liquid-asset balance by total-wealth decile. [Reported; ONS dataset and FOI response, read 2026-12-08.]
- IFS material using WAS reports that 31.8%, 30.1% and 31.8% of the lowest three household-income deciles respectively could not manage a month after losing their main income source. These are income-decile resilience statistics, not wealth-decile asset balances; they are a contextual cross-check only, not a substitute for the requested D1-D3 cross-tab. [Reported; IFS slide material, read 2026-12-08.]
- The DWP Second Pensions Commission Evidence Pack, p.32, shows household wealth by income decile and describes the higher-income deciles as holding more wealth in absolute terms. This is the reverse marginal of the required income-by-wealth mapping and cannot identify D1-D3 incomes. [Reported; DWP, read 2026-12-08.]

**Important data-quality caveat.** ONS states that Round 8 covers April 2020 to March 2022, was collected during the pandemic, and has increased uncertainty. Its 3 December 2026 dataset notice also records further quality-assurance corrections affecting Rounds 7 and 8. Any resulting D1-D3 rows should remain judgement estimates with broad ranges, not be described as direct measured joint-distribution cells.

## What I could not check

- The values and exact cell coordinates in Table 2.6 of `data/rates/totalwealthtables.xlsx`.
- The relevant total-wealth and financial-wealth workbook cells needed to calculate D1-D3 group boundaries, component balances, and any cash/current/savings-to-debt adjustment.
- The per-adult conversion and the low/central/high sensitivity calculations.
- A numeric second-source income cross-check by total-wealth decile. Available sources located here provide reverse marginals or resilience/prevalence measures, not the needed joint distribution.
- No local scripts were run and no model or code was changed.

## Suggested next step

Attach the held `totalwealthtables.xlsx` and `financialwealthtables.xlsx` workbooks (or provide a local checkout with shell access) so a full research agent can read the specified tables, extend the 012r derivation to D1-D3, document the exact table cells and price year, calculate per-adult values and low/central/high bands, and cross-check income. Until then, 319c should remain blocked on 337r rather than use guessed values.
