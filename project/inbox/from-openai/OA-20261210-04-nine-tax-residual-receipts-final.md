---
id: OA-20261210-04
type: brief-deliverable
question: What receipts remain after replacing the nine WDT taxes, how should each remaining line be classified, and which overlap with the WDT base?
in-reply-to: 357r
supersedes: OA-20261210-03
repo-commit: 81f5115
sources: https://www.gov.uk/government/publications/october-2026-economic-and-fiscal-outlook/economic-and-fiscal-outlook-october-2026 (OBR, Tables 4.1 and A.5, published 2026-10-30; read 2026-12-10); https://www.gov.uk/government/publications/hmrc-annual-report-and-accounts-2025-to-2026/hmrcs-annual-report-and-accounts-2025-to-2026-our-accounts-and-annexes (HMRC, note 2.6, published 2026-07-09; read 2026-12-10); https://www.gov.uk/government/statistics/paye-and-corporate-tax-receipts-from-the-banking-sector-2026/paye-corporation-tax-bank-payroll-tax-bank-levy-and-bank-surcharge-receipts-2026 (HMRC, published 2026-10-01; read 2026-12-10); https://www.gov.uk/government/statistics/hmrc-tax-and-nics-receipts-for-the-uk/hmrc-tax-receipts-and-national-insurance-contributions-for-the-uk-new-annual-bulletin (HMRC, updated 2026-11-20; read 2026-12-10); https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/articles/newtreatmentofstudentloansinthepublicsectorfinancesandnationalaccounts/2018-12-17 (ONS, 2018-12-17; read 2026-12-10); https://obr.uk/forecasts-in-depth/brief-guides-and-explainers/public-finances/ (OBR, read 2026-12-10); https://www.gov.uk/government/statistics/income-tax-liabilities-statistics-tax-year-2022-to-2023-to-tax-year-2025-to-2026/bulletin-supporting-documentation (HMRC, read 2026-12-10); repo: data/country-packs/GBR/receipts.csv, model-specs/swf-redesign.md section 6, model-specs/corporate-levy.md (main 81f5115)
verified: read-only
confidence: high
status: new
---

## Answer

On the latest OBR outturn basis, the nine taxes account for **£950.4bn, or about 30.96% of GDP** in 2025-26. Public-sector current receipts were **£1,231bn, or 40.1% of GDP**, leaving **£280.6bn, or about 9.14% of GDP** outside the nine. Of that remainder, **£126.6bn (4.12% of GDP) is non-tax current receipts** (interest and dividends, gross operating surplus, and other receipts). At least **£67.0bn (2.18% of GDP)** is separately identified consumption and behaviour-related excise taxation; further excise and behaviour taxes are buried in the OBR's grouped “other HMRC taxes” line. The one clearly identified remaining tax on an ownership value of property is **ATED**, about **£0.2bn** on HMRC's cash basis (roughly 0.007% of GDP); it is included inside the OBR property-transaction-tax line and is a genuine property-base overlap to flag.

This is an updated outturn comparison, not a like-for-like replacement of the pack's forecast. The pack records the nine at **31.46%** and current receipts at **41.2%**. The latest OBR outturn puts those at **30.96%** and **40.1%**, respectively. The nine are therefore 0.50 percentage points lower and total current receipts 1.1 points lower in the later outturn. The residual is 9.14%, against 9.74% implied by the pack. The broad conclusion is unchanged: roughly nine to ten per cent of GDP remains, but the pack's 2025-26 forecast and the latest outturn must not be presented as if they were the same vintage.

## Evidence

### 1. Reconciliation: nine replaced taxes and the remainder

The OBR's October 2026 EFO reports 2025-26 outturn of £1,231bn current receipts and 40.1% of GDP (Table 4.1; Table A.5). The implied nominal-GDP denominator is approximately **£3,069.8bn** (£1,231bn / 0.401; derived from rounded OBR figures). The percentages below are derived by dividing each Table A.5 amount by that denominator. They are approximate because the source amounts and the 40.1% total are rounded.

| OBR Table A.5 line, 2025-26 outturn | £bn (reported) | % GDP (derived) | Treatment |
|---|---:|---:|---|
| Income tax | 329.3 | 10.73 | **WDT replacement: phase two** |
| National Insurance contributions | 204.4 | 6.66 | **WDT replacement: phase two** |
| Value added tax | 180.3 | 5.87 | **WDT replacement: phase two** |
| Corporation tax | 98.3 | 3.20 | **WDT replacement: phase one** |
| Business rates | 33.6 | 1.09 | **WDT replacement: phase one** |
| Council tax | 50.4 | 1.64 | **WDT replacement: phase one** |
| Capital gains tax | 24.3 | 0.79 | **WDT replacement: phase one** |
| Inheritance tax | 8.5 | 0.28 | **WDT replacement: phase one** |
| Property transaction taxes | 16.6 | 0.54 | **WDT replacement: phase one; includes ATED** |
| Stamp taxes on shares | 4.7 | 0.15 | **WDT replacement: phase one** |
| **Nine-tax total (ten receipt lines)** | **950.4** | **30.96** | **Replaced** |
| Petroleum revenue tax | -0.4 | -0.01 | Extractive-sector tax; negative outturn |
| Fuel duties | 24.6 | 0.80 | Consumption / transport excise |
| VAT refunds | 30.5 | 0.99 | PSNB-neutral accounting line, not an additional tax to retire |
| Tobacco duties | 7.5 | 0.24 | Consumption excise |
| Alcohol duties | 12.4 | 0.40 | Consumption excise |
| Air passenger duty | 4.6 | 0.15 | Transport / behaviour-related excise |
| Insurance premium tax | 9.0 | 0.29 | Insurance-consumption tax |
| Climate change levy | 1.7 | 0.06 | Energy / environmental tax |
| Bank levy | 1.5 | 0.05 | Financial-sector balance-sheet levy |
| Bank surcharge | 1.2 | 0.04 | Financial-sector profit surcharge |
| Apprenticeship levy | 4.3 | 0.14 | Payroll / labour-linked levy |
| Digital services tax | 0.9 | 0.03 | Tax on digital-services revenues |
| Other HMRC taxes | 11.2 | 0.36 | Mixed: excise, environmental, customs and corporate-related taxes (see below) |
| Vehicle excise duties | 8.9 | 0.29 | Vehicle / transport tax |
| Licence fee receipts | 3.9 | 0.13 | Public-service licence fee |
| Environmental levies | 13.7 | 0.45 | Energy / environmental levies |
| Emissions trading scheme | 2.1 | 0.07 | Emissions / environmental receipts |
| Energy profits levy | 2.8 | 0.09 | Extractive-sector profits tax |
| Electricity generator levy | 0.0 | 0.00 | Energy-sector levy; rounded to zero |
| Other taxes | 13.6 | 0.44 | Not itemised further in Table A.5 |
| Interest and dividends | 40.6 | 1.32 | **Non-tax current receipts** |
| Gross operating surplus | 82.9 | 2.70 | **Non-tax current receipts** |
| Other receipts | 3.1 | 0.10 | **Non-tax current receipts** |
| **Remainder after the nine** | **280.6** | **9.14** | **Not replaced** |
| **Current receipts total** | **1,231.0** | **40.10** | |

The nine taxes are ten Table A.5 lines because stamp duties are split between property transaction taxes and stamp taxes on shares. This matches the specification's six phase-one taxes plus income tax, NICs and VAT in phase two; the spec explicitly says stamp duties comprise two receipt lines (model-specs/swf-redesign.md, section 6).

**Pack comparison.** data/country-packs/GBR/receipts.csv labels its 2025-26 observations as forecasts. Its nine components are income tax 10.6, NICs 6.53, VAT 6.22, corporation tax 3.37, CGT 0.77, IHT 0.27, stamp duties 0.66, business rates 1.29 and council tax 1.75 (% GDP). These sum to **31.46%**. The same file gives total_current **41.2%** and total_hmrc **31.61%**. (All figures quoted as written; repo source: data/country-packs/GBR/receipts.csv, main 81f5115.)

The OBR's later outturn is 30.96% for the nine and 40.1% for current receipts. Therefore:
- nine-tax difference: **-0.50 percentage points** (OBR outturn less pack forecast; derived);
- total-current-receipts difference: **-1.10 points** (derived);
- remainder: **9.14%** outturn versus **9.74%** implied by the pack (derived).

The OBR's Table 4.1 also reports National Accounts taxes at **36.0% of GDP**. This is not the same measure as the pack's total_hmrc 31.61%. HMRC's annual bulletin reports **£937.8bn / 30.7% of GDP** for 2025-26 on a cash-receipts basis; the OBR's National Accounts tax measure uses a different accounting basis and coverage, including NICs and taxes recorded in the National Accounts. Do not reconcile these totals by simple subtraction. The pack CSV does not state its source URL or denominator, so the exact component-level cause of its forecast-to-outturn differences cannot be identified from the repository file alone. The most defensible explanation is a different forecast vintage versus later outturn, compounded by different accounting/coverage concepts where HMRC cash receipts and National Accounts totals are compared. Do not claim a more precise reconciliation than that.

### 2. Classification of the remaining lines

The identifiable residual is not one coherent tax category:

- **Consumption and behaviour-related excises:** fuel duties (0.80%), tobacco (0.24%), alcohol (0.40%), air passenger duty (0.15%), insurance premium tax (0.29%) and vehicle excise duties (0.29%). Together these are **£67.0bn / 2.18% of GDP** (derived). The OBR's “other HMRC taxes” line also includes betting and gaming duties, soft drinks industry levy and vaping tax, so 2.18% is a separately identifiable subtotal, not a complete measure of all excise/behaviour taxes.
- **Environmental and externality-related receipts:** climate change levy (0.06%), environmental levies (0.45%) and emissions trading scheme (0.07%), together **£17.5bn / 0.57%** (derived). The grouped other-HMRC line also contains landfill tax, aggregates levy and the carbon border adjustment mechanism.
- **Labour-linked:** apprenticeship levy, **£4.3bn / 0.14%**. It is not one of the nine and remains in this accounting residual.
- **Financial-sector levies:** bank levy and bank surcharge, together **£2.7bn / 0.09%** (derived). HMRC reports bank levy receipts of £1.4bn on a cash basis and says the charge is on UK balance-sheet equity and liabilities of banks and building societies; bank surcharge receipts were £1.2bn and reflect taxable profits. OBR's accrual-based Table A.5 reports £1.5bn and £1.2bn. These are financial-sector levies, not a direct tax on an individual's net-wealth base.
- **Other corporate / sectoral taxes:** digital services tax (0.03%), energy profits levy (0.09%), petroleum revenue tax (-0.01%) and electricity generator levy (rounded to zero). The grouped other-HMRC line includes diverted profits tax and residential property developer tax. These tax revenues/profits or sector-specific bases, not the general household wealth stock.
- **Mixed / not separately identifiable:** “other HMRC taxes” (£11.2bn / 0.36%) comprises landfill tax, aggregates levy, betting and gaming duties, customs duties, diverted profits tax, soft drinks industry levy, residential property developer tax, carbon border adjustment mechanism, vaping tax and plastic packaging tax (OBR Table A.5 footnote 6). “Other taxes” (£13.6bn / 0.44%) is not disaggregated in Table A.5, so its constituent bases cannot be classified with confidence.
- **Licence fee receipts:** £3.9bn / 0.13%; a public-service licence fee, not a general wealth tax.
- **VAT refunds:** £30.5bn / 0.99%; listed by the OBR among PSNB-neutral taxes, but it is an accounting/receipt line rather than a separate tax head whose abolition should be counted as an additional WDT replacement.
- **Non-tax current receipts:** interest and dividends (£40.6bn / 1.32%), gross operating surplus (£82.9bn / 2.70%) and other receipts (£3.1bn / 0.10%). Total **£126.6bn / 4.12%** (derived). These are not taxes to abolish. OBR's public-finances guide describes interest earned on public assets, including student loans, and income from public corporations as examples of other public-sector receipts.

### 3. Double-counting against the WDT base

**One direct property-base overlap identified: Annual Tax on Enveloped Dwellings (ATED).** OBR footnote 4 says its £16.6bn property-transaction-tax line includes SDLT, devolved property transaction taxes and ATED. HMRC's 2025-26 annual accounts separately report ATED of **£0.2bn** within total stamp taxes of £19.7bn. On the OBR-implied GDP denominator, £0.2bn is approximately **0.007% of GDP** (derived; HMRC cash-basis figure, so indicative rather than exactly additive to the OBR accrual line). ATED is charged because a company owns or part-owns a UK residential property above the relevant value threshold during a chargeable period. Unlike ordinary SDLT, it is an annual charge on property ownership, so it is the residual item that most clearly overlaps a WDT property-wealth base. It is small, but should be named rather than silently hidden inside “property transaction taxes”.

**No other remaining line was established as a direct match to the household WDT wealth base.** The bank levy is balance-sheet-related, but HMRC describes its base as UK balance-sheet equity and liabilities of banks and building societies; it is not a tax on the household's own net wealth. The bank surcharge is on bank taxable profits. The corporate-levy specification (model-specs/corporate-levy.md, main 81f5115) says the WDT corporate levy is charged on positive gains in listed-company market capitalisation, with credits for the part held inside the UK household WDT base. That makes the bank levy/surcharge worth keeping visible as adjacent financial-sector charges, but the available evidence does not establish that either has the same tax base as the corporate levy or household WDT. Likewise, the energy profits levy, digital services tax and residential property developer tax are profit/revenue-based, not annual taxes on the same property or household wealth stock.

The OBR's £16.6bn property-transaction-tax line does not separately expose ATED. HMRC's £0.2bn is therefore the best available separate size, but it is a cash-basis comparator and should not be added mechanically to OBR's accrual figures. No further residual annual property-ownership tax was identified in the OBR/HMRC material reviewed.

### 4. Income tax components and student loans

Dividend and savings income are not separate receipt lines to add to income tax: they are components of the income-tax base. HMRC's income-tax liabilities documentation lists earnings, savings and dividends as income sources charged through Income Tax. The OBR Table A.5 footnote also says the income-tax line includes tax on savings income. Therefore adding separate dividend-tax or savings-tax estimates to the £329.3bn income-tax line would double-count.

Student-loan repayments are not a tax in the National Accounts. ONS explains that student-loan principal repayments are linked to a loan asset and are not compulsory, unrequited payments; they therefore do not meet the definition of a tax. Interest on the portion of student loans expected to be repaid contributes to government interest income, not a separate tax head. The OBR's public-finances guide explicitly lists interest earned on assets such as student loans as a source of public-sector receipts. No separate student-loan repayment amount should be added to the tax-replacement arithmetic.

### 5. Plain statement for the papers

The nine taxes proposed for replacement account for about **31.0% of GDP** on the latest 2025-26 OBR outturn basis, leaving about **9.1% of GDP** of public-sector current receipts outside the replacement. The remainder includes at least **2.2% of GDP** in separately identified consumption and behaviour-related excises, about **0.6%** in environmental and emissions-related receipts, and **4.1%** in non-tax receipts such as interest, dividends and public-sector operating surplus; other residual lines include labour, financial-sector and sector-specific levies, fees, VAT-refund accounting and unitemised taxes. The one clearly identified remaining annual tax on an ownership value of property is ATED, about **£0.2bn** on HMRC's cash basis (roughly **0.007% of GDP**), included within the OBR's property-transaction-tax line; dividend and savings taxes are already inside income tax, while student-loan repayments are not taxes.

## What I could not check

1. The repository's receipts.csv does not identify its source URL, publication vintage or GDP denominator. I can quote its forecast values and compare them with the latest OBR outturn, but cannot independently reconstruct its exact forecast inputs or apportion the differences to individual policy/forecast revisions.
2. The OBR's “other taxes” line (£13.6bn) is not itemised in Table A.5. Its composition and exact tax-base overlap cannot be determined from that table.
3. The OBR's “other HMRC taxes” line is itemised by type but not by amount. The excise and environmental portions inside it cannot be separately sized from the material reviewed.
4. The ATED figure (£0.2bn) is from HMRC's cash-basis annual accounts, while the OBR total is National Accounts/accrual-based. It is a useful scale indicator, not an exact same-basis decomposition of the OBR £16.6bn line.
5. The detailed incidence or behavioural effects of the residual taxes are outside this brief and have not been estimated.
6. This is read-only research. No workbook, model run, or local reconciliation script was available or run.
7. Branch context: at session start, inbox/openai was diverged from main. GitHub compare reported main 716 commits ahead of inbox/openai and inbox/openai 82 commits ahead of main, with merge base 1e260a2. This note reads main at 81f5115 and is written only to inbox/openai; it was not rebased onto main.

## Suggested next step

The guru should record the **latest-outturn residual as approximately 9.1% of GDP**, while retaining the pack's **9.7% forecast residual** as a separate vintage if it is still the model's declared 2025-26 base. Before using one as the definitive paper headline, reconcile the source vintage and denominator behind receipts.csv with OBR October 2026. Keep ATED visible as the small property-base overlap, and do not count dividend/savings income or student-loan repayments as extra tax heads.
