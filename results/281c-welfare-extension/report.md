# 281c: the WFR extension: CGT with the death uplift, and risk priced per system

Driver `ext.py` (imports `results/259c-welfare-check/wfr.py` and `results/271c-welfare-risk/risk.py` unchanged), files `tables.md` (all tables), `sweep.csv`, `betas.csv`, `flips.csv`, `results.json`. 20,000 paths, 200 paired bootstrap draws, gamma 2, 30 years, cases g0, g11, g21 (mean returns 1.99, 3.15, 4.15%), revenue 1, 2 and 3 times the model level (0.476% of wealth a year). All costs are certainty-equivalent wealth (CEW) against no tax in basis points (negative = worse for the taxpayer). Nothing under `model/`, `wfr.py`, `risk.py` or a paper changed.

## Run ids

Every figure in this report is from the by-hand run of brief 281c at commit 07189e0: `NPY_DISABLE_CPU_FEATURES=X86_V4 python3 -I results/281c-welfare-extension/ext.py --out <dir>` (808 s after stage 0; Python 3.13, numpy 2.5.3, the workflow's pins). The committed files are its output.

Study run on Actions: **47549474117** (commit 07189e0, `welfare-extension study`, started by the `[run]` push, conclusion success; artifact zip sha256 a6235c83...1086e per the upload log). Its log shows the same stage 0 line (six files identical) and the same rate check. I could not download its artifact (the agent network blocks the artifact store; no read workflow was added), so the figures below are from the by-hand run, whose file sha256 are: `tables.md` f19d8b5d, `results.json` 49df1db8, `sweep.csv` d6c3f05a, `betas.csv` b9d76baf, `flips.csv` ae6be904. Comparing them with the artifact is open (a read workflow, or the author downloads it). The earlier run 47547611607 (commit 551639a) failed stage 0 and is superseded; the reason is in section 0.

## Verdict

1. **CGT with the death uplift is not the cheap comparator that 259c's and 271c's "CGT, full deferral" is.** With nothing realised it raises nothing at any rate. With 3% or 10% realised a year it needs a far higher rate for the same revenue (58% and 27% against 18% for 259c's versions, g11, price 0), costs the taxpayer more than the 259c version with the same share realised in every reachable cell at the four head prices (by 6 to 268 bp), and runs out of reach early: at twice the model revenue only the 10% version at g11 and g21, and at three times neither.
2. **Against the flat WDT it changes sign in places.** At the model revenue level and price 0, 259c's CGT 3% was cheaper than the flat WDT by 80 bp (g11) and 198 bp (g21); the uplift version is dearer by 62 bp (g11) and cheaper by only 4 bp (g21). It becomes cheaper than the flat WDT again at higher prices of risk (above 0.36 at g11 for 3% realised, 0.42 for 10%; above 0.13 at g21 for 10%).
3. **Charging each system for its own market risk moves most flip prices against the flat WDT.** Per unit of revenue the flat WDT's receipts load on the market more than most: at the model level only the progressive WDT's load more, and at g11 and g21 also, by 1 to 7%, those of 259c's CGT with little realised. At g11 the flat WDT then keeps its lead over the income tax with carry-forward up to a price of 0.38 (0.50 at one price), the stock tax 0.43 (0.52), the consumption tax 0.21 (0.29), uplift CGT 3% 0.27 (0.36).
4. **At price 0 nothing in part B applies, and the flat WDT is still not the cheapest** (section 3).

The report chooses no price of risk.

## 0. Neutral check (stage 0)

Both programmes were re-run through the driver's import with the new kind installed but not asked for, and their table scripts applied. All six files (259c `tables.md`, `headline.csv`, `sweep.csv`; 271c `tables.md`, `sweep.csv`, `flips.csv`) are identical to the committed ones, 0 differing lines, the commit hash in headers masked.

**This holds only with each file on the numerics path that made it.** 271c's files come from the repo's pinned path (`NPY_DISABLE_CPU_FEATURES=X86_V4`); 259c's from the CPU's own AVX-512 path. The first Actions run (47547611607, commit 551639a) ran both on the pinned path: 259c's csv files then differ in the last digits (largest difference 5.6e-16 in `headline.csv` and `sweep.csv`, measured by hand on the same path) and `tables.md` in three limit-test residuals (1e-16 against 0, 7.11e-15 against 6.22e-15, 2.8e-16 against 1.7e-16); 271c's were identical. The driver stopped there, as the brief orders. Re-running 259c's unchanged script on the CPU's own path reproduced its three files byte for byte, so the driver was changed to run each reference on its own path and run again. On a machine without AVX-512 the driver accepts 259c differences of rounding size only (same text, every number within 1e-12) and labels them "rounding only"; by hand they are "identical".

Other checks (all 0): with a share 1 realised the uplift CGT equals the income tax without offset; with 0 it raises nothing; its first 29 years equal 259c's CGT; the solver's rates equal `risk.one` (271c) for its ten systems at price 0.5; on a rate grid no rate below 99% raises more than 99% does, so "out of reach" is real.

## 1. A: CGT with the death uplift

**Rule.** A share phi of the holding is realised each year pro rata, losses lost (as 259c), for all 30 years; the gain still unrealised at the end is forgiven. HMRC HS282 (2026): no CGT on death, and the heir acquires at market value on the date of death. 259c instead taxes all remaining gain in year 30.

**Reach.** Largest revenue of the uplift tax at any rate up to 99%, as a multiple of the target (price 0):

| revenue level | 3% realised: g0 / g11 / g21 | 10% realised: g0 / g11 / g21 |
|---|---|---|
| 1x | 1.11 / 1.53 / 1.88 | 1.87 / 2.46 / 2.94 |
| 2x | 0.55 / 0.77 / 0.94 | 0.94 / 1.23 / 1.47 |
| 3x | 0.37 / 0.51 / 0.63 | 0.62 / 0.82 / 0.98 |

A value below 1 is "out of reach". With nothing realised: **no revenue at any rate**, in every case.

**At the model revenue level, one price of risk for all** (rate; CEW; rank among all reachable systems, 1 = cheapest; gap to the flat WDT, + = cheaper than flat, [95% paired bootstrap]):

| case, CGT | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| g11, 3%, 259c | 17.7%; -820; 3/12; +80 [+75, +84] | 22.0%; -1011; 2/12; +106 [+101, +111] | 32.1%; -1439; 3/11; +188 [+180, +194] | 71.7%; -2956; 7/10; +958 [+946, +968] |
| g11, 3%, uplift | 58.1%; -962; 6/12; -62 [-66, -57] | 71.7%; -1156; 6/12; -39 [-44, -33] | out of reach | out of reach |
| g11, 10%, 259c | 17.8%; -911; 5/12; -11 [-16, -7] | 22.2%; -1108; 4/12; +10 [+4, +15] | 32.0%; -1521; 4/11; +106 [+98, +113] | 67.7%; -2723; 4/10; +1191 [+1175, +1204] |
| g11, 10%, uplift | 27.4%; -990; 7/12; -90 [-94, -86] | 33.8%; -1185; 8/12; -68 [-73, -62] | 48.2%; -1585; 5/11; +42 [+35, +50] | out of reach |
| g21, 3%, 259c | 13.2%; -814; 2/12; +198 [+195, +201] | 17.5%; -1064; 2/12; +254 [+250, +258] | 28.4%; -1675; 3/12; +389 [+384, +394] | 88.6%; -4471; 8/10; +1346 [+1341, +1352] |
| g21, 3%, uplift | 45.2%; -1008; 6/12; +4 [+1, +8] | 59.0%; -1275; 6/12; +43 [+39, +47] | 95.0%; -1898; 7/12; +166 [+161, +172] | out of reach |
| g21, 10%, 259c | 13.4%; -917; 5/12; +95 [+92, +97] | 17.9%; -1188; 4/12; +130 [+126, +133] | 29.1%; -1814; 5/12; +250 [+245, +255] | 86.7%; -4024; 4/10; +1793 [+1787, +1799] |
| g21, 10%, uplift | 21.3%; -1030; 8/12; -18 [-20, -15] | 27.9%; -1305; 7/12; +13 [+10, +16] | 44.8%; -1924; 8/12; +141 [+136, +146] | out of reach |

Flat WDT rates and CEW for the same cells: g11 16.4%, -900; 20.3%, -1117; 29.6%, -1627; 72.7%, -3914. g21 12.5%, -1012; 16.4%, -1318; 26.2%, -2064; 86.8%, -5817. g0, 2x and 3x: `tables.md`. At g0 the flat WDT leads both uplift versions at the model level up to a price of 0.86 (10%) and wherever the 3% version is reachable.

**Flip price of the flat WDT against the uplift CGT** (one price): g11 1x 0.36 (3%), 0.42 (10%); g11 2x, 10%: flat leads wherever both reach (to 0.2); g21 1x: 3% uplift cheaper than flat at every price at which it reaches (to 0.5), 10% from 0.13; g21 2x, 10%: uplift cheaper wherever it reaches (to 0.3).

**Cheapest system over theta 0 to 1, with the uplift CGT in place of 259c's CGT** (one price):

| case, level | 259c's ten | with the uplift CGT |
|---|---|---|
| g0, 1x | progressive to 0.6; flat 0.7; CGT deferral 0.8 to 0.9; CGT 10% at 1 | progressive to 0.6; flat 0.7 to 0.8; flat with envelope 0.9; uplift 10% at 1 |
| g11, 1x | CGT deferral to 0.5; consumption 0.6 to 0.9; stock at 1 | progressive to 0.3; consumption 0.4 to 0.9; stock at 1 |
| g11, 2x | CGT deferral to 0.4; consumption 0.5 to 0.9; stock at 1 | progressive to 0.1; consumption 0.2 to 0.9; stock at 1 |
| g11, 3x | CGT deferral to 0.4; consumption 0.5 to 0.9; stock at 1 | consumption to 0.9; stock at 1 |
| g21, 1x | CGT deferral to 0.3; consumption 0.4 to 0.9; stock at 1 | progressive at 0; consumption 0.1 to 0.9; stock at 1 |
| g21, 2x and 3x | CGT deferral to 0.3; consumption 0.4 to 0.9; stock at 1 | consumption to 0.9; stock at 1 |

**Why the uplift version is dearer here** (my reading, not tested separately): it must raise the whole sum from realisations inside the 30 years, so tax falls earlier on average than when a large part waits to year 30, and revenue equivalence at a safe 1% with an asset returning 3 to 4% favours late tax (259c's point 5 on timing).

**What this one-life frame cannot show.** Death is only the horizon here, and nothing follows it. In a chain of lives the forgiven gain is never taxed: the heir starts at the uplifted basis, a later sale by the heir is taxed on the rise since the death only, and the heir faces the same forgiveness again. The uplift also gives a reason not to sell before death (lock-in), which would lower the share realised as the rate rises; here phi is fixed, so the rates of 45 to 95% for the 3% version assume holders go on realising 3% a year at those rates. That makes its reach an upper bound and omits the cost of the distorted holding. Inheritance tax, which applies to the same estate, is not modelled. None of this is modelled in this brief.

## 2. B: risk priced per system

**Measure.** x = the present value (at 1%) of a system's net receipts on a path, divided by its mean; y = the present value of the market return, sum of d^t (R_t - 1), divided by its mean; beta = cov(x, y) / var(y), at each system's rate for the revenue target at price 0. Both are per unit of expected value, so all systems raise the same. The **per-system price** is theta x beta / beta of the flat WDT: the flat WDT is priced as in 271c, the others in proportion. It can exceed 1. Sensitivity: y from the untaxed holding's gains, sum of d^t W_{t-1} (R_t - 1).

### (i) Betas at the model revenue level [95%]; ratio to the flat WDT

| system | g0 beta | g11 beta | g21 beta | ratio g0 / g11 / g21 | ratio, untaxed-gains measure |
|---|---|---|---|---|---|
| flat WDT | 1.22 [1.21, 1.22] | 1.39 [1.38, 1.40] | 1.57 [1.56, 1.58] | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| flat WDT, envelope | 0.94 [0.92, 0.95] | 1.27 [1.26, 1.28] | 1.51 [1.50, 1.52] | 0.77 / 0.91 / 0.96 | 0.79 / 0.92 / 0.97 |
| progressive WDT | 1.41 [1.40, 1.42] | 1.76 [1.74, 1.78] | 2.09 [2.07, 2.12] | 1.16 / 1.26 / 1.33 | 1.21 / 1.32 / 1.40 |
| income tax, no offset | 0.57 [0.56, 0.57] | 0.88 [0.87, 0.89] | 1.15 [1.14, 1.16] | 0.47 / 0.63 / 0.73 | 0.47 / 0.63 / 0.73 |
| income tax, carry-forward | 0.90 [0.89, 0.91] | 1.23 [1.22, 1.24] | 1.48 [1.47, 1.49] | 0.74 / 0.89 / 0.94 | 0.76 / 0.89 / 0.94 |
| CGT 259c, full deferral | 1.19 [1.18, 1.21] | 1.48 [1.46, 1.49] | 1.68 [1.67, 1.69] | 0.98 / 1.06 / 1.07 | 1.03 / 1.08 / 1.09 |
| CGT 259c, 3% | 1.13 [1.11, 1.14] | 1.43 [1.42, 1.44] | 1.65 [1.64, 1.66] | 0.93 / 1.03 / 1.05 | 0.97 / 1.05 / 1.07 |
| CGT 259c, 10% | 0.98 [0.97, 0.99] | 1.34 [1.32, 1.35] | 1.59 [1.58, 1.60] | 0.81 / 0.96 / 1.01 | 0.84 / 0.98 / 1.02 |
| stock tax | 0.30 [0.30, 0.31] | 0.50 [0.49, 0.51] | 0.68 [0.67, 0.69] | 0.25 / 0.36 / 0.43 | 0.25 / 0.35 / 0.42 |
| consumption tax | 0.58 [0.57, 0.59] | 0.90 [0.89, 0.91] | 1.19 [1.18, 1.20] | 0.48 / 0.65 / 0.76 | 0.49 / 0.66 / 0.77 |
| CGT uplift, 3% | 0.99 [0.98, 1.00] | 1.28 [1.27, 1.29] | 1.47 [1.46, 1.48] | 0.81 / 0.92 / 0.94 | 0.83 / 0.91 / 0.92 |
| CGT uplift, 10% | 0.92 [0.91, 0.93] | 1.25 [1.24, 1.26] | 1.47 [1.46, 1.48] | 0.76 / 0.90 / 0.94 | 0.77 / 0.90 / 0.93 |

CGT uplift with nothing realised has no receipts and no beta. 2x and 3x, and ratio intervals (half-width at most 0.009 at 1x): `tables.md`, `betas.csv`. The flat WDT's own beta falls with the revenue level (1.39 at 1x, 1.18 at 3x, g11), because a higher tax rate shrinks the holding sooner after good years.

### (ii) Per-system price: ranking at the model revenue level

CEW bp, with the price actually charged in brackets; the cheapest of all twelve in bold. "-" = out of reach.

**g11**

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| flat WDT | -900 (0.00) | -1117 (0.20) | -1627 (0.50) | -3914 (1.00) |
| flat WDT, envelope | -1000 (0.00) | -1187 (0.18) | -1562 (0.45) | -2573 (0.91) |
| progressive WDT | -775 (0.00) | -1111 (0.25) | -2047 (0.63) | - |
| income tax, no offset | -1201 (0.00) | -1294 (0.13) | -1451 (0.32) | -1753 (0.63) |
| income tax, carry-forward | -1022 (0.00) | -1198 (0.18) | -1541 (0.44) | -2421 (0.89) |
| CGT 259c, full deferral | **-767 (0.00)** | **-963 (0.21)** | -1426 (0.53) | -3341 (1.06) |
| CGT 259c, 3% | -820 (0.00) | -1017 (0.21) | -1465 (0.51) | -3098 (1.03) |
| CGT 259c, 10% | -911 (0.00) | -1099 (0.19) | -1488 (0.48) | -2594 (0.96) |
| stock tax | -1411 (0.00) | -1443 (0.07) | -1495 (0.18) | -1584 (0.36) |
| consumption tax | -1038 (0.00) | -1124 (0.13) | **-1269 (0.32)** | **-1557 (0.65)** |
| CGT uplift, 3% | -962 (0.00) | -1139 (0.18) | -1506 (0.46) | - |
| CGT uplift, 10% | -990 (0.00) | -1163 (0.18) | -1506 (0.45) | -2402 (0.90) |

**g21**

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| flat WDT | -1012 (0.00) | -1318 (0.20) | -2064 (0.50) | -5817 (1.00) |
| flat WDT, envelope | -1058 (0.00) | -1344 (0.19) | -1977 (0.48) | -4019 (0.96) |
| progressive WDT | -839 (0.00) | -1363 (0.27) | -3005 (0.67) | - |
| income tax, no offset | -1204 (0.00) | -1370 (0.15) | -1661 (0.37) | -2282 (0.73) |
| income tax, carry-forward | -1076 (0.00) | -1348 (0.19) | -1932 (0.47) | -3726 (0.94) |
| CGT 259c, full deferral | **-745 (0.00)** | **-997 (0.21)** | -1653 (0.54) | -5473 (1.07) |
| CGT 259c, 3% | -814 (0.00) | -1080 (0.21) | -1748 (0.53) | - |
| CGT 259c, 10% | -917 (0.00) | -1192 (0.20) | -1829 (0.51) | -4100 (1.01) |
| stock tax | -1402 (0.00) | -1464 (0.09) | -1561 (0.22) | **-1733 (0.43)** |
| consumption tax | -909 (0.00) | -1043 (0.15) | **-1283 (0.38)** | -1817 (0.76) |
| CGT uplift, 3% | -1008 (0.00) | -1255 (0.19) | -1813 (0.47) | - |
| CGT uplift, 10% | -1030 (0.00) | -1285 (0.19) | -1844 (0.47) | - |

Cheapest over theta 0 to 1, per-system price:

| case, level | 259c's ten | with the uplift CGT |
|---|---|---|
| g0, 1x | progressive to 0.3; flat 0.4 to 0.7; flat with envelope 0.8 to 0.9; income tax with carry-forward at 1 | the same |
| g11, 1x | CGT deferral to 0.3; consumption from 0.4 | progressive to 0.2; consumption from 0.3 |
| g11, 2x | CGT deferral to 0.3; consumption 0.4 to 0.9; stock at 1 | progressive to 0.1; consumption 0.2 to 0.9; stock at 1 |
| g11, 3x | CGT deferral to 0.2; consumption 0.3 to 0.9; stock at 1 | consumption to 0.9; stock at 1 |
| g21, 1x | CGT deferral to 0.2; consumption 0.3 to 0.9; stock at 1 | progressive at 0; consumption 0.1 to 0.9; stock at 1 |

On the untaxed-gains measure the switches at the model level move by 0.1 at most on the grid (more at g0 3x: `tables.md`), but at g11 1x with the uplift CGT the order becomes progressive to 0.1, **flat WDT at 0.2**, consumption from 0.3. At 0.2 in that cell the flat WDT, the consumption tax (gap -8 bp, interval -22 to +4) and uplift CGT 3% (-20) are close; on the market-return measure the progressive WDT leads the flat by 6 bp [3, 9] there.

### (iii) Flip prices of the flat WDT, model revenue level

"leads to x": the flat WDT is cheaper below the price x; "above x": cheaper only above x; "leads" / "behind": cheaper / dearer at every price at which both can raise the revenue (to the price in brackets).

| flat WDT against | g11: one price (271c) | g11: per system | g11: per system, gains measure | g21: one price | g21: per system | g21: gains measure |
|---|---|---|---|---|---|---|
| flat WDT, envelope | leads to 0.52 | leads to 0.40 | leads to 0.41 | leads to 0.42 | leads to 0.32 | leads to 0.33 |
| progressive WDT | above 0.47 | above 0.21 | above 0.18 | above 0.41 | above 0.17 | above 0.15 |
| income tax, no offset | leads to 0.49 | leads to 0.38 | leads to 0.38 | leads to 0.35 | leads to 0.25 | leads to 0.25 |
| income tax, carry-forward | leads to 0.50 | leads to 0.38 | leads to 0.39 | leads to 0.40 | leads to 0.29 | leads to 0.29 |
| CGT 259c, full deferral | behind | behind | behind | behind | behind | behind |
| CGT 259c, 3% | behind | behind | behind | behind | behind (to 0.9) | behind (to 0.9) |
| CGT 259c, 10% | leads to 0.12 | leads to 0.09 | leads to 0.11 | behind | behind | behind |
| stock tax | leads to 0.52 | leads to 0.43 | leads to 0.43 | leads to 0.37 | leads to 0.29 | leads to 0.28 |
| consumption tax | leads to 0.29 | leads to 0.21 | leads to 0.21 | behind | behind | behind |
| CGT uplift, 3% | leads to 0.36 | leads to 0.27 | leads to 0.26 | behind (to 0.5) | behind (to 0.5) | behind (to 0.5) |
| CGT uplift, 10% | leads to 0.42 | leads to 0.32 | leads to 0.32 | leads to 0.13 | leads to 0.08 | leads to 0.08 |

2x and 3x: `tables.md` and `flips.csv`. Against the progressive WDT the per-system price helps the flat WDT: the progressive receipts are the most exposed (beta 1.76 at g11), so the flat WDT becomes cheaper from 0.21 instead of 0.47.

## 3. What a pooled-fund case at price 0 would have to show

The claim, in words: **because the state collects from very many holders through a fund that lasts, the swings in WDT receipts cost taxpayers nothing, so each system may be compared on expected revenue at the safe rate.** To meet it one has to show that (a) the swings that matter are the part shared by all holders (the market), since pooling across holders removes only the rest, and that this shared part costs nothing although it moves with income; (b) the fund can carry the shortfalls over time without calling on taxpayers in bad years, within stated reserve limits and at a counted cost; and (c) the same standard is applied to the receipts the WDT replaces.

Results here and before that bear on it:

- **Pooling cannot help in this model's measure.** One asset: all the risk in every system's receipts is the shared part. Every system that raises money has a positive beta (0.30 to 0.68 for the stock tax, 1.22 to 1.57 for the flat WDT at the model level), and the flat WDT's is among the highest.
- **Arrow-Lind** (271c section 4, secondary source) asks for returns independent of taxpayers' income; 271c judged they are not.
- **A reserve is needed and is not free:** 271c's single-holder reserve for the flat WDT at g11 is 21.1% of wealth (95%), carried at about 70 bp at the central cost. It is an upper bound for a pooled fund; the model's own fund is not run in either brief.
- **Even granted, price 0 does not make the flat WDT cheapest.** At g11 1x it trails 259c's CGT with full deferral (by 133 bp), the progressive WDT (125) and 259c's CGT 3% (80); with the uplift CGT in place of 259c's, only the progressive WDT. At g21 it trails the progressive WDT (173), the consumption tax (103) and, by 4 bp, uplift CGT 3%. At g0 only the progressive WDT is cheaper (67).
- **It leads at price 0** over both income taxes, the stock tax and uplift CGT 10% in all three cases, over the consumption tax at g0 and g11, and over uplift CGT 3% at g0 and g11.
- Not shown by anything here: the fund-level covariance across holders and cohorts, reserve-breach tests, and the covariance of the replaced taxes (OA-20261205-05 and -06).

## 4. Paper 19 and 271c: what holds, changes or falls

Paper 19 (`papers/legacy/19_Taxpayer_Welfare.md`) uses a one-period model that no brief since has re-run; this brief's results are from the 30-year one-asset model. "Falls" and "changes" below are about what the sentence may claim, not a rerun of the paper's calculation. The paper models no death uplift anywhere.

| # | paper 19 text | verdict | what the writing agent can say |
|---|---|---|---|
| P1 | "a controlled baseline with all distortions suppressed shows the flat WDT leading income tax and CGT by 17.4 basis points" (also "The flat WDT leads by 17.4 basis points over income tax and CGT, and by 133.1 basis points over stock wealth and consumption tax.") | changes | The gaps are 1.74 and 13.31 bp (259c). "CGT" there means every gain realised each period, not UK CGT. In the 30-year model: the lead over income and stock taxes keeps its sign at price 0; CGT without uplift is cheaper than the flat WDT at g11 and g21; uplift CGT is dearer at g11 (62 bp at 3% realised) and about equal at g21; the consumption tax is cheaper at g21. |
| P2 | "In the controlled baseline (WFR §3.1), CGT is modelled without a realisation decision — the agent realises all gains each period, making CGT structurally identical to income tax." | holds | As a description of the construction (here too: share 1 realised equals the income tax exactly). Add that it is not UK CGT, which does not tax unrealised gains at death. |
| P3 | "CGT is examined at its idealised best in the baseline and at a realistic calibration in (WFR §4.2)." | changes | Neither has the death uplift. With deferral and uplift CGT raises nothing in this model, so there is no "best" CGT that is both UK law and revenue-equivalent without a stated realisation share. |
| P4 | "Income tax and CGT are welfare-equivalent when the realisation rule is suppressed." (and the two sentences like it in the controlled baseline) | holds | Only as a property of the construction. |
| P5 | "CGT is cheaper at revenue equivalence. The welfare cost arises entirely from the lock-in distortion" | falls for UK CGT | With the uplift the revenue-equivalent rate is higher than the flat WDT's (58% and 27% against 16% at g11), and at equal revenue the uplift CGT differs from the flat WDT without any lock-in. The lock-in figures themselves were not tested. |
| P6 | "No ranking reversal occurs across the full 1%–5% range. The flat WDT leads income tax and CGT at every target in Ver. A" | falls outside the one-period model | 30 years: 259c's CGT deferral is cheaper than the flat WDT from the model level up (g11), and the uplift CGT stops reaching the target between 1.1 and 2.9 times the model level (0.5 to 1.4% of wealth a year). |
| P7 | "The flat WDT achieves the highest CEW of any system in 100% of the 73 historical windows." | changes (scope) | Keep only with "in the one-period model". In the 30-year model at price 0 the progressive WDT is cheaper in every case. Historical windows were not run here. |
| P8 | "contracting the agent's consumption variance below the level of every alternative tax system modelled here at revenue equivalence" | changes (add the other side) | The variance was not recomputed. The risk taken off the taxpayer sits in the state's receipts: per unit of revenue the flat WDT's beta is exceeded at the model level only by the progressive WDT's and, at g11 and g21, slightly by 259c's CGT with little realised. Priced, that lowers the flat WDT's standing (section 2). |
| P9 | "CGT with endogenous portfolio choice imposes a welfare cost of 141–143 basis points at the reference calibration" and "This cost is eliminated by construction under the WDT" | not touched | No portfolio choice here. (259c could not reproduce 141 to 143 bp.) The death uplift would add to the incentive to hold. |

271c, section 4 and verdict:

| # | 271c text | verdict | note |
|---|---|---|---|
| R1 | "A wealth-delta tax's receipts move with asset returns, which are positively correlated with income, so Arrow-Lind gives no licence for price 0" | holds, and wider | Every system's receipts have positive beta, so the argument gives no system price 0. |
| R2 | "the Review's 1% is theta = 1% over the model asset's premium" and "I take the supported range as **about 0.2 to 0.9, centred on 0.5**." | holds | Arithmetic unchanged; not revisited. It now reads as the flat WDT's price; others are scaled by their beta ratio. |
| R3 | "a stream proportional to wealth gains has beta near 1, which pushes the right price up, not down" | changes | Measured for the flat WDT: 1.22, 1.39, 1.57 (g0, g11, g21) against the market return, 0.92 to 0.93 against the untaxed holding's gains. "Near 1" depends on the measure; the direction holds. |
| R4 | "at the central price (0.5) CGT with full deferral is the cheapest at g11 (-1,372 bp against -1,627 for the flat WDT); at 0.9 the consumption tax is." | falls for UK CGT | Holds only for 259c's CGT at one price. With the uplift, full deferral raises nothing; at 0.5 the consumption tax is cheapest (-1,418) and uplift CGT 10% (-1,585) is 42 bp cheaper than the flat WDT. Per system, consumption is cheapest at 0.5 (-1,269; 259c's CGT deferral -1,426; flat -1,627). |
| R5 | "The flat WDT is dominated by CGT with full deferral and by the consumption tax at prices of 0.3 to 0.5 and above in both growth cases" | changes | CGT: true of the no-uplift version (at every price, in fact), not of UK CGT. Consumption tax: dearer than the flat WDT only below 0.29 at g11 (one price) or 0.21 (per system); cheaper at every price at g21. |
| R6 | "it keeps a lead over the income and stock taxes only below roughly 0.4 to 0.5." | changes under per-system prices | Below 0.38 to 0.43 at g11 and 0.25 to 0.29 at g21 (0.50 to 0.52 and 0.35 to 0.40 at one price). |
| R7 | (verdict) "the flat WDT is not the cheapest system for the taxpayer, and neither is the progressive one, unless there is no extra growth" and "never beats CGT with full deferral" | falls at the low end for UK CGT | With the uplift CGT the progressive WDT is cheapest at g11 up to 0.3 (one price) or 0.2 (market-return measure), and on the gains measure the flat WDT is cheapest at 0.2. At g21 neither is cheapest above 0. "Never beats CGT with full deferral" holds only for the no-uplift version. |

## 5. Limits and next step

- One asset, one life, no interim consumption, portfolio choice or avoidance; the realisation share is a parameter, not a choice.
- beta is a linear measure at the price-0 rates, held fixed as the price rises (rates rise, which would lower most betas, as the 2x and 3x rows show). The anchor on the flat WDT is the brief's; anchoring elsewhere moves levels, not the order of the ratios.
- Intervals cover path sampling only.
- **Next step, to brief once 289r is in:** the incremental risk of replacing the six retired taxes (CGT, inheritance tax, stamp duties, council tax, business rates, corporation tax) with the WDT. This report compares whole systems each raising the same sum from one holder; it does not give the change in the state's risk (OA-20261205-06). It was held out of this brief.

## Sources
- HMRC, HS282 *Death, personal representatives and legatees* (2026), as read in `research/notes/OA-20261205-03-wfr-and-uk-cgt-comparison.md`: [HS282](https://www.gov.uk/government/publications/death-personal-representatives-and-legatees-hs282-self-assessment-helpsheet/hs282-death-personal-representatives-and-legatees-2026).
- `results/259c-welfare-check/report.md` (259c), `results/271c-welfare-risk/report.md` (271c), inbox items OA-20261205-03 to -06.
