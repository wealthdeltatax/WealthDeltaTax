---
id: OA-20261219-10
type: brief-deliverable
question: What do the cited sources state for each row in source-read batch R09?
in-reply-to: 447
supersedes: none
repo-commit: 71b09c8
sources: https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/theeffectsoftaxesandbenefitsonhouseholdincome/2024 (read 2026-12-19, pp. 1-2); https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/theeffectsoftaxesandbenefitsonhouseholdincomefinancialyearending2014/financialyearending2024 (read 2026-12-19, dataset/version notice); https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/householddisposableincomeandinequality/financialyearending2025 (read 2026-12-19); https://www.gov.uk/government/statistics/personal-incomes-statistics-for-the-tax-year-2023-to-2024/personal-incomes-statistics-2023-to-2024-commentary (read 2026-12-19); https://www.gov.uk/vat-rates (read 2026-12-19); https://www.iser.essex.ac.uk/wp-content/uploads/files/working-papers/iser/2021-04.pdf (read 2026-12-19, abstract and Tables 2, 5, 6, pp. 21-28); https://www.aeaweb.org/articles?id=10.1257%2Fpol.20200258 (read 2026-12-19, abstract and metadata only)
verified: unverified
confidence: high
status: new
---

## Answer

R09: 3 rows found, 2 not-found, 1 ambiguous. ONS FYE 2024 reports mean equivalised original income of £9,600 for the poorest fifth and £116,600 for the richest fifth, and final income of £25,700 and £85,100 respectively; the batch row does not specify which income stage, so it is ambiguous. ONS FYE 2025 reports median household disposable income of £39,200. HMRC says additional-rate taxpayers paid £103bn of Income Tax in 2023-24, but its Personal Incomes Statistics do not supply a wealth denominator. The standard VAT rate is 20%. Gregg and Kanabar report a 0.3 wealth rank-rank slope. The Switzerland paper's abstract gives the 43% reported-wealth response and the 24% mobility and 21% housing components, but does not state the requested residual share; the body was not read.

Not-found rows: REG-I-H4a-SH7, REG-I-W9e-SW9.

## Evidence

Date read for every row below: 2026-12-19.

### Register rows

| row | read | quantity as the source labels it | number as stated | unit | period or year | where | quote | URL | date read |
|---|---|---|---:|---|---|---|---|---|---|
| REG-I-H3f-SH2 | ambiguous | Mean equivalised income at the bottom and top quintile ends; income stage not specified in row | Original income: bottom £9,600, top £116,600; final income: bottom £25,700, top £85,100; post-cash-benefit/direct-tax income: bottom £15,200, top £85,600 | £ per year | UK, FYE 2024; richest and poorest fifths of people, equivalised | ONS, Effects of taxes and benefits on UK household income, FYE 2024, Main points and section 2, Figure 1 | “mean equivalised household income before taxes and benefits (£116,600) ... poorest fifth (£9,600)”; “final incomes for the richest fifth and poorest fifth were £85,100 and £25,700” | https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/theeffectsoftaxesandbenefitsonhouseholdincome/2024 | 2026-12-19 |
| REG-I-H3g-SH4 | found | Median household disposable income | £39,200 | £ per year | UK, FYE 2025 (April 2024 to March 2025); ONS Household Finances Survey | ONS, Average household income, UK: FYE 2025, Main points | “Median household disposable income in the UK was £39,200” | https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/householddisposableincomeandinequality/financialyearending2025 | 2026-12-19 |
| REG-I-H4a-SH7 | not-found | Income tax paid by additional-rate taxpayers per £ of wealth, D10 and wider |  | % of wealth a year | UK Income Tax liability over GB wealth; additional-rate band used as income proxy | HMRC Personal Incomes Statistics 2023-24, Table 3.4 commentary. It reports £103bn total Income Tax liabilities for additional-rate taxpayers, but does not provide the corresponding D10 wealth denominator or a tax/wealth ratio. | “Income Tax liabilities of additional rate taxpayers increased by £19.9 billion (23.9%) to £103 billion.” | https://www.gov.uk/government/statistics/personal-incomes-statistics-for-the-tax-year-2023-to-2024/personal-incomes-statistics-2023-to-2024-commentary | 2026-12-19 |
| REG-I-T3q-ST11 | found | VAT standard rate | 20% | % | UK statute, rate applying in 2026-27 | GOV.UK, VAT rates, standard rate section | “The standard rate of VAT is 20%.” | https://www.gov.uk/vat-rates | 2026-12-19 |
| REG-I-W4f-SW10 | found | Intergenerational wealth rank-rank slope | 0.3 | coefficient | Great Britain; adult offspring and parents, WAS wave 3 and wave 5 panel | Gregg and Kanabar, abstract, Table 2, Tables 5 and 6 | “rank-rank elasticity of 0.3” | https://www.iser.essex.ac.uk/wp-content/uploads/files/working-papers/iser/2021-04.pdf | 2026-12-19 |
| REG-I-W9e-SW9 | not-found | Share of reported taxable-wealth increase after a one-percentage-point canton-rate cut that is not mobility or housing-price change |  | % of the response | Swiss cantons, 2000s; six-year response; abstract and metadata only | Brülhart et al., abstract. It gives the total reported-wealth response and two component shares, but does not state the requested residual percentage. The body was not read, as specified by the batch. | “24 percent of the effect arises from taxpayer mobility and 21 percent from a concurrent rise in housing prices” | https://www.aeaweb.org/articles?id=10.1257%2Fpol.20200258 | 2026-12-19 |

## What I could not check

- The SH2 row says only “equivalised income at the two ends” and does not specify original, gross, disposable, post-tax or final income. The linked FYE 2024 dataset page was checked for version/correction notices; no FYE 2024-specific correction notice was listed on that page. The ONS bulletin provides clearly labelled values for original, post-cash-benefit/direct-tax and final income; the row is therefore ambiguous rather than assigned one stage.
- HMRC reports £103bn in Income Tax liabilities for additional-rate taxpayers, but it does not cross-tabulate that tax liability against Wealth and Assets Survey wealth decile or provide the wealth denominator needed for the requested ratio.
- The Switzerland paper's abstract reports a 43% rise in reported taxable wealth after a one-percentage-point rate cut, with 24% attributed to mobility and 21% to housing-price changes. It says savings explain no more than a small fraction of the remainder, but the abstract does not state the requested share excluding mobility and housing. I have not calculated 100%-24%-21%.
- The SW9 batch explicitly limited the read to abstract and metadata; the paper's body and tables were not consulted.

## Suggested next step

Agent 5 can run the R09 note checker and sample re-read. Keep H3f ambiguous until the intended income stage is specified, and retain the SW9 not-found status unless a separate body-reading task is assigned.
