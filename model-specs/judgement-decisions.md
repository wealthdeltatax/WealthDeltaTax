# Judgement-row decisions (gate check G3)

Status: **all pending.** One line per register row flagged `(J)` in `model-specs/inputs.md` (108 today, 115 with the seven fund-design rows of brief 207c, 119 with the four waterfall rows of brief 213c, 125 with the six replacement-rule rows of brief 208c, 130 with I-D15a to I-D15e of brief 209c; the guru reconciled the register's prose count of 84 with the 70 flags on 2026-11-17: 17 rows listed in the prose were not flagged and are now flagged, and the three bracketed rows I-H2a8 to I-H2a10 of brief 028r were added; I-D1a, I-D1b and I-D1b2 were added with the level 2 return bands of 036r on 2026-11-18; I-D13a to I-D13e were added with the route mix of 068g on 2026-11-19; I-D4h was added with 069r on 2026-11-19; I-D9i to I-D9k were added with 337r on 2026-12-09; I-D4a was flagged with 355c on 2026-12-10, when its central was recomputed from the pack). The gate (`order.md` section 4.1, G3) is true when the set of ids below equals the set of `(J)` rows and every decision cell reads `accepted`, `fixed at <value>` or `replaced by <row id>` with a date. The author decides; the guru records.

| ID | Input | Low | Central | High | Decision | Date |
|---|---|---|---|---|---|---|
| I-D10b | Rise in dwelling and land value if council tax is retired, full capitalisation (metric S1; | 19.4 | 24.2 | 26.7 | pending |  |
| I-D10c | Share of a cut in stamp duty that ends up in the pre-tax house price (metric S1; M2, M4) | 0 | 40 | 100 | pending |  |
| I-D13a | Share of initial wealth value held on Route A, no declaration (D13; kernel route mix, M1a, | 48 | 50 | 53 | pending |  |
| I-D13b | Share of initial wealth value held on Route B, payment from the asset (D13; kernel route m | 25 | 25 | 25 | pending |  |
| I-D13c | Share of initial wealth value held on Route C, self-declared and verified later (D13; kern | 5 | 8 | 10 | pending |  |
| I-D13d | Share of initial wealth value held on Route D, auction on the declared value (D13; kernel  | 17 | 17 | 17 | pending |  |
| I-D13e | Route B payment mode (D13; kernel, M2b, M2c) | sale | sale | sale | pending |  |
| I-D14a | Verification hazard, Route C: yearly chance a self-declared Route C asset is verified (D14 | 0 | 5 | 10 | pending |  |
| I-D14b | Corrective-auction hazard, Route D: yearly chance a Route D asset is re-auctioned at the t | 0 | 5 | 10 | pending |  |
| I-D14c | Consumption share of net worth each year, `c` (D14; kernel `grow_and_consume`, M1a, M2, M7, M7c, M7d) | 0.5 | 3.5 | 5 | pending |  |
| I-D14d | Trailing years in the mean refund `A`, `a_window` (D14; reserve rule, P1, P3) | 3 | 5 | 10 | pending |  |
| I-D14e | Years after the long reserve fills over which coverage is measured, `horizon` (D14; reserv | 5 | 10 | 15 | pending |  |
| I-D14f | Share of the fund held in the safe asset, `safe_share` (D14; fund, M1c) | 0 | 0 | 100 | pending |  |
| I-D14g | Reference year of the expenditure-to-GDP ratio used for reserve coverage, `exp_ref_year` ( | 2019 | 2019 | 2019 | pending |  |
| I-D14h | Reference entry wealth of a declaring holder, `V0` (D14; M7, O7, OD1: one Route C line) | 20 | 20 | 20 | pending |  |
| I-D15a | Elasticity of capital gains tax receipts to household wealth over GDP (D15; retired-tax switch, M1d, M1e) | 0 | 0.5 | 1 | pending |  |
| I-D15b | Elasticity of inheritance tax receipts to household wealth over GDP (D15; retired-tax switch, M1d, M1e) | 0 | 0.5 | 1 | pending |  |
| I-D15c | Elasticity of stamp duties receipts to household wealth over GDP (D15; retired-tax switch, M1d, M1e) | 0 | 0.5 | 1 | pending |  |
| I-D15d | Elasticity of income tax receipts to household wealth over GDP (D15; retired-tax switch, M1d, M1e) | 0 | 0.5 | 1 | pending |  |
| I-D15e | Elasticity of National Insurance receipts to household wealth over GDP (D15; retired-tax switch, M1d, M1e) | 0 | 0.5 | 1 | pending |  |
| I-D1a | Mean real total return on wealth, **arithmetic**, level 2 (g; M1a identity, P3) | 3.41 | 4.74 | 6.07 | pending |  |
| I-D1b | Standard deviation of annual real total return, marginal, level 2 | 7.47 | 8.22 | 8.96 | pending |  |
| I-D1b2 | Lag-1 autocorrelation of the annual real return, level 2 | 0.19 | 0.30 | 0.42 | pending |  |
| I-D1h | Scenario range, real return on pension wealth, `r_pension` (household step; no held series | 3.44 | 5.20 | 6.96 | pending |  |
| I-D1i | Scenario range, real return on net financial wealth, `r_financial` (household step; no hel | 3.44 | 5.20 | 6.96 | pending |  |
| I-D1j | Scenario assumption, real return on physical wealth (contents and vehicles), `r_physical` | 0 | 0 | 0 | pending |  |
| I-D1k | Scenario range, pension accrual, aggregate, ONS basis: pension adjustment D.8 over househo | 3.01 | 4.83 | 9.74 | pending |  |
| I-D1l | Scenario ceiling, pension wealth held by a tail line (D10a, D10b, RL3, RL2, RL1), an absol | not found | 0.386 | not found | pending |  |
| I-D1m | Scenario range, real annual interest rate on deferred WDT lien balances, `r_def` (househol | 0.00 | 2.00 | 3.00 | pending |  |
| I-D1n | Scenario switch, pension valuation basis: multiplier on the opening pension stock, IFS gil | 1.00 | 1.96 | 2.02 | pending |  |
| I-D1o | Scenario range, real holding gain on property (housing), `PROPERTY_GAIN` (household arm; t | -0.0995 | 1.6455 | 3.2454 | pending |  |
| I-D1p | Scenario axis, the fund's return setting, `fund_return` (household arm; the switch of brie | safe | none (scenario axis) | market | pending |  |
| I-D4a | Household wealth to GDP, total wealth incl. private pensions (ω numerator; M1a, M2) | 5.80 | 6.14 | 7.5 | fixed at 6.14 | 2026-12-10 |
| I-D4b | Share of adults at or above W_min = £150,000 (half of £300,000 median house price; M2b, ω) | 49.3 | 52.4 | 64.3 | pending |  |
| I-D4c | Share of total wealth held by those adults (ω; M1a, M2) | 89.7 | 91.5 | 96.4 | pending |  |
| I-D4e | Wealth missing from WAS at the top, as % of WAS total (ω, tail add-on) | 0.0 | 5.0 | 5.6 | pending |  |
| I-D4h | Adults per household, all households, Great Britain (M2b, ω) | 1.77 | 1.93 | 1.93 | pending |  |
| I-D4i | Pareto alpha splitting the named Rich List tier (tail construction; M1a, M2) | 1.2 | 1.5 | 2.0 | pending |  |
| I-D4j | Number of entries in the Rich List used for the named tier (tail construction; M1a) | 350 | 350 | 350 | pending |  |
| I-D4k | First cut of the named tier, as a share of its members (tail construction; M1a) | 1 | 1 | 1 | pending |  |
| I-D4l | Second cut of the named tier, as a share of its members (tail construction; M1a) | 10 | 10 | 10 | pending |  |
| I-D5a | Loss of taxable base to all behavioural responses at a 1% annual wealth tax, after 4 to 8  | 7 | 12 | 17 | pending |  |
| I-D5b | Part of the response that is avoidance or under-reporting (D5; shifts declared alpha, M1a) | 3.5 | 6.0 | 8.5 | pending |  |
| I-D5c | Share of affected people leaving UK tax residence after a targeted tax rise (D5; ω, M7) | 0 | 6 | 11 | pending |  |
| I-D5d | Understatement of assessed value for assets with discretionary valuation, such as private  | 0 | 11 | 22 | pending |  |
| I-D6b | Share of business rates receipts borne by the top income decile (D6; M1d, M4) | 23.2 | 23.7 | 23.7 | pending |  |
| I-D6c | Share of corporation tax receipts borne by the top income decile (D6; M1d, M4) | 22.7 | 25.2 | 25.7 | pending |  |
| I-D6d | Share of capital gains tax receipts borne by the top income decile (D6; M1d, M4) | 52.0 | 55.0 | 55.0 | pending |  |
| I-D6e | Share of inheritance tax receipts borne by the top income decile (D6; M1d, M4) | 25.0 | 28.5 | 30.4 | pending |  |
| I-D6f | Share of stamp duties on property receipts borne by the top income decile (D6; M1d, M4) | 21.8 | 21.8 | 28.2 | pending |  |
| I-D6g | Share of stamp taxes on shares receipts borne by the top income decile (D6; M1d, M4) | 21.8 | 25.0 | 28.5 | pending |  |
| I-D6i | Share of business rates receipts borne by the bottom five income deciles (D6; M1d, M4) | 29.8 | 30.6 | 32.4 | pending |  |
| I-D6j | Share of corporation tax receipts borne by the bottom five income deciles (D6; M1d, M4) | 28.5 | 29.5 | 33.9 | pending |  |
| I-D6k | Share of capital gains tax receipts borne by the bottom five income deciles (D6; M1d, M4) | 2.5 | 3.3 | 4.9 | pending |  |
| I-D6l | Share of inheritance tax receipts borne by the bottom five income deciles (D6; M1d, M4) | 33.3 | 34.5 | 40.4 | pending |  |
| I-D6m | Share of stamp duties on property receipts borne by the bottom five income deciles (D6; M1 | 24.5 | 36.0 | 36.0 | pending |  |
| I-D6n | Share of stamp taxes on shares receipts borne by the bottom five income deciles (D6; M1d,  | 33.3 | 33.3 | 36.0 | pending |  |
| I-D7a | Corporate levy yield, v2 (M1b) | 2.77 | 2.82 | 2.88 | pending |  |
| I-D7f | Share of the listed companies' market-cap gain held inside the UK household base (`s_in`; corporate levy) | 11.6 | 30 | 41.2 | pending |  |
| I-D7g | Rate on attributed foreign holders (`tau_f`; corporate levy, `tranche`) | 4 | 15 | 70 | pending |  |
| I-D7h | Ratio `tau_h / tau_f` (corporate levy, `tranche`) | 1 | 2 | 6 | pending |  |
| I-D7i | Share of foreign holdings attributed (`a`; corporate levy, `tranche`) | 0 | 50 | 100 | pending |  |
| I-D9a | Mean gross household income, wealth D4 to 5 (M2b, M2c) | 40,200 | 50,300 | 60,400 | pending |  |
| I-D9b | Mean gross household income, wealth D6 to 7 | 50,400 | 63,000 | 75,600 | pending |  |
| I-D9c | Mean gross household income, wealth D8 to 9 | 57,200 | 71,500 | 85,800 | pending |  |
| I-D9d | Mean gross household income, wealth D10 | 57,100 | 71,400 | 85,700 | pending |  |
| I-D9i | Mean gross household income, wealth D1 (lowest decile, below about £17,100) | 20,400 | 25,500 | 41,600 | pending |  |
| I-D9j | Same, wealth D2 (about £17,100 to £45,800) | 24,800 | 31,000 | 44,100 | pending |  |
| I-D9k | Same, wealth D3 (about £45,800 to £104,300) | 30,000 | 37,500 | 47,100 | pending |  |
| I-D8d | Reserve unit option (D8; fund design 207c) | 1 | 2 | 3 | pending |  |
| I-D8e | Window `w` of the reserve unit `A` (D8; fund design 207c) | 3 | 5 | 10 | pending |  |
| I-D8f | Short reserve multiple `s` (D8; fund design 207c) | 0.5 | 3 | 6 | pending |  |
| I-D8g | Short reserve multiple `s_b` of the largest refund in 10 years (D8; 207c) | 1 | 1.5 | 2 | pending |  |
| I-D8h | Long reserve multiple `l` (D8; fund design 207c) | 3 | 3 | 3 | pending |  |
| I-D8i | Smoothing window `q` of the long-reserve level (D8; 207c) | 1 | 3 | 5 | pending |  |
| I-D8j | Cap ratchet `delta` (D8; fund design 207c) | 0.05 | 1 | 1 | pending |  |
| I-D8k | Fund waterfall switch (D8; 213c) | 0 | 0 | 1 | pending |  |
| I-D8l | L multiple `n` of the revenue already replaced in the long-reserve target L* = max(l A, n (D + Delta)) (D8; 213c) | 0 | 0 | 5 | pending |  |
| I-D8m | Fund running cost `o`, basis points of fund assets a year (D8; 213c, 219c) | 5 | 20 | 55 | pending |  |
| I-D8n | Cap flag: the cap S* + L* binds and the surplus is released (D8; 213c) | 0 | 1 | 1 | pending |  |
| I-D8o | Replacement step `x`, share of the original a year (D8; 208c) | 0.01 | 0.05 | 0.1 | pending |  |
| I-D8p | Council multiplier `m` of the phase-two taxes (D8; 208c) | 0 | 0.1 | 1 | pending |  |
| I-D8q | Pause level `p`: cut paused when L at year end is below `p L*` (D8; 208c) | 0.5 | 0.75 | 1 | pending |  |
| I-D8r | Phase threshold `theta` (D8; 208c) | 0.9 | 1 | 1 | pending |  |
| I-D8s | Extra-cut case, 0 E0, 1 E1, 2 E2, 3 E3 (D8; 208c) | 0 | 1 | 3 | pending |  |
| I-D8t | Phase rule, 1 sequential, 2 simultaneous (D8; 208c) | 1 | 1 | 2 | pending |  |
| I-H2a10 | Share of households in income decile 10 (highest) with total wealth below W_min = £150,000 | 0.0 | 11.7 | 25.0 | pending |  |
| I-H2a8 | Share of households in income decile 8 with total wealth below W_min = £150,000, the non-p | 0.0 | 29.8 | 32.8 | pending |  |
| I-H2a9 | Share of households in income decile 9 with total wealth below W_min = £150,000, the non-p | 0.0 | 22.6 | 25.7 | pending |  |
| I-H3a | Average gross income, equivalised disposable income quintile bottom, FYE 2023 (016g M-5) | 23,179 | 23,296 | 23,412 | pending |  |
| I-H3b | Average gross income, equivalised disposable income quintile 2nd, FYE 2023 (016g M-5) | 38,470 | 38,663 | 38,857 | pending |  |
| I-H3c | Average gross income, equivalised disposable income quintile 3rd, FYE 2023 (016g M-5) | 52,927 | 53,193 | 53,459 | pending |  |
| I-H3d | Average gross income, equivalised disposable income quintile 4th, FYE 2023 (016g M-5) | 73,330 | 73,698 | 74,067 | pending |  |
| I-H3e | Average gross income, equivalised disposable income quintile top, FYE 2023 (016g M-5) | 140,644 | 141,350 | 142,057 | pending |  |
| I-H3i | Median hourly pay, care workers, England independent sector, Dec 2025 (016g M-5) | 12.60 | 12.71 | 16.11 | pending |  |
| I-H3j | Annual gross pay, care worker at the hourly medians above, full time (016g M-5) | 24,570 | 24,785 | 31,415 | pending |  |
| I-H4a | Income tax paid by additional-rate taxpayers per £ of wealth, D10 and wider (016g M-4) | 1.26 | 1.87 | 2.93 | pending |  |
| I-H4d | VAT paid by the top income quintile per £ of top-quintile household wealth (016g M-4) | 0.2 | 0.24 | 0.3 | pending |  |
| I-M5c | Zucman global minimum tax, revenue at the US$1bn threshold (M5) | 200 | 225 | 250 | pending |  |
| I-M5g | UK 2% minimum tax, income tax already paid as a share of wealth, the credit (M5, M6 compar | 0.1 | 0.2 | 0.5 | pending |  |
| I-M5n | Independent yield of a 1% annual wealth tax, before behavioural response (cross-check on I | 10 | 10 | 33 | pending |  |
| I-M6a | IHT liability over the wealth of adults at or above W_min (M6) | 0.051 | 0.057 | 0.058 | pending |  |
| I-M6b | IHT liability over wealth decile D10 (M6) | 0.098 | 0.112 | 0.127 | pending |  |
| I-M6c | IHT liability over wealth deciles D8 to 9 (M6) | 0.0 | 0.019 | 0.036 | pending |  |
| I-M6d | IHT liability over wealth deciles D4 to 7 (M6) | 0 | 0 | 0 | pending |  |
| I-M6h | CGT liability over the wealth of adults at or above W_min (M6) | 0.093 | 0.146 | 0.199 | pending |  |
| I-M6i | CGT liability over wealth decile D10 (M6) | 0.099 | 0.238 | 0.438 | pending |  |
| I-M6k | CGT liability, UK, all payers (M6, M8 base) | 12.1 | 18.2 | 24.2 | pending |  |
| I-M8c | CGT reform in full: aligned rates plus no uplift (M8 specification) | 10 | 12.3 | 14.3 | pending |  |
| I-M8d | Proportional property tax, rate on property value, replacing council tax and stamp duty (M | 0.44 | 0.71 | 0.81 | pending |  |
| I-T2c | Taxable dividends plus interest over aggregate net financial wealth, 2023-24 income over 2 | 4.7 | 4.7 | 4.7 | pending |  |
| I-T2d | Share of taxable investment income received by wealth decile 10 (014g 5) | 56 | 70 | 90 | pending |  |
| I-T2e | Income tax on investment income in wealth decile 10 as % of its net financial wealth (014g | 1.68 | 2.36 | 3.42 | pending |  |
| I-T4e | Accrued (unrealised) gain as a share of the market value of gain-bearing assets (014g 6) | 20 | 35 | 50 | pending |  |
| I-T4f | Accrued gains in wealth decile 10 (014g 6) | 636 | 1,113 | 1,591 | pending |  |
| I-T5e | Annual realised gains over total gain-bearing wealth, all households (014g 7) | 0.9 | 1.7 | 1.7 | pending |  |
| I-T5f | Annual realised gains over D10 gain-bearing wealth (014g 7) | 1.1 | 2.1 | 2.2 | pending |  |
| I-T6m | Adult ISA holdings as % of total household wealth (014g 8: ISA exempt class) | 6.7 | 7.0 | 7.7 | pending |  |
| I-W1b | Return to net worth, top 0.1% against the 75th percentile, 2004 to 2015 (014g 1) | 4.5 | 4.5 | 4.5 | pending |  |
| I-W1c | UK portfolio-implied financial return, top wealth decile minus the bottom deciles (014g 1) | 1.8 | 1.9 | 2.0 | pending |  |
| I-W1d | Standard deviation of the persistent individual component of the return to net worth (015g | 5 | 5.5 | 6 | pending |  |
| I-W2b | Slope of a child's return fixed effect on the parent's (015g; persistence across generatio | 0.127 | 0.13 | 0.136 | pending |  |
| I-W2c | Slope of the return percentile of children on fathers', net worth and financial wealth (01 | 0.12 | 0.14 | 0.16 | pending |  |
| I-W3a | Net (active) saving rate by wealth, flat from about the 20th percentile upward (014g 2; OH | 6 | 7 | 8 | pending |  |
| I-W3c | UK: share of the change in family financial wealth that is net saving, the rest being asse | 7 | 15 | 24 | pending |  |
| I-W4c | UK: four-year rank correlation of wealth, 2016-18 to 2020-22 (014g 2) | 74 | 75.5 | 77 | pending |  |
| I-W5a | Top 10% share of household total wealth, Round 8, households basis (014g 3; OH1a start) | 40.1 | 40.7 | 43.9 | pending |  |
| I-W5b | Top 1% share of total wealth, Round 8, Pareto-implied on a household basis (014g 3; OH1a s | 10.5 | 13.0 | 13.3 | pending |  |
| I-W6a1 | Share of households with wealth of at least £150,000, Round 8 (016g M-1; OB1) | 62.9 | 63.7 | 63.7 | pending |  |
| I-W6a2 | Share of total wealth held by households with at least £150,000, Round 8 (016g M-1; OB1) | 95.2 | 95.2 | 95.2 | pending |  |
| I-W6b1 | Share of households with wealth of at least £250,000, Round 8 (016g M-1; OB1) | 53.1 | 53.8 | 53.8 | pending |  |
| I-W6b2 | Share of total wealth held by households with at least £250,000, Round 8 (016g M-1; OB1) | 91.4 | 91.4 | 91.4 | pending |  |
| I-W6c1 | Share of households with wealth of at least £500,000, Round 8 (016g M-1; OB1) | 33.8 | 34.2 | 34.2 | pending |  |
| I-W6c2 | Share of total wealth held by households with at least £500,000, Round 8 (016g M-1; OB1) | 76.6 | 76.6 | 76.6 | pending |  |
| I-W6d1 | Share of households with wealth of at least £1,000,000, Round 8 (016g M-1; OB1) | 14.1 | 14.1 | 15.0 | pending |  |
| I-W6d2 | Share of total wealth held by households with at least £1,000,000, Round 8 (016g M-1; OB1) | 48.9 | 48.9 | 48.9 | pending |  |
| I-W6e1 | Share of households with wealth of at least £2,000,000, Round 8 (016g M-1; OB1) | 2.92 | 3.45 | 3.51 | pending |  |
| I-W6e2 | Share of total wealth held by households with at least £2,000,000, Round 8 (016g M-1; OB1) | 19.7 | 24.9 | 25.5 | pending |  |
| I-W6f1 | Share of households with wealth of at least £5,000,000, Round 8 (016g M-1; OB1) | 0.31 | 0.5 | 0.52 | pending |  |
| I-W6f2 | Share of total wealth held by households with at least £5,000,000, Round 8 (016g M-1; OB1) | 5.3 | 9.0 | 9.5 | pending |  |
| I-W6g1 | Share of households with wealth of at least £10,000,000, Round 8 (016g M-1; OB1) | 0.06 | 0.12 | 0.12 | pending |  |
| I-W6g2 | Share of total wealth held by households with at least £10,000,000, Round 8 (016g M-1; OB1 | 1.9 | 4.2 | 4.5 | pending |  |
| I-W8a | UK: annual probability that a top-decile adult falls out of the top decile (016g M-2) | 7.8 | 10.6 | 13.4 | pending |  |
| I-W8b | UK: annual probability that a family in the bottom half moves into the top half (016g M-2) | 3.3 | 3.6 | 3.8 | pending |  |
| I-W9a | Excess mass of reported wealth just below the wealth tax notch, as a multiple of the count | 4.3 | 4.6 | 4.9 | pending |  |
| I-W9b | Elasticity of reported wealth with respect to the net-of-tax rate (016g M-3; OD1, I-D5a cr | 0.6 | 1.3 | 2.0 | pending |  |
| I-W9e | Switzerland: share of the rise in reported taxable wealth after a one point cut in the can | 55 | 55 | 55 | pending |  |
