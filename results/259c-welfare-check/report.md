# 259c: taxpayer welfare comparison rebuilt from first principles

Script `wfr.py` (independent of the legacy code), tables `tables.py` → `tables.md`, `headline.csv`, `sweep.csv`, raw `results.json`. Run: `python3 -I results/259c-welfare-check/wfr.py --out results/259c-welfare-check` (about 135 s, 20,000 paths, 10,000 in the sweep, 200 bootstrap draws), then `python3 -I results/259c-welfare-check/tables.py`. No paper, model or register is touched. All costs below are certainty-equivalent wealth over 30 years against no tax, in basis points (bp), gamma 2, unless stated. Full tables for every case, gamma 1 and 4, the historical block bootstrap, heterogeneity and sensitivities are in `tables.md`.

## 1. The model

**Question.** A representative taxpayer holds one risky asset for N = 30 years from W0 = 1 (three times the threshold W_min). Return R_t is gross real. She has CRRA preferences over terminal wealth (the model's M13), no interim consumption, no portfolio choice. Tax is paid from wealth at the end of each year. Cost (CEW) = CE(W_N under the system) / CE(W_N, no tax) − 1 on the same paths. CE(x) = (E x^(1−γ))^(1/(1−γ)), log-mean for γ = 1.

**Taxed amount.** The accrued gain G_t = W_{t−1}(R_t − 1); a negative T_t is a refund.

| system | rule |
|---|---|
| Flat symmetric WDT | T = τG, refunds at the same rate |
| Flat WDT with the lifetime envelope | refunds capped at net tax paid so far |
| Progressive symmetric WDT | T = λ·τ(W/W_min)·G, 217c logistic-in-ln schedule (k 1, τ0 0.04, τm 0.9); λ scales the schedule |
| Income tax | τ·max(G, 0); a second version carries losses forward |
| CGT | a share φ of the holding is realised each year pro rata, losses lost, all realised at the horizon; φ = 0 (full deferral), 3%, 10% |
| Stock wealth tax | T = σ·W_{t−1} |
| Consumption tax | a terminal levy c·W_N, tax-exclusive |

The CGT realisation *choice* was dropped: with terminal-wealth preferences the holder always defers, so the cost is set by the forced share φ, which is a stated parameter rather than a result.

**Revenue equivalence.** Each system's rate is solved so that the expected present value of net receipts per unit W0 equals Θ(ρ) = ρ·Σ d^t E[W_{t−1}, no tax], ρ being the revenue level as a share of untaxed wealth a year. Three ways of valuing receipts: `rf1` (expected PV at a safe 1%), `rfm` (discounted at the asset's own mean return), `q` (market price: receipts valued as if the paths had mean 1 + rf, welfare on the real paths). A rate above 99% is "out of reach".

**Return processes.** (a) Lognormal, iid, sd 8.22% (register I-D1b). (b) Stationary block bootstrap (mean block 5) of the UK `capital_tr` real return, 1947 to 2019 (mean 5.37%, sd 7.56%), shifted to each case's mean. (c) Heterogeneous: the old paper's four tiers recentred to −4.0, −1.5, +1.5, +4.0 pp, with its wealth (2.9, 7.1, 19.9, 139.6 £m); an equal-wealth variant; five persistent types at sd 5.5 pp (I-W1d).

**Cases.** Mean = GDP growth 1.5704% + growth of payer wealth over GDP (g0 −0.058%, g11 1.1%, g21 2.1%) + the tax drag. Drag = the 217c M2 proxy, the median over paths of the decade mean of M1a over payer wealth, from `results/247c-reinvest/s0_series.npz` (0.751, 0.639, 0.789, 0.414, 0.434, 0.471, 0.275, 0.288, 0.334, 0.363 % a year by decade; mean 0.476). Pre-tax means: g0 1.99%, g11 3.15%, g21 4.15%.

**Limit tests (all pass, `all_pass` True in `tables.md`).** Zero tax gives zero cost (0); the Domar-Musgrave one-period variance relation (1e-16); the flat closed form (7e-15); stock tax equals income tax at deterministic r (1e-15); CGT with φ = 1 equals income tax (0); CGT φ = 0 closed form (0); income tax with carry-forward equals income tax without losses (0); the envelope equals the flat tax without losses (0); logistic k = 0 is constant and the logistic equals `model_v3.core.schedule.tau` (0); the solver misses the revenue target by at most 2.5e-10; the consumption tax costs exactly −c (3e-16).

**Intervals.** Paired path bootstrap (B = 200) of each cost and of the gap to flat WDT, rates solved once on the full sample. They cover path sampling only, not parameter uncertainty.

## 2. Six systems at the model's own revenue level (0.476% of wealth a year)

Lognormal returns, receipts valued at the safe 1% (`rf1`), gamma 2, CEW bp over 30 years [95% interval].

| system | g0 | g11 | g21 |
|---|---|---|---|
| Flat symmetric WDT | −628 [−646, −612] | −900 [−910, −889] | −1012 [−1020, −1004] |
| Flat WDT, envelope | −900 [−910, −890] | −1000 [−1008, −992] | −1058 [−1066, −1051] |
| Progressive symmetric WDT | −562 [−578, −545] | −775 [−786, −764] | −839 [−847, −831] |
| Income tax, no loss offset | −1195 [−1199, −1190] | −1201 [−1205, −1197] | −1204 [−1208, −1201] |
| Income tax, carry-forward | −943 [−953, −935] | −1022 [−1029, −1013] | −1076 [−1083, −1069] |
| CGT, full deferral | −744 [−753, −734] | −767 [−773, −760] | −745 [−749, −741] |
| CGT, 3% realised a year | −787 [−797, −778] | −820 [−827, −813] | −814 [−819, −810] |
| CGT, 10% realised a year | −882 [−890, −874] | −911 [−917, −904] | −917 [−923, −912] |
| Stock wealth tax | −1421 [−1421, −1421] | −1411 [−1411, −1410] | −1402 [−1402, −1401] |
| Consumption tax | −1219 [−1219, −1219] | −1038 [−1038, −1038] | −909 [−909, −909] |

The historical block bootstrap gives the same order with smaller costs for the WDT (g11 flat −800, progressive −683, income −1160, CGT deferral −675, stock −1413, consumption −1016). Gamma 1 and 4 are in `tables.md` (g11 section).

**What this says, and what it does not.**
1. At equal expected revenue with receipts valued at a safe rate, the flat symmetric WDT beats the income tax (by 301 bp at g11, 566 at g0), the stock tax (511) and the consumption tax (138 at g11; it loses by 103 at g21). It loses to CGT with full deferral at g11 and g21 (by 133 and 267 bp) and to the progressive WDT in every case (by 125 at g11).
2. The flat WDT's lead over income tax comes from loss offset: the income tax without offset charges tax on gains only, while the WDT pays refunds. With losses carried forward the gap falls to 122 bp (g11).
3. **The lead disappears when the state's risk is priced.** Symmetric accrual taxation shares risk with the state (sd / mean of the PV of receipts 0.69 for flat WDT against 0.27 for the stock tax; 2.6% of paths have net outflow). Equal *expected* revenue gives that risk-sharing to the taxpayer for nothing. At sd 15% and 22.2% the flat WDT's cost turns positive (+401 and +2,969 bp at the model level): a gain to the taxpayer funded by the state's unpriced risk. Valuing receipts at market price (`q`) the ranking reverses: g11 flat WDT −2,800, progressive −3,059, income −1,586, CGT deferral −2,110, stock −1,402, consumption −1,413 bp; the stock and consumption taxes are cheapest. Discounting at the asset's own mean return (`rfm`) is in between (flat −892, progressive −801, stock −1,400, consumption −1,385, CGT −1,030 at g11).
4. The envelope costs the flat WDT 271, 100 and 46 bp (g0, g11, g21): unlimited symmetric refunds subsidise persistent losers. In the heterogeneous run the "Poor" tier gets +504 bp under the uncapped flat WDT and −42 bp with the envelope.
5. The progressive WDT beating the flat one is partly timing: a rate rising with wealth is back-loaded and compounds less. It is not evidence that progressivity is cheap in risk terms.
6. CGT's cost is driven by the forced realisation share and by how deferred revenue is discounted (φ = 0 to 10% moves g11 from −767 to −911 bp), not by a first-principles number. In the M14-style lock-in test the cost of a realising switch rises with the embedded gain (164 bp at gain share 0.2 up to 764 bp at 0.9, CGT rate 17.7%; 218 to 1,071 bp at 24%), but the holder stays unlocked at sd 15% and 22.2% because the diversification gain is larger.
7. Concentration (heterogeneous tiers, paper wealth, model level; last tier over first, ratio of mean terminal wealth): no tax 493, flat WDT 415, income tax 450, stock 499, consumption 493. The order stock > income > WDT matches the old paper's direction.

## 3. Revenue-level sweep

Grid: 0.5, 1, 1.5, 2, 3, 4, 5, 6 times the model's mean level (0.476%), in `sweep.csv` and `tables.md`, nine case/valuation blocks at gamma 2.

- **Reach.** At g11 the flat WDT reaches about 1.9% of wealth a year (4× the model level) and is "out of reach" at 2% over 30 years at 1% discounting; the progressive WDT is out of reach at 2% too, and at g0 neither reaches 4× (1.9%). Only the envelope, income, CGT and consumption versions reach 2%. The 2% level of the old paper is therefore not available to a wealth-delta tax in the multi-year model; its 33% rate works for one period only.
- **Where the ranking changes** (g11, `rf1`, linear interpolation between grid points): progressive WDT vs CGT full deferral at 0.44% a year (WDT cheaper below); progressive vs CGT 3% at 0.72%; envelope vs consumption at 0.78%; flat WDT vs consumption at 1.15%; progressive vs consumption at 1.41%; income tax with carry-forward vs consumption at 0.62%. At g0 the progressive WDT is cheapest to about 1.0% and then CGT deferral; flat WDT vs CGT deferral flips at 0.94%. At g11 CGT with full deferral is cheapest from the model level up to 5×, and the consumption tax only at 6×.
- **Welfare gaps grow quickly:** at 2× the model level the flat WDT costs 1,961 bp (g11), at 3× 3,271 bp, against 890 bp at 1×. The model is stylised there (one asset, no portfolio response, no avoidance); read the high-revenue rows as direction, not size.
- The `q`-priced sweeps are in `tables.md`; I did not summarise their crossings here.

## 4. The old paper's numbers (papers/legacy/19, 19a), classified

Old code: `model_v1/wfr_core.py` was removed from the tree in commit `11e22e0` (009c); recoverable with `git archive 11e22e0^ model_v1`. **I did not run it** (it needs `wdt_core` and the TOML). The stored `OUTPUTS/WFR/wfr_results.json` (wfr_core_v2, 2026-09-28) is readable and I recomputed from it.

| quoted number | status | note |
|---|---|---|
| Design is one period | differs | The paper's calculation is one period over a 30-state gross-return distribution (2000–2029 scenario), not a 30-year path. This report's model is multi-year. |
| Ver. A table 3.1 cost values (γ 2: WDT −175.39, income −177.13, stock and consumption −188.70 bp; γ 1: −182.03/−182.88; γ 4: −162.17/−165.83); rates 33.404% and 32.067% | matches | Reproduced exactly by an independent recompute from the stored states (mean 5.987%, sd 5.337% net return). |
| Ver. B (two states, R_good 1.1132, R_bad 1.0065): −181.98, −175.25, −161.88 bp, rate 33.404% | matches | Reproduced exactly once the stored mean and sd are used. |
| 17.4 bp (flat WDT lead over income tax and CGT) | differs | The paper's own table gives 0.0174 percentage points = **1.74 bp**; the text is 10 times too large. |
| 133.1 bp (lead over stock and consumption) | differs | The table gives 0.1331 pp = **13.31 bp**; 10 times too large. |
| 141 to 143 bp CGT lock-in | not reproducible | The units are consistent (1.4122 pp). Its parameters (embedded gain share, rate, asset sd) are not stated in the text; my M14-style test gives 164 to 1,071 bp across a grid, so 141 lies below the grid's lowest non-zero case (0.2 gain share). Not reproduced; the old code was not run. |
| Input series "UK equity capital gains, mean 10.45%, sd 8.31%" | differs | In the JST file 10.45% is `capital_tr` **nominal** total return on all capital (sd 8.37% with n−1, 8.31% with ddof 0), not equity and not capital gains. JST UK equity capital gain: nominal mean 8.86%, sd 24.3%; real total return mean 8.26%, sd 22.1%. The distribution the model actually uses is net 5.987% / 5.337%, which is neither. |
| E[T] = 2% of W0 | differs | At the stated mean 10.45% and rate 33.404%, E[T] would be 3.49%, not 2%; the stated 2% implies mean 5.987%. A rate of 19.14% would give 2% at the stated mean. |
| 479× concentration | matches, with a flaw | 479.01 reproduces for no tax with the chronological 2000–2029 path, the paper's δ and W0. The paper's stock and consumption values equal the **no-tax** value (479.0): the stock tax is applied as a proportional scaling that cannot change concentration. An annual stock tax at σ = 1.887% gives 499.5 here. |
| WDT 286–288× and income 320× | not reproducible | I get 229 and 272 with representative rates; the paper's tier-population rates are needed. |
| Ordering WDT < income < stock in cost | matches (qualitatively) | Direction agrees with section 2 point 7 and the cost table at the safe-rate valuation. |

## 5. Savings of people below the threshold (LDW and the household arm)

**What the repo says.**
- LDW opens with "the roughly 99% of the adult population who will never cross the WDT exemption threshold". The register item I-D4b gives the share of adults at or above W_min = £150,000 as **52.4%** (bounds 49.3 to 64.3), so non-payers are about 47.6% (35.7 to 50.7), not 1%. The 99% looks like the old £2m threshold (the old paper's W_min); I have not verified that, and the two cannot both describe the same policy.
- The household arm follows 14 payer lines. **Non-payers have no wealth path, saving rate, pension accrual, housing or age profile in it.** They enter only through M4a/M4b (tax saving by income decile, I-H2a1..10 from WAS round 8). So the arm cannot say whether their savings are too low or too high: it has none to compare.
- Register I-D4c: payers hold 91.5% of wealth (89.7 to 96.4), so non-payers hold about 8.5% (3.6 to 10.3).
- Payer-line saving in the arm: 1.0063% of income to net financial wealth (the non-pension ratio) and 4.83% of income of pension accrual (D.8 over B.6g). 254c found the reinvested yield double counted with these (overlap 34 to 61% of s·y in year 1; corrected s about 70 to 72 for 1.1% growth and 99 to 100 for 2.1%). The correction concerns payer lines only; non-payers carry no reinvestment, so **no double counting arises for them** and nothing in the 254c fix needs revisiting.

**UK evidence (fetched 2026-12-04; not from memory).**

| item | figure | source |
|---|---|---|
| Household saving ratio | 11.1% in Q1 2024; 6.6% in Q2 2022 (low since the pandemic); no annual 2023/24 figure and no split by income in the article | ONS, Households' finances and saving, 2020 to 2024 |
| Median household total wealth | £293,700 with pensions; £181,700 without | ONS, Household total wealth in Great Britain, April 2020 to March 2022 |
| Wealth concentration | wealthiest 1% hold 10% of wealth, the same as the least wealthy 50% together; top 10% start at £1,200,500, bottom 10% end at £16,500 | same |
| Composition | net property 40%, private pension 35%, net financial 14%, physical 10% | same |
| Wealth by age | median £15,200 aged 16 to 24; peak £502,500 aged 65 to 74 | same |
| Home ownership | an overall rate is not in that bulletin; median wealth by tenure £647,400 outright, £404,700 mortgaged, £40,800 renting; 5% of renters have property wealth | same |
| Low-savings households (working-age adults, GB, 2018–20) | no savings: 5% (7% bottom income third); under £1,000: 30% (45% bottom third, 26% middle, 18% top); under three months' income: 51% | Resolution Foundation, *Precautionary tales* |
| Pension participation | 79% of employees in 2021, up from 47% in 2012 (no split by income in the part read) | same |

The ONS round carries a warning: accreditation suspended, telephone collection during COVID-19, changed pension method; pension-inclusive totals are not comparable with earlier releases. The Resolution Foundation figures are for 2018 to 2020 and I read only the first 100,000 of 144,470 characters of the PDF; the middle-tertile figures are read from chart labels.

**Findings.**
1. **Wealth share: consistent.** The arm's implied non-payer wealth share (about 8.5%) is close to the ONS least-wealthy-half share (about 10%). This is not a sign that non-payer savings are too high or low; it shows the threshold choice is coherent with the WAS shape.
2. **Saving: cannot be judged from the arm.** Payer lines save about 1.0% (financial) plus 4.83% (pension) of income, 5.8% together; the ONS household ratio, all households, was 6.6% to 11.1% in 2022–24. The arm's payer total is below that range, but the ONS ratio includes non-payers and pension flows and was unusually volatile, so this is a sign the payer saving may be low, not a finding. For non-payers the evidence is that a large minority hold almost nothing: 30% of working-age adults under £1,000 and 45% in the bottom income third (2018–20). Their saving is therefore probably *low*, not high, and low saving means the tax-bill saving of M4a/M4b matters more to them than any wealth effect.
3. **How non-payers feed the numbers.** (a) The fund's tax base is payer wealth only, so non-payer saving does not enter it directly. It would matter through the number of people who cross W_min as their wealth grows; the arm does not model that, and I did not compute the share crossing over 30 years. (b) The welfare model in this brief is for a payer; non-payers appear nowhere, so the six-system cost ranking says nothing about them. Their gain is M4a/M4b, which does not depend on their own saving.
4. The pension share is large (35% of household wealth); the arm treats pension accrual as a flow to payers only. Whether pension wealth below W_min counts toward the threshold is not stated in what I read; the register's I-D4b uses net household wealth, which in ONS tables includes private pension wealth.

## 6. Weak assumptions

| assumption | how much it moves the headline | brief that would fix it |
|---|---|---|
| Equal *expected* revenue values the state's risk at nothing | At `q` pricing flat WDT −2,800 bp against −900 (g11, model level); ranking reverses (stock and consumption cheapest). At sd 15% the flat WDT gains +401 bp. | New: price risk-sharing explicitly (state risk premium, or revenue stabilisation cost) |
| Revenue level of 2% of W0 a year is reachable | Out of reach for flat/progressive WDT and stock tax over 30 years at 3.15% mean return; model level 0.476%; at 2× the flat cost is 1,961 bp, at 3× 3,271 bp | 260c (receipts needed by the replacement), then rerun the sweep at those levels |
| Unlimited symmetric refunds (no envelope) | 46 to 271 bp (g21 to g0) of the flat WDT's cost; 504 bp gain for a persistently losing type | Fold into the headline: use the envelope variant as the base case |
| CGT cost set by forced realisation φ and discount rate | φ 0 to 10%: 144 bp at g11; discount 0% to asset return: 349 bp at g11 (rf0 −664 to rf_m −1,013) | New: realisation behaviour from data (UK CGT realisation rates), not a parameter |
| Terminal-wealth preferences, one asset, no portfolio or interim consumption | Removes the CGT realisation choice (always defers) and any reallocation; size not measured | New: lifetime consumption-saving model with portfolio choice |
| Path-sampling intervals only | Intervals are 10 to 25 bp wide at g11; parameter uncertainty (sd, mean, horizon) moves cost by hundreds of bp (sd 15%: 1,288 bp for flat; n 10 to 50: −290 to −1,557 bp) | New: parameter-uncertainty intervals from the register bands |
| Old paper series mislabelled and nominal; stated moments (10.45%/8.31%) are not the model's (5.987%/5.337%) | E[T] 3.49% not 2% at the stated moments | Paper-side correction brief (not this one) |
| Old paper headline gaps 10 times too large (17.4 bp is 1.74; 133.1 bp is 13.31) | Factor 10 on the two quoted gaps | Paper-side correction brief (author decides) |
| Old paper's stock-tax concentration equals no tax | 479.0 against 499.5 with a real annual stock tax | Paper-side correction brief |
| LDW "roughly 99%" below the threshold against I-D4b 52.4% | Non-payers 47.6% (35.7 to 50.7) of adults, not 1% | Paper-side correction brief; check against W_min £2m |
| Non-payers have no saving or wealth path in the arm | Not computed; they hold about 8.5% of wealth, a fixed share | New: non-payer wealth and saving paths by age (WAS shares), to test how many cross W_min |
| Progressive schedule beats flat partly by timing | 125 bp at g11 of which the timing share was not separated | New: compare at equal PV of tax-rate profile |
| Payer-line saving (5.8% of income) below the ONS household ratio (6.6 to 11.1%) | Not measured here | A brief on the arm's saving inputs (I-H rows) |
