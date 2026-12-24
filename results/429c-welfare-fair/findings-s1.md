# 429c S1: the WFR checked (findings for the guru)

Figures here are stored figures of 259c (`results/259c-welfare-check/`, commit in its files), 271c and 281c (run 47549474117), or `checks.md` (run 49755706624, 429c, commit d2b123d8). Situation a: g11 (1.1% growth), model level 0.476% of wealth a year, theta 0, unless stated. CEW in bp; negative is worse for the taxpayer.

## Verdict
The stored cells are right as computations. Two things in the method need the guru or the author before the WFR stands as a headline, and one assumption should be said on the page.
1. **281c's per-system price charges a system's market risk twice.** 271c values every system's receipts under one measure (mean return lowered by theta), so a system that moves more with the market already loses more value. 281c then multiplies theta by the system's beta again. Test: at the market price, value of receipts plus value of the taxpayer's terminal wealth must equal the opening wealth. One measure: 0.999 for every system. Per system: 1.07 (income tax with carry-forward), 0.96 (CGT, full deferral), 1.46 (stock tax), 1.25 (consumption tax). 281c's verdict 3 ("charging each system for its own market risk moves most flip prices against the flat WDT") does not stand on this test. 429c uses one price for every system.
2. **The CGT basis after a partial realisation is overstated** (259c, carried into 281c): the rule is (1 - phi) B + phi (Wg - T); cash reinvestment gives (1 - phi) B + phi Wg - T. Full deferral and the income tax are unaffected. At theta 0 the revenue-equivalent rate falls (uplift 3%: 58% to 51%) and CEW moves by -1 to +5 bp; at theta 0.5 by +3 to +8 bp. No ordering against the flat WDT changes in these cells; the narrowest gap is CGT 10% at theta 0 (11 bp before, about 8 after). The earlier drivers are unchanged, as the brief orders.
3. **Theta 0 is "no risk charged to anyone", not "no system favoured".** Without a charge, a system that hands more of its risk to the state gives that insurance away free, and the flat WDT hands over more than most. At theta 0 the flat WDT goes from -887 to +401 (a gain) when the return sd goes from 8.22% to 15% (259c sensitivity). The headline should say this beside the number.

## (a) Cells re-derived
15 stored cells (flat WDT, income tax with carry-forward, CGT full deferral and 3%, CGT with death uplift, stock tax, consumption tax; theta 0 and 0.5, one price and per system) agree within 0.01 bp (1e-6): `checks.md`. The uplift CGT with nothing realised raises nothing.

## (b) Each rule against its real counterpart
| system | what is computed | what differs in the real tax | which way it leans |
|---|---|---|---|
| flat WDT | one rate on every year's gain, refunds at the same rate | the design has a threshold, a rising schedule and the lifetime envelope | refunds without a cap favour persistent low-return holders |
| WDT, envelope | refunds capped at net tax paid | closest to the design among the flat versions; no threshold | against the WDT by 46 to 271 bp relative to uncapped |
| progressive WDT | the 217c logistic schedule, scaled to the target | the scale factor is solved, so it is not the designed rates | partly a timing gain (259c point 5) |
| income tax | annual tax on the gain, without or with loss carry-forward | the UK does not tax unrealised gains as income | a construct, not UK law |
| CGT, realised at year 30 | share phi realised a year, all the rest at year 30 | UK CGT forgives gains held until death (281c adds this); **losses are lost here, UK CGT carries capital losses forward** | lost losses favour the WDT; the year-30 charge counts against CGT relative to UK law |
| CGT, death uplift | the same, the remaining gain forgiven | needs a chosen realisation share; no lock-in, no inheritance tax; losses lost as above | fixed phi at 50 to 100% rates overstates its reach |
| stock tax | sigma on opening wealth each year | thresholds, valuation, exemptions absent | none measured |
| consumption tax | one levy on terminal wealth | VAT is paid through life and not on bequests | late collection favours it at a low safe rate |

## (c) Assumptions that decide the ranking (flat WDT against the rivals)
| assumption | favours | evidence (259c sensitivity unless stated) |
|---|---|---|
| theta 0 (state risk free) | WDT | theta 0.5: flat -1627, CGT deferral -1372, consumption -1418 (271c) |
| return sd 8.22% | a higher sd favours the WDT at theta 0 | sd 15%: flat +401, CGT deferral -340, stock -1451 |
| historical block bootstrap instead of lognormal | same order, WDT less costly | flat -800, CGT deferral -675, stock -1413 |
| gamma 2 | gamma 1 favours CGT deferral, gamma 4 the WDT | flat against CGT deferral: -241, -133, +84 at gamma 1, 2, 4 |
| horizon 30 | longer favours CGT over the WDT, and the WDT over the stock tax | flat against CGT deferral at 10, 30, 50 years: +16, -133, -436 |
| safe rate 1% for receipts | a higher rate favours the WDT (late tax needs a higher rate) | at the asset's mean: flat -880, CGT deferral -1013, consumption -1376 |
| receipts valued at the fund's return, not 1% (429c run) | WDT | at 4.74%, a, model: flat WDT -887, year-30 capital gains -1308, consumption -1745 |
| revenue level 0.476% | a low level favours the WDT against consumption | flat against consumption flips at 1.15% of wealth a year |
| no portfolio choice | CGT (lock-in not costed); effect on the WDT unknown | not measured |
| no interim consumption | CGT deferral (nothing forces a sale but phi) | not measured |
| one taxpayer, one asset, start at 3 times the threshold | depends on the holder: the uncapped WDT favours a persistent loser | 259c: poor tier +504 uncapped, -42 with the envelope |

## (d) The paper's figures against the study (no paper edited)
- Gaps of 17.4 and 133.1 bp: the paper's own table gives 1.74 and 13.31 bp. Ten times too large.
- 479 times concentration under a stock or consumption tax: it reproduces for **no tax**; the paper's stock tax does not change concentration by construction. A real annual stock tax gives 499.5 on the same path; in the 30-year model: no tax 493, flat WDT 415, income tax 450, stock 499, consumption 493.
- LDW "roughly 99%" below the threshold: the register (I-D4b) puts 52.4% of adults at or above £150,000, so about 47.6% are below.

## (e) The revenue levels
- The 31.5% of GDP is not an input of the WFR. It is 268c's year-100 median in situation b (2.97 x income tax of 10.6% of GDP), and the current pack puts the nine taxes at 30.958% (389c). The WFR equates revenue as a share of the taxpayer's wealth.
- 0.476% is the median realised net WDT over payer wealth in one 217c run. The council medians are 0.764% (a) and 1.194% (b), from 268c, before the 389c rebase.
- The study shows both levels. The council level is the one aligned with run 10's situations; both council figures should be recomputed after run 10. A single representative holder at a median rate is not the distribution of rates payers face.
