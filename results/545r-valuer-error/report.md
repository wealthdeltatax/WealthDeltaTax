# 545r: how far professional valuers err, and whether they err together

Research, agent 2, 2026-12-29. For agent 4 and the guru. 543c's driver and inputs are unchanged. Figures 543c uses are read from `design.md` on `code/543c-declaration-envelope`.

## Answer

- **Property** has real evidence. 543c's central 0.10 is about right.
- **Private companies:** evidence exists, all proxies. It suggests 543c's central 0.45 is high for a full professional valuation.
- **Art:** the one usable figure is auction estimate against price, about 0.43. 543c's central 0.30 may be low. Nothing found for other chattels.
- **Other assets:** no source found.
- **Correlation between valuers:** no direct estimate found for any asset type. 543c's 0, 0.3, 0.6 remain assumptions.

The reading taken: the brief fixes the scope, so no scope template was put to the author. This is a targeted search, not a systematic review.

## How to read the figures

- **Read** says how a figure was obtained. `extract`: the source document was opened with the web fetch tool, which returns a model's reading of it; no figure was checked against the file itself or hashed. `second-hand`: a study as summarised by another paper.
- **sd** is the standard deviation of log(estimate / true value), the quantity 543c uses. Conversions are mine and assume a normal error: mean absolute error x 1.253; median absolute error / 0.674; interquartile range / 1.349; mean absolute difference between two valuers / 1.128.
- Sale price against valuation includes noise in the price itself, so it overstates valuer error against true value. Spread between valuers leaves out any error they share, so it understates it.

## 1. Spread by asset type

### Property

| Source | What is measured | Figure | As sd | Read |
|---|---|---|---|---|
| MSCI, Valuation and Sale Price Comparison 2025 | Commercial: sale price against last uninfluenced valuation, market-adjusted; mean absolute difference | UK 7.4% (2025), range 7.4 to 13.9% over 2000-2025; global 8.6% | 0.09 to 0.17 | extract |
| Cannon and Cole (MPRA 52621), Tables 4A | US commercial: sale against appraisal two quarters earlier, 7,214 sales, 1984-2010 | mean absolute 12.5%, median 8.1% (market-adjusted) | 0.16 from the mean, 0.12 from the median (tails are fat) | extract |
| Giacoletti, Table 8a | California houses: transitory house-specific price shock, 2001-2012. Price noise, not valuer error | sd 0.08 to 0.14 | as stated | extract |
| Crosby and others (1998), in Skitmore and others | UK: paired valuations of 120 properties by different valuers, 1983-85 | mean difference 8.6%; simulated sd 7% | 0.07 to 0.08 between valuers | second-hand |
| Adair and others (1996), same | UK: 446 valuations of hypothetical properties | sd about the group mean 7.4% and 9.4% | 0.07 to 0.09 between valuers | second-hand |
| Hager and Lord (1985), same | UK: 10 valuers a property | sd about 6 to 7% | 0.06 to 0.07 | second-hand |
| Plastina (farmland, Iowa) | 9 appraisers each value 3 farms, 2019 and 2020 | coefficient of variation 4.5 to 5.9% | about 0.05 between valuers | extract |

### Private companies

| Source | What is measured | Figure | As sd | Read |
|---|---|---|---|---|
| Lie and Lie, Table 2A | Listed US firms: log(multiple-based estimate / market value), one multiple at a time | interquartile range 0.53 (book), 0.61 (EV/EBITDA), 0.69 (P/E) | 0.39 to 0.51 | extract |
| Kaplan and Ruback (NBER w4724), Table 2 | 51 highly leveraged US deals, 1983-89: log(estimate / transaction value), cash flow and comparables methods | sd of log error 22 to 29% | 0.22 to 0.29 | extract |
| Gilson, Hotchkiss and Ruback (2000), abstract | Firms leaving bankruptcy: estimate from management forecasts against market value | ratio from below 0.2 to above 2.5; incentives to misstate | not converted | extract (abstract only) |
| Agarwal and others, private company valuations by mutual funds (slides) | Same private security, same quarter, across fund families, 2010-16 | coefficient of variation mean 10%, median 6% | about 0.1 between holders, who share information: not independent valuations | extract |

None of these is a professional valuation of an unlisted company against its sale price. **That was not found.**

### Chattels and art

| Source | What is measured | Figure | As sd | Read |
|---|---|---|---|---|
| Aubry and others, Biased Auctioneers, Table I | Paintings sold at auction 2008-15: hammer price / mid pre-sale estimate | quartiles 0.71, 0.88, 1.26 | about 0.43 (from the quartiles) | extract |
| Korteweg and others, Table 3 | Idiosyncratic **return** of a painting | sd 0.199 | not a valuation error | extract |
| IRS Art Advisory Panel, 2024 | Panel review of taxpayer appraisals | 149 items, 47% adjusted, net value down 14% | not convertible: adversarial review, not blind | extract |

The 0.43 is a proxy with faults in both directions. Unsold lots (35%) are left out and the ratio is winsorised, which narrow it. Auction price noise and estimates set to attract bidders widen it. The median of 0.88 shows the estimate is not centred on the hammer price (buyer's premium is excluded).

**Jewellery, furniture, cars, wine, other chattels: no source found.** **Spread between independent appraisers of the same artwork: no source found.**

### Other assets

**No source found.** Farmland is listed under property.

## 2. Do valuers err together?

**No study found reports the correlation of errors between independent valuers of the same asset.** Indirect evidence says a common part exists:

| Evidence | What it shows | Limit |
|---|---|---|
| MSCI: UK value-weighted sale premium over valuation runs from -5.6% (2008) to +8.7% (2014) | In a given year valuations are off in the same direction across a market (lag behind the market) | Includes market movement; not two valuers on one asset |
| Eriksen and others: 8,533 foreclosed US homes appraised twice within 6 months | The appraiser who knew the contract price came in 4.2 to 5.7% higher (log) and was at or above it 92.7% of the time | Shows anchoring on a shared figure, not correlation between blind valuers. Bears on WDT: keeping the declared value from the bodies matters |
| Aubry and others | Auction estimate errors persist by artist and by auction house | One estimator's habit, not agreement between estimators |

**A bound for property, by my arithmetic.** If error against true value has sd T and the spread between valuers is B, the correlation is 1 - (B/T)². Taking T from sale price comparisons (which also contain price noise) gives an upper bound:

| B (between valuers) | T (against sale price) | rho at most |
|---|---|---|
| 0.07 | 0.09 | 0.43 |
| 0.08 | 0.125 | 0.59 |
| 0.07 | 0.17 | 0.83 |

B and T come from different countries, decades and samples, so this is an order of magnitude only. If much of T is price noise, rho could be near zero. Nothing comparable is possible for private companies or chattels.

## 3. Low, central, high, and what would change in 543c

"(J)" is my judgement from the evidence above, not a sourced figure.

| Quantity | 543c now | Suggested | Basis |
|---|---|---|---|
| sd, property | 0.07, 0.10, 0.15 | 0.07, 0.10, 0.17 (J) | Low: between valuers. High: worst MSCI year. Only the high moves |
| sd, private company | 0.25, 0.45, 0.60 | 0.22, 0.30, 0.50 (J) | Low: Kaplan and Ruback. High: single multiples. A valuer with forecasts and several methods should beat one multiple |
| sd, chattels and art | 0.20, 0.30, 0.40 | 0.20, 0.40, 0.50 (J) | Central near the art figure (0.43). Low and high have no source. Chattels other than paintings have none at all |
| sd, other | 0.20, 0.35, 0.50 | no source found; leave | |
| rho | 0, 0.3, 0.6 | 0, 0.3, 0.6, plus 0.8 as a stress case (J) | No direct estimate. 0.3 is not measured |

The suggestions are for agent 4 and the guru to decide. Nothing here shows how 543c's results would move; that needs its run.

## Gaps and how to close them

- Correlation: would need blind repeat valuations of the same assets. A valuers' firm, a tax authority or a land assessor holding two independent figures per asset could supply it.
- UK private company valuations against later sale: HMRC Shares and Assets Valuation holds such pairs; no publication found.
- Residential UK: paired lender valuations would give B for homes; not found.
- A check of the quoted tables against the files themselves has not been done. A shell here cannot reach these sites.

## Sources

Not added to `literature/references.bib`; research adds only on the author's confirmation. Candidates to keep: Cannon and Cole, MSCI, Skitmore and others, Plastina, Lie and Lie, Kaplan and Ruback, Aubry and others, Eriksen and others. Author lists and years still need checking before any entry.

- MSCI: https://www.msci.com/downloads/documents/indexes/real-assets/real-estate-methodology-documents/index-and-methodology-review/Valuation-and-Sale-Price_Comparison-2025.pdf
- Cannon and Cole: https://mpra.ub.uni-muenchen.de/52621/1/MPRA_paper_52621.pdf
- Giacoletti: https://www.stern.nyu.edu/sites/default/files/assets/documents/MarcoGiacolettiJMP-1.pdf
- Skitmore and others, Valuation accuracy and variation: https://www.prres.org/uploads/796/1601/Skitmore_Irons_Armitage_Valuation_Accuracy_and_Variation.pdf
- Plastina, How appraised values differ: https://ageconsearch.umn.edu/record/342901/files/How_Appraised_Values_Differ_Plastina.pdf
- Lie and Lie: https://www.biz.uiowa.edu/faculty/elie/valbymult.pdf
- Kaplan and Ruback: https://www.nber.org/papers/w4724.pdf
- Gilson, Hotchkiss and Ruback: https://econpapers.repec.org/RePEc:oup:rfinst:v:13:y:2000:i:1:p:43-74
- Agarwal and others: https://cdar.berkeley.edu/sites/default/files/ABCHY-MF-Private-Holding-191001.pdf
- Aubry and others: https://openaccess.city.ac.uk/id/eprint/35368/1/Biased%20Auctioneers%20JF.pdf
- Korteweg and others: https://www.aeaweb.org/conference/2016/retrieve.php?pdfid=20561&tk=KtNiTaab
- IRS Art Advisory Panel: https://www.irs.gov/pub/irs-prior/p5392--062025.pdf
- Eriksen and others, repeat appraisals: https://fanniemae.com/media/18666/display (working version) and https://link.springer.com/10.1007/s11146-019-09716-w (abstract)
