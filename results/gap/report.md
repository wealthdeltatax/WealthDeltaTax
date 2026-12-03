# 252c: why 237c and 247c give different boundaries at the same wealth growth

Analysis only; nothing under `model/` changed. Driver `gap.py` (about 9 minutes on 2 cores, run in the session), tables `tables.py`. Household arm, `median_mid`, 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, E0, x 1 to 10% (the brief's 1, 2, 3, 5, 10 are among them). **One seed and 200 paths: a boundary difference under about 0.3 x, or a success difference under about 5 points, is inside the noise.** Numbers: `summary.csv`, `gap_shares.csv`, `composition.json`, `factors_by_decade.csv`, `factor_gap_by_decade.csv`, `who.csv`, `clock.csv`, `wealth_by_decade.csv`, `reproduction.json`, `<case>.json`.

## Answer
- **The gap is a class effect, and nothing else.** 237c and 247c differ in one thing: 237c adds the extra gain to all four classes (flat pp, every line, every year), 247c to net financial and pension only. Matched on realised growth (1.07% a year), the boundary is **5.04 (all classes) against 3.21 (net financial and pension)**: a gap of 1.83 x, 23 points of political success at x 5% (75.5% against 52.5%). Who gets the gain and when it arrives are the same in both studies (everyone, constant), so those hypotheses explain 0 of this gap; they do change the level of either number (below).
- **Within the class effect, property raises the boundary and pension lowers it.** Single-class cases, each matched to 1.07%: property 6.79, physical 3.89, net financial 3.64, pension 2.75. Weighting those by the pounds each class gets in each study reproduces both boundaries to within 0.25 x (4.79 against 5.04; 3.07 against 3.21), so the gap is placed by class: property +2.97 x, physical +0.42, net financial −0.71, pension −0.96 of the 1.72 x the linear mix gives (the rest, 0.11 x or 6%, is the interaction). In words: removing the property and physical pounds (55% of the all-class extra pounds) removes the part that helps, and what is left is weighted to pension (64% of the extra pounds in 247c, 29% in 237c).
- **The factor that carries it is F4, the net settlement.** M1a = F1 x F2 x F3 x F4 (235c). With growth matched, F1 (payer wealth over GDP), F2 and F3 differ by 7%, 13% and 11% in decade 10 and in the opposite direction. In decade 10 the ratio of M1a, all classes to net financial and pension, is 1.55 (ln 0.435): F1 −0.074, F2 −0.138, F3 −0.115, **F4 +0.762** (net settlement 0.74 against 0.34). In-life net settlement per unit of gain (F4a) is 0.26 against 0.09, death settlement 0.39 against 0.13. For pension alone F4 is 0.23 in decade 10 (property 2.01): the tax assessed on pension gains is not received in the year. The arm never sells pension; the tax on a line is paid from its non-pension classes and what they cannot pay is carried as a lien (`arm.py`, `HouseholdHook._pay`, 132c). That is hypothesis 4 as the mechanism: the receipts lag the assessments by more the larger the pension share of the gain. I did not measure the lien balance separately, so this is read from F4a, F4b and the class cases, not from the ledger.
- **Which number the 50% headline should quote: the all-class figure, about 5%.** The OBR's forward case halves the historical rise in household wealth over GDP (about 300% in 1980 to 700%), and the Resolution Foundation reconstruction says three quarters of that rise was revaluation of existing holdings, not saving (OA-20261202-03, section 3). Revaluation lands on every class the household holds in proportion to what it holds (property, pension and financial wealth together are 90% of payer wealth in the arm), which is what 237c's flat extra rate does; 247c adds only the retained yield, on two classes; active saving was a quarter of the historical rise, and 254c is still testing whether that route double counts saving. At 1.07% matched, quote **boundary 5.0 (75.5% success at x 5%)**; 237c as run (1.10%) gives 5.24. The 3.2 of 247c is what the boundary is if all of the growth came through net financial and pension alone, and it is the floor of the range, not a competing central value (pension only: 2.75; property only: 6.79).
- **Two other choices move either number as much as the class mix does** (read them as sensitivities): back-loading the same pp-years takes the all-class boundary from 5.04 to 3.20 and the net-financial-and-pension one from 3.21 to 2.54; restricting the gain to payer lines raises them to 6.58 and 3.50. The headline at 5 assumes the growth is there from year 1 and reaches everyone.

## Cases, calibration and match
Extra real gain by class, added as a driver override; calibrated by secant at x 5% so that the **median over paths of ln(R10/R1)/90** (R: mean payer wealth over GDP in years 91 to 100 and 1 to 10) is 1.07% (target 0.0107). The match error is 0.00 to 0.08 basis points of growth in every matched case (`match_error_bp` in `summary.csv`); the reproduced 237c central case is not matched (1.099%).

| Case | Extra gain (pp) | Realised growth % | Error bp | Success % at x 1 / 2 / 3 / 5 / 10 | Boundary x (75%) | Fund failure x 10 |
|---|---|---|---|---|---|---|
| **all_flat** (237c form) | 1.762 | 1.069 | −0.08 | 100 / 99.5 / 95.5 / 75.5 / 31 | **5.04** | 1.5% |
| **finpen** (247c form) | 2.131 | 1.070 | 0.00 | 100 / 90 / 79 / 52.5 / 22.5 | **3.21** | 9.5% |
| property only | 2.739 | 1.070 | +0.03 | 100 / 100 / 100 / 97 / 32.5 | 6.79 | 0 |
| physical only | 5.254 | 1.070 | +0.01 | 100 / 99.5 / 92 / 52.5 / 10.5 | 3.89 | 0.5% |
| net financial only | 4.389 | 1.070 | −0.04 | 100 / 94.5 / 83 / 58.5 / 28.5 | 3.64 | 0.5% |
| pension only | 2.233 | 1.070 | +0.04 | 99.5 / 87 / 71 / 46 / 11 | 2.75 | 8% |
| all classes, rate proportional to the class gain | 1.236 mean | 1.070 | −0.05 | 100 / 100 / 99 / 84.5 / 32 | 5.79 | 0 |
| all, payer lines only | 2.293 | 1.070 | 0.00 | 100 / 100 / 100 / 88 / 49 | 6.58 | 0.5% |
| all, top lines only (opening wealth at or above 20 W_min) | 5.984 | 1.070 | +0.02 | 100 / 100 / 100 / 92.5 / 44 | 6.64 | 0 |
| all, body lines only (payers below 20 W_min) | 2.331 | 1.070 | −0.01 | 100 / 100 / 97.5 / 78.5 / 38.5 | 5.32 | 1% |
| net fin + pension, payer lines only | 2.658 | 1.070 | −0.01 | 100 / 93 / 82.5 / 57 / 23.5 | 3.50 | 6.5% |
| net fin + pension, top lines only | not matchable | | | | | |
| net fin + pension, body lines only | 2.689 | 1.070 | −0.04 | 100 / 90.5 / 80.5 / 52.5 / 20 | 3.28 | 5.5% |
| all, back-loaded (ramp 2t/(T+1), same pp-years) | 1.462 | 1.070 | 0.00 | 100 / 94.5 / 79.5 / 45 / 10.5 | 3.20 | 1% |
| net fin + pension, back-loaded | 1.794 | 1.070 | −0.01 | 99.5 / 86.5 / 65 / 40.5 / 8.5 | 2.54 | 7% |

The extra gain for the single classes is far above 237c's for the small ones (physical 5.3 pp) because a class that holds 9% of payer wealth needs a large rate to move the ratio; these are calibration devices, not return assumptions. Net financial and pension on the top lines only could not be matched: the rate it needs (above 15 pp on the top lines' two classes) makes the model's account check (1e-9 absolute on a balance) fail on huge balances; recorded as failed in `finpen_top.json`. "All classes pro rata to wealth" and "all classes flat in pp" are the same case (a flat rate on every class is the same extra pounds in proportion to what each class holds), so it is run once; the proportional-to-gain variant (the rate follows each class's own base gain) is the other reading and gives 5.79.

## The gap placed, in x (`gap_shares.csv`, `composition.json`)
| Step | From | To | Change in boundary x | Share of the 1.83 gap |
|---|---|---|---|---|
| The gap | net fin + pension (3.21) | all classes (5.04) | +1.83 | 100% |
| Hypothesis 1, class mix by pounds (linear mix of the single-class boundaries): property | | | +2.97 | 163% |
| physical | | | +0.42 | 23% |
| net financial (the all-class mix has less of it) | | | −0.71 | −39% |
| pension (the all-class mix has less of it) | | | −0.96 | −53% |
| interaction (the mix is not exactly linear) | | | +0.11 | 6% |
| Hypothesis 2, who: payers only, all classes / net fin + pension | 5.04 / 3.21 | 6.58 / 3.50 | +1.55 / +0.29 | 0% of the gap (both studies treat everyone); moves the level |
| Hypothesis 2, who: top only / body only, all classes | 5.04 | 6.64 / 5.32 | +1.60 / +0.28 | 0% of the gap |
| Hypothesis 3, when: back-loaded, all classes / net fin + pension | 5.04 / 3.21 | 3.20 / 2.54 | −1.84 / −0.68 | 0% of the gap (both constant); moves the level |
| Hypothesis 4, settlement: read in F4 | | | decade 10: F4 +0.76 of the 0.44 log gap in M1a | the carrier of hypothesis 1, not separate |

The class shares are signed and add to 100%: property is what makes the all-class case better and pension the main reason the net-financial-and-pension case is worse. The linear mix reproduces the two runs to within 0.25 x and 0.14 x (4.79, 3.07 against 5.04, 3.21), so I would not read the shares closer than a quarter of the gap.

## Factors at x 5% by decade (pooled; `factors_by_decade.csv`, `factor_gap_by_decade.csv`)
| | all_flat d1 | d5 | d10 | finpen d1 | d5 | d10 | property d10 | pension d10 |
|---|---|---|---|---|---|---|---|---|
| M1a % GDP | 5.87 | 7.55 | 14.38 | 4.91 | 6.02 | 9.31 | 22.26 | 7.05 |
| F1 payer W/GDP | 5.47 | 9.56 | 17.10 | 5.29 | 8.70 | 18.41 | 14.12 | 19.18 |
| F2 average rate on gains | 0.192 | 0.177 | 0.246 | 0.182 | 0.173 | 0.282 | 0.200 | 0.296 |
| F3 gain over wealth | 0.041 | 0.045 | 0.047 | 0.037 | 0.050 | 0.052 | 0.039 | 0.053 |
| F4 net settlement | 1.35 | 0.99 | 0.74 | 1.40 | 0.81 | 0.34 | 2.01 | 0.23 |
| F4a in-life net per gain | 0.76 | 0.59 | 0.26 | 0.72 | 0.53 | 0.09 | 0.64 | 0.04 |
| F4b death per gain | 0.59 | 0.40 | 0.39 | 0.68 | 0.28 | 0.13 | 1.37 | 0.07 |

Payer wealth over GDP by decade (median, `wealth_by_decade.csv`): 5.4, 7.7, 10.5, 13.8 in decades 1, 4, 7, 10 (all classes) and 5.2, 6.9, 9.7, 13.6 (net financial and pension), so the match holds in level, not only in the growth rate. The early decades go the other way (F3, gain over wealth, is larger for all classes in decade 1: ln +0.126), so the whole gap is made in decades 5 to 10, where F4 falls.

## Who gets the pounds (year 1; `who.csv`)
Of the all-class extra pounds, property gets 44%, pension 29%, net financial 16%, physical 11%; payer lines get 89% and the top lines (at or above 20 W_min, 22% of wealth) 22%. For net financial and pension 64% goes to pension and 17% to the top lines. Extra gain on all lines also lifts non-payers over the threshold: 27.3m payers in decade 1 against 26.0m when only payer lines gain, which is why the payer-only cases do better (they do not add payers, but the payers they keep have the growth).

## The settlement clock (hypothesis 4; `clock.csv`)
M1a is lumpy with n 3: the mean of M1a over years 1, 4, 7 .. is 5.69, over years 2, 5, 8 .. 4.28 and over 3, 6, 9 .. 14.80 (% of GDP, all classes, x 5%); the spike year carries 3.5 times the low year. Net financial and pension has the same clock (4.33, 3.15, 10.23: 3.25 times). The extra gain is assessed and settled in the same years in both studies: the pattern is the same and the shape does not explain the gap; what differs is how much of the assessed amount arrives (F4).

## Reproduction (`reproduction.json`; 430 values: the 34 headline measures at each of 10 x with their sub-values)
- **s 0 (247c) against this driver's zero case: 0 of 430 differ.** The 237c flat case against the same zero case: **1 of 430** (`D_over_3A_max_median` at x 5%, 1.6108 stored against 1.6104 here), which is the known 241c effect (the stored 237c output is from before the dead-line floor changed; 237c's own report says the same).
- 237c central (1.817 pp, all classes): 1 of 430 differs (`n_binds_share_mean` at x 10%, 0.6786 stored against 0.67865 here, a rounding in the stored file). 247c s 50: 0 of 430. So the driver reproduces both studies, and its class-dict mechanism ('gn') is theirs.
- The per-line mechanism ('ln', needed for the who and when cases) was checked against the class dict on both uniform cases: **0 differences in every success share and the boundary** (all_flat 5.036 on both, finpen 3.211 on both; the calibrated rates agree to 0.001 pp).

## Cautions
- One seed, 200 paths, one schedule; the gap of 1.83 x is well outside the noise, the splits among the classes (shares) and the small who effects (under 0.3 x) are not.
- Calibration is by the median path of payer wealth over GDP at x 5%; the mean path grows faster in the cases with large single-class rates.
- The OBR comparison is by analogy: no study here knows the class split of the OBR's wealth growth. If it were mostly housing and equity (the revaluation reading), the all-class figure or higher is right; if mostly pension and retained yield, the lower figures are.
- The 254c question (does the s x y route double count saving) bears on the 247c number only and is not tested here.
- The match uses the 237c/247c growth measure; other measures (mean, other years) are not matched.
- The model's account check (balances to 1e-9 absolute) fails at very large balances: `finpen_top` could not be matched for that reason.
