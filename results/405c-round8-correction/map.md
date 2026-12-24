# 405c: the exact cell map of the Round 8 wealth workbooks

Held copy: ONS Wealth and Assets Survey Round 8, 24 January 2025 edition (`data/rates/totalwealthtables.xlsx`, `financialwealthtables.xlsx`), period April 2020 to March 2022. ONS posted a correction notice on 3 December 2026; the corrected workbook is not yet published, so every number below is the pre-correction vintage. Cells were read with openpyxl. `compare.py` reads the same rows from a second workbook: `python3 -I results/405c-round8-correction/compare.py NEW_TOTAL.xlsx [NEW_FINANCIAL.xlsx]`. It finds the period column by its row-3 header, prints before, after, percent change and percent of GDP (ratio and £bn rows), and marks rows moving more than 0.5 percent (`--flag` changes it).

## How to read the table
- **reported**: a cell is the number. **derived**: arithmetic on cells only. **interpolated**: between cells, with decile bounds taken from `model-specs/inputs.md` (not in the workbook). **denominator**: the cell is only the base of a ratio whose numerator is external; the register ratio moves by minus the percent change of the cell. **modelled**: needs the cells plus a fitted model. **none**: no cell.
- Columns: K in Tables 2.1, 2.2, 2.5 and 5.12 (April 2020 to March 2022), I in Table 2.6. Table 2.2 row blocks: total wealth 4 to 13 (deciles 1 to 10), net property 14 to 23, net financial 24 to 33, physical 34 to 43, private pension 44 to 53, weighted households 64 to 73. Table 2.1 row 8 is total wealth including pensions (£13,568bn), row 9 excluding (£8,760bn). Table 2.5 rows 44 to 51 are weighted counts by band (51 all, 26.991m).
- "Workbook now" is what `compare.py` computes from the held file. It reproduces the register within rounding for every derived and interpolated row except I-D4c (below).

## The map
| Row | Kind | Cells (sheet: rows; column K in Tables 2.1, 2.2, 2.5; I in 2.6; K in 5.12) | Register | Workbook now | Note |
|---|---|---|---|---|---|
| I-D4a | reported | Table 2.1: 8 (reported, £bn); Table 2.2: 4-13 (cross-check: deciles sum) | 6.14 | 6.135 | Table 2.1 total wealth incl. pensions, £bn, over the pack GDP; the ratio is derived |
| I-D4c | interpolated | Table 2.2: 4-13 | 91.5 | 90.859 | log-linear between the D4, D6 decile bounds at the 106c household threshold £267,412 (bounds from inputs.md, not the workbook); the method does not reproduce 91.5 exactly, see map.md |
| I-D9a | modelled | Table 2.6: 4-14 (25th pct by income decile); Table 2.6: 15-25 (median); Table 2.6: 26-36 (75th); Table 2.6: 48-58 (weighted counts) | 50300.0 |  | mean gross income of wealth D4-5: lognormal fit to the Table 2.6 quartiles by income decile (012r), anchored to external income means (S9); no cell is the number |
| I-D9b | modelled | Table 2.6: 4-14 (25th pct by income decile); Table 2.6: 15-25 (median); Table 2.6: 26-36 (75th); Table 2.6: 48-58 (weighted counts) | 63000.0 |  | mean gross income of wealth D6-7: lognormal fit to the Table 2.6 quartiles by income decile (012r), anchored to external income means (S9); no cell is the number |
| I-D9c | modelled | Table 2.6: 4-14 (25th pct by income decile); Table 2.6: 15-25 (median); Table 2.6: 26-36 (75th); Table 2.6: 48-58 (weighted counts) | 71500.0 |  | mean gross income of wealth D8-9: lognormal fit to the Table 2.6 quartiles by income decile (012r), anchored to external income means (S9); no cell is the number |
| I-D9d | modelled | Table 2.6: 4-14 (25th pct by income decile); Table 2.6: 15-25 (median); Table 2.6: 26-36 (75th); Table 2.6: 48-58 (weighted counts) | 71400.0 |  | mean gross income of wealth D10: lognormal fit to the Table 2.6 quartiles by income decile (012r), anchored to external income means (S9); no cell is the number |
| I-D9i | modelled | Table 2.6: 4-14; Table 2.6: 15-25; Table 2.6: 26-36 | 25500.0 |  | same method as I-D9a for wealth D1 |
| I-D9j | modelled | Table 2.6: 4-14; Table 2.6: 15-25; Table 2.6: 26-36 | 31000.0 |  | same method as I-D9a for wealth D2 |
| I-D9k | modelled | Table 2.6: 4-14; Table 2.6: 15-25; Table 2.6: 26-36 | 37500.0 |  | same method as I-D9a for wealth D3 |
| I-D9e | derived | Table 2.2: 27-28 over 7-8 | 6.6 | 6.557 | net financial wealth over total wealth, two deciles pooled |
| I-D9f | derived | Table 2.2: 29-30 over 9-10 | 9.3 | 9.346 | net financial wealth over total wealth, two deciles pooled |
| I-D9g | derived | Table 2.2: 31-32 over 11-12 | 12.8 | 12.770 | net financial wealth over total wealth, two deciles pooled |
| I-D9h | derived | Table 2.2: 33 over 13 | 19.3 | 19.321 | D10 |
| I-D9l | derived | Table 2.2: 24 over 4 | -104.9 | -104.922 | decile 1: net financial over total wealth |
| I-D9m | derived | Table 2.2: 25 over 5 | 4.2 | 4.214 | decile 2: net financial over total wealth |
| I-D9n | derived | Table 2.2: 26 over 6 | 5.8 | 5.769 | decile 3: net financial over total wealth |
| I-W5a | derived | Table 2.2: 13 over 4-13 | 40.7 | 40.708 | top decile share |
| I-W5b | derived | Table 2.2: 13, 4-13, 73; Table 2.5: 51 | 13.0 | 12.985 | Pareto tail on the top decile plus the missing wealth I-D4e (an input, not in the workbook): share of the top 1% of households |
| I-W5c | none | none | 16.5 |  | Advani, Summers and Tarrant (SW5); not this workbook |
| I-W5d | none | none | 52.5 |  | Advani, Summers and Tarrant (SW5); not this workbook |
| I-W5e | derived | Table 2.2: 44-53 over 4-13; Table 2.1: 13 (cross-check: 35 percent) | 35.4 | 35.434 | private pension wealth over total wealth |
| I-W6a1 | interpolated | Table 2.5: 44-51 (weighted counts by band) | 63.7 | 63.718 | log-linear in the threshold between the Table 2.5 band edges (£85k, 200k, 300k, 500k, 1m), at £150,000 |
| I-W6a2 | interpolated | Table 2.2: 4-13 | 95.2 | 95.156 | log-linear between decile bounds £104k, 293k, 567k, 1,208k (bounds from inputs.md) at £150,000 |
| I-W6b1 | interpolated | Table 2.5: 44-51 (weighted counts by band) | 53.8 | 53.758 | log-linear in the threshold between the Table 2.5 band edges (£85k, 200k, 300k, 500k, 1m), at £250,000 |
| I-W6b2 | interpolated | Table 2.2: 4-13 | 91.4 | 91.359 | log-linear between decile bounds £104k, 293k, 567k, 1,208k (bounds from inputs.md) at £250,000 |
| I-W6c1 | interpolated | Table 2.5: 44-51 (weighted counts by band) | 34.2 | 34.204 | log-linear in the threshold between the Table 2.5 band edges (£85k, 200k, 300k, 500k, 1m), at £500,000 |
| I-W6c2 | interpolated | Table 2.2: 4-13 | 76.6 | 76.587 | log-linear between decile bounds £104k, 293k, 567k, 1,208k (bounds from inputs.md) at £500,000 |
| I-W6d1 | interpolated | Table 2.5: 44-51 (weighted counts by band) | 14.1 | 14.138 | log-linear in the threshold between the Table 2.5 band edges (£85k, 200k, 300k, 500k, 1m), at £1,000,000 |
| I-W6d2 | interpolated | Table 2.2: 4-13 | 48.9 | 48.873 | log-linear between decile bounds £104k, 293k, 567k, 1,208k (bounds from inputs.md) at £1,000,000 |
| I-W6e1 | derived | Table 2.2: 13, 73, 4-13; Table 2.5: 51 | 3.45 | 3.455 | Pareto tail (022r) at £2,000,000; needs the external I-D4e |
| I-W6e2 | derived | Table 2.2: 13, 73, 4-13; Table 2.5: 51 | 24.9 | 24.914 | Pareto tail (022r) at £2,000,000 |
| I-W6f1 | derived | Table 2.2: 13, 73, 4-13; Table 2.5: 51 | 0.5 | 0.501 | Pareto tail (022r) at £5,000,000; needs the external I-D4e |
| I-W6f2 | derived | Table 2.2: 13, 73, 4-13; Table 2.5: 51 | 9.0 | 9.029 | Pareto tail (022r) at £5,000,000 |
| I-W6g1 | derived | Table 2.2: 13, 73, 4-13; Table 2.5: 51 | 0.12 | 0.116 | Pareto tail (022r) at £10,000,000; needs the external I-D4e |
| I-W6g2 | derived | Table 2.2: 13, 73, 4-13; Table 2.5: 51 | 4.2 | 4.190 | Pareto tail (022r) at £10,000,000 |
| I-T4a | derived | Table 2.2: 17-18 (property); Table 2.2: 27-28 (financial) | 460.0 | 459.686 | net property plus net financial wealth, D4-5 |
| I-T4b | derived | Table 2.2: 19-20 (property); Table 2.2: 29-30 (financial) | 1251.0 | 1,250.772 | net property plus net financial wealth, D6-7 |
| I-T4c | derived | Table 2.2: 21-22 (property); Table 2.2: 31-32 (financial) | 2460.0 | 2,460.393 | net property plus net financial wealth, D8-9 |
| I-T4d | derived | Table 2.2: 23-23 (property); Table 2.2: 33-33 (financial) | 3181.0 | 3,181.292 | net property plus net financial wealth, D10 |
| I-T4f | derived | Table 2.2: 23, 33 (D10 property, financial) | 1113.0 | 1,113.452 | accrued gains D10 = I-T4e (35%, external) x the D10 gain-bearing wealth |
| I-T6b | derived | Table 2.2: 49-50 over 9-10 | 32.5 | 32.471 | private pension wealth over total wealth, D6-7 |
| I-T6c | derived | Table 2.2: 51-52 over 11-12 | 35.4 | 35.363 | private pension wealth over total wealth, D8-9 |
| I-T6d | derived | Table 2.2: 53-53 over 13-13 | 36.4 | 36.396 | private pension wealth over total wealth, D10 |
| I-T6e | derived | Table 2.2: 19-20 over 9-10 | 45.6 | 45.556 | net property wealth over total wealth, D6-7 |
| I-T6f | derived | Table 2.2: 21-22 over 11-12 | 42.7 | 42.718 | net property wealth over total wealth, D8-9 |
| I-T6g | derived | Table 2.2: 23-23 over 13-13 | 38.3 | 38.278 | net property wealth over total wealth, D10 |
| I-T6h | derived | Table 2.2: 29-30 over 9-10 | 9.3 | 9.346 | net financial wealth over total wealth, D6-7 |
| I-T6i | derived | Table 2.2: 31-32 over 11-12 | 12.8 | 12.770 | net financial wealth over total wealth, D8-9 |
| I-T6j | derived | Table 2.2: 33-33 over 13-13 | 19.3 | 19.321 | net financial wealth over total wealth, D10 |
| I-T2c | denominator | Table 2.2: 24-33 (net financial, all) | 4.7 | 1,914.782 | numerator (taxable dividends and interest) is HMRC/ONS income data; the ratio moves by minus the percent change of this cell sum |
| I-T2d | none | none | 70.0 |  | a share of income received by wealth decile 10: no wealth workbook cell |
| I-T2e | denominator | Table 2.2: 33 (net financial D10) | 2.36 | 1,067.140 | numerator (income tax on investment income, D10) external; ratio moves by minus this cell |
| I-T4e | none | none | 35.0 |  | accrued gains share of market value: external (HMRC/ONS); only its D10 base I-T4d is in the workbook |
| I-T5e | denominator | Table 2.2: 14-33 (property plus financial, all) | 1.7 | 7,375.607 | realised gains (HMRC) over gain-bearing wealth: the denominator is this cell sum |
| I-T5f | denominator | Table 2.2: 23, 33 (D10 property and financial) | 2.1 | 3,181.292 | realised gains over D10 gain-bearing wealth |
| I-T6m | denominator | Table 2.1: 8 (total wealth incl. pensions) | 7.0 | 13,568.000 | ISA holdings (HMRC, ST8) over total household wealth: the denominator is Table 2.1 cell row 8 (= Table 2.2 sum) |
| I-H4a | denominator | Table 2.2: 13 (D10 total wealth) | 1.87 | 5,523.204 | income tax paid by additional-rate taxpayers (HMRC, SH7) per pound of wealth: the wealth is this cell |
| X-5.12 | reported | Table 5.12: 6 (net financial, reported); Table 2.2: 24-33 (cross-check: sums to it) |  | 1,915.000 | cross-check for I-D9e to n: Table 5.12 net financial wealth against the Table 2.2 sum (financial workbook needed) |
## Where the workbook and the OpenAI table-level map disagree (OA-20261213-03 and -04)
- **I-D9a to d and I-D9i to k are not "no cell".** `model-specs/inputs.md` and `research/notes/012r-b1-derivations.md` section 2 derive them from Table 2.6 (wealth quartiles by net equivalised income decile, column I, rows 4 to 36 and weighted counts 48 to 58), a lognormal fit, and external income means (S9). So the cells exist, but no cell is the number. A correction to Table 2.6 moves them; a correction to Table 2.2 alone does not. `compare.py` reports the largest percent change among those cells.
- **I-D4c does not reproduce from the workbook alone.** Register 91.5; the log-linear read of the Table 2.2 decile sums at the 107c threshold £267,412 gives 90.86. The register method fits the threshold to the adult share (012r); the fit is not in the held files. Treat the row as interpolated from Table 2.2 rows 4 to 13 and reproduce it only to within 0.7 points. A correction would move the interpolation, not the fitted threshold.
- **I-W5b and I-W6e to g are not workbook cells.** They are derived from Table 2.2 row 13 (D10), row 73 (D10 households) and Table 2.5 row 51, plus the external missing-wealth add-on I-D4e (5%) and the D10 bound £1,208k. With those they reproduce (13.0, 3.45 and 24.9, 0.50 and 9.0, 0.12 and 4.2).
- **I-D4a** is reported (Table 2.1 K8, £13,568bn) but the ratio needs the pack GDP (2,211.48bn), not in the workbook. The deciles in Table 2.2 sum to £13,567,890m, matching row 8.
- **I-T2c to e, I-T5e, I-T5f, I-T6m, I-H4a** have only a denominator in the workbook; the numerators are HMRC or other data. **I-T2d and I-T4e** have no cell. **I-W5c and d** are Advani et al. (SW5). **I-T4f** = I-T4e x the Table 2.2 D10 gain-bearing wealth.
- Agrees with the OA map: I-D4a, I-D9e to h and l to n (Table 2.2, net financial over total; Table 5.12 net financial £1,915bn is a cross-check and equals the Table 2.2 sum of rows 24 to 33), I-W5a and e, I-W6a to d (interpolated from Tables 2.2 and 2.5), the I-T4 and I-T6 sums.

## Exposure scale (390c chain)
`python3 -I results/405c-round8-correction/compare.py --exposure 0.1`. The base is built from the Table 2.2 decile sums (pack `wealth_distribution.csv`), plus the tail I-D4e, less the launch loss I-D5a on the payer lines, over year-1 GDP (results/390c-wealth-reconcile/report.md). A 0.1 percent change in total wealth:
- moves I-D4a (6.135 x GDP) by 0.0061 x GDP (0.61 percent of GDP);
- moves the run's 5.65 base by 0.0057 x GDP (to 5.6557) if spread over every decile; 0.0056 if all in the top decile (where a pension reclassification would sit);
- moves every read of a fund or liability against the base by minus 0.100 percent of itself (a fund of 10 percent of GDP is 1.770 percent of the base, 1.768 after). The fund-size reads are therefore as exposed as the base itself and no more; there is no leverage in the chain, because I-D5a and I-D4e do not move with the workbook.
- A change in the **shape** (pension wealth moving between deciles) leaves the total alone but moves I-W5a (a 1 percent change in D10 total moves it 0.6 percent), I-D9h, I-T6d, I-T4d and the Pareto rows I-W5b and I-W6e to g. The Pareto rows are the most sensitive: alpha moves with the D10 mean.

## Use
When ONS publishes the corrected workbook, drop both files in a new folder and run `compare.py` on them; the rows flagged MOVED are the register rows to revisit. Nothing here changes a model file, register row or run.
