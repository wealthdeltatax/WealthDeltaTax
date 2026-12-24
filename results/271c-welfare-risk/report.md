# 271c: the state's risk priced in the taxpayer welfare comparison

Driver `risk.py` (imports `results/259c-welfare-check/wfr.py` unchanged), tables `tables.py`; files `results.json`, `sweep.csv` (every price of risk, case, level, system), `flips.csv`, `tables.md` (all tables). 20,000 paths, 200 bootstrap draws, gamma 2, 30 years, lognormal returns (sd 8.22%, I-D1b); costs are certainty-equivalent wealth against no tax in basis points (negative = worse for the taxpayer), as in 259c. It took 141 seconds, so it ran in the session, not on Actions (the brief asks for Actions only over about 10 minutes; no workflow added). Nothing under `model/` changed.

## Verdict

**Once the state's risk is priced at any price the evidence supports, the flat WDT is not the cheapest system for the taxpayer, and neither is the progressive one, unless there is no extra growth.** At the model's revenue level (0.476% of wealth a year) and the two growth cases the cheapest system is CGT with full deferral up to a price of risk of about 0.3 to 0.5 of the market price, then the consumption tax, then at the full market price the stock wealth tax. The ranking flips inside the supported range, so the answer depends on the price: the flat WDT beats the income tax, the stock tax and (below about 0.3) the consumption tax at low prices, loses to each of them above prices of 0.29 to 0.52, and never beats CGT with full deferral. With no extra growth (g0) the progressive WDT is cheapest up to a price of 0.6 to 0.7 and then CGT. What is true in 259c at price 0 stays true for the WDT's lead over the income and stock taxes only to about half the market price.

## 1. What is priced, and how

**(a) The price of risk.** theta is the share of the market price of the asset's risk charged to the state's receipts. Every system's receipts are a function of the same market return, so all their risk is systematic. At theta 0 the receipts are valued at the safe 1% on the real paths (259c's `rf1`, so the numbers at theta 0 equal 259c's: flat WDT -900 bp at g11); at theta 1 they are valued as if the asset earned only the safe rate (259c's `q`). In between the paths are rescaled to the mean (1 + m) - theta (m - rf). Each system's rate is solved so that the value of its receipts equals the same pound target as at theta 0, so a riskier stream needs a higher rate to deliver the same value. The taxpayer's welfare stays on the real paths. The code reproduces 259c's `q` figures at g11 (flat WDT -2,800, progressive -3,059, income -1,586, CGT deferral -2,110, stock -1,402, consumption -1,413 bp) when the target is rebuilt on the rescaled paths too; the version here keeps the target fixed, so at theta 1 the numbers differ from 259c's (flat WDT -3,914 against -2,800): 259c's convention lowers the revenue demanded as the price of risk rises, this one does not.

**(b) A reserve.** The state holds a reserve covering the cumulative shortfall of receipts against their expected path in 95% (central) or 99% of paths over the 30 years. Carrying it costs the fund's running cost (I-D8m: 5, 20 or 55 bp of assets a year, 20 central), over the whole horizon, converted to bp of untaxed certainty-equivalent wealth (the unit of CEW). Total cost = CEW minus that carry. Reserve sizes at g11 and the model level: flat WDT 21.1% of wealth (95%) and 25.8% (99%), progressive 22.8 and 25.8, income tax with carry-forward 18.5 and 21.7, CGT with full deferral 24.1 and 26.2, stock tax 8.6 and 10.8, consumption tax 14.5 and 17.6. At 20 bp the carry is 29 to 80 bp (flat WDT 70), at 55 bp 79 to 220 bp (`tables.md`, last table). It is a second-order cost beside the pricing of risk (hundreds to thousands of bp), and moves each flip price down by about 0.03 to 0.05 (flat WDT against the income tax at g11: 0.50 to 0.46). The reserve is sized on the full sample, so the intervals on the total carry the sampling of CEW only.

## 2. The six systems at four prices (g11, the model's revenue level; `tables.md` has every case and level)

CEW bp [95% interval]. The prices: 0 (259c), 0.2 (low), 0.5 (central), 1 (the market price of the asset's risk).

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -900 [-910, -889] | -1117 [-1130, -1104] | -1627 [-1645, -1609] | -3914 [-3945, -3882] |
| Progressive symmetric WDT | -775 [-786, -764] | -1028 [-1042, -1014] | -1640 [-1660, -1618] | -4124 [-4158, -4089] |
| Income tax, no offset | -1201 [-1205, -1197] | -1353 [-1358, -1349] | -1621 [-1626, -1615] | -2184 [-2190, -2176] |
| Income tax, carry-forward | -1022 [-1029, -1013] | -1223 [-1232, -1212] | -1630 [-1641, -1616] | -2733 [-2750, -2712] |
| CGT, full deferral | -767 [-773, -760] | -950 [-958, -942] | -1372 [-1383, -1361] | -2990 [-3011, -2968] |
| CGT, 3% realised | -820 [-827, -813] | -1011 [-1019, -1003] | -1439 [-1451, -1428] | -2956 [-2977, -2934] |
| Stock wealth tax | -1411 [-1411, -1410] | -1505 [-1505, -1505] | -1657 [-1657, -1656] | -1932 [-1932, -1931] |
| Consumption tax | -1038 [-1038, -1038] | -1174 [-1174, -1174] | -1418 [-1418, -1418] | -1947 [-1947, -1947] |

Gap to the flat WDT (positive: cheaper than flat WDT), g11, model level, [95% interval of the gap]: progressive +125 [123, 127], +89, -12 [-16, -9], -210 at theta 0, 0.2, 0.5, 1; income tax with carry-forward -122, -106, -3 [-9, 5], +1,181; consumption -138, -57, +209, +1,967; stock -511, -388, -30 [-48, -12], +1,983; CGT 3% +80, +106, +188, +958 (`tables.md`). At the central price the flat WDT, the two income taxes, the progressive WDT and the stock tax are within 36 bp of each other, and the gaps to the flat WDT lie inside or next to their intervals except for the stock tax (-30, interval -48 to -12): a tie for ranking. The intervals cover path sampling only, not parameters.

At 2 and 3 times the model's revenue the WDT cannot raise the revenue at the higher prices: at 2x and theta 1 the flat and progressive WDT, the carry-forward income tax and both CGT versions are out of reach (rate above 99%); at 3x the flat WDT is out of reach from theta 0.5. Pricing the risk makes the WDT's reach shorter as well as its cost higher. At 2x (g11): flat -1,978, -2,462, -3,573 and out of reach; CGT with full deferral -1,568, -1,956, -2,872 and out of reach; the stock tax -2,845, -3,033, -3,332, -3,867 and the consumption tax -2,076, -2,349, -2,837, -3,895.

## 3. Where the ranking flips (`tables.md`, `flips.csv`)

Cheapest system by price of risk, CEW alone (the reserve moves each switch down by about 0.1 on the grid):

| case, level | cheapest as the price rises from 0 to 1 |
|---|---|
| g0, 1x | progressive WDT to 0.6; flat WDT 0.7; CGT deferral 0.8 to 0.9; CGT 10% at 1 |
| g0, 2x | progressive WDT to 0.1; CGT deferral 0.2 to 0.8; income tax (no offset) 0.9 to 1 |
| g11, 1x | CGT deferral to 0.5; consumption tax 0.6 to 0.9; stock tax at 1 |
| g11, 2x and 3x | CGT deferral to 0.4; consumption tax 0.5 to 0.9; stock tax at 1 |
| g21, 1x and 2x | CGT deferral to 0.3; consumption tax 0.4 to 0.9; stock tax at 1 |

The flat WDT against each rival (flip price = the theta at which the lead changes; g11 and g21, model level): behind CGT 3% at every price in both cases (never flips); beats the income tax with carry-forward up to 0.50 (g11) and 0.40 (g21); beats the stock tax up to 0.52 and 0.37; beats the consumption tax up to 0.29 at g11 and never at g21; beats the progressive WDT only above 0.47 (g11) and 0.41 (g21). At g0 the flat WDT leads the others up to 0.80 to 0.96. At 2x and 3x the flips move down to 0.1 to 0.4; at 3x the flat WDT leads nothing beyond a price of 0.3 or so.

## 4. The price the evidence supports

I read three sources (fetched, summaries read, not the full texts): the HM Treasury Green Book Discount Rate Review, *Findings and Recommendations* (2026): the UK equity premium is "c.5%"; the average public project's beta is about 0.4 to 0.5; its central estimate of the risk premium for an average project is 1.9%, systematic sources alone support 0.5%, and it recommends **1%** as one social risk premium for all projects, "irrespective of their betas" (the Treasury response accepts one common premium and systematic risk in the discount rate for economic appraisals, and states no value of its own in the part I read); the Arrow-Lind result (via the encyclopedia summary): risk spread over many taxpayers carries a social cost near zero only if returns are independent of individual income, and a risk premium is due when they are positively correlated with it; and the Cambridge Judge Business School 125-year report (world equities 5.2% real a year, bills 0.5%, 25-year equity premium over bills 4.3%).
- **What this supports.** A wealth-delta tax's receipts move with asset returns, which are positively correlated with income, so Arrow-Lind gives no licence for price 0; and the Review's own premium is above zero in every case it considers. Applied to the receipts as they stand (no beta adjustment, as the Review recommends for standard projects), the Review's 1% is theta = 1% over the model asset's premium: **1.0 at g0 (premium 0.99%), 0.47 at g11 (2.15%), 0.32 at g21 (3.15%)**; its 1.9% central estimate is 0.88 at g11 and 0.60 at g21; its systematic-only 0.5% is 0.23 at g11 and 0.16 at g21. I take the supported range as **about 0.2 to 0.9, centred on 0.5**.
- **My step, not the Review's.** Mapping a project premium into a share of this asset's premium is my arithmetic, and the Review prices a project with a beta below the WDT's receipts (a stream proportional to wealth gains has beta near 1), which pushes the right price up, not down. The prices 0.2 and 0.5 on the grid were chosen as the lower and the central point of that range.

**Inside the range:** at the central price (0.5) CGT with full deferral is the cheapest at g11 (-1,372 bp against -1,627 for the flat WDT); at 0.9 the consumption tax is. The flat WDT is dominated by CGT with full deferral and by the consumption tax at prices of 0.3 to 0.5 and above in both growth cases; it keeps a lead over the income and stock taxes only below roughly 0.4 to 0.5.

## 5. What this cannot say

- One asset, no portfolio response, no avoidance, no interim consumption. Pricing risk through a uniform rescale of the return mean is a CAPM-style charge for a representative taxpayer: no variance-only premium, no cross-section of taxpayers, no state balance sheet. The price of risk is a share of this asset's own premium, so it moves with the growth case; the Review's premium does not, which is why the supported theta differs by case.
- CGT with full deferral is a limit (259c, point 6): realisation is forced, not chosen, and the CGT 3% version is the less flattering rival; the flat WDT is behind CGT 3% at every price at g11 and g21.
- The reserve costs only its running cost; it does not include the political cost of an unfunded year, interest on borrowing, or the buffer's own return risk. A higher carry (55 bp) shifts the flips down by about 0.1.
- The model's own fund (L and L*) is not run here: the reserve is sized from the receipts of a single representative holder, not from the model's pooled receipts, which diversify across holders and are smaller in relative variance. The numbers in section 1 are therefore an upper bound on the reserve a pooled fund needs.
- Revenue level: 2x and 3x are the model's multiples in the one-asset setting, where the WDT is out of reach at the higher prices; read them as direction.

## Sources
- HM Treasury, *Green Book Discount Rate Review: Findings and Recommendations* (paras 51 to 59), and the Treasury's response: [Findings and Recommendations](https://assets.publishing.service.gov.uk/media/6a43915e7ac6fd9c6a94abbe/Findings_and_Recommendations_-_Green_Book_Discount_Rate_Review.pdf); [HM Treasury response](https://www.gov.uk/government/publications/green-book-discount-rate-review-2026/green-book-discount-rate-review-hm-treasury-response).
- Arrow and Lind (1970) as summarised in [the Arrow-Lind principle](https://en.wikipedia.org/wiki/Arrow%E2%80%93Lind_principle) (secondary source; the paper itself not read).
- Cambridge Judge Business School, [report: stocks have far outperformed over the past 125 years](https://www.jbs.cam.ac.uk/2025/report-stocks-have-far-outperformed-over-the-past-125-years/) (world figures; no UK-specific premium there).
- `results/259c-welfare-check/report.md` and `wfr.py` (259c); register rows I-D1b, I-D8m.
