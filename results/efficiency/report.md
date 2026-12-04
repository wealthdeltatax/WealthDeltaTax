# 261c: efficiency and friction if the WDT replaces the six, then the nine taxes

Research and arithmetic only; nothing under `model/`, no run. Tables with sources: `per_tax.csv` (the nine taxes), `wealth_tax_evidence.csv` (avoidance, evasion, emigration), `scenario_grid.csv` (the arithmetic of the scenario table). Sources I read are in the csvs ("read" column): most were read at the abstract or search-snippet level through the web tools; Advani and Tarrant (2021) and Tippet and Zucman (2026) were read from the repo copies. A number I could not source is left blank, not guessed.

## Answer
- **The literature does not support a number for the efficiency gain of replacing the nine taxes with the WDT. It supports a comparison per pound and a list of what would flip the sign.** The sourced marginal excess burdens of the taxes to be replaced run from 0.24 (consumption) to 0.83 (company income) per £1 of revenue (Tran and Wende 2017, an Australian general-equilibrium model, the only single source covering four of the nine taxes; stamp duty 0.71 from a secondary Australian source). Council tax, business rates, capital gains tax and inheritance tax: no number found. For the WDT the only sourced cost figures are from top-wealth taxes in Scandinavia: 0.54 per £1 from intensive-margin responses, and a marginal cost of funds of about 2.2 (excess burden about 1.2), 4.2 with migration (Jakobsen, Kleven, Kolsrud, Landais and Muñoz). **Whether the WDT beats the taxes it replaces depends on whether its marginal excess burden is below about 0.24 to 0.83 per £1; the evidence neither confirms nor rules that out.** Those top-wealth figures are for a tax on stocks of the richest, at high rates and with a mobile base; the WDT taxes gains, on a wide base, with a settlement and death clock; no study measures that base.
- **Growth ranking (ordinal, the most robust result here).** OECD (Johansson et al. 2008; Arnold et al. 2011): corporate income taxes most harmful to growth, then personal income taxes, then consumption, recurrent taxes on immovable property least. So of the nine, replacing corporation tax, income tax and NICs has most to gain, council tax the least (it is the one tax the ranking says to keep); the replacement mix matters more than the headline count. The revenue-neutral shift away from income taxes is put at +0.25% to +1% of long-run GDP per capita (unit of the shift not confirmed in the text I read).
- **Friction: saving is modest and certain, the cost side is large and uncertain.** HMRC's cost of collection is 0.51p per £1 (2023-24, NAO 2025), so 0.04% of GDP for the six (8.11% of GDP) and 0.16% for the nine (31.5% of GDP), at most, if collecting the WDT cost nothing; Tippet and Zucman's own proposal puts administration under 1% of revenue, about 0.01 to 0.1% of GDP for these revenue sizes (the author's side of the evidence, for a 1,000-household tax, not independent). Business compliance cost for all taxes is £15.4 billion a year by HMRC, which the NAO says is too low (no equivalent for individuals). Against that: a wealth tax's base erodes. Switzerland: a 1pp cut in the rate raises reported wealth by at least 43% after six years, 24% of it by mobility and 21% by housing prices, the remainder savings and evasion with savings small. Elasticities in the literature run from 0.054 (Norway) to 43.2 (Switzerland) (Advani and Tarrant 2021, Table 1); their UK estimate for a well-designed tax is 7 to 17. In Colombia two-fifths of the richest 0.01% evade, hiding a third of their wealth offshore, and misreporting is concentrated in assets with no third-party reporting. The current tax gap is 5.3% of liabilities (2023-24; 6.4% provisional for 2024-25), 40% of it corporation tax, so the taxes to be replaced are not leak-free either.
- **For the model: the growth effect, in pp a year on the 1.1% and 2.1% wealth-growth cases, is within about −0.004 to +0.02, which is small against the cases.** Derivation (arithmetic on the sources above, low confidence): upper bound, the OECD level effect of +0.25 to +1% of GDP per capita phased over 50 to 100 years is 0.0025 to 0.02 pp a year; lower bound, the migration response alone (value added −0.10% per 1pp of top wealth tax rate) at an average burden of 1 to 2% of payer wealth is −0.1 to −0.2% of level, over 50 to 100 years −0.001 to −0.004 pp a year. **The savings (intensive-margin) response is the unquantified part**: Jakobsen et al. (QJE 2020) find the long-run elasticity "sizeable" at the top but I read no number. So the lower bound is a floor of the sourced channels, not of the effect. Use the range as "the efficiency channel does not move 255c or 260c by more than a few hundredths of a point a year"; the larger exposure in 255c is the revenue side (base erosion cuts what the tax raises: 7 to 17% of the base per 1% rate on Advani and Tarrant's UK reading), not the growth side, and that is a sensitivity on s, not on growth.

## 1. Per-tax table (the nine)
| Tax | Marginal excess burden per £1 | Compliance and administration | Evasion, avoidance | Growth ranking |
|---|---|---|---|---|
| Corporation tax | 0.83 (Australia, 2017) | HMRC share about 12% of collection cost (NAO via summary) | 40% of the 2023-24 gap (35% in 2024-25 provisional) | most harmful |
| Council tax | not sourced | not sourced | not sourced | recurrent property, least harmful |
| Business rates | not sourced; falls mostly on rents (IFS) | not sourced | not sourced | property |
| Capital gains tax | not sourced | cost-yield 1.70% in 1985-86 (historic) | in the income tax, NICs and CGT gap, 3.0% of liabilities | capital |
| Inheritance tax | not sourced | cost-yield 2.32% (1985-86, transfer tax) | not sourced | not ranked |
| Stamp duties | 0.71 (secondary, Australia) | cost-yield 0.59% (1985-86) | not sourced | transaction tax, Mirrlees: should not exist |
| Income tax | 0.34 (labour 0.30, asset income 0.48) | self assessment about 25% and PAYE 18% of collection cost | with NICs and CGT, 3.0% of liabilities | personal income, second most harmful |
| NICs | 0.30 (proxy) | about 5% of collection cost | in the 3.0% above | with income tax |
| VAT | 0.24 | about 21% of collection cost | gap 5.0% (2023-24) to 6.2% (2024-25 provisional) | consumption, third |
Full rows with sources and the notes on each in `per_tax.csv`.

## 2. Scenario table
Revenue replaced: six 8.11% of GDP (`metrics.md` M1e, 2025-26), nine 31.5% (`swf-redesign.md`). "Efficiency" is per £1 of revenue replaced, because applying a marginal figure to a whole slice of revenue overstates (the US average deadweight loss is 13 to 22 pence per £1, Ballard, Shoven and Whalley, below the marginal figures); `scenario_grid.csv` shows the upper-scale arithmetic (marginal basis, six to 7.8 and nine to 30 percent of GDP in either direction) and is not an estimate.

| | (a) six replaced | (b) nine replaced |
|---|---|---|
| Tax wedge on the replaced bases | removed: 8.11% of GDP of tax | removed: 31.5% of GDP of tax; replaced by the WDT's burden on payers |
| Efficiency change per £1, low case (WDT burden 0.24, replaced taxes at the lowest sourced 0.24) | 0 | 0 |
| central (WDT 0.54, the intensive-margin cost; replaced taxes at the mid of the sourced range, 0.535 for the six, 0.35 for the nine) | about 0 (−0.005) | −0.19 (the WDT costs more than the three large taxes) |
| high (WDT 0.24; replaced at the top of the range, 0.83 and 0.47) | +0.59 | +0.23 |
| worst (WDT 1.2) | −0.37 to −0.96 | −0.73 to −0.96 |
| Investment and saving | the OECD ranking favours; Jakobsen et al.: investment −0.07% per 1pp top wealth tax (migration only) | same; more weight on the wealth tax |
| Labour supply | small gain from removing corporation and stamp duty effects; no number | larger gain if income tax and NICs go (MEB 0.30 to 0.34); no number for the labour response |
| Compliance and administration saving | at most 0.04% of GDP (HMRC 0.51p per £1) | at most 0.16% of GDP; business compliance £15.4bn for all taxes |
| Cost side: base erosion, avoidance, mismeasurement | Colombia and Switzerland range above; the WDT's delta base is untested | same, on a much larger yield: a larger share of GDP rides on the same elasticity |
| Cost of a long transition | not measured (the model gives 39% of the nine replaced at year 100, 246c) | same |
| Confidence | low | low |
| What flips the sign | WDT marginal excess burden above about 0.24 to 0.83 per £1, set by the intensive margin (savings and avoidance) | the same, plus the weight of income tax, NICs and VAT (burdens 0.24 to 0.34) being lower than corporation tax's 0.83 |
The central row is a convention (the mid of the sourced range, and the one sourced intensive-margin figure for the WDT), not an estimate.

## 3. Where the evidence stops
- **No study of a delta base.** Every wealth-tax study taxes the stock. Whether taxing gains, with settlement and a death clock, avoids the valuation, liquidity and mobility responses is the author's claim (papers 10, 10a), not independent evidence.
- **Marginal against average.** Excess burdens are marginal for a small rise in each tax; replacing whole taxes changes the base.
- **Australian model, not UK data**, for the central taxes; no source for four of the nine at all.
- **General equilibrium and incidence.** Corporation tax and business rates fall partly on wages and rents (IFS on business rates); not netted here.
- **Political economy and the transition** (exemptions, lobbying, the 100 years of 246c) are outside all the sources.
- **A better study would need:** UK taxable-wealth elasticities on a gains base (HMRC data on realisations and wealth, as Advani and Tarrant propose), UK marginal excess burdens by tax from one consistent model, and a saving-response estimate at the tax rates in the model (the QJE long-run elasticity with its number).

## Limits of this read
Most sources were read at abstract or search-snippet level; Jakobsen et al. (NBER 32153) first 100,000 characters only; NSW transfer-duty review not retrievable (redirect), so the 0.71 comes from a secondary submission. Not used: Mirrlees Review chapters, Kleven, CBO, Auerbach and Hines (searched, no per-tax figure retrieved). No entry was added to `references.bib` or `internal.json`; candidates for the research role to add on the author's confirmation: Johansson et al. 2008, Arnold et al. 2011, Tran and Wende 2017, Jakobsen et al. 2025, Londoño-Vélez and Ávila-Mahecha 2021, NAO 2025, HMRC tax gaps 2025.
