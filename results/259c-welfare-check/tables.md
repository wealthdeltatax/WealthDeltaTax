## Limit tests of the model

| test | result |
|---|---|
| zero_tax_max_abs_cew | 0.00e+00 |
| dm_one_period_ratio_minus_predicted | 1.11e-16 |
| flat_closed_form_max_abs_diff | 7.11e-15 |
| stock_equals_income_at_r_max_abs_diff | 1.33e-15 |
| cgt_m1_equals_income_max_abs_diff | 0.00e+00 |
| cgt_phi0_closed_form_max_abs_diff | 0.00e+00 |
| incCF_equals_inc0_without_losses_max_abs_diff | 0.00e+00 |
| envelope_no_losses_max_abs_diff | 0.00e+00 |
| envelope_first_year_loss_tax_paid_pv | 0.00e+00 |
| logistic_k0_constant_max_dev | 0.00e+00 |
| logistic_vs_model_schedule_max_abs_diff | 0.00e+00 |
| solver_max_abs_revenue_miss | 2.51e-10 |
| consumption_tax_cew_equals_minus_c_max_abs_diff | 2.78e-16 |
| all_pass | True |
| failing | [] |

## The model inputs

| decade | net WDT over payer wealth, % a year (217c, x 5%, M2 proxy) |
|---|---|
| dec1 | 0.751 |
| dec2 | 0.639 |
| dec3 | 0.789 |
| dec4 | 0.414 |
| dec5 | 0.434 |
| dec6 | 0.471 |
| dec7 | 0.275 |
| dec8 | 0.288 |
| dec9 | 0.334 |
| dec10 | 0.363 |
| mean over the 100 years | 0.476 |

Pre-tax arithmetic growth of payer wealth by case (GDP growth 1.57% + growth over GDP of -0.06%, 1.1%, 2.1% + the tax drag above): g0 1.99%, g11 3.15%, g21 4.15%. Return sd 8.22% (register I-D1b). JST 'capital_tr' real, 1947 to 2019: mean 5.37%, sd 7.56% (shifted to each case's mean in the historical runs).

## Headline, lognormal returns, the model's level (0.48% of wealth a year), receipts discounted at 1% (a safe rate); gamma 2

| system | g0 rate | g0 CEW, bp over 30 years [95%] | g11 rate | g11 CEW, bp over 30 years [95%] | g21 rate | g21 CEW, bp over 30 years [95%] |
|---|---|---|---|---|---|---|
| Flat symmetric WDT | 25.85% | -628 [-646, -612] | 16.40% | -900 [-910, -889] | 12.45% | -1012 [-1020, -1004] |
| Flat WDT, refunds capped (envelope) | 22.36% | -900 [-910, -890] | 15.65% | -1000 [-1008, -992] | 12.22% | -1058 [-1066, -1051] |
| Progressive symmetric WDT | x1.84 of the schedule | -562 [-578, -545] | x0.97 of the schedule | -775 [-786, -764] | x0.62 of the schedule | -839 [-847, -831] |
| Income tax, no loss offset | 11.85% | -1195 [-1199, -1190] | 10.23% | -1201 [-1205, -1197] | 9.06% | -1204 [-1208, -1201] |
| Income tax, losses carried forward | 20.83% | -943 [-953, -935] | 14.96% | -1022 [-1029, -1013] | 11.85% | -1076 [-1083, -1069] |
| CGT, full deferral | 26.57% | -744 [-753, -734] | 17.13% | -767 [-773, -760] | 12.91% | -745 [-749, -741] |
| CGT, 3% realised a year | 27.73% | -787 [-797, -778] | 17.67% | -820 [-827, -813] | 13.22% | -814 [-819, -810] |
| CGT, 10% realised a year | 27.06% | -882 [-890, -874] | 17.84% | -911 [-917, -904] | 13.43% | -917 [-923, -912] |
| Stock wealth tax | 0.51% | -1421 [-1421, -1421] | 0.51% | -1411 [-1411, -1410] | 0.52% | -1402 [-1402, -1401] |
| Consumption tax | 12.19% | -1219 [-1219, -1219] | 10.38% | -1038 [-1038, -1038] | 9.09% | -909 [-909, -909] |

| flat WDT advantage over (bp over 30 years, positive = WDT cheaper) | g0 | g11 | g21 |
|---|---|---|---|
| Flat WDT, refunds capped (envelope) | 271 [261, 281] | 100 [96, 104] | 46 [44, 48] |
| Progressive symmetric WDT | -67 [-70, -63] | -125 [-127, -123] | -173 [-175, -172] |
| Income tax, no loss offset | 566 [554, 579] | 301 [293, 308] | 192 [187, 197] |
| Income tax, losses carried forward | 315 [306, 325] | 122 [118, 126] | 64 [61, 66] |
| CGT, full deferral | 116 [106, 125] | -133 [-138, -129] | -267 [-271, -263] |
| CGT, 3% realised a year | 159 [149, 169] | -80 [-84, -75] | -198 [-201, -195] |
| CGT, 10% realised a year | 253 [243, 264] | 11 [7, 16] | -95 [-97, -92] |
| Stock wealth tax | 793 [775, 809] | 511 [500, 522] | 389 [381, 398] |
| Consumption tax | 591 [573, 607] | 138 [127, 149] | -103 [-111, -95] |

## Headline, lognormal returns, the model's level (0.48% of wealth a year), receipts discounted at the asset's own mean return; gamma 2

| system | g0 rate | g0 CEW, bp over 30 years [95%] | g11 rate | g11 CEW, bp over 30 years [95%] | g21 rate | g21 CEW, bp over 30 years [95%] |
|---|---|---|---|---|---|---|
| Flat symmetric WDT | 25.75% | -626 [-643, -609] | 16.27% | -892 [-903, -881] | 12.30% | -1000 [-1008, -993] |
| Flat WDT, refunds capped (envelope) | 21.97% | -884 [-894, -874] | 15.30% | -978 [-986, -970] | 11.94% | -1035 [-1042, -1028] |
| Progressive symmetric WDT | x1.85 of the schedule | -567 [-584, -551] | x1.00 of the schedule | -801 [-812, -789] | x0.67 of the schedule | -893 [-902, -884] |
| Income tax, no loss offset | 11.81% | -1190 [-1195, -1186] | 10.15% | -1191 [-1195, -1187] | 8.95% | -1190 [-1194, -1187] |
| Income tax, losses carried forward | 20.50% | -929 [-938, -921] | 14.65% | -1002 [-1009, -993] | 11.59% | -1053 [-1060, -1047] |
| CGT, full deferral | 30.49% | -861 [-871, -850] | 22.86% | -1030 [-1039, -1022] | 19.44% | -1127 [-1134, -1121] |
| CGT, 3% realised a year | 30.83% | -871 [-882, -861] | 22.04% | -1012 [-1020, -1004] | 18.06% | -1097 [-1104, -1091] |
| CGT, 10% realised a year | 28.61% | -926 [-935, -918] | 20.13% | -1016 [-1023, -1008] | 16.00% | -1076 [-1083, -1070] |
| Stock wealth tax | 0.51% | -1416 [-1416, -1416] | 0.51% | -1400 [-1400, -1399] | 0.51% | -1386 [-1386, -1386] |
| Consumption tax | 13.99% | -1399 [-1399, -1399] | 13.85% | -1385 [-1385, -1385] | 13.70% | -1370 [-1370, -1370] |

| flat WDT advantage over (bp over 30 years, positive = WDT cheaper) | g0 | g11 | g21 |
|---|---|---|---|
| Flat WDT, refunds capped (envelope) | 258 [248, 268] | 85 [82, 89] | 34 [33, 36] |
| Progressive symmetric WDT | -59 [-62, -55] | -92 [-94, -90] | -108 [-109, -106] |
| Income tax, no loss offset | 564 [552, 578] | 299 [291, 306] | 190 [185, 195] |
| Income tax, losses carried forward | 303 [294, 313] | 109 [105, 113] | 53 [51, 55] |
| CGT, full deferral | 236 [227, 244] | 138 [135, 141] | 127 [125, 129] |
| CGT, 3% realised a year | 246 [237, 255] | 120 [117, 123] | 97 [95, 99] |
| CGT, 10% realised a year | 300 [291, 311] | 123 [120, 127] | 76 [74, 78] |
| Stock wealth tax | 790 [773, 807] | 507 [497, 518] | 386 [377, 394] |
| Consumption tax | 773 [756, 789] | 493 [482, 503] | 370 [362, 377] |

## Headline, lognormal returns, the model's level (0.48% of wealth a year), receipts at their market price (risk-neutral valuation, safe rate 1%); gamma 2

| system | g0 rate | g0 CEW, bp over 30 years [95%] | g11 rate | g11 CEW, bp over 30 years [95%] | g21 rate | g21 CEW, bp over 30 years [95%] |
|---|---|---|---|---|---|---|
| Flat symmetric WDT | 51.14% | -1422 [-1453, -1393] | 51.20% | -2800 [-2826, -2773] | 51.10% | -3789 [-3812, -3768] |
| Flat WDT, refunds capped (envelope) | 32.70% | -1325 [-1338, -1310] | 32.98% | -2060 [-2075, -2045] | 33.11% | -2702 [-2718, -2687] |
| Progressive symmetric WDT | x4.28 of the schedule | -1467 [-1500, -1435] | x4.29 of the schedule | -3059 [-3089, -3027] | x4.28 of the schedule | -4275 [-4303, -4252] |
| Income tax, no loss offset | 13.65% | -1364 [-1369, -1359] | 13.77% | -1586 [-1591, -1581] | 13.88% | -1791 [-1796, -1786] |
| Income tax, losses carried forward | 29.51% | -1326 [-1339, -1315] | 29.75% | -1967 [-1979, -1950] | 29.91% | -2548 [-2563, -2535] |
| CGT, full deferral | 45.05% | -1316 [-1331, -1299] | 45.38% | -2110 [-2126, -2093] | 45.32% | -2682 [-2697, -2669] |
| CGT, 3% realised a year | 47.83% | -1317 [-1331, -1302] | 48.29% | -2091 [-2107, -2074] | 48.29% | -2697 [-2712, -2683] |
| CGT, 10% realised a year | 43.18% | -1318 [-1330, -1306] | 43.69% | -1960 [-1973, -1946] | 43.86% | -2517 [-2531, -2504] |
| Stock wealth tax | 0.51% | -1417 [-1417, -1417] | 0.51% | -1402 [-1402, -1401] | 0.51% | -1389 [-1389, -1389] |
| Consumption tax | 14.12% | -1412 [-1412, -1412] | 14.13% | -1413 [-1413, -1413] | 14.13% | -1413 [-1413, -1413] |

| flat WDT advantage over (bp over 30 years, positive = WDT cheaper) | g0 | g11 | g21 |
|---|---|---|---|
| Flat WDT, refunds capped (envelope) | -97 [-118, -78] | -740 [-750, -727] | -1087 [-1094, -1079] |
| Progressive symmetric WDT | 46 [41, 50] | 259 [254, 265] | 487 [482, 491] |
| Income tax, no loss offset | -58 [-84, -33] | -1214 [-1235, -1192] | -1998 [-2015, -1981] |
| Income tax, losses carried forward | -96 [-116, -77] | -833 [-846, -821] | -1240 [-1249, -1231] |
| CGT, full deferral | -106 [-121, -89] | -690 [-700, -679] | -1106 [-1116, -1098] |
| CGT, 3% realised a year | -105 [-122, -87] | -709 [-719, -698] | -1091 [-1098, -1084] |
| CGT, 10% realised a year | -104 [-124, -85] | -840 [-852, -825] | -1272 [-1280, -1263] |
| Stock wealth tax | -5 [-37, 24] | -1398 [-1425, -1371] | -2400 [-2423, -2378] |
| Consumption tax | -10 [-41, 19] | -1387 [-1413, -1360] | -2376 [-2399, -2355] |

## Headline, lognormal returns, the old paper's level (2% of wealth a year), receipts discounted at 1% (a safe rate); gamma 2

| system | g0 rate | g0 CEW, bp over 30 years [95%] | g11 rate | g11 CEW, bp over 30 years [95%] | g21 rate | g21 CEW, bp over 30 years [95%] |
|---|---|---|---|---|---|---|
| Flat symmetric WDT | out of reach | – | out of reach | – | 79.75% | -5458 [-5484, -5436] |
| Flat WDT, refunds capped (envelope) | out of reach | – | 97.89% | -5463 [-5488, -5437] | 79.07% | -5590 [-5613, -5571] |
| Progressive symmetric WDT | out of reach | – | out of reach | – | x6.05 of the schedule | -5282 [-5309, -5258] |
| Income tax, no loss offset | 71.18% | -5521 [-5535, -5507] | 63.49% | -5642 [-5654, -5628] | 58.01% | -5754 [-5767, -5744] |
| Income tax, losses carried forward | out of reach | – | 97.31% | -5471 [-5497, -5440] | 78.31% | -5600 [-5622, -5580] |
| CGT, full deferral | out of reach | – | 72.04% | -3508 [-3531, -3483] | 54.27% | -3240 [-3257, -3224] |
| CGT, 3% realised a year | out of reach | – | out of reach | – | 69.24% | -3663 [-3682, -3645] |
| CGT, 10% realised a year | out of reach | – | out of reach | – | out of reach | – |
| Stock wealth tax | 3.08% | -6064 [-6065, -6063] | 3.20% | -6157 [-6158, -6156] | 3.31% | -6248 [-6249, -6248] |
| Consumption tax | 51.27% | -5127 [-5127, -5127] | 43.65% | -4365 [-4365, -4365] | 38.24% | -3824 [-3824, -3824] |

| flat WDT advantage over (bp over 30 years, positive = WDT cheaper) | g0 | g11 | g21 |
|---|---|---|---|
| Flat WDT, refunds capped (envelope) | – | – | 132 [128, 137] |
| Progressive symmetric WDT | – | – | -176 [-178, -174] |
| Income tax, no loss offset | – | – | 296 [282, 310] |
| Income tax, losses carried forward | – | – | 142 [137, 147] |
| CGT, full deferral | – | – | -2218 [-2228, -2210] |
| CGT, 3% realised a year | – | – | -1795 [-1802, -1789] |
| CGT, 10% realised a year | – | – | – |
| Stock wealth tax | – | – | 790 [764, 814] |
| Consumption tax | – | – | -1634 [-1660, -1612] |

## Headline, lognormal returns, the old paper's level (2% of wealth a year), receipts discounted at the asset's own mean return; gamma 2

| system | g0 rate | g0 CEW, bp over 30 years [95%] | g11 rate | g11 CEW, bp over 30 years [95%] | g21 rate | g21 CEW, bp over 30 years [95%] |
|---|---|---|---|---|---|---|
| Flat symmetric WDT | out of reach | – | 94.01% | -4948 [-4981, -4913] | 70.82% | -4973 [-4999, -4951] |
| Flat WDT, refunds capped (envelope) | out of reach | – | 88.18% | -5019 [-5044, -4993] | 68.69% | -5023 [-5045, -5003] |
| Progressive symmetric WDT | out of reach | – | x8.30 of the schedule | -4946 [-4979, -4910] | x5.37 of the schedule | -4932 [-4960, -4908] |
| Income tax, no loss offset | 68.70% | -5386 [-5400, -5373] | 58.68% | -5343 [-5355, -5330] | 51.52% | -5307 [-5319, -5297] |
| Income tax, losses carried forward | out of reach | – | 87.20% | -5028 [-5054, -4997] | 67.79% | -5037 [-5058, -5018] |
| CGT, full deferral | out of reach | – | 96.13% | -4976 [-5006, -4944] | 81.76% | -5055 [-5077, -5034] |
| CGT, 3% realised a year | out of reach | – | out of reach | – | out of reach | – |
| CGT, 10% realised a year | out of reach | – | out of reach | – | out of reach | – |
| Stock wealth tax | 2.97% | -5931 [-5932, -5931] | 2.95% | -5863 [-5864, -5862] | 2.94% | -5808 [-5809, -5807] |
| Consumption tax | 58.83% | -5883 [-5883, -5883] | 58.24% | -5824 [-5824, -5824] | 57.61% | -5761 [-5761, -5761] |

| flat WDT advantage over (bp over 30 years, positive = WDT cheaper) | g0 | g11 | g21 |
|---|---|---|---|
| Flat WDT, refunds capped (envelope) | – | 71 [62, 80] | 49 [45, 54] |
| Progressive symmetric WDT | – | -2 [-3, -1] | -42 [-44, -39] |
| Income tax, no loss offset | – | 396 [373, 418] | 333 [319, 346] |
| Income tax, losses carried forward | – | 80 [70, 88] | 64 [59, 69] |
| CGT, full deferral | – | 28 [25, 32] | 82 [78, 85] |
| CGT, 3% realised a year | – | – | – |
| CGT, 10% realised a year | – | – | – |
| Stock wealth tax | – | 915 [882, 951] | 834 [808, 858] |
| Consumption tax | – | 877 [844, 911] | 787 [762, 810] |

## Headline, lognormal returns, the old paper's level (2% of wealth a year), receipts at their market price (risk-neutral valuation, safe rate 1%); gamma 2

| system | g0 rate | g0 CEW, bp over 30 years [95%] | g11 rate | g11 CEW, bp over 30 years [95%] | g21 rate | g21 CEW, bp over 30 years [95%] |
|---|---|---|---|---|---|---|
| Flat symmetric WDT | out of reach | – | out of reach | – | out of reach | – |
| Flat WDT, refunds capped (envelope) | out of reach | – | out of reach | – | out of reach | – |
| Progressive symmetric WDT | out of reach | – | out of reach | – | out of reach | – |
| Income tax, no loss offset | 79.80% | -5964 [-5979, -5950] | 80.51% | -6568 [-6580, -6554] | 81.14% | -7059 [-7071, -7048] |
| Income tax, losses carried forward | out of reach | – | out of reach | – | out of reach | – |
| CGT, full deferral | out of reach | – | out of reach | – | out of reach | – |
| CGT, 3% realised a year | out of reach | – | out of reach | – | out of reach | – |
| CGT, 10% realised a year | out of reach | – | out of reach | – | out of reach | – |
| Stock wealth tax | 2.99% | -5953 [-5954, -5952] | 2.99% | -5909 [-5910, -5909] | 2.99% | -5874 [-5875, -5873] |
| Consumption tax | 59.38% | -5938 [-5938, -5938] | 59.44% | -5944 [-5944, -5944] | 59.40% | -5940 [-5940, -5940] |

| flat WDT advantage over (bp over 30 years, positive = WDT cheaper) | g0 | g11 | g21 |
|---|---|---|---|
| Flat WDT, refunds capped (envelope) | – | – | – |
| Progressive symmetric WDT | – | – | – |
| Income tax, no loss offset | – | – | – |
| Income tax, losses carried forward | – | – | – |
| CGT, full deferral | – | – | – |
| CGT, 3% realised a year | – | – | – |
| CGT, 10% realised a year | – | – | – |
| Stock wealth tax | – | – | – |
| Consumption tax | – | – | – |

## Headline, historical block bootstrap returns, the model's level (0.48% of wealth a year), receipts discounted at 1% (a safe rate); gamma 2

| system | g0 rate | g0 CEW, bp over 30 years [95%] | g11 rate | g11 CEW, bp over 30 years [95%] | g21 rate | g21 CEW, bp over 30 years [95%] |
|---|---|---|---|---|---|---|
| Flat symmetric WDT | 24.55% | -488 [-512, -465] | 15.79% | -800 [-811, -785] | 12.08% | -937 [-945, -928] |
| Flat WDT, refunds capped (envelope) | 20.97% | -870 [-882, -859] | 14.98% | -949 [-956, -940] | 11.81% | -1007 [-1014, -1000] |
| Progressive symmetric WDT | x1.63 of the schedule | -465 [-486, -447] | x0.88 of the schedule | -683 [-692, -671] | x0.57 of the schedule | -758 [-765, -749] |
| Income tax, no loss offset | 11.73% | -1155 [-1160, -1149] | 10.07% | -1160 [-1163, -1155] | 8.92% | -1165 [-1168, -1160] |
| Income tax, losses carried forward | 19.21% | -878 [-886, -869] | 14.16% | -953 [-960, -945] | 11.37% | -1009 [-1016, -1002] |
| CGT, full deferral | 24.34% | -648 [-659, -638] | 16.24% | -675 [-680, -668] | 12.40% | -674 [-679, -669] |
| CGT, 3% realised a year | 25.19% | -699 [-709, -689] | 16.68% | -732 [-738, -725] | 12.67% | -741 [-745, -735] |
| CGT, 10% realised a year | 24.60% | -806 [-816, -796] | 16.72% | -838 [-844, -831] | 12.82% | -850 [-855, -844] |
| Stock wealth tax | 0.51% | -1424 [-1424, -1423] | 0.52% | -1413 [-1414, -1413] | 0.52% | -1404 [-1404, -1404] |
| Consumption tax | 11.91% | -1191 [-1191, -1191] | 10.16% | -1016 [-1016, -1016] | 8.90% | -890 [-890, -890] |

| flat WDT advantage over (bp over 30 years, positive = WDT cheaper) | g0 | g11 | g21 |
|---|---|---|---|
| Flat WDT, refunds capped (envelope) | 382 [370, 395] | 149 [143, 156] | 70 [67, 73] |
| Progressive symmetric WDT | -23 [-28, -17] | -117 [-120, -114] | -180 [-181, -178] |
| Income tax, no loss offset | 667 [649, 685] | 360 [353, 370] | 227 [223, 233] |
| Income tax, losses carried forward | 389 [373, 405] | 153 [149, 160] | 72 [69, 75] |
| CGT, full deferral | 159 [146, 175] | -125 [-131, -117] | -263 [-267, -259] |
| CGT, 3% realised a year | 211 [197, 225] | -68 [-74, -60] | -197 [-200, -193] |
| CGT, 10% realised a year | 318 [304, 332] | 38 [32, 45] | -87 [-90, -83] |
| Stock wealth tax | 936 [912, 959] | 613 [602, 629] | 467 [459, 477] |
| Consumption tax | 703 [679, 725] | 216 [205, 231] | -47 [-55, -38] |

## Headline, historical block bootstrap returns, the model's level (0.48% of wealth a year), receipts discounted at the asset's own mean return; gamma 2

| system | g0 rate | g0 CEW, bp over 30 years [95%] | g11 rate | g11 CEW, bp over 30 years [95%] | g21 rate | g21 CEW, bp over 30 years [95%] |
|---|---|---|---|---|---|---|
| Flat symmetric WDT | 24.47% | -486 [-510, -463] | 15.66% | -793 [-803, -778] | 11.95% | -927 [-935, -918] |
| Flat WDT, refunds capped (envelope) | 20.64% | -856 [-868, -845] | 14.65% | -928 [-935, -919] | 11.55% | -986 [-992, -979] |
| Progressive symmetric WDT | x1.65 of the schedule | -471 [-492, -453] | x0.91 of the schedule | -708 [-717, -696] | x0.62 of the schedule | -811 [-818, -801] |
| Income tax, no loss offset | 11.69% | -1151 [-1156, -1145] | 9.99% | -1151 [-1154, -1146] | 8.82% | -1153 [-1156, -1148] |
| Income tax, losses carried forward | 18.94% | -866 [-874, -857] | 13.87% | -935 [-941, -926] | 11.14% | -989 [-996, -982] |
| CGT, full deferral | 27.90% | -749 [-762, -738] | 21.62% | -907 [-914, -897] | 18.63% | -1019 [-1025, -1011] |
| CGT, 3% realised a year | 27.99% | -774 [-786, -763] | 20.76% | -904 [-911, -895] | 17.28% | -998 [-1004, -990] |
| CGT, 10% realised a year | 26.03% | -848 [-858, -838] | 18.86% | -935 [-942, -928] | 15.27% | -999 [-1004, -991] |
| Stock wealth tax | 0.51% | -1419 [-1419, -1418] | 0.51% | -1402 [-1403, -1402] | 0.51% | -1388 [-1389, -1388] |
| Consumption tax | 13.65% | -1365 [-1365, -1365] | 13.52% | -1352 [-1352, -1352] | 13.36% | -1336 [-1336, -1336] |

| flat WDT advantage over (bp over 30 years, positive = WDT cheaper) | g0 | g11 | g21 |
|---|---|---|---|
| Flat WDT, refunds capped (envelope) | 370 [358, 383] | 135 [130, 142] | 59 [55, 62] |
| Progressive symmetric WDT | -15 [-20, -10] | -85 [-88, -82] | -117 [-119, -115] |
| Income tax, no loss offset | 664 [646, 682] | 358 [351, 368] | 225 [220, 231] |
| Income tax, losses carried forward | 379 [363, 395] | 142 [137, 148] | 62 [59, 65] |
| CGT, full deferral | 263 [251, 277] | 114 [109, 120] | 91 [89, 94] |
| CGT, 3% realised a year | 287 [275, 301] | 111 [106, 117] | 71 [68, 73] |
| CGT, 10% realised a year | 361 [348, 375] | 142 [137, 149] | 71 [69, 74] |
| Stock wealth tax | 932 [908, 956] | 610 [599, 625] | 461 [453, 470] |
| Consumption tax | 879 [855, 901] | 559 [549, 574] | 409 [401, 418] |

## Headline, historical block bootstrap returns, the model's level (0.48% of wealth a year), receipts at their market price (risk-neutral valuation, safe rate 1%); gamma 2

| system | g0 rate | g0 CEW, bp over 30 years [95%] | g11 rate | g11 CEW, bp over 30 years [95%] | g21 rate | g21 CEW, bp over 30 years [95%] |
|---|---|---|---|---|---|---|
| Flat symmetric WDT | 47.85% | -1154 [-1195, -1113] | 47.89% | -2495 [-2519, -2463] | 47.97% | -3486 [-3507, -3460] |
| Flat WDT, refunds capped (envelope) | 30.19% | -1258 [-1274, -1242] | 30.43% | -1894 [-1907, -1877] | 30.51% | -2479 [-2492, -2463] |
| Progressive symmetric WDT | x3.67 of the schedule | -1169 [-1210, -1132] | x3.67 of the schedule | -2624 [-2651, -2590] | x3.69 of the schedule | -3810 [-3833, -3780] |
| Income tax, no loss offset | 13.72% | -1339 [-1345, -1332] | 13.86% | -1565 [-1569, -1558] | 13.94% | -1766 [-1772, -1760] |
| Income tax, losses carried forward | 26.42% | -1201 [-1213, -1189] | 26.55% | -1745 [-1757, -1730] | 26.77% | -2262 [-2275, -2247] |
| CGT, full deferral | 38.93% | -1078 [-1096, -1062] | 39.18% | -1699 [-1711, -1683] | 39.26% | -2200 [-2213, -2185] |
| CGT, 3% realised a year | 40.85% | -1112 [-1129, -1097] | 41.19% | -1727 [-1740, -1712] | 41.25% | -2248 [-2261, -2232] |
| CGT, 10% realised a year | 37.89% | -1178 [-1192, -1164] | 38.24% | -1730 [-1742, -1717] | 38.36% | -2216 [-2226, -2201] |
| Stock wealth tax | 0.51% | -1420 [-1420, -1419] | 0.51% | -1405 [-1405, -1404] | 0.51% | -1391 [-1392, -1391] |
| Consumption tax | 13.78% | -1378 [-1378, -1378] | 13.81% | -1381 [-1381, -1381] | 13.79% | -1379 [-1379, -1379] |

| flat WDT advantage over (bp over 30 years, positive = WDT cheaper) | g0 | g11 | g21 |
|---|---|---|---|
| Flat WDT, refunds capped (envelope) | 104 [78, 130] | -601 [-614, -582] | -1007 [-1017, -997] |
| Progressive symmetric WDT | 16 [10, 20] | 129 [125, 134] | 323 [319, 329] |
| Income tax, no loss offset | 185 [151, 219] | -930 [-950, -902] | -1720 [-1736, -1701] |
| Income tax, losses carried forward | 48 [17, 78] | -750 [-763, -731] | -1225 [-1235, -1214] |
| CGT, full deferral | -75 [-99, -49] | -796 [-809, -778] | -1286 [-1296, -1274] |
| CGT, 3% realised a year | -42 [-68, -16] | -767 [-781, -749] | -1238 [-1247, -1228] |
| CGT, 10% realised a year | 24 [-3, 51] | -764 [-780, -745] | -1271 [-1281, -1259] |
| Stock wealth tax | 266 [225, 307] | -1090 [-1115, -1058] | -2095 [-2116, -2068] |
| Consumption tax | 224 [183, 264] | -1114 [-1138, -1082] | -2107 [-2128, -2081] |

## Headline, historical block bootstrap returns, the old paper's level (2% of wealth a year), receipts discounted at 1% (a safe rate); gamma 2

| system | g0 rate | g0 CEW, bp over 30 years [95%] | g11 rate | g11 CEW, bp over 30 years [95%] | g21 rate | g21 CEW, bp over 30 years [95%] |
|---|---|---|---|---|---|---|
| Flat symmetric WDT | out of reach | – | out of reach | – | 81.74% | -5474 [-5498, -5445] |
| Flat WDT, refunds capped (envelope) | out of reach | – | out of reach | – | 80.28% | -5627 [-5648, -5603] |
| Progressive symmetric WDT | out of reach | – | out of reach | – | x6.20 of the schedule | -5283 [-5307, -5252] |
| Income tax, no loss offset | 71.83% | -5461 [-5478, -5442] | 63.89% | -5593 [-5604, -5579] | 58.29% | -5705 [-5717, -5692] |
| Income tax, losses carried forward | out of reach | – | 95.49% | -5396 [-5422, -5368] | 77.72% | -5532 [-5555, -5507] |
| CGT, full deferral | out of reach | – | 68.31% | -3167 [-3187, -3141] | 52.17% | -2976 [-2992, -2957] |
| CGT, 3% realised a year | out of reach | – | 93.27% | -3599 [-3623, -3571] | 65.90% | -3398 [-3414, -3375] |
| CGT, 10% realised a year | out of reach | – | out of reach | – | 97.68% | -4278 [-4296, -4254] |
| Stock wealth tax | 3.09% | -6085 [-6087, -6084] | 3.21% | -6182 [-6183, -6181] | 3.32% | -6270 [-6271, -6269] |
| Consumption tax | 50.07% | -5007 [-5007, -5007] | 42.72% | -4272 [-4272, -4272] | 37.43% | -3743 [-3743, -3743] |

| flat WDT advantage over (bp over 30 years, positive = WDT cheaper) | g0 | g11 | g21 |
|---|---|---|---|
| Flat WDT, refunds capped (envelope) | – | – | 153 [146, 159] |
| Progressive symmetric WDT | – | – | -192 [-194, -189] |
| Income tax, no loss offset | – | – | 231 [217, 246] |
| Income tax, losses carried forward | – | – | 58 [51, 64] |
| CGT, full deferral | – | – | -2498 [-2510, -2487] |
| CGT, 3% realised a year | – | – | -2077 [-2086, -2068] |
| CGT, 10% realised a year | – | – | -1197 [-1204, -1189] |
| Stock wealth tax | – | – | 796 [772, 826] |
| Consumption tax | – | – | -1732 [-1755, -1703] |

## Headline, historical block bootstrap returns, the old paper's level (2% of wealth a year), receipts discounted at the asset's own mean return; gamma 2

| system | g0 rate | g0 CEW, bp over 30 years [95%] | g11 rate | g11 CEW, bp over 30 years [95%] | g21 rate | g21 CEW, bp over 30 years [95%] |
|---|---|---|---|---|---|---|
| Flat symmetric WDT | out of reach | – | 96.57% | -4956 [-4987, -4916] | 71.54% | -4920 [-4943, -4891] |
| Flat WDT, refunds capped (envelope) | out of reach | – | 88.32% | -5014 [-5039, -4985] | 68.59% | -4987 [-5007, -4964] |
| Progressive symmetric WDT | out of reach | – | x8.60 of the schedule | -4953 [-4985, -4913] | x5.36 of the schedule | -4860 [-4885, -4829] |
| Income tax, no loss offset | 69.21% | -5321 [-5337, -5302] | 58.76% | -5277 [-5288, -5263] | 51.55% | -5242 [-5254, -5230] |
| Income tax, losses carried forward | out of reach | – | 84.79% | -4913 [-4939, -4886] | 66.65% | -4928 [-4951, -4904] |
| CGT, full deferral | out of reach | – | 90.92% | -4529 [-4556, -4498] | 78.33% | -4682 [-4702, -4657] |
| CGT, 3% realised a year | out of reach | – | out of reach | – | 97.53% | -4721 [-4743, -4693] |
| CGT, 10% realised a year | out of reach | – | out of reach | – | out of reach | – |
| Stock wealth tax | 2.98% | -5952 [-5953, -5951] | 2.96% | -5885 [-5886, -5884] | 2.95% | -5826 [-5827, -5825] |
| Consumption tax | 57.40% | -5740 [-5740, -5740] | 56.87% | -5687 [-5687, -5687] | 56.20% | -5620 [-5620, -5620] |

| flat WDT advantage over (bp over 30 years, positive = WDT cheaper) | g0 | g11 | g21 |
|---|---|---|---|
| Flat WDT, refunds capped (envelope) | – | 59 [47, 74] | 67 [60, 74] |
| Progressive symmetric WDT | – | -3 [-3, -2] | -60 [-63, -57] |
| Income tax, no loss offset | – | 322 [301, 349] | 322 [309, 337] |
| Income tax, losses carried forward | – | -42 [-54, -27] | 8 [2, 16] |
| CGT, full deferral | – | -426 [-434, -417] | -239 [-243, -234] |
| CGT, 3% realised a year | – | – | -199 [-206, -193] |
| CGT, 10% realised a year | – | – | – |
| Stock wealth tax | – | 929 [897, 970] | 906 [881, 936] |
| Consumption tax | – | 731 [699, 770] | 700 [676, 729] |

## Headline, historical block bootstrap returns, the old paper's level (2% of wealth a year), receipts at their market price (risk-neutral valuation, safe rate 1%); gamma 2

| system | g0 rate | g0 CEW, bp over 30 years [95%] | g11 rate | g11 CEW, bp over 30 years [95%] | g21 rate | g21 CEW, bp over 30 years [95%] |
|---|---|---|---|---|---|---|
| Flat symmetric WDT | out of reach | – | out of reach | – | out of reach | – |
| Flat WDT, refunds capped (envelope) | out of reach | – | out of reach | – | out of reach | – |
| Progressive symmetric WDT | out of reach | – | out of reach | – | out of reach | – |
| Income tax, no loss offset | 81.86% | -5967 [-5984, -5948] | 82.80% | -6605 [-6617, -6591] | 83.21% | -7091 [-7102, -7078] |
| Income tax, losses carried forward | out of reach | – | out of reach | – | out of reach | – |
| CGT, full deferral | out of reach | – | out of reach | – | out of reach | – |
| CGT, 3% realised a year | out of reach | – | out of reach | – | out of reach | – |
| CGT, 10% realised a year | out of reach | – | out of reach | – | out of reach | – |
| Stock wealth tax | 3.00% | -5974 [-5975, -5973] | 3.00% | -5931 [-5933, -5930] | 3.00% | -5892 [-5893, -5891] |
| Consumption tax | 57.93% | -5793 [-5793, -5793] | 58.07% | -5807 [-5807, -5807] | 57.99% | -5799 [-5799, -5799] |

| flat WDT advantage over (bp over 30 years, positive = WDT cheaper) | g0 | g11 | g21 |
|---|---|---|---|
| Flat WDT, refunds capped (envelope) | – | – | – |
| Progressive symmetric WDT | – | – | – |
| Income tax, no loss offset | – | – | – |
| Income tax, losses carried forward | – | – | – |
| CGT, full deferral | – | – | – |
| CGT, 3% realised a year | – | – | – |
| CGT, 10% realised a year | – | – | – |
| Stock wealth tax | – | – | – |
| Consumption tax | – | – | – |

## Headline, lognormal, model level, receipts at 1%, case g11, gamma 1

| system | rate | CEW bp [95%] |
|---|---|---|
| Flat symmetric WDT | 16.40% | -1151 [-1161, -1142] |
| Flat WDT, refunds capped (envelope) | 15.65% | -1204 [-1212, -1196] |
| Progressive symmetric WDT | x0.97 of the schedule | -1052 [-1064, -1043] |
| Income tax, no loss offset | 10.23% | -1296 [-1300, -1292] |
| Income tax, losses carried forward | 14.96% | -1214 [-1222, -1207] |
| CGT, full deferral | 17.13% | -910 [-915, -905] |
| CGT, 3% realised a year | 17.67% | -979 [-984, -973] |
| CGT, 10% realised a year | 17.84% | -1079 [-1085, -1073] |
| Stock wealth tax | 0.51% | -1402 [-1403, -1402] |
| Consumption tax | 10.38% | -1038 [-1038, -1038] |

## Headline, lognormal, model level, receipts at 1%, case g11, gamma 4

| system | rate | CEW bp [95%] |
|---|---|---|
| Flat symmetric WDT | 16.40% | -372 [-398, -346] |
| Flat WDT, refunds capped (envelope) | 15.65% | -620 [-635, -606] |
| Progressive symmetric WDT | x0.97 of the schedule | -270 [-288, -252] |
| Income tax, no loss offset | 10.23% | -1020 [-1028, -1012] |
| Income tax, losses carried forward | 14.96% | -665 [-677, -651] |
| CGT, full deferral | 17.13% | -456 [-469, -445] |
| CGT, 3% realised a year | 17.67% | -496 [-508, -484] |
| CGT, 10% realised a year | 17.84% | -589 [-601, -577] |
| Stock wealth tax | 0.51% | -1427 [-1428, -1426] |
| Consumption tax | 10.38% | -1038 [-1038, -1038] |

## What the state bears: revenue risk (lognormal, g11, model level, receipts at 1%)

| system | sd / mean of the PV of receipts | share of paths with net outflow | CEW per year, bp (gamma 2) |
|---|---|---|---|
| Flat symmetric WDT | 0.69 | 2.6% | -31.4 |
| Flat WDT, refunds capped (envelope) | 0.63 | 0.0% | -35.1 |
| Progressive symmetric WDT | 0.91 | 3.8% | -26.9 |
| Income tax, no loss offset | 0.44 | 0.0% | -42.6 |
| Income tax, losses carried forward | 0.62 | 0.0% | -35.9 |
| CGT, full deferral | 0.74 | 0.0% | -26.6 |
| CGT, 3% realised a year | 0.72 | 0.0% | -28.5 |
| CGT, 10% realised a year | 0.68 | 0.0% | -31.8 |
| Stock wealth tax | 0.27 | 0.0% | -50.6 |
| Consumption tax | 0.45 | 0.0% | -36.5 |

## Revenue-level sweep, case/discounting g0/rf1, gamma 2: CEW in bp over 30 years (x = multiple of the model's mean level, 0.48%)

| revenue level a year | Flat symmetric WDT | Flat WDT, refunds capped (envelope) | Progressive symmetric WDT | Income tax, no loss offset | Income tax, losses carried forward | CGT, full deferral | CGT, 3% realised a year | CGT, 10% realised a year | Stock wealth tax | Consumption tax | cheapest |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24% (0.5x) | -267 | -424 | -231 | -589 | -452 | -359 | -379 | -423 | -710 | -610 | Progressive symmetric WDT |
| 0.48% (1.0x) | -612 | -891 | -548 | -1191 | -937 | -739 | -781 | -875 | -1421 | -1221 | Progressive symmetric WDT |
| 0.71% (1.5x) | -1046 | -1406 | -971 | -1809 | -1463 | -1143 | -1211 | -1361 | -2135 | -1831 | Progressive symmetric WDT |
| 0.95% (2.0x) | -1582 | -1976 | -1516 | -2444 | -2034 | -1575 | -1676 | -1891 | -2852 | -2441 | Progressive symmetric WDT |
| 1.43% (3.0x) | -3013 | -3316 | -3008 | -3773 | -3354 | -2558 | – | – | -4296 | -3662 | CGT, full deferral |
| 1.90% (4.0x) | – | – | – | -5203 | – | – | – | – | -5760 | -4883 | Consumption tax |
| 2.38% (5.0x) | – | – | – | -6781 | – | – | – | – | -7258 | -6104 | Consumption tax |
| 2.85% (6.0x) | – | – | – | – | – | – | – | – | -8847 | -7324 | Consumption tax |

Order flips (linear interpolation between grid points): Flat symmetric WDT vs CGT, full deferral at 0.94% (Flat symmetric WDT cheaper below); Progressive symmetric WDT vs CGT, full deferral at 1.01% (Progressive symmetric WDT cheaper below); Income tax, no loss offset vs Consumption tax at 0.93% (Income tax, no loss offset cheaper below)

## Revenue-level sweep, case/discounting g0/rfm, gamma 2: CEW in bp over 30 years (x = multiple of the model's mean level, 0.48%)

| revenue level a year | Flat symmetric WDT | Flat WDT, refunds capped (envelope) | Progressive symmetric WDT | Income tax, no loss offset | Income tax, losses carried forward | CGT, full deferral | CGT, 3% realised a year | CGT, 10% realised a year | Stock wealth tax | Consumption tax | cheapest |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24% (0.5x) | -266 | -418 | -234 | -588 | -446 | -414 | -418 | -445 | -708 | -700 | Progressive symmetric WDT |
| 0.48% (1.0x) | -609 | -875 | -553 | -1187 | -923 | -856 | -864 | -918 | -1416 | -1401 | Progressive symmetric WDT |
| 0.71% (1.5x) | -1037 | -1376 | -974 | -1798 | -1435 | -1330 | -1344 | -1427 | -2123 | -2101 | Progressive symmetric WDT |
| 0.95% (2.0x) | -1562 | -1926 | -1511 | -2423 | -1988 | -1847 | -1868 | -1979 | -2829 | -2802 | Progressive symmetric WDT |
| 1.43% (3.0x) | -2944 | -3200 | -2942 | -3718 | -3243 | -3068 | – | – | -4239 | -4203 | Progressive symmetric WDT |
| 1.90% (4.0x) | – | – | – | -5086 | – | – | – | – | -5644 | -5603 | Income tax, no loss offset |
| 2.38% (5.0x) | – | – | – | -6545 | – | – | – | – | -7043 | -7004 | Income tax, no loss offset |
| 2.85% (6.0x) | – | – | – | – | – | – | – | – | -8432 | -8405 | Consumption tax |

Order flips (linear interpolation between grid points): Flat WDT, refunds capped (envelope) vs CGT, 3% realised a year at 0.25% (Flat WDT, refunds capped (envelope) cheaper below)

## Revenue-level sweep, case/discounting g0/q, gamma 2: CEW in bp over 30 years (x = multiple of the model's mean level, 0.48%)

| revenue level a year | Flat symmetric WDT | Flat WDT, refunds capped (envelope) | Progressive symmetric WDT | Income tax, no loss offset | Income tax, losses carried forward | CGT, full deferral | CGT, 3% realised a year | CGT, 10% realised a year | Stock wealth tax | Consumption tax | cheapest |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24% (0.5x) | -574 | -625 | -579 | -675 | -633 | -618 | -620 | -629 | -709 | -706 | Flat symmetric WDT |
| 0.48% (1.0x) | -1389 | -1310 | -1432 | -1358 | -1311 | -1300 | -1299 | -1302 | -1417 | -1412 | CGT, 3% realised a year |
| 0.71% (1.5x) | -2437 | -2058 | -2492 | -2050 | -2039 | -2072 | -2062 | -2025 | -2126 | -2118 | CGT, 10% realised a year |
| 0.95% (2.0x) | – | -2870 | – | -2750 | -2823 | -2983 | – | – | -2834 | -2825 | Income tax, no loss offset |
| 1.43% (3.0x) | – | – | – | -4178 | – | – | – | – | -4249 | -4237 | Income tax, no loss offset |
| 1.90% (4.0x) | – | – | – | -5645 | – | – | – | – | -5664 | -5649 | Income tax, no loss offset |
| 2.38% (5.0x) | – | – | – | – | – | – | – | – | -7077 | -7061 | Consumption tax |
| 2.85% (6.0x) | – | – | – | – | – | – | – | – | -8488 | -8474 | Consumption tax |

Order flips (linear interpolation between grid points): Flat symmetric WDT vs Flat WDT, refunds capped (envelope) at 0.33% (Flat symmetric WDT cheaper below); Flat symmetric WDT vs Income tax, no loss offset at 0.42% (Flat symmetric WDT cheaper below); Flat symmetric WDT vs Income tax, losses carried forward at 0.34% (Flat symmetric WDT cheaper below); Flat symmetric WDT vs CGT, full deferral at 0.32% (Flat symmetric WDT cheaper below); Flat symmetric WDT vs CGT, 3% realised a year at 0.32% (Flat symmetric WDT cheaper below); Flat symmetric WDT vs Stock wealth tax at 0.50% (Flat symmetric WDT cheaper below); Flat symmetric WDT vs Consumption tax at 0.49% (Flat symmetric WDT cheaper below); Flat WDT, refunds capped (envelope) vs Progressive symmetric WDT at 0.30% (Progressive symmetric WDT cheaper below); Flat WDT, refunds capped (envelope) vs Income tax, no loss offset at 0.68% (Flat WDT, refunds capped (envelope) cheaper below); Flat WDT, refunds capped (envelope) vs Income tax, losses carried forward at 0.49% (Flat WDT, refunds capped (envelope) cheaper below); Flat WDT, refunds capped (envelope) vs CGT, full deferral at 0.57% (CGT, full deferral cheaper below); Flat WDT, refunds capped (envelope) vs CGT, 3% realised a year at 0.65% (CGT, 3% realised a year cheaper below); Flat WDT, refunds capped (envelope) vs Stock wealth tax at 0.87% (Flat WDT, refunds capped (envelope) cheaper below); Flat WDT, refunds capped (envelope) vs Consumption tax at 0.85% (Flat WDT, refunds capped (envelope) cheaper below); Progressive symmetric WDT vs Income tax, no loss offset at 0.37% (Progressive symmetric WDT cheaper below); Progressive symmetric WDT vs Income tax, losses carried forward at 0.31% (Progressive symmetric WDT cheaper below); Progressive symmetric WDT vs CGT, full deferral at 0.29% (Progressive symmetric WDT cheaper below); Progressive symmetric WDT vs CGT, 3% realised a year at 0.29% (Progressive symmetric WDT cheaper below); Progressive symmetric WDT vs Stock wealth tax at 0.45% (Progressive symmetric WDT cheaper below); Progressive symmetric WDT vs Consumption tax at 0.44% (Progressive symmetric WDT cheaper below); Income tax, no loss offset vs Income tax, losses carried forward at 0.74% (Income tax, losses carried forward cheaper below); Income tax, no loss offset vs CGT, full deferral at 0.65% (CGT, full deferral cheaper below); Income tax, no loss offset vs CGT, 3% realised a year at 0.67% (CGT, 3% realised a year cheaper below); Income tax, losses carried forward vs CGT, full deferral at 0.53% (CGT, full deferral cheaper below); Income tax, losses carried forward vs CGT, 3% realised a year at 0.56% (CGT, 3% realised a year cheaper below); CGT, full deferral vs CGT, 3% realised a year at 0.37% (CGT, full deferral cheaper below); CGT, full deferral vs Stock wealth tax at 0.78% (CGT, full deferral cheaper below); CGT, full deferral vs Consumption tax at 0.77% (CGT, full deferral cheaper below)

## Revenue-level sweep, case/discounting g11/rf1, gamma 2: CEW in bp over 30 years (x = multiple of the model's mean level, 0.48%)

| revenue level a year | Flat symmetric WDT | Flat WDT, refunds capped (envelope) | Progressive symmetric WDT | Income tax, no loss offset | Income tax, losses carried forward | CGT, full deferral | CGT, 3% realised a year | CGT, 10% realised a year | Stock wealth tax | Consumption tax | cheapest |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24% (0.5x) | -425 | -479 | -355 | -591 | -494 | -376 | -400 | -442 | -703 | -519 | Progressive symmetric WDT |
| 0.48% (1.0x) | -890 | -990 | -764 | -1198 | -1016 | -760 | -812 | -903 | -1411 | -1038 | CGT, full deferral |
| 0.71% (1.5x) | -1400 | -1538 | -1235 | -1821 | -1571 | -1153 | -1237 | -1387 | -2125 | -1557 | CGT, full deferral |
| 0.95% (2.0x) | -1961 | -2128 | -1778 | -2464 | -2164 | -1555 | -1677 | -1898 | -2846 | -2076 | CGT, full deferral |
| 1.43% (3.0x) | -3271 | -3464 | -3123 | -3821 | -3492 | -2394 | -2614 | -3030 | -4314 | -3114 | CGT, full deferral |
| 1.90% (4.0x) | -4906 | -5079 | -4882 | -5308 | -5091 | -3292 | -3663 | – | -5836 | -4152 | CGT, full deferral |
| 2.38% (5.0x) | – | – | – | -7020 | – | -4277 | – | – | -7463 | -5190 | CGT, full deferral |
| 2.85% (6.0x) | – | – | – | – | – | – | – | – | – | -6228 | Consumption tax |

Order flips (linear interpolation between grid points): Flat symmetric WDT vs Consumption tax at 1.15% (Flat symmetric WDT cheaper below); Flat WDT, refunds capped (envelope) vs Consumption tax at 0.78% (Flat WDT, refunds capped (envelope) cheaper below); Progressive symmetric WDT vs CGT, full deferral at 0.44% (Progressive symmetric WDT cheaper below); Progressive symmetric WDT vs CGT, 3% realised a year at 0.72% (Progressive symmetric WDT cheaper below); Progressive symmetric WDT vs Consumption tax at 1.41% (Progressive symmetric WDT cheaper below); Income tax, losses carried forward vs Consumption tax at 0.62% (Income tax, losses carried forward cheaper below)

## Revenue-level sweep, case/discounting g11/rfm, gamma 2: CEW in bp over 30 years (x = multiple of the model's mean level, 0.48%)

| revenue level a year | Flat symmetric WDT | Flat WDT, refunds capped (envelope) | Progressive symmetric WDT | Income tax, no loss offset | Income tax, losses carried forward | CGT, full deferral | CGT, 3% realised a year | CGT, 10% realised a year | Stock wealth tax | Consumption tax | cheapest |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24% (0.5x) | -423 | -470 | -369 | -589 | -486 | -504 | -494 | -494 | -700 | -693 | Progressive symmetric WDT |
| 0.48% (1.0x) | -882 | -968 | -789 | -1188 | -996 | -1022 | -1003 | -1007 | -1400 | -1385 | Progressive symmetric WDT |
| 0.71% (1.5x) | -1380 | -1495 | -1266 | -1798 | -1530 | -1556 | -1531 | -1542 | -2099 | -2078 | Progressive symmetric WDT |
| 0.95% (2.0x) | -1921 | -2054 | -1804 | -2420 | -2093 | -2110 | -2082 | -2103 | -2797 | -2770 | Progressive symmetric WDT |
| 1.43% (3.0x) | -3149 | -3285 | -3076 | -3703 | -3318 | -3294 | -3275 | -3328 | -4191 | -4155 | Progressive symmetric WDT |
| 1.90% (4.0x) | -4605 | -4692 | -4596 | -5050 | -4708 | -4640 | – | – | -5580 | -5540 | Progressive symmetric WDT |
| 2.38% (5.0x) | – | – | – | -6476 | – | – | – | – | -6964 | -6926 | Income tax, no loss offset |
| 2.85% (6.0x) | – | – | – | – | – | – | – | – | -8338 | -8311 | Consumption tax |

Order flips (linear interpolation between grid points): Flat WDT, refunds capped (envelope) vs CGT, full deferral at 1.50% (Flat WDT, refunds capped (envelope) cheaper below); Flat WDT, refunds capped (envelope) vs CGT, 3% realised a year at 1.30% (Flat WDT, refunds capped (envelope) cheaper below); Income tax, losses carried forward vs CGT, full deferral at 1.15% (Income tax, losses carried forward cheaper below); Income tax, losses carried forward vs CGT, 3% realised a year at 0.73% (Income tax, losses carried forward cheaper below)

## Revenue-level sweep, case/discounting g11/q, gamma 2: CEW in bp over 30 years (x = multiple of the model's mean level, 0.48%)

| revenue level a year | Flat symmetric WDT | Flat WDT, refunds capped (envelope) | Progressive symmetric WDT | Income tax, no loss offset | Income tax, losses carried forward | CGT, full deferral | CGT, 3% realised a year | CGT, 10% realised a year | Stock wealth tax | Consumption tax | cheapest |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24% (0.5x) | -1334 | -1003 | -1490 | -790 | -959 | -1006 | -998 | -954 | -701 | -706 | Stock wealth tax |
| 0.48% (1.0x) | -2768 | -2035 | -3019 | -1580 | -1944 | -2077 | -2056 | -1933 | -1402 | -1412 | Stock wealth tax |
| 0.71% (1.5x) | -4246 | -3087 | -4412 | -2368 | -2952 | -3239 | -3198 | -2935 | -2104 | -2118 | Stock wealth tax |
| 0.95% (2.0x) | – | -4147 | – | -3154 | -3980 | -4553 | – | – | -2806 | -2825 | Stock wealth tax |
| 1.43% (3.0x) | – | – | – | -4714 | – | – | – | – | -4212 | -4237 | Stock wealth tax |
| 1.90% (4.0x) | – | – | – | -6247 | – | – | – | – | -5622 | -5649 | Stock wealth tax |
| 2.38% (5.0x) | – | – | – | – | – | – | – | – | -7035 | -7062 | Stock wealth tax |
| 2.85% (6.0x) | – | – | – | – | – | – | – | – | -8454 | -8474 | Stock wealth tax |

Order flips (linear interpolation between grid points): Flat WDT, refunds capped (envelope) vs CGT, 3% realised a year at 0.28% (CGT, 3% realised a year cheaper below)

## Revenue-level sweep, case/discounting g21/rf1, gamma 2: CEW in bp over 30 years (x = multiple of the model's mean level, 0.48%)

| revenue level a year | Flat symmetric WDT | Flat WDT, refunds capped (envelope) | Progressive symmetric WDT | Income tax, no loss offset | Income tax, losses carried forward | CGT, full deferral | CGT, 3% realised a year | CGT, 10% realised a year | Stock wealth tax | Consumption tax | cheapest |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24% (0.5x) | -489 | -513 | -396 | -593 | -523 | -370 | -402 | -450 | -697 | -455 | CGT, full deferral |
| 0.48% (1.0x) | -1007 | -1054 | -833 | -1203 | -1072 | -743 | -811 | -914 | -1402 | -911 | CGT, full deferral |
| 0.71% (1.5x) | -1559 | -1627 | -1319 | -1831 | -1649 | -1119 | -1227 | -1394 | -2116 | -1366 | CGT, full deferral |
| 0.95% (2.0x) | -2150 | -2236 | -1862 | -2481 | -2260 | -1499 | -1651 | -1894 | -2840 | -1821 | CGT, full deferral |
| 1.43% (3.0x) | -3478 | -3591 | -3160 | -3862 | -3612 | -2272 | -2528 | -2970 | -4330 | -2732 | CGT, full deferral |
| 1.90% (4.0x) | -5078 | -5209 | -4859 | -5405 | -5219 | -3066 | -3456 | -4203 | -5907 | -3642 | CGT, full deferral |
| 2.38% (5.0x) | – | – | – | -7273 | – | -3888 | -4458 | – | – | -4553 | CGT, full deferral |
| 2.85% (6.0x) | – | – | – | – | – | -4748 | – | – | – | -5463 | CGT, full deferral |

Order flips (linear interpolation between grid points): Progressive symmetric WDT vs CGT, 3% realised a year at 0.29% (Progressive symmetric WDT cheaper below); Progressive symmetric WDT vs Consumption tax at 0.84% (Progressive symmetric WDT cheaper below)

## Revenue-level sweep, case/discounting g21/rfm, gamma 2: CEW in bp over 30 years (x = multiple of the model's mean level, 0.48%)

| revenue level a year | Flat symmetric WDT | Flat WDT, refunds capped (envelope) | Progressive symmetric WDT | Income tax, no loss offset | Income tax, losses carried forward | CGT, full deferral | CGT, 3% realised a year | CGT, 10% realised a year | Stock wealth tax | Consumption tax | cheapest |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24% (0.5x) | -486 | -505 | -424 | -590 | -515 | -558 | -541 | -529 | -693 | -686 | Progressive symmetric WDT |
| 0.48% (1.0x) | -995 | -1031 | -887 | -1188 | -1049 | -1124 | -1093 | -1071 | -1386 | -1372 | Progressive symmetric WDT |
| 0.71% (1.5x) | -1529 | -1578 | -1391 | -1797 | -1601 | -1698 | -1655 | -1628 | -2078 | -2058 | Progressive symmetric WDT |
| 0.95% (2.0x) | -2090 | -2149 | -1939 | -2416 | -2175 | -2283 | -2231 | -2203 | -2770 | -2744 | Progressive symmetric WDT |
| 1.43% (3.0x) | -3306 | -3372 | -3179 | -3691 | -3397 | -3490 | -3434 | -3418 | -4150 | -4115 | Progressive symmetric WDT |
| 1.90% (4.0x) | -4666 | -4722 | -4609 | -5021 | -4737 | -4772 | -4742 | – | -5526 | -5487 | Progressive symmetric WDT |
| 2.38% (5.0x) | -6200 | -6226 | -6199 | -6422 | -6229 | -6207 | – | – | -6896 | -6859 | Progressive symmetric WDT |
| 2.85% (6.0x) | – | – | – | – | – | – | – | – | -8259 | -8231 | Consumption tax |

Order flips (linear interpolation between grid points): Flat WDT, refunds capped (envelope) vs CGT, full deferral at 2.25% (Flat WDT, refunds capped (envelope) cheaper below); Income tax, losses carried forward vs CGT, full deferral at 2.19% (Income tax, losses carried forward cheaper below)

## Revenue-level sweep, case/discounting g21/q, gamma 2: CEW in bp over 30 years (x = multiple of the model's mean level, 0.48%)

| revenue level a year | Flat symmetric WDT | Flat WDT, refunds capped (envelope) | Progressive symmetric WDT | Income tax, no loss offset | Income tax, losses carried forward | CGT, full deferral | CGT, 3% realised a year | CGT, 10% realised a year | Stock wealth tax | Consumption tax | cheapest |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24% (0.5x) | -1929 | -1360 | -2325 | -898 | -1270 | -1306 | -1315 | -1251 | -694 | -706 | Stock wealth tax |
| 0.48% (1.0x) | -3765 | -2684 | -4244 | -1784 | -2523 | -2661 | -2672 | -2493 | -1389 | -1412 | Stock wealth tax |
| 0.71% (1.5x) | -5442 | -3955 | -5695 | -2657 | -3747 | -4090 | -4091 | -3713 | -2085 | -2118 | Stock wealth tax |
| 0.95% (2.0x) | – | -5155 | – | -3515 | -4930 | -5657 | – | – | -2783 | -2825 | Stock wealth tax |
| 1.43% (3.0x) | – | – | – | -5176 | – | – | – | – | -4181 | -4237 | Stock wealth tax |
| 1.90% (4.0x) | – | – | – | -6741 | – | – | – | – | -5585 | -5649 | Stock wealth tax |
| 2.38% (5.0x) | – | – | – | – | – | – | – | – | -6998 | -7062 | Stock wealth tax |
| 2.85% (6.0x) | – | – | – | – | – | – | – | – | -8424 | -8474 | Stock wealth tax |

Order flips (linear interpolation between grid points): Flat WDT, refunds capped (envelope) vs CGT, full deferral at 0.51% (CGT, full deferral cheaper below); Flat WDT, refunds capped (envelope) vs CGT, 3% realised a year at 0.49% (CGT, 3% realised a year cheaper below)

## Heterogeneous returns: paper_tiers_paper_wealth/model (gamma 2, CEW in bp over 30 years by type; concentration = last over first type, ratio of mean terminal wealth)

| system | rate | Poor | Ok | Good | Great | concentration |
|---|---|---|---|---|---|---|
| no tax | – |  |  |  |  | 493.7 |
| Flat symmetric WDT | 7.67% | 521 | -85 | -731 | -1212 | 415.0 |
| Flat WDT, refunds capped (envelope) | 7.63% | -41 | -256 | -761 | -1217 | 428.6 |
| Progressive symmetric WDT | x0.10 of the schedule | 23 | -14 | -367 | -1195 | 422.8 |
| Income tax, no loss offset | 6.77% | -465 | -667 | -966 | -1251 | 450.4 |
| Income tax, losses carried forward | 7.53% | -90 | -300 | -782 | -1220 | 430.9 |
| CGT, full deferral | 7.72% | -16 | -171 | -487 | -633 | 463.7 |
| Stock wealth tax | 0.52% | -1478 | -1444 | -1404 | -1373 | 499.6 |
| Consumption tax | 6.63% | -663 | -663 | -663 | -663 | 493.7 |

## Heterogeneous returns: paper_tiers_equal_wealth/model (gamma 2, CEW in bp over 30 years by type; concentration = last over first type, ratio of mean terminal wealth)

| system | rate | Poor | Ok | Good | Great | concentration |
|---|---|---|---|---|---|---|
| no tax | – |  |  |  |  | 10.3 |
| Flat symmetric WDT | 11.95% | 811 | -142 | -1124 | -1832 | 7.8 |
| Flat WDT, refunds capped (envelope) | 11.12% | -61 | -375 | -1096 | -1730 | 8.3 |
| Progressive symmetric WDT | x0.44 of the schedule | 267 | -58 | -729 | -1546 | 8.1 |
| Income tax, no loss offset | 8.52% | -583 | -834 | -1202 | -1550 | 9.1 |
| Income tax, losses carried forward | 10.80% | -129 | -429 | -1106 | -1708 | 8.4 |
| CGT, full deferral | 11.31% | -23 | -253 | -716 | -929 | 9.3 |
| Stock wealth tax | 0.52% | -1469 | -1435 | -1396 | -1365 | 10.4 |
| Consumption tax | 8.41% | -841 | -841 | -841 | -841 | 10.3 |

## Heterogeneous returns: persistent_sd55_5types/model (gamma 2, CEW in bp over 30 years by type; concentration = last over first type, ratio of mean terminal wealth)

| system | rate | z-1.28 | z-0.52 | z+0.00 | z+0.52 | z+1.28 | concentration |
|---|---|---|---|---|---|---|---|
| no tax | – |  |  |  |  |  | 60.7 |
| Flat symmetric WDT | 8.35% | 1484 | 263 | -455 | -1089 | -1878 | 43.5 |
| Flat WDT, refunds capped (envelope) | 7.83% | 13 | -111 | -502 | -1041 | -1774 | 48.8 |
| Progressive symmetric WDT | x0.20 of the schedule | 192 | 68 | -164 | -561 | -1443 | 49.4 |
| Income tax, no loss offset | 6.77% | -280 | -550 | -810 | -1121 | -1624 | 51.8 |
| Income tax, losses carried forward | 7.70% | -25 | -160 | -535 | -1049 | -1757 | 49.2 |
| CGT, full deferral | 7.66% | -0 | -56 | -338 | -576 | -707 | 56.3 |
| Stock wealth tax | 0.52% | -1520 | -1460 | -1421 | -1384 | -1334 | 62.0 |
| Consumption tax | 6.53% | -653 | -653 | -653 | -653 | -653 | 60.7 |

## Heterogeneous returns: paper_tiers_paper_wealth/paper2pct (gamma 2, CEW in bp over 30 years by type; concentration = last over first type, ratio of mean terminal wealth)

| system | rate | Poor | Ok | Good | Great | concentration |
|---|---|---|---|---|---|---|
| no tax | – |  |  |  |  | 493.7 |
| Flat symmetric WDT | 56.01% | 3654 | -1091 | -4555 | -6330 | 136.4 |
| Flat WDT, refunds capped (envelope) | 55.73% | -384 | -1972 | -4660 | -6341 | 173.2 |
| Progressive symmetric WDT | x0.76 of the schedule | 188 | -128 | -2544 | -6391 | 152.2 |
| Income tax, no loss offset | 48.23% | -2961 | -3991 | -5275 | -6274 | 252.9 |
| Income tax, losses carried forward | 55.22% | -682 | -2142 | -4694 | -6332 | 179.1 |
| CGT, full deferral | 32.45% | -70 | -763 | -2076 | -2670 | 364.5 |
| Stock wealth tax | out of reach |  |  |  |  | – |
| Consumption tax | 27.90% | -2790 | -2790 | -2790 | -2790 | 493.7 |

## Heterogeneous returns: paper_tiers_equal_wealth/paper2pct (gamma 2, CEW in bp over 30 years by type; concentration = last over first type, ratio of mean terminal wealth)

| system | rate | Poor | Ok | Good | Great | concentration |
|---|---|---|---|---|---|---|
| no tax | – |  |  |  |  | 10.3 |
| Flat symmetric WDT | out of reach |  |  |  |  | – |
| Flat WDT, refunds capped (envelope) | out of reach |  |  |  |  | – |
| Progressive symmetric WDT | out of reach |  |  |  |  | – |
| Income tax, no loss offset | 61.21% | -3626 | -4799 | -6181 | -7186 | 4.4 |
| Income tax, losses carried forward | out of reach |  |  |  |  | – |
| CGT, full deferral | 47.59% | -108 | -1165 | -3074 | -3924 | 6.3 |
| Stock wealth tax | 3.32% | -6454 | -6358 | -6246 | -6156 | 11.1 |
| Consumption tax | 35.36% | -3536 | -3536 | -3536 | -3536 | 10.3 |

## Heterogeneous returns: persistent_sd55_5types/paper2pct (gamma 2, CEW in bp over 30 years by type; concentration = last over first type, ratio of mean terminal wealth)

| system | rate | z-1.28 | z-0.52 | z+0.00 | z+0.52 | z+1.28 | concentration |
|---|---|---|---|---|---|---|---|
| no tax | – |  |  |  |  |  | 60.7 |
| Flat symmetric WDT | out of reach |  |  |  |  |  | – |
| Flat WDT, refunds capped (envelope) | out of reach |  |  |  |  |  | – |
| Progressive symmetric WDT | out of reach |  |  |  |  |  | – |
| Income tax, no loss offset | 62.53% | -2400 | -4214 | -5586 | -6842 | -8212 | 13.4 |
| Income tax, losses carried forward | out of reach |  |  |  |  |  | – |
| CGT, full deferral | 32.20% | -0 | -254 | -1466 | -2436 | -2976 | 42.3 |
| Stock wealth tax | out of reach |  |  |  |  |  | – |
| Consumption tax | 27.45% | -2745 | -2745 | -2745 | -2745 | -2745 | 60.7 |

## Sensitivities (case g11, lognormal, gamma 2; CEW bp over the horizon): sd, discount rate, horizon

| variant | revenue level | Flat symmetric WDT | Flat WDT, refunds capped (envelope) | Progressive symmetric WDT | Income tax, no loss offset | Income tax, losses carried forward | CGT, full deferral | Stock wealth tax | Consumption tax |
|---|---|---|---|---|---|---|---|---|---|
| base | 0.48% | -887 | -987 | -760 | -1194 | -1012 | -754 | -1411 | -1032 |
| base | 2.00% | out of reach | -5454 | out of reach | -5629 | -5459 | -3454 | -6162 | -4340 |
| sigma15 | 0.48% | 401 | -425 | 260 | -1016 | -593 | -340 | -1451 | -1022 |
| sigma15 | 2.00% | out of reach | -3866 | out of reach | -5040 | -4061 | -1816 | -6279 | -4300 |
| sigma22 | 0.48% | 2969 | 96 | 1022 | -850 | -323 | -103 | -1520 | -1006 |
| sigma22 | 2.00% | out of reach | -1224 | out of reach | -4411 | -2496 | -591 | -6474 | -4231 |
| rf0 | 0.48% | -890 | -996 | -748 | -1198 | -1021 | -664 | -1416 | -911 |
| rf0 | 2.00% | out of reach | out of reach | out of reach | -5799 | out of reach | -2999 | -6326 | -3830 |
| rf2 | 0.48% | -883 | -977 | -772 | -1190 | -1003 | -862 | -1406 | -1176 |
| rf2 | 2.00% | -5111 | -5228 | -5106 | -5480 | -5233 | -4025 | -6016 | -4947 |
| rf_m | 0.48% | -880 | -966 | -787 | -1185 | -992 | -1013 | -1400 | -1376 |
| rf_m | 2.00% | -4932 | -5004 | -4930 | -5330 | -5011 | -4897 | -5867 | -5789 |
| n10 | 0.48% | -290 | -350 | -278 | -394 | -355 | -306 | -467 | -420 |
| n10 | 2.00% | -1466 | -1600 | -1457 | -1712 | -1609 | -1382 | -1969 | -1765 |
| n50 | 0.48% | -1557 | -1672 | -1184 | -2046 | -1717 | -1121 | -2386 | -1432 |
| n50 | 2.00% | out of reach | out of reach | out of reach | out of reach | out of reach | -5063 | out of reach | -6022 |
| W0 = 1.5 W_min | 0.48% | -887 | -987 | -745 | -1194 | -1012 | -754 | -1411 | -1032 |
| W0 = 1.5 W_min | 2.00% | out of reach | -5454 | out of reach | -5629 | -5459 | -3454 | -6162 | -4340 |
| W0 = 10 W_min | 0.48% | -887 | -987 | -798 | -1194 | -1012 | -754 | -1411 | -1032 |
| W0 = 10 W_min | 2.00% | out of reach | -5454 | out of reach | -5629 | -5459 | -3454 | -6162 | -4340 |
| W0 = 30 W_min | 0.48% | -887 | -987 | -838 | -1194 | -1012 | -754 | -1411 | -1032 |
| W0 = 30 W_min | 2.00% | out of reach | -5454 | out of reach | -5629 | -5459 | -3454 | -6162 | -4340 |
| W_min indexed at 1.57% | 0.48% | -887 | -987 | -778 | -1194 | -1012 | -754 | -1411 | -1032 |
| W_min indexed at 1.57% | 2.00% | out of reach | -5454 | out of reach | -5629 | -5459 | -3454 | -6162 | -4340 |
| W_min indexed at 3.15% | 0.48% | -887 | -987 | -801 | -1194 | -1012 | -754 | -1411 | -1032 |
| W_min indexed at 3.15% | 2.00% | out of reach | -5454 | out of reach | -5629 | -5459 | -3454 | -6162 | -4340 |
| Q pricing | 0.48% | -2774 | -2038 | -3023 | -1581 | -1946 | -2062 | -1402 | -1408 |
| Q pricing | 2.00% | out of reach | out of reach | out of reach | -6563 | out of reach | out of reach | -5912 | -5922 |
| Q pricing, sd 15% | 0.48% | 135 | -763 | 27 | -1202 | -907 | -751 | -1441 | -1396 |
| Q pricing, sd 15% | 2.00% | out of reach | out of reach | out of reach | -5479 | out of reach | out of reach | -6026 | -5873 |
| Q pricing, sd 22.2% | 0.48% | 7658 | 114 | 5361 | -960 | -433 | -194 | -1510 | -1375 |
| Q pricing, sd 22.2% | 2.00% | out of reach | out of reach | out of reach | -4639 | -3194 | out of reach | -6220 | -5782 |
| Q pricing, n 50 | 0.48% | -4443 | -3575 | -4992 | -2629 | -3391 | -3449 | -2337 | -2348 |
| Q pricing, n 50 | 2.00% | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | -9895 | -9873 |

## CGT lock-in (M14 style): cost of a CGT that realises the embedded gain on a switch to a diversified asset

| CGT rate | sd of asset A | embedded gain share | cost, bp of CE | locked in (stays in A) |
|---|---|---|---|---|
| 17.7% | 15.0% | 0.0 | 0 | False |
| 17.7% | 15.0% | 0.2 | 164 | False |
| 17.7% | 15.0% | 0.4 | 326 | False |
| 17.7% | 15.0% | 0.6 | 493 | False |
| 17.7% | 15.0% | 0.8 | 670 | False |
| 17.7% | 15.0% | 0.9 | 764 | False |
| 17.7% | 22.2% | 0.0 | 0 | False |
| 17.7% | 22.2% | 0.2 | 164 | False |
| 17.7% | 22.2% | 0.4 | 326 | False |
| 17.7% | 22.2% | 0.6 | 493 | False |
| 17.7% | 22.2% | 0.8 | 670 | False |
| 17.7% | 22.2% | 0.9 | 764 | False |
| 24.0% | 15.0% | 0.0 | 0 | False |
| 24.0% | 15.0% | 0.2 | 218 | False |
| 24.0% | 15.0% | 0.4 | 439 | False |
| 24.0% | 15.0% | 0.6 | 675 | False |
| 24.0% | 15.0% | 0.8 | 932 | False |
| 24.0% | 15.0% | 0.9 | 1071 | False |
| 24.0% | 22.2% | 0.0 | 0 | False |
| 24.0% | 22.2% | 0.2 | 218 | False |
| 24.0% | 22.2% | 0.4 | 439 | False |
| 24.0% | 22.2% | 0.6 | 675 | False |
| 24.0% | 22.2% | 0.8 | 932 | False |
| 24.0% | 22.2% | 0.9 | 1071 | False |

## The old paper's series against the JST file (UK, 1947 to 2019)

| series | mean % | sd % (n-1) | geometric % |
|---|---|---|---|
| eq_capgain_nominal | 8.86 | 24.26 | 6.41 |
| eq_capgain_real | 3.78 | 21.40 | 1.53 |
| eq_tr_nominal | 13.59 | 25.27 | 11.10 |
| eq_tr_real | 8.26 | 22.10 | 6.01 |
| housing_capgain_nominal | 7.62 | 8.70 | 7.29 |
| housing_capgain_real | 2.70 | 8.35 | 2.37 |
| housing_tr_nominal | 11.58 | 8.83 | 11.25 |
| housing_tr_real | 6.48 | 8.53 | 6.15 |
| bond_tr_nominal | 6.95 | 12.60 | 6.26 |
| bond_tr_real | 2.01 | 11.38 | 1.39 |
| capital_tr_nominal | 10.45 | 8.37 | 10.15 |
| capital_tr_real | 5.37 | 7.56 | 5.10 |
| risky_tr_nominal | 12.63 | 9.98 | 12.21 |
| risky_tr_real | 7.46 | 9.21 | 7.07 |
| safe_tr_nominal | 6.27 | 7.19 | 6.04 |
| safe_tr_real | 1.38 | 6.43 | 1.18 |

What the old paper's own rates imply: {"mean_gain_implied_by_wdt_rate_pct": 5.9873, "mean_positive_gain_implied_by_income_rate_pct": 6.2369, "base_implied_by_stock_rate": 1.0599, "base_implied_by_consumption_rate": 1.04, "implied_expected_loss_part_pct": 0.2496, "revenue_at_stated_mean_and_wdt_rate_pct": 3.4907, "rate_for_2pct_at_stated_mean_pct": 19.1388}

| gain mean | sd | gamma | flat WDT rate | flat WDT CEW (one period, bp) | income rate | income CEW (bp) |
|---|---|---|---|---|---|---|
| 5.99% | 8.31% | 1.0 | 33.41% | -172 | 27.98% | -177 |
| 5.99% | 8.31% | 2.0 | 33.41% | -156 | 27.98% | -164 |
| 5.99% | 8.31% | 4.0 | 33.41% | -124 | 27.98% | -140 |
| 10.45% | 8.31% | 1.0 | 19.14% | -172 | 19.14% | -172 |
| 10.45% | 8.31% | 2.0 | 19.14% | -163 | 19.14% | -163 |
| 10.45% | 8.31% | 4.0 | 19.14% | -145 | 19.14% | -145 |

(The paper's Ver. B reports flat WDT -1.8198, -1.7525, -1.6188% and income tax the same, at rate 33.404%.)
