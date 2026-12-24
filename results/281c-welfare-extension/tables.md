# 281c tables (20000 paths, B = 200, commit 07189e0; gamma 2; certainty-equivalent wealth over 30 years against no tax, bp; negative = worse for the taxpayer; model revenue level 0.476% of wealth a year)

## Stage 0 and checks

| file | lines | differing lines | result | largest numeric difference | run on the file's own numerics path |
|---|---|---|---|---|---|
| 259c/tables.md | 727 | 0 | identical | 0.0e+00 | True |
| 259c/headline.csv | 823 | 0 | identical | 0.0e+00 | True |
| 259c/sweep.csv | 2161 | 0 | identical | 0.0e+00 | True |
| 271c/tables.md | 398 | 0 | identical | 0.0e+00 | True |
| 271c/sweep.csv | 991 | 0 | identical | 0.0e+00 | True |
| 271c/flips.csv | 46 | 0 | identical | 0.0e+00 | True |

| check (max abs difference) | value |
|---|---|
| phi1_equals_income_tax | 0.0e+00 |
| phi0_raises_nothing | 0.0e+00 |
| first_29_years_equal_259c_cgt | 0.0e+00 |
| simulate_equals_receipts | 0.0e+00 |
| rates here against risk.one (271c) at theta 0.5 | 0.0e+00 |
| uplift revenue on a rate grid above that at 99% | 0.0e+00 |

## A. One price for all systems (271c convention): rate and CEW [95%]

### g0, 1x

| system | theta 0 rate | theta 0 CEW | theta 0.2 rate | theta 0.2 CEW | theta 0.5 rate | theta 0.5 CEW | theta 1 rate | theta 1 CEW |
|---|---|---|---|---|---|---|---|---|
| Flat symmetric WDT | 25.85% | -628 [-646, -612] | 29.54% | -734 [-754, -716] | 37.08% | -962 [-986, -940] | 59.79% | -1725 [-1760, -1692] |
| Flat WDT, refunds capped by the envelope | 22.36% | -900 [-910, -890] | 24.71% | -996 [-1007, -985] | 28.95% | -1170 [-1183, -1157] | 38.20% | -1551 [-1567, -1535] |
| Progressive symmetric WDT | x1.84 | -562 [-578, -545] | x2.18 | -679 [-698, -660] | x2.88 | -935 [-959, -911] | x5.09 | -1782 [-1818, -1746] |
| Income tax, no loss offset | 11.85% | -1195 [-1199, -1190] | 12.57% | -1262 [-1267, -1257] | 13.74% | -1373 [-1378, -1368] | 15.96% | -1579 [-1585, -1573] |
| Income tax, losses carried forward | 20.83% | -943 [-953, -935] | 22.92% | -1036 [-1046, -1027] | 26.64% | -1200 [-1212, -1190] | 34.62% | -1549 [-1563, -1536] |
| CGT, full deferral (phi 0) | 26.57% | -744 [-753, -734] | 29.96% | -845 [-855, -834] | 36.38% | -1041 [-1053, -1027] | 52.04% | -1547 [-1564, -1527] |
| CGT, 3% of the holding realised a year | 27.73% | -787 [-797, -778] | 31.45% | -888 [-898, -878] | 38.63% | -1079 [-1091, -1067] | 56.89% | -1546 [-1562, -1529] |
| CGT, 10% realised a year | 27.06% | -882 [-890, -874] | 30.46% | -978 [-988, -970] | 36.85% | -1153 [-1164, -1143] | 52.21% | -1538 [-1552, -1525] |
| Stock wealth tax | 0.51% | -1421 [-1421, -1421] | 0.53% | -1462 [-1462, -1462] | 0.55% | -1526 [-1526, -1526] | 0.60% | -1637 [-1637, -1636] |
| Consumption tax | 12.19% | -1219 [-1219, -1219] | 12.91% | -1291 [-1291, -1291] | 14.09% | -1409 [-1409, -1409] | 16.31% | -1631 [-1631, -1631] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | 86.97% | -888 [-897, -879] | 98.31% | -984 [-994, -974] | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | 40.12% | -930 [-938, -921] | 44.96% | -1023 [-1032, -1014] | 54.05% | -1189 [-1200, -1179] | 75.86% | -1544 [-1558, -1532] |

### g0, 2x

| system | theta 0 rate | theta 0 CEW | theta 0.2 rate | theta 0.2 CEW | theta 0.5 rate | theta 0.5 CEW | theta 1 rate | theta 1 CEW |
|---|---|---|---|---|---|---|---|---|
| Flat symmetric WDT | 56.44% | -1606 [-1640, -1574] | 64.65% | -1901 [-1938, -1866] | 81.44% | -2535 [-2578, -2494] | out of reach | out of reach |
| Flat WDT, refunds capped by the envelope | 48.78% | -1990 [-2009, -1970] | 54.01% | -2207 [-2227, -2185] | 63.37% | -2595 [-2618, -2571] | 83.62% | -3428 [-3455, -3400] |
| Progressive symmetric WDT | x4.46 | -1539 [-1572, -1506] | x5.31 | -1870 [-1907, -1833] | x7.09 | -2552 [-2594, -2510] | out of reach | out of reach |
| Income tax, no loss offset | 25.89% | -2450 [-2458, -2441] | 27.50% | -2584 [-2593, -2575] | 30.18% | -2802 [-2811, -2792] | 35.26% | -3201 [-3211, -3190] |
| Income tax, losses carried forward | 46.21% | -2045 [-2062, -2028] | 51.07% | -2249 [-2268, -2231] | 59.79% | -2610 [-2631, -2590] | 78.78% | -3372 [-3396, -3346] |
| CGT, full deferral (phi 0) | 53.15% | -1585 [-1602, -1564] | 59.91% | -1819 [-1838, -1796] | 72.75% | -2294 [-2317, -2268] | out of reach | out of reach |
| CGT, 3% of the holding realised a year | 62.63% | -1688 [-1706, -1670] | 72.30% | -1923 [-1943, -1903] | 92.04% | -2388 [-2412, -2364] | out of reach | out of reach |
| CGT, 10% realised a year | 68.74% | -1904 [-1921, -1889] | 79.55% | -2121 [-2140, -2104] | out of reach | out of reach | out of reach | out of reach |
| Stock wealth tax | 1.12% | -2852 [-2852, -2851] | 1.16% | -2932 [-2933, -2931] | 1.22% | -3057 [-3058, -3056] | 1.32% | -3272 [-3273, -3271] |
| Consumption tax | 24.38% | -2438 [-2438, -2438] | 25.82% | -2582 [-2582, -2582] | 28.18% | -2818 [-2818, -2818] | 32.62% | -3262 [-3262, -3262] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |

### g0, 3x

| system | theta 0 rate | theta 0 CEW | theta 0.2 rate | theta 0.2 CEW | theta 0.5 rate | theta 0.5 CEW | theta 1 rate | theta 1 CEW |
|---|---|---|---|---|---|---|---|---|
| Flat symmetric WDT | 94.01% | -3029 [-3073, -2985] | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| Flat WDT, refunds capped by the envelope | 81.21% | -3330 [-3356, -3302] | 90.08% | -3690 [-3719, -3661] | out of reach | out of reach | out of reach | out of reach |
| Progressive symmetric WDT | x8.38 | -3023 [-3068, -2979] | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| Income tax, no loss offset | 43.12% | -3780 [-3793, -3769] | 45.96% | -3979 [-3992, -3967] | 50.68% | -4298 [-4311, -4286] | 59.74% | -4869 [-4883, -4856] |
| Income tax, losses carried forward | 78.64% | -3366 [-3390, -3341] | 87.46% | -3708 [-3734, -3681] | out of reach | out of reach | out of reach | out of reach |
| CGT, full deferral (phi 0) | 79.72% | -2571 [-2597, -2544] | 89.87% | -3008 [-3037, -2977] | out of reach | out of reach | out of reach | out of reach |
| CGT, 3% of the holding realised a year | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT, 10% realised a year | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| Stock wealth tax | 1.87% | -4295 [-4296, -4295] | 1.93% | -4413 [-4414, -4412] | 2.04% | -4596 [-4597, -4595] | 2.24% | -4907 [-4908, -4906] |
| Consumption tax | 36.57% | -3657 [-3657, -3657] | 38.72% | -3872 [-3872, -3872] | 42.26% | -4226 [-4226, -4226] | 48.92% | -4892 [-4892, -4892] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |

### g11, 1x

| system | theta 0 rate | theta 0 CEW | theta 0.2 rate | theta 0.2 CEW | theta 0.5 rate | theta 0.5 CEW | theta 1 rate | theta 1 CEW |
|---|---|---|---|---|---|---|---|---|
| Flat symmetric WDT | 16.40% | -900 [-910, -889] | 20.34% | -1117 [-1130, -1104] | 29.60% | -1627 [-1645, -1609] | 72.66% | -3914 [-3945, -3882] |
| Flat WDT, refunds capped by the envelope | 15.65% | -1000 [-1008, -992] | 18.99% | -1208 [-1217, -1198] | 25.99% | -1639 [-1651, -1626] | 46.68% | -2858 [-2877, -2839] |
| Progressive symmetric WDT | x0.97 | -775 [-786, -764] | x1.30 | -1028 [-1042, -1014] | x2.12 | -1640 [-1660, -1618] | x6.33 | -4124 [-4158, -4089] |
| Income tax, no loss offset | 10.23% | -1201 [-1205, -1197] | 11.62% | -1353 [-1358, -1349] | 14.10% | -1621 [-1626, -1615] | 19.56% | -2184 [-2190, -2176] |
| Income tax, losses carried forward | 14.96% | -1022 [-1029, -1013] | 18.02% | -1223 [-1232, -1212] | 24.35% | -1630 [-1641, -1616] | 42.58% | -2733 [-2750, -2712] |
| CGT, full deferral (phi 0) | 17.13% | -767 [-773, -760] | 21.13% | -950 [-958, -942] | 30.15% | -1372 [-1383, -1361] | 62.53% | -2990 [-3011, -2968] |
| CGT, 3% of the holding realised a year | 17.67% | -820 [-827, -813] | 22.02% | -1011 [-1019, -1003] | 32.08% | -1439 [-1451, -1428] | 71.70% | -2956 [-2977, -2934] |
| CGT, 10% realised a year | 17.84% | -911 [-917, -904] | 22.19% | -1108 [-1115, -1099] | 32.03% | -1521 [-1532, -1510] | 67.70% | -2723 [-2741, -2704] |
| Stock wealth tax | 0.51% | -1411 [-1411, -1410] | 0.55% | -1505 [-1505, -1505] | 0.61% | -1657 [-1657, -1656] | 0.73% | -1932 [-1932, -1931] |
| Consumption tax | 10.38% | -1038 [-1038, -1038] | 11.74% | -1174 [-1174, -1174] | 14.18% | -1418 [-1418, -1418] | 19.47% | -1947 [-1947, -1947] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | 58.06% | -962 [-969, -953] | 71.72% | -1156 [-1164, -1145] | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | 27.41% | -990 [-997, -982] | 33.78% | -1185 [-1193, -1175] | 48.16% | -1585 [-1596, -1572] | out of reach | out of reach |

### g11, 2x

| system | theta 0 rate | theta 0 CEW | theta 0.2 rate | theta 0.2 CEW | theta 0.5 rate | theta 0.5 CEW | theta 1 rate | theta 1 CEW |
|---|---|---|---|---|---|---|---|---|
| Flat symmetric WDT | 36.00% | -1978 [-1998, -1957] | 44.90% | -2462 [-2486, -2437] | 65.94% | -3573 [-3602, -3542] | out of reach | out of reach |
| Flat WDT, refunds capped by the envelope | 34.40% | -2145 [-2160, -2129] | 41.95% | -2587 [-2605, -2569] | 57.87% | -3481 [-3502, -3459] | out of reach | out of reach |
| Progressive symmetric WDT | x2.34 | -1796 [-1818, -1773] | x3.19 | -2375 [-2401, -2347] | x5.35 | -3645 [-3678, -3611] | out of reach | out of reach |
| Income tax, no loss offset | 22.46% | -2470 [-2477, -2461] | 25.65% | -2773 [-2781, -2764] | 31.44% | -3297 [-3306, -3287] | 44.34% | -4347 [-4358, -4335] |
| Income tax, losses carried forward | 33.13% | -2174 [-2187, -2156] | 40.28% | -2599 [-2615, -2579] | 55.33% | -3447 [-3467, -3422] | out of reach | out of reach |
| CGT, full deferral (phi 0) | 34.26% | -1568 [-1580, -1555] | 42.26% | -1956 [-1971, -1940] | 60.31% | -2872 [-2893, -2851] | out of reach | out of reach |
| CGT, 3% of the holding realised a year | 38.21% | -1691 [-1705, -1678] | 48.55% | -2101 [-2117, -2084] | 74.22% | -3045 [-3066, -3022] | out of reach | out of reach |
| CGT, 10% realised a year | 42.34% | -1912 [-1925, -1898] | 54.78% | -2334 [-2349, -2317] | 86.49% | -3215 [-3234, -3194] | out of reach | out of reach |
| Stock wealth tax | 1.13% | -2845 [-2846, -2844] | 1.22% | -3033 [-3033, -3032] | 1.37% | -3332 [-3333, -3332] | 1.65% | -3867 [-3868, -3867] |
| Consumption tax | 20.76% | -2076 [-2076, -2076] | 23.49% | -2349 [-2349, -2349] | 28.37% | -2837 [-2837, -2837] | 38.95% | -3895 [-3895, -3895] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | 69.72% | -2097 [-2111, -2081] | 90.83% | -2516 [-2531, -2497] | out of reach | out of reach | out of reach | out of reach |

### g11, 3x

| system | theta 0 rate | theta 0 CEW | theta 0.2 rate | theta 0.2 CEW | theta 0.5 rate | theta 0.5 CEW | theta 1 rate | theta 1 CEW |
|---|---|---|---|---|---|---|---|---|
| Flat symmetric WDT | 60.44% | -3287 [-3316, -3258] | 76.05% | -4084 [-4115, -4051] | out of reach | out of reach | out of reach | out of reach |
| Flat WDT, refunds capped by the envelope | 57.87% | -3481 [-3503, -3459] | 71.18% | -4184 [-4207, -4160] | out of reach | out of reach | out of reach | out of reach |
| Progressive symmetric WDT | x4.43 | -3140 [-3171, -3107] | x6.19 | -4060 [-4094, -4025] | out of reach | out of reach | out of reach | out of reach |
| Income tax, no loss offset | 37.72% | -3828 [-3837, -3816] | 43.46% | -4281 [-4291, -4268] | 54.05% | -5040 [-5051, -5027] | 78.34% | -6460 [-6472, -6446] |
| Income tax, losses carried forward | 56.35% | -3502 [-3522, -3477] | 69.44% | -4182 [-4205, -4154] | 97.81% | -5492 [-5519, -5461] | out of reach | out of reach |
| CGT, full deferral (phi 0) | 51.39% | -2411 [-2429, -2393] | 63.39% | -3036 [-3057, -3014] | 90.46% | -4602 [-4629, -4572] | out of reach | out of reach |
| CGT, 3% of the holding realised a year | 62.73% | -2634 [-2653, -2614] | 81.88% | -3310 [-3331, -3286] | out of reach | out of reach | out of reach | out of reach |
| CGT, 10% realised a year | 79.76% | -3048 [-3067, -3028] | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| Stock wealth tax | 1.90% | -4313 [-4314, -4312] | 2.07% | -4593 [-4594, -4592] | 2.35% | -5036 [-5036, -5035] | 2.91% | -5808 [-5809, -5807] |
| Consumption tax | 31.14% | -3114 [-3114, -3114] | 35.23% | -3523 [-3523, -3523] | 42.55% | -4255 [-4255, -4255] | 58.42% | -5842 [-5842, -5842] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |

### g21, 1x

| system | theta 0 rate | theta 0 CEW | theta 0.2 rate | theta 0.2 CEW | theta 0.5 rate | theta 0.5 CEW | theta 1 rate | theta 1 CEW |
|---|---|---|---|---|---|---|---|---|
| Flat symmetric WDT | 12.45% | -1012 [-1020, -1004] | 16.35% | -1318 [-1328, -1308] | 26.18% | -2064 [-2079, -2050] | 86.81% | -5817 [-5843, -5795] |
| Flat WDT, refunds capped by the envelope | 12.22% | -1058 [-1066, -1051] | 15.84% | -1358 [-1367, -1349] | 24.26% | -2031 [-2044, -2019] | 55.97% | -4261 [-4283, -4242] |
| Progressive symmetric WDT | x0.62 | -839 [-847, -831] | x0.92 | -1203 [-1215, -1192] | x1.74 | -2140 [-2158, -2123] | x7.73 | -5989 [-6015, -5967] |
| Income tax, no loss offset | 9.06% | -1204 [-1208, -1201] | 10.93% | -1436 [-1441, -1432] | 14.53% | -1868 [-1874, -1863] | 23.56% | -2866 [-2875, -2859] |
| Income tax, losses carried forward | 11.85% | -1076 [-1083, -1069] | 15.24% | -1368 [-1377, -1360] | 23.02% | -2010 [-2022, -1999] | 51.50% | -4060 [-4079, -4042] |
| CGT, full deferral (phi 0) | 12.91% | -745 [-749, -741] | 16.88% | -977 [-983, -972] | 26.68% | -1555 [-1564, -1547] | 73.22% | -4469 [-4490, -4450] |
| CGT, 3% of the holding realised a year | 13.22% | -814 [-819, -810] | 17.48% | -1064 [-1070, -1058] | 28.39% | -1675 [-1685, -1666] | 88.56% | -4471 [-4494, -4452] |
| CGT, 10% realised a year | 13.43% | -917 [-923, -912] | 17.86% | -1188 [-1195, -1181] | 29.13% | -1814 [-1825, -1804] | 86.68% | -4024 [-4044, -4008] |
| Stock wealth tax | 0.52% | -1402 [-1402, -1401] | 0.58% | -1548 [-1549, -1548] | 0.67% | -1789 [-1790, -1789] | 0.87% | -2246 [-2247, -2246] |
| Consumption tax | 9.09% | -909 [-909, -909] | 10.91% | -1091 [-1091, -1091] | 14.36% | -1436 [-1436, -1436] | 22.82% | -2282 [-2282, -2282] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | 45.23% | -1008 [-1014, -1002] | 59.01% | -1275 [-1283, -1268] | 94.99% | -1898 [-1910, -1888] | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | 21.30% | -1030 [-1036, -1024] | 27.94% | -1305 [-1313, -1298] | 44.78% | -1924 [-1935, -1913] | out of reach | out of reach |

### g21, 2x

| system | theta 0 rate | theta 0 CEW | theta 0.2 rate | theta 0.2 CEW | theta 0.5 rate | theta 0.5 CEW | theta 1 rate | theta 1 CEW |
|---|---|---|---|---|---|---|---|---|
| Flat symmetric WDT | 27.46% | -2159 [-2174, -2144] | 36.43% | -2803 [-2822, -2786] | 59.32% | -4302 [-4326, -4280] | out of reach | out of reach |
| Flat WDT, refunds capped by the envelope | 26.99% | -2242 [-2256, -2229] | 35.35% | -2866 [-2883, -2850] | 55.04% | -4203 [-4224, -4184] | out of reach | out of reach |
| Progressive symmetric WDT | x1.49 | -1871 [-1888, -1855] | x2.26 | -2663 [-2685, -2644] | x4.53 | -4441 [-4469, -4417] | out of reach | out of reach |
| Income tax, no loss offset | 19.98% | -2483 [-2491, -2477] | 24.35% | -2948 [-2957, -2941] | 32.93% | -3786 [-3796, -3778] | 55.14% | -5561 [-5573, -5551] |
| Income tax, losses carried forward | 26.27% | -2267 [-2281, -2255] | 34.26% | -2874 [-2889, -2859] | 53.07% | -4160 [-4180, -4142] | out of reach | out of reach |
| CGT, full deferral (phi 0) | 25.81% | -1504 [-1512, -1495] | 33.76% | -1979 [-1989, -1968] | 53.36% | -3183 [-3199, -3167] | out of reach | out of reach |
| CGT, 3% of the holding realised a year | 28.06% | -1657 [-1667, -1648] | 37.83% | -2174 [-2186, -2162] | 64.69% | -3462 [-3480, -3445] | out of reach | out of reach |
| CGT, 10% realised a year | 30.81% | -1900 [-1912, -1890] | 42.77% | -2469 [-2483, -2457] | 77.99% | -3769 [-3789, -3754] | out of reach | out of reach |
| Stock wealth tax | 1.14% | -2839 [-2840, -2839] | 1.28% | -3135 [-3135, -3134] | 1.53% | -3615 [-3616, -3614] | 2.03% | -4504 [-4505, -4503] |
| Consumption tax | 18.19% | -1819 [-1819, -1819] | 21.81% | -2181 [-2181, -2181] | 28.71% | -2871 [-2871, -2871] | 45.65% | -4565 [-4565, -4565] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | 51.91% | -2155 [-2167, -2144] | 72.40% | -2737 [-2752, -2724] | out of reach | out of reach | out of reach | out of reach |

### g21, 3x

| system | theta 0 rate | theta 0 CEW | theta 0.2 rate | theta 0.2 CEW | theta 0.5 rate | theta 0.5 CEW | theta 1 rate | theta 1 CEW |
|---|---|---|---|---|---|---|---|---|
| Flat symmetric WDT | 46.46% | -3486 [-3508, -3466] | 62.64% | -4501 [-4526, -4479] | out of reach | out of reach | out of reach | out of reach |
| Flat WDT, refunds capped by the envelope | 45.78% | -3597 [-3616, -3579] | 60.97% | -4570 [-4592, -4550] | 97.60% | -6485 [-6508, -6466] | out of reach | out of reach |
| Progressive symmetric WDT | x2.82 | -3169 [-3193, -3147] | x4.49 | -4413 [-4440, -4389] | out of reach | out of reach | out of reach | out of reach |
| Income tax, no loss offset | 33.80% | -3866 [-3876, -3857] | 41.87% | -4565 [-4576, -4555] | 58.24% | -5769 [-5782, -5759] | out of reach | out of reach |
| Income tax, losses carried forward | 44.81% | -3619 [-3638, -3602] | 59.69% | -4568 [-4588, -4549] | 96.49% | -6457 [-6478, -6437] | out of reach | out of reach |
| CGT, full deferral (phi 0) | 38.72% | -2279 [-2291, -2267] | 50.63% | -3012 [-3028, -2997] | 80.05% | -4935 [-4957, -4915] | out of reach | out of reach |
| CGT, 3% of the holding realised a year | 45.00% | -2536 [-2550, -2523] | 62.18% | -3349 [-3367, -3332] | out of reach | out of reach | out of reach | out of reach |
| CGT, 10% realised a year | 55.05% | -2978 [-2995, -2965] | 82.14% | -3894 [-3913, -3878] | out of reach | out of reach | out of reach | out of reach |
| Stock wealth tax | 1.93% | -4329 [-4330, -4329] | 2.20% | -4777 [-4778, -4777] | 2.70% | -5498 [-5499, -5497] | 3.81% | -6780 [-6781, -6779] |
| Consumption tax | 27.28% | -2728 [-2728, -2728] | 32.72% | -3272 [-3272, -3272] | 43.07% | -4307 [-4307, -4307] | 68.47% | -6847 [-6847, -6847] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |

## A. CGT with the death uplift beside 259c's CGT: rate, CEW, rank among all reachable systems (1 = cheapest), gaps [95%]

### g0, 1x (largest revenue of the uplift tax over rates to 99%, as a multiple of the target at theta 0: 3% 1.11, 10% 1.87)

| CGT | theta | rate | CEW | rank | gap to flat WDT (+ = cheaper than flat) | gap to the same phi without uplift |
|---|---|---|---|---|---|---|
| phi 0%, all realised at the horizon (259c) | 0 | 26.57% | -744 [-753, -734] | 3 of 12 | -116 [-125, -106] |  |
| phi 0%, all realised at the horizon (259c) | 0.2 | 29.96% | -845 [-855, -834] | 3 of 12 | -111 [-122, -100] |  |
| phi 0%, all realised at the horizon (259c) | 0.5 | 36.38% | -1041 [-1053, -1027] | 3 of 11 | -79 [-92, -67] |  |
| phi 0%, all realised at the horizon (259c) | 1 | 52.04% | -1547 [-1564, -1527] | 4 of 11 | +178 [+160, +195] |  |
| phi 0%, death uplift | 0 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.2 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.5 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 1 | no revenue at any rate | - | - | - | - |
| phi 3%, all realised at the horizon (259c) | 0 | 27.73% | -787 [-797, -778] | 4 of 12 | -159 [-169, -149] |  |
| phi 3%, all realised at the horizon (259c) | 0.2 | 31.45% | -888 [-898, -878] | 4 of 12 | -153 [-165, -143] |  |
| phi 3%, all realised at the horizon (259c) | 0.5 | 38.63% | -1079 [-1091, -1067] | 4 of 11 | -117 [-131, -104] |  |
| phi 3%, all realised at the horizon (259c) | 1 | 56.89% | -1546 [-1562, -1529] | 3 of 11 | +179 [+160, +198] |  |
| phi 3%, death uplift | 0 | 86.97% | -888 [-897, -879] | 6 of 12 | -259 [-269, -249] | -101 [-104, -97] |
| phi 3%, death uplift | 0.2 | 98.31% | -984 [-994, -974] | 6 of 12 | -250 [-260, -238] | -96 [-100, -92] |
| phi 3%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 1 | out of reach | out of reach | - | - | - |
| phi 10%, all realised at the horizon (259c) | 0 | 27.06% | -882 [-890, -874] | 5 of 12 | -253 [-264, -243] |  |
| phi 10%, all realised at the horizon (259c) | 0.2 | 30.46% | -978 [-988, -970] | 5 of 12 | -244 [-256, -233] |  |
| phi 10%, all realised at the horizon (259c) | 0.5 | 36.85% | -1153 [-1164, -1143] | 5 of 11 | -191 [-206, -177] |  |
| phi 10%, all realised at the horizon (259c) | 1 | 52.21% | -1538 [-1552, -1525] | 1 of 11 | +187 [+165, +209] |  |
| phi 10%, death uplift | 0 | 40.12% | -930 [-938, -921] | 8 of 12 | -301 [-311, -291] | -48 [-51, -45] |
| phi 10%, death uplift | 0.2 | 44.96% | -1023 [-1032, -1014] | 8 of 12 | -288 [-300, -277] | -44 [-47, -42] |
| phi 10%, death uplift | 0.5 | 54.05% | -1189 [-1200, -1179] | 7 of 11 | -227 [-241, -213] | -36 [-39, -32] |
| phi 10%, death uplift | 1 | 75.86% | -1544 [-1558, -1532] | 2 of 11 | +181 [+161, +203] | -6 [-11, -1] |

### g0, 2x (largest revenue of the uplift tax over rates to 99%, as a multiple of the target at theta 0: 3% 0.55, 10% 0.94)

| CGT | theta | rate | CEW | rank | gap to flat WDT (+ = cheaper than flat) | gap to the same phi without uplift |
|---|---|---|---|---|---|---|
| phi 0%, all realised at the horizon (259c) | 0 | 53.15% | -1585 [-1602, -1564] | 2 of 10 | +21 [+5, +37] |  |
| phi 0%, all realised at the horizon (259c) | 0.2 | 59.91% | -1819 [-1838, -1796] | 1 of 10 | +82 [+65, +98] |  |
| phi 0%, all realised at the horizon (259c) | 0.5 | 72.75% | -2294 [-2317, -2268] | 1 of 9 | +241 [+224, +258] |  |
| phi 0%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 0%, death uplift | 0 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.2 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.5 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 1 | no revenue at any rate | - | - | - | - |
| phi 3%, all realised at the horizon (259c) | 0 | 62.63% | -1688 [-1706, -1670] | 4 of 10 | -82 [-99, -66] |  |
| phi 3%, all realised at the horizon (259c) | 0.2 | 72.30% | -1923 [-1943, -1903] | 4 of 10 | -22 [-40, -5] |  |
| phi 3%, all realised at the horizon (259c) | 0.5 | 92.04% | -2388 [-2412, -2364] | 2 of 9 | +147 [+128, +166] |  |
| phi 3%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 3%, death uplift | 0 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 0.2 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 1 | out of reach | out of reach | - | - | - |
| phi 10%, all realised at the horizon (259c) | 0 | 68.74% | -1904 [-1921, -1889] | 5 of 10 | -298 [-317, -281] |  |
| phi 10%, all realised at the horizon (259c) | 0.2 | 79.55% | -2121 [-2140, -2104] | 5 of 10 | -220 [-241, -201] |  |
| phi 10%, all realised at the horizon (259c) | 0.5 | out of reach | out of reach | - | - |  |
| phi 10%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 10%, death uplift | 0 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 0.2 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 1 | out of reach | out of reach | - | - | - |

### g0, 3x (largest revenue of the uplift tax over rates to 99%, as a multiple of the target at theta 0: 3% 0.37, 10% 0.62)

| CGT | theta | rate | CEW | rank | gap to flat WDT (+ = cheaper than flat) | gap to the same phi without uplift |
|---|---|---|---|---|---|---|
| phi 0%, all realised at the horizon (259c) | 0 | 79.72% | -2571 [-2597, -2544] | 1 of 8 | +458 [+441, +475] |  |
| phi 0%, all realised at the horizon (259c) | 0.2 | 89.87% | -3008 [-3037, -2977] | 1 of 6 | - |  |
| phi 0%, all realised at the horizon (259c) | 0.5 | out of reach | out of reach | - | - |  |
| phi 0%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 0%, death uplift | 0 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.2 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.5 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 1 | no revenue at any rate | - | - | - | - |
| phi 3%, all realised at the horizon (259c) | 0 | out of reach | out of reach | - | - |  |
| phi 3%, all realised at the horizon (259c) | 0.2 | out of reach | out of reach | - | - |  |
| phi 3%, all realised at the horizon (259c) | 0.5 | out of reach | out of reach | - | - |  |
| phi 3%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 3%, death uplift | 0 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 0.2 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 1 | out of reach | out of reach | - | - | - |
| phi 10%, all realised at the horizon (259c) | 0 | out of reach | out of reach | - | - |  |
| phi 10%, all realised at the horizon (259c) | 0.2 | out of reach | out of reach | - | - |  |
| phi 10%, all realised at the horizon (259c) | 0.5 | out of reach | out of reach | - | - |  |
| phi 10%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 10%, death uplift | 0 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 0.2 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 1 | out of reach | out of reach | - | - | - |

### g11, 1x (largest revenue of the uplift tax over rates to 99%, as a multiple of the target at theta 0: 3% 1.53, 10% 2.46)

| CGT | theta | rate | CEW | rank | gap to flat WDT (+ = cheaper than flat) | gap to the same phi without uplift |
|---|---|---|---|---|---|---|
| phi 0%, all realised at the horizon (259c) | 0 | 17.13% | -767 [-773, -760] | 1 of 12 | +133 [+129, +138] |  |
| phi 0%, all realised at the horizon (259c) | 0.2 | 21.13% | -950 [-958, -942] | 1 of 12 | +167 [+161, +172] |  |
| phi 0%, all realised at the horizon (259c) | 0.5 | 30.15% | -1372 [-1383, -1361] | 1 of 11 | +255 [+248, +262] |  |
| phi 0%, all realised at the horizon (259c) | 1 | 62.53% | -2990 [-3011, -2968] | 8 of 10 | +925 [+914, +935] |  |
| phi 0%, death uplift | 0 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.2 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.5 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 1 | no revenue at any rate | - | - | - | - |
| phi 3%, all realised at the horizon (259c) | 0 | 17.67% | -820 [-827, -813] | 3 of 12 | +80 [+75, +84] |  |
| phi 3%, all realised at the horizon (259c) | 0.2 | 22.02% | -1011 [-1019, -1003] | 2 of 12 | +106 [+101, +111] |  |
| phi 3%, all realised at the horizon (259c) | 0.5 | 32.08% | -1439 [-1451, -1428] | 3 of 11 | +188 [+180, +194] |  |
| phi 3%, all realised at the horizon (259c) | 1 | 71.70% | -2956 [-2977, -2934] | 7 of 10 | +958 [+946, +968] |  |
| phi 3%, death uplift | 0 | 58.06% | -962 [-969, -953] | 6 of 12 | -62 [-66, -57] | -142 [-145, -139] |
| phi 3%, death uplift | 0.2 | 71.72% | -1156 [-1164, -1145] | 6 of 12 | -39 [-44, -33] | -145 [-149, -141] |
| phi 3%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 1 | out of reach | out of reach | - | - | - |
| phi 10%, all realised at the horizon (259c) | 0 | 17.84% | -911 [-917, -904] | 5 of 12 | -11 [-16, -7] |  |
| phi 10%, all realised at the horizon (259c) | 0.2 | 22.19% | -1108 [-1115, -1099] | 4 of 12 | +10 [+4, +15] |  |
| phi 10%, all realised at the horizon (259c) | 0.5 | 32.03% | -1521 [-1532, -1510] | 4 of 11 | +106 [+98, +113] |  |
| phi 10%, all realised at the horizon (259c) | 1 | 67.70% | -2723 [-2741, -2704] | 4 of 10 | +1191 [+1175, +1204] |  |
| phi 10%, death uplift | 0 | 27.41% | -990 [-997, -982] | 7 of 12 | -90 [-94, -86] | -79 [-81, -77] |
| phi 10%, death uplift | 0.2 | 33.78% | -1185 [-1193, -1175] | 8 of 12 | -68 [-73, -62] | -78 [-80, -75] |
| phi 10%, death uplift | 0.5 | 48.16% | -1585 [-1596, -1572] | 5 of 11 | +42 [+35, +50] | -64 [-67, -61] |
| phi 10%, death uplift | 1 | out of reach | out of reach | - | - | - |

### g11, 2x (largest revenue of the uplift tax over rates to 99%, as a multiple of the target at theta 0: 3% 0.77, 10% 1.23)

| CGT | theta | rate | CEW | rank | gap to flat WDT (+ = cheaper than flat) | gap to the same phi without uplift |
|---|---|---|---|---|---|---|
| phi 0%, all realised at the horizon (259c) | 0 | 34.26% | -1568 [-1580, -1555] | 1 of 11 | +410 [+401, +418] |  |
| phi 0%, all realised at the horizon (259c) | 0.2 | 42.26% | -1956 [-1971, -1940] | 1 of 11 | +506 [+496, +515] |  |
| phi 0%, all realised at the horizon (259c) | 0.5 | 60.31% | -2872 [-2893, -2851] | 2 of 10 | +700 [+690, +710] |  |
| phi 0%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 0%, death uplift | 0 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.2 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.5 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 1 | no revenue at any rate | - | - | - | - |
| phi 3%, all realised at the horizon (259c) | 0 | 38.21% | -1691 [-1705, -1678] | 2 of 11 | +287 [+278, +294] |  |
| phi 3%, all realised at the horizon (259c) | 0.2 | 48.55% | -2101 [-2117, -2084] | 2 of 11 | +361 [+351, +369] |  |
| phi 3%, all realised at the horizon (259c) | 0.5 | 74.22% | -3045 [-3066, -3022] | 3 of 10 | +528 [+517, +536] |  |
| phi 3%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 3%, death uplift | 0 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 0.2 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 1 | out of reach | out of reach | - | - | - |
| phi 10%, all realised at the horizon (259c) | 0 | 42.34% | -1912 [-1925, -1898] | 4 of 11 | +66 [+57, +73] |  |
| phi 10%, all realised at the horizon (259c) | 0.2 | 54.78% | -2334 [-2349, -2317] | 3 of 11 | +128 [+117, +136] |  |
| phi 10%, all realised at the horizon (259c) | 0.5 | 86.49% | -3215 [-3234, -3194] | 4 of 10 | +358 [+345, +367] |  |
| phi 10%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 10%, death uplift | 0 | 69.72% | -2097 [-2111, -2081] | 7 of 11 | -119 [-126, -111] | -185 [-190, -180] |
| phi 10%, death uplift | 0.2 | 90.83% | -2516 [-2531, -2497] | 7 of 11 | -54 [-62, -44] | -182 [-187, -176] |
| phi 10%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 1 | out of reach | out of reach | - | - | - |

### g11, 3x (largest revenue of the uplift tax over rates to 99%, as a multiple of the target at theta 0: 3% 0.51, 10% 0.82)

| CGT | theta | rate | CEW | rank | gap to flat WDT (+ = cheaper than flat) | gap to the same phi without uplift |
|---|---|---|---|---|---|---|
| phi 0%, all realised at the horizon (259c) | 0 | 51.39% | -2411 [-2429, -2393] | 1 of 10 | +876 [+864, +887] |  |
| phi 0%, all realised at the horizon (259c) | 0.2 | 63.39% | -3036 [-3057, -3014] | 1 of 9 | +1048 [+1037, +1059] |  |
| phi 0%, all realised at the horizon (259c) | 0.5 | 90.46% | -4602 [-4629, -4572] | 2 of 5 | - |  |
| phi 0%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 0%, death uplift | 0 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.2 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.5 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 1 | no revenue at any rate | - | - | - | - |
| phi 3%, all realised at the horizon (259c) | 0 | 62.73% | -2634 [-2653, -2614] | 2 of 10 | +653 [+642, +663] |  |
| phi 3%, all realised at the horizon (259c) | 0.2 | 81.88% | -3310 [-3331, -3286] | 2 of 9 | +775 [+763, +784] |  |
| phi 3%, all realised at the horizon (259c) | 0.5 | out of reach | out of reach | - | - |  |
| phi 3%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 3%, death uplift | 0 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 0.2 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 1 | out of reach | out of reach | - | - | - |
| phi 10%, all realised at the horizon (259c) | 0 | 79.76% | -3048 [-3067, -3028] | 3 of 10 | +239 [+227, +249] |  |
| phi 10%, all realised at the horizon (259c) | 0.2 | out of reach | out of reach | - | - |  |
| phi 10%, all realised at the horizon (259c) | 0.5 | out of reach | out of reach | - | - |  |
| phi 10%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 10%, death uplift | 0 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 0.2 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 1 | out of reach | out of reach | - | - | - |

### g21, 1x (largest revenue of the uplift tax over rates to 99%, as a multiple of the target at theta 0: 3% 1.88, 10% 2.94)

| CGT | theta | rate | CEW | rank | gap to flat WDT (+ = cheaper than flat) | gap to the same phi without uplift |
|---|---|---|---|---|---|---|
| phi 0%, all realised at the horizon (259c) | 0 | 12.91% | -745 [-749, -741] | 1 of 12 | +267 [+263, +271] |  |
| phi 0%, all realised at the horizon (259c) | 0.2 | 16.88% | -977 [-983, -972] | 1 of 12 | +341 [+336, +346] |  |
| phi 0%, all realised at the horizon (259c) | 0.5 | 26.68% | -1555 [-1564, -1547] | 2 of 12 | +509 [+503, +515] |  |
| phi 0%, all realised at the horizon (259c) | 1 | 73.22% | -4469 [-4490, -4450] | 7 of 10 | +1348 [+1342, +1354] |  |
| phi 0%, death uplift | 0 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.2 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.5 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 1 | no revenue at any rate | - | - | - | - |
| phi 3%, all realised at the horizon (259c) | 0 | 13.22% | -814 [-819, -810] | 2 of 12 | +198 [+195, +201] |  |
| phi 3%, all realised at the horizon (259c) | 0.2 | 17.48% | -1064 [-1070, -1058] | 2 of 12 | +254 [+250, +258] |  |
| phi 3%, all realised at the horizon (259c) | 0.5 | 28.39% | -1675 [-1685, -1666] | 3 of 12 | +389 [+384, +394] |  |
| phi 3%, all realised at the horizon (259c) | 1 | 88.56% | -4471 [-4494, -4452] | 8 of 10 | +1346 [+1341, +1352] |  |
| phi 3%, death uplift | 0 | 45.23% | -1008 [-1014, -1002] | 6 of 12 | +4 [+1, +8] | -194 [-196, -190] |
| phi 3%, death uplift | 0.2 | 59.01% | -1275 [-1283, -1268] | 6 of 12 | +43 [+39, +47] | -211 [-214, -207] |
| phi 3%, death uplift | 0.5 | 94.99% | -1898 [-1910, -1888] | 7 of 12 | +166 [+161, +172] | -223 [-228, -218] |
| phi 3%, death uplift | 1 | out of reach | out of reach | - | - | - |
| phi 10%, all realised at the horizon (259c) | 0 | 13.43% | -917 [-923, -912] | 5 of 12 | +95 [+92, +97] |  |
| phi 10%, all realised at the horizon (259c) | 0.2 | 17.86% | -1188 [-1195, -1181] | 4 of 12 | +130 [+126, +133] |  |
| phi 10%, all realised at the horizon (259c) | 0.5 | 29.13% | -1814 [-1825, -1804] | 5 of 12 | +250 [+245, +255] |  |
| phi 10%, all realised at the horizon (259c) | 1 | 86.68% | -4024 [-4044, -4008] | 4 of 10 | +1793 [+1787, +1799] |  |
| phi 10%, death uplift | 0 | 21.30% | -1030 [-1036, -1024] | 8 of 12 | -18 [-20, -15] | -113 [-114, -110] |
| phi 10%, death uplift | 0.2 | 27.94% | -1305 [-1313, -1298] | 7 of 12 | +13 [+10, +16] | -117 [-119, -114] |
| phi 10%, death uplift | 0.5 | 44.78% | -1924 [-1935, -1913] | 8 of 12 | +141 [+136, +146] | -110 [-113, -106] |
| phi 10%, death uplift | 1 | out of reach | out of reach | - | - | - |

### g21, 2x (largest revenue of the uplift tax over rates to 99%, as a multiple of the target at theta 0: 3% 0.94, 10% 1.47)

| CGT | theta | rate | CEW | rank | gap to flat WDT (+ = cheaper than flat) | gap to the same phi without uplift |
|---|---|---|---|---|---|---|
| phi 0%, all realised at the horizon (259c) | 0 | 25.81% | -1504 [-1512, -1495] | 1 of 11 | +655 [+649, +662] |  |
| phi 0%, all realised at the horizon (259c) | 0.2 | 33.76% | -1979 [-1989, -1968] | 1 of 11 | +825 [+817, +833] |  |
| phi 0%, all realised at the horizon (259c) | 0.5 | 53.36% | -3183 [-3199, -3167] | 2 of 10 | +1119 [+1112, +1128] |  |
| phi 0%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 0%, death uplift | 0 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.2 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.5 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 1 | no revenue at any rate | - | - | - | - |
| phi 3%, all realised at the horizon (259c) | 0 | 28.06% | -1657 [-1667, -1648] | 2 of 11 | +502 [+496, +507] |  |
| phi 3%, all realised at the horizon (259c) | 0.2 | 37.83% | -2174 [-2186, -2162] | 2 of 11 | +629 [+623, +635] |  |
| phi 3%, all realised at the horizon (259c) | 0.5 | 64.69% | -3462 [-3480, -3445] | 3 of 10 | +840 [+834, +846] |  |
| phi 3%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 3%, death uplift | 0 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 0.2 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 1 | out of reach | out of reach | - | - | - |
| phi 10%, all realised at the horizon (259c) | 0 | 30.81% | -1900 [-1912, -1890] | 5 of 11 | +259 [+253, +263] |  |
| phi 10%, all realised at the horizon (259c) | 0.2 | 42.77% | -2469 [-2483, -2457] | 4 of 11 | +334 [+328, +339] |  |
| phi 10%, all realised at the horizon (259c) | 0.5 | 77.99% | -3769 [-3789, -3754] | 5 of 10 | +533 [+526, +538] |  |
| phi 10%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 10%, death uplift | 0 | 51.91% | -2155 [-2167, -2144] | 6 of 11 | +4 [-0, +8] | -255 [-258, -250] |
| phi 10%, death uplift | 0.2 | 72.40% | -2737 [-2752, -2724] | 6 of 11 | +66 [+61, +71] | -268 [-273, -263] |
| phi 10%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 1 | out of reach | out of reach | - | - | - |

### g21, 3x (largest revenue of the uplift tax over rates to 99%, as a multiple of the target at theta 0: 3% 0.63, 10% 0.98)

| CGT | theta | rate | CEW | rank | gap to flat WDT (+ = cheaper than flat) | gap to the same phi without uplift |
|---|---|---|---|---|---|---|
| phi 0%, all realised at the horizon (259c) | 0 | 38.72% | -2279 [-2291, -2267] | 1 of 10 | +1208 [+1199, +1218] |  |
| phi 0%, all realised at the horizon (259c) | 0.2 | 50.63% | -3012 [-3028, -2997] | 1 of 10 | +1489 [+1481, +1499] |  |
| phi 0%, all realised at the horizon (259c) | 0.5 | 80.05% | -4935 [-4957, -4915] | 2 of 6 | - |  |
| phi 0%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 0%, death uplift | 0 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.2 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 0.5 | no revenue at any rate | - | - | - | - |
| phi 0%, death uplift | 1 | no revenue at any rate | - | - | - | - |
| phi 3%, all realised at the horizon (259c) | 0 | 45.00% | -2536 [-2550, -2523] | 2 of 10 | +950 [+944, +957] |  |
| phi 3%, all realised at the horizon (259c) | 0.2 | 62.18% | -3349 [-3367, -3332] | 3 of 10 | +1153 [+1146, +1159] |  |
| phi 3%, all realised at the horizon (259c) | 0.5 | out of reach | out of reach | - | - |  |
| phi 3%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 3%, death uplift | 0 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 0.2 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 3%, death uplift | 1 | out of reach | out of reach | - | - | - |
| phi 10%, all realised at the horizon (259c) | 0 | 55.05% | -2978 [-2995, -2965] | 4 of 10 | +508 [+501, +514] |  |
| phi 10%, all realised at the horizon (259c) | 0.2 | 82.14% | -3894 [-3913, -3878] | 4 of 10 | +608 [+601, +613] |  |
| phi 10%, all realised at the horizon (259c) | 0.5 | out of reach | out of reach | - | - |  |
| phi 10%, all realised at the horizon (259c) | 1 | out of reach | out of reach | - | - |  |
| phi 10%, death uplift | 0 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 0.2 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 0.5 | out of reach | out of reach | - | - | - |
| phi 10%, death uplift | 1 | out of reach | out of reach | - | - | - |

## B. Beta of each system's discounted receipts (x) on the market (y), per unit of expected value, at the theta 0 rate [95%]; ratio = beta / beta of the flat WDT

### g0, 1x

| system | beta (market return) | ratio | beta (untaxed gains; sensitivity) | ratio |
|---|---|---|---|---|
| Flat symmetric WDT | 1.216 [1.209, 1.222] | 1.000 [1.000, 1.000] | 0.917 [0.914, 0.919] | 1.000 [1.000, 1.000] |
| Flat WDT, refunds capped by the envelope | 0.936 [0.925, 0.946] | 0.769 [0.764, 0.774] | 0.728 [0.724, 0.731] | 0.794 [0.788, 0.798] |
| Progressive symmetric WDT | 1.411 [1.396, 1.423] | 1.160 [1.156, 1.164] | 1.113 [1.111, 1.115] | 1.214 [1.208, 1.219] |
| Income tax, no loss offset | 0.566 [0.559, 0.572] | 0.465 [0.461, 0.470] | 0.428 [0.424, 0.432] | 0.467 [0.463, 0.471] |
| Income tax, losses carried forward | 0.898 [0.887, 0.906] | 0.738 [0.734, 0.744] | 0.693 [0.689, 0.698] | 0.756 [0.751, 0.761] |
| CGT, full deferral (phi 0) | 1.194 [1.180, 1.206] | 0.981 [0.975, 0.987] | 0.944 [0.940, 0.947] | 1.029 [1.023, 1.035] |
| CGT, 3% of the holding realised a year | 1.125 [1.112, 1.136] | 0.925 [0.919, 0.930] | 0.889 [0.885, 0.892] | 0.970 [0.963, 0.974] |
| CGT, 10% realised a year | 0.985 [0.973, 0.994] | 0.810 [0.804, 0.815] | 0.774 [0.770, 0.778] | 0.844 [0.838, 0.849] |
| Stock wealth tax | 0.303 [0.299, 0.307] | 0.249 [0.246, 0.252] | 0.225 [0.222, 0.228] | 0.246 [0.242, 0.249] |
| Consumption tax | 0.581 [0.574, 0.587] | 0.478 [0.473, 0.482] | 0.450 [0.446, 0.454] | 0.491 [0.486, 0.495] |
| CGT with death uplift, nothing realised (phi 0) | no revenue |  |  |  |
| CGT with death uplift, 3% realised a year | 0.991 [0.979, 1.000] | 0.814 [0.808, 0.820] | 0.760 [0.754, 0.766] | 0.829 [0.822, 0.836] |
| CGT with death uplift, 10% realised a year | 0.921 [0.909, 0.930] | 0.757 [0.752, 0.763] | 0.710 [0.705, 0.715] | 0.775 [0.769, 0.781] |

### g0, 2x

| system | beta (market return) | ratio | beta (untaxed gains; sensitivity) | ratio |
|---|---|---|---|---|
| Flat symmetric WDT | 1.124 [1.120, 1.127] | 1.000 [1.000, 1.000] | 0.825 [0.821, 0.830] | 1.000 [1.000, 1.000] |
| Flat WDT, refunds capped by the envelope | 0.864 [0.855, 0.873] | 0.769 [0.763, 0.775] | 0.659 [0.655, 0.663] | 0.799 [0.793, 0.803] |
| Progressive symmetric WDT | 1.229 [1.221, 1.235] | 1.093 [1.090, 1.095] | 0.923 [0.919, 0.926] | 1.118 [1.116, 1.120] |
| Income tax, no loss offset | 0.535 [0.528, 0.541] | 0.476 [0.471, 0.481] | 0.401 [0.397, 0.405] | 0.486 [0.482, 0.492] |
| Income tax, losses carried forward | 0.838 [0.829, 0.845] | 0.746 [0.740, 0.751] | 0.636 [0.632, 0.641] | 0.771 [0.766, 0.777] |
| CGT, full deferral (phi 0) | 1.194 [1.180, 1.206] | 1.062 [1.053, 1.070] | 0.944 [0.940, 0.947] | 1.143 [1.133, 1.153] |
| CGT, 3% of the holding realised a year | 1.109 [1.096, 1.120] | 0.987 [0.978, 0.994] | 0.874 [0.870, 0.878] | 1.059 [1.050, 1.068] |
| CGT, 10% realised a year | 0.929 [0.919, 0.938] | 0.827 [0.820, 0.833] | 0.723 [0.719, 0.727] | 0.876 [0.868, 0.883] |
| Stock wealth tax | 0.296 [0.292, 0.300] | 0.263 [0.260, 0.267] | 0.220 [0.217, 0.223] | 0.266 [0.263, 0.270] |
| Consumption tax | 0.581 [0.574, 0.587] | 0.517 [0.511, 0.522] | 0.450 [0.446, 0.454] | 0.545 [0.539, 0.551] |
| CGT with death uplift, nothing realised (phi 0) | no revenue |  |  |  |
| CGT with death uplift, 3% realised a year | out of reach |  |  |  |
| CGT with death uplift, 10% realised a year | out of reach |  |  |  |

### g0, 3x

| system | beta (market return) | ratio | beta (untaxed gains; sensitivity) | ratio |
|---|---|---|---|---|
| Flat symmetric WDT | 1.017 [1.016, 1.017] | 1.000 [1.000, 1.000] | 0.722 [0.716, 0.729] | 1.000 [1.000, 1.000] |
| Flat WDT, refunds capped by the envelope | 0.781 [0.774, 0.789] | 0.768 [0.762, 0.776] | 0.582 [0.578, 0.585] | 0.805 [0.799, 0.811] |
| Progressive symmetric WDT | 1.030 [1.029, 1.030] | 1.013 [1.012, 1.013] | 0.733 [0.727, 0.740] | 1.015 [1.015, 1.016] |
| Income tax, no loss offset | 0.498 [0.492, 0.503] | 0.490 [0.484, 0.495] | 0.370 [0.367, 0.373] | 0.512 [0.507, 0.518] |
| Income tax, losses carried forward | 0.766 [0.759, 0.773] | 0.754 [0.747, 0.760] | 0.570 [0.565, 0.574] | 0.789 [0.782, 0.795] |
| CGT, full deferral (phi 0) | 1.194 [1.180, 1.206] | 1.174 [1.161, 1.185] | 0.944 [0.940, 0.947] | 1.306 [1.290, 1.321] |
| CGT, 3% of the holding realised a year | out of reach |  |  |  |
| CGT, 10% realised a year | out of reach |  |  |  |
| Stock wealth tax | 0.287 [0.283, 0.292] | 0.283 [0.278, 0.287] | 0.213 [0.210, 0.216] | 0.295 [0.290, 0.300] |
| Consumption tax | 0.581 [0.574, 0.587] | 0.572 [0.565, 0.577] | 0.450 [0.446, 0.454] | 0.623 [0.615, 0.630] |
| CGT with death uplift, nothing realised (phi 0) | no revenue |  |  |  |
| CGT with death uplift, 3% realised a year | out of reach |  |  |  |
| CGT with death uplift, 10% realised a year | out of reach |  |  |  |

### g11, 1x

| system | beta (market return) | ratio | beta (untaxed gains; sensitivity) | ratio |
|---|---|---|---|---|
| Flat symmetric WDT | 1.394 [1.385, 1.402] | 1.000 [1.000, 1.000] | 0.929 [0.927, 0.931] | 1.000 [1.000, 1.000] |
| Flat WDT, refunds capped by the envelope | 1.267 [1.255, 1.277] | 0.909 [0.906, 0.911] | 0.855 [0.853, 0.857] | 0.920 [0.917, 0.923] |
| Progressive symmetric WDT | 1.759 [1.740, 1.776] | 1.262 [1.256, 1.267] | 1.230 [1.225, 1.235] | 1.324 [1.316, 1.331] |
| Income tax, no loss offset | 0.879 [0.871, 0.887] | 0.631 [0.627, 0.634] | 0.583 [0.580, 0.587] | 0.628 [0.624, 0.632] |
| Income tax, losses carried forward | 1.235 [1.224, 1.245] | 0.886 [0.883, 0.889] | 0.828 [0.825, 0.831] | 0.891 [0.888, 0.895] |
| CGT, full deferral (phi 0) | 1.475 [1.461, 1.487] | 1.058 [1.055, 1.061] | 1.006 [1.004, 1.007] | 1.082 [1.079, 1.086] |
| CGT, 3% of the holding realised a year | 1.433 [1.419, 1.445] | 1.028 [1.024, 1.031] | 0.977 [0.975, 0.978] | 1.051 [1.047, 1.054] |
| CGT, 10% realised a year | 1.338 [1.324, 1.349] | 0.960 [0.957, 0.963] | 0.911 [0.909, 0.913] | 0.981 [0.977, 0.984] |
| Stock wealth tax | 0.500 [0.494, 0.505] | 0.359 [0.355, 0.362] | 0.324 [0.321, 0.328] | 0.349 [0.345, 0.353] |
| Consumption tax | 0.902 [0.892, 0.911] | 0.647 [0.644, 0.651] | 0.613 [0.610, 0.616] | 0.660 [0.656, 0.663] |
| CGT with death uplift, nothing realised (phi 0) | no revenue |  |  |  |
| CGT with death uplift, 3% realised a year | 1.285 [1.274, 1.295] | 0.921 [0.917, 0.926] | 0.848 [0.842, 0.854] | 0.912 [0.906, 0.918] |
| CGT with death uplift, 10% realised a year | 1.250 [1.239, 1.260] | 0.897 [0.893, 0.900] | 0.834 [0.829, 0.838] | 0.897 [0.893, 0.902] |

### g11, 2x

| system | beta (market return) | ratio | beta (untaxed gains; sensitivity) | ratio |
|---|---|---|---|---|
| Flat symmetric WDT | 1.295 [1.289, 1.301] | 1.000 [1.000, 1.000] | 0.849 [0.845, 0.852] | 1.000 [1.000, 1.000] |
| Flat WDT, refunds capped by the envelope | 1.178 [1.169, 1.185] | 0.909 [0.906, 0.912] | 0.783 [0.781, 0.785] | 0.923 [0.920, 0.925] |
| Progressive symmetric WDT | 1.558 [1.546, 1.569] | 1.203 [1.200, 1.206] | 1.055 [1.053, 1.056] | 1.243 [1.239, 1.246] |
| Income tax, no loss offset | 0.831 [0.824, 0.838] | 0.642 [0.638, 0.646] | 0.547 [0.544, 0.551] | 0.645 [0.641, 0.649] |
| Income tax, losses carried forward | 1.156 [1.147, 1.164] | 0.893 [0.889, 0.896] | 0.765 [0.762, 0.768] | 0.901 [0.898, 0.904] |
| CGT, full deferral (phi 0) | 1.475 [1.461, 1.487] | 1.139 [1.134, 1.143] | 1.006 [1.004, 1.007] | 1.185 [1.178, 1.191] |
| CGT, 3% of the holding realised a year | 1.419 [1.404, 1.430] | 1.095 [1.090, 1.099] | 0.966 [0.964, 0.967] | 1.138 [1.131, 1.144] |
| CGT, 10% realised a year | 1.287 [1.274, 1.297] | 0.994 [0.989, 0.997] | 0.872 [0.869, 0.873] | 1.027 [1.021, 1.031] |
| Stock wealth tax | 0.489 [0.484, 0.495] | 0.378 [0.374, 0.382] | 0.317 [0.314, 0.321] | 0.374 [0.369, 0.378] |
| Consumption tax | 0.902 [0.892, 0.911] | 0.697 [0.692, 0.701] | 0.613 [0.610, 0.616] | 0.722 [0.716, 0.727] |
| CGT with death uplift, nothing realised (phi 0) | no revenue |  |  |  |
| CGT with death uplift, 3% realised a year | out of reach |  |  |  |
| CGT with death uplift, 10% realised a year | 1.184 [1.175, 1.192] | 0.914 [0.910, 0.918] | 0.784 [0.779, 0.788] | 0.923 [0.919, 0.927] |

### g11, 3x

| system | beta (market return) | ratio | beta (untaxed gains; sensitivity) | ratio |
|---|---|---|---|---|
| Flat symmetric WDT | 1.177 [1.174, 1.180] | 1.000 [1.000, 1.000] | 0.755 [0.751, 0.761] | 1.000 [1.000, 1.000] |
| Flat WDT, refunds capped by the envelope | 1.071 [1.064, 1.077] | 0.910 [0.906, 0.913] | 0.699 [0.695, 0.702] | 0.926 [0.922, 0.928] |
| Progressive symmetric WDT | 1.329 [1.322, 1.335] | 1.129 [1.127, 1.131] | 0.867 [0.862, 0.872] | 1.148 [1.146, 1.149] |
| Income tax, no loss offset | 0.773 [0.766, 0.779] | 0.657 [0.653, 0.661] | 0.505 [0.502, 0.508] | 0.668 [0.664, 0.673] |
| Income tax, losses carried forward | 1.060 [1.053, 1.066] | 0.900 [0.896, 0.904] | 0.689 [0.685, 0.693] | 0.913 [0.909, 0.916] |
| CGT, full deferral (phi 0) | 1.475 [1.461, 1.487] | 1.253 [1.245, 1.260] | 1.006 [1.004, 1.007] | 1.331 [1.320, 1.341] |
| CGT, 3% of the holding realised a year | 1.402 [1.387, 1.412] | 1.191 [1.182, 1.197] | 0.953 [0.950, 0.954] | 1.261 [1.250, 1.270] |
| CGT, 10% realised a year | 1.218 [1.206, 1.226] | 1.034 [1.028, 1.039] | 0.818 [0.816, 0.820] | 1.083 [1.075, 1.089] |
| Stock wealth tax | 0.476 [0.470, 0.481] | 0.404 [0.400, 0.408] | 0.308 [0.304, 0.312] | 0.408 [0.403, 0.412] |
| Consumption tax | 0.902 [0.892, 0.911] | 0.767 [0.760, 0.772] | 0.613 [0.610, 0.616] | 0.811 [0.803, 0.818] |
| CGT with death uplift, nothing realised (phi 0) | no revenue |  |  |  |
| CGT with death uplift, 3% realised a year | out of reach |  |  |  |
| CGT with death uplift, 10% realised a year | out of reach |  |  |  |

### g21, 1x

| system | beta (market return) | ratio | beta (untaxed gains; sensitivity) | ratio |
|---|---|---|---|---|
| Flat symmetric WDT | 1.569 [1.560, 1.580] | 1.000 [1.000, 1.000] | 0.934 [0.933, 0.936] | 1.000 [1.000, 1.000] |
| Flat WDT, refunds capped by the envelope | 1.509 [1.499, 1.520] | 0.961 [0.960, 0.963] | 0.903 [0.901, 0.904] | 0.966 [0.965, 0.967] |
| Progressive symmetric WDT | 2.095 [2.075, 2.118] | 1.335 [1.330, 1.341] | 1.309 [1.304, 1.316] | 1.401 [1.393, 1.411] |
| Income tax, no loss offset | 1.148 [1.139, 1.158] | 0.731 [0.728, 0.734] | 0.679 [0.677, 0.683] | 0.727 [0.724, 0.730] |
| Income tax, losses carried forward | 1.476 [1.467, 1.488] | 0.940 [0.939, 0.943] | 0.880 [0.878, 0.882] | 0.942 [0.940, 0.944] |
| CGT, full deferral (phi 0) | 1.680 [1.669, 1.694] | 1.071 [1.069, 1.073] | 1.016 [1.015, 1.017] | 1.088 [1.085, 1.090] |
| CGT, 3% of the holding realised a year | 1.650 [1.638, 1.663] | 1.052 [1.050, 1.053] | 0.997 [0.996, 0.998] | 1.067 [1.065, 1.070] |
| CGT, 10% realised a year | 1.587 [1.577, 1.601] | 1.011 [1.010, 1.013] | 0.958 [0.957, 0.959] | 1.025 [1.023, 1.027] |
| Stock wealth tax | 0.679 [0.673, 0.686] | 0.433 [0.430, 0.436] | 0.393 [0.389, 0.396] | 0.421 [0.417, 0.424] |
| Consumption tax | 1.185 [1.177, 1.196] | 0.755 [0.753, 0.758] | 0.716 [0.714, 0.718] | 0.767 [0.764, 0.769] |
| CGT with death uplift, nothing realised (phi 0) | no revenue |  |  |  |
| CGT with death uplift, 3% realised a year | 1.468 [1.457, 1.478] | 0.935 [0.931, 0.939] | 0.859 [0.853, 0.864] | 0.919 [0.914, 0.924] |
| CGT with death uplift, 10% realised a year | 1.472 [1.462, 1.483] | 0.938 [0.935, 0.941] | 0.870 [0.865, 0.874] | 0.931 [0.927, 0.935] |

### g21, 2x

| system | beta (market return) | ratio | beta (untaxed gains; sensitivity) | ratio |
|---|---|---|---|---|
| Flat symmetric WDT | 1.462 [1.455, 1.470] | 1.000 [1.000, 1.000] | 0.859 [0.856, 0.862] | 1.000 [1.000, 1.000] |
| Flat WDT, refunds capped by the envelope | 1.407 [1.399, 1.416] | 0.962 [0.961, 0.964] | 0.831 [0.829, 0.834] | 0.968 [0.967, 0.969] |
| Progressive symmetric WDT | 1.880 [1.866, 1.895] | 1.286 [1.283, 1.290] | 1.145 [1.144, 1.147] | 1.334 [1.329, 1.339] |
| Income tax, no loss offset | 1.085 [1.076, 1.094] | 0.742 [0.739, 0.745] | 0.638 [0.634, 0.641] | 0.742 [0.739, 0.746] |
| Income tax, losses carried forward | 1.382 [1.374, 1.392] | 0.946 [0.944, 0.948] | 0.815 [0.812, 0.817] | 0.949 [0.947, 0.951] |
| CGT, full deferral (phi 0) | 1.680 [1.669, 1.694] | 1.149 [1.147, 1.153] | 1.016 [1.015, 1.017] | 1.183 [1.179, 1.188] |
| CGT, 3% of the holding realised a year | 1.637 [1.625, 1.649] | 1.120 [1.117, 1.123] | 0.988 [0.987, 0.989] | 1.150 [1.146, 1.155] |
| CGT, 10% realised a year | 1.540 [1.530, 1.552] | 1.053 [1.051, 1.056] | 0.925 [0.924, 0.927] | 1.077 [1.075, 1.081] |
| Stock wealth tax | 0.665 [0.659, 0.672] | 0.455 [0.452, 0.459] | 0.385 [0.381, 0.388] | 0.448 [0.444, 0.452] |
| Consumption tax | 1.185 [1.177, 1.196] | 0.811 [0.808, 0.814] | 0.716 [0.714, 0.718] | 0.834 [0.830, 0.838] |
| CGT with death uplift, nothing realised (phi 0) | no revenue |  |  |  |
| CGT with death uplift, 3% realised a year | out of reach |  |  |  |
| CGT with death uplift, 10% realised a year | 1.408 [1.398, 1.417] | 0.963 [0.960, 0.966] | 0.827 [0.822, 0.831] | 0.963 [0.959, 0.967] |

### g21, 3x

| system | beta (market return) | ratio | beta (untaxed gains; sensitivity) | ratio |
|---|---|---|---|---|
| Flat symmetric WDT | 1.331 [1.327, 1.337] | 1.000 [1.000, 1.000] | 0.769 [0.764, 0.773] | 1.000 [1.000, 1.000] |
| Flat WDT, refunds capped by the envelope | 1.283 [1.277, 1.289] | 0.963 [0.962, 0.965] | 0.746 [0.742, 0.750] | 0.970 [0.969, 0.971] |
| Progressive symmetric WDT | 1.628 [1.620, 1.637] | 1.223 [1.220, 1.225] | 0.962 [0.958, 0.966] | 1.251 [1.249, 1.253] |
| Income tax, no loss offset | 1.007 [1.000, 1.015] | 0.757 [0.753, 0.760] | 0.587 [0.583, 0.590] | 0.763 [0.759, 0.767] |
| Income tax, losses carried forward | 1.267 [1.260, 1.275] | 0.952 [0.950, 0.954] | 0.736 [0.732, 0.739] | 0.956 [0.954, 0.959] |
| CGT, full deferral (phi 0) | 1.680 [1.669, 1.694] | 1.262 [1.258, 1.268] | 1.016 [1.015, 1.017] | 1.321 [1.314, 1.330] |
| CGT, 3% of the holding realised a year | 1.621 [1.609, 1.634] | 1.218 [1.213, 1.223] | 0.977 [0.976, 0.979] | 1.271 [1.264, 1.278] |
| CGT, 10% realised a year | 1.477 [1.469, 1.489] | 1.110 [1.107, 1.114] | 0.883 [0.881, 0.885] | 1.148 [1.144, 1.154] |
| Stock wealth tax | 0.648 [0.641, 0.654] | 0.487 [0.483, 0.490] | 0.374 [0.370, 0.377] | 0.486 [0.482, 0.491] |
| Consumption tax | 1.185 [1.177, 1.196] | 0.890 [0.886, 0.895] | 0.716 [0.714, 0.718] | 0.932 [0.926, 0.939] |
| CGT with death uplift, nothing realised (phi 0) | no revenue |  |  |  |
| CGT with death uplift, 3% realised a year | out of reach |  |  |  |
| CGT with death uplift, 10% realised a year | out of reach |  |  |  |

## B. Per-system price: each system charged theta x its beta ratio (market return): price charged, rate, CEW [95%], gap to the flat WDT

### g0, 1x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 25.85%, -628 [-646, -612], gap +0 [+0, +0] | price 0.20: 29.54%, -734 [-754, -716], gap +0 [+0, +0] | price 0.50: 37.08%, -962 [-986, -940], gap +0 [+0, +0] | price 1.00: 59.79%, -1725 [-1760, -1692], gap +0 [+0, +0] |
| Flat WDT, refunds capped by the envelope | price 0.00: 22.36%, -900 [-910, -890], gap -271 [-281, -261] | price 0.15: 24.13%, -972 [-983, -962], gap -238 [-249, -226] | price 0.38: 27.23%, -1099 [-1111, -1087], gap -137 [-152, -122] | price 0.77: 33.54%, -1359 [-1373, -1345], gap +366 [+343, +390] |
| Progressive symmetric WDT | price 0.00: x1.84, -562 [-578, -545], gap +67 [+63, +70] | price 0.23: x2.24, -701 [-721, -682], gap +33 [+29, +36] | price 0.58: x3.12, -1025 [-1051, -1000], gap -63 [-68, -59] | price 1.16: x6.38, -2280 [-2321, -2240], gap -555 [-562, -548] |
| Income tax, no loss offset | price 0.00: 11.85%, -1195 [-1199, -1190], gap -566 [-579, -554] | price 0.09: 12.17%, -1225 [-1230, -1220], gap -491 [-506, -476] | price 0.23: 12.69%, -1274 [-1279, -1269], gap -312 [-331, -293] | price 0.47: 13.60%, -1360 [-1365, -1354], gap +365 [+337, +395] |
| Income tax, losses carried forward | price 0.00: 20.83%, -943 [-953, -935], gap -315 [-325, -306] | price 0.15: 22.34%, -1010 [-1020, -1001], gap -276 [-288, -265] | price 0.37: 24.93%, -1125 [-1136, -1115], gap -163 [-178, -149] | price 0.74: 30.13%, -1353 [-1366, -1342], gap +372 [+351, +395] |
| CGT, full deferral (phi 0) | price 0.00: 26.57%, -744 [-753, -734], gap -116 [-125, -106] | price 0.20: 29.89%, -843 [-853, -832], gap -109 [-119, -98] | price 0.49: 36.15%, -1034 [-1046, -1020], gap -72 [-85, -60] | price 0.98: 51.30%, -1523 [-1539, -1503], gap +202 [+184, +219] |
| CGT, 3% of the holding realised a year | price 0.00: 27.73%, -787 [-797, -778], gap -159 [-169, -149] | price 0.19: 31.14%, -880 [-890, -870], gap -145 [-157, -134] | price 0.46: 37.62%, -1052 [-1064, -1040], gap -90 [-104, -77] | price 0.93: 53.48%, -1460 [-1476, -1444], gap +265 [+244, +284] |
| CGT, 10% realised a year | price 0.00: 27.06%, -882 [-890, -874], gap -253 [-264, -243] | price 0.16: 29.76%, -959 [-968, -950], gap -224 [-236, -213] | price 0.40: 34.65%, -1094 [-1104, -1085], gap -132 [-147, -118] | price 0.81: 45.50%, -1376 [-1388, -1364], gap +349 [+327, +372] |
| Stock wealth tax | price 0.00: 0.51%, -1421 [-1421, -1421], gap -793 [-809, -775] | price 0.05: 0.52%, -1431 [-1431, -1430], gap -696 [-715, -676] | price 0.12: 0.52%, -1446 [-1446, -1446], gap -484 [-507, -460] | price 0.25: 0.53%, -1472 [-1473, -1472], gap +253 [+220, +288] |
| Consumption tax | price 0.00: 12.19%, -1219 [-1219, -1219], gap -591 [-607, -573] | price 0.10: 12.52%, -1252 [-1252, -1252], gap -518 [-536, -498] | price 0.24: 13.05%, -1305 [-1305, -1305], gap -344 [-366, -320] | price 0.48: 14.00%, -1400 [-1400, -1400], gap +325 [+293, +361] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | price 0.00: 86.97%, -888 [-897, -879], gap -259 [-269, -249] | price 0.16: 96.01%, -965 [-975, -955], gap -230 [-241, -219] | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | price 0.00: 40.12%, -930 [-938, -921], gap -301 [-311, -291] | price 0.15: 43.69%, -999 [-1008, -990], gap -264 [-276, -253] | price 0.38: 50.09%, -1118 [-1128, -1108], gap -156 [-170, -141] | price 0.76: 63.99%, -1358 [-1370, -1346], gap +367 [+346, +391] |

### g0, 2x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 56.44%, -1606 [-1640, -1574], gap +0 [+0, +0] | price 0.20: 64.65%, -1901 [-1938, -1866], gap +0 [+0, +0] | price 0.50: 81.44%, -2535 [-2578, -2494], gap +0 [+0, +0] | out of reach |
| Flat WDT, refunds capped by the envelope | price 0.00: 48.78%, -1990 [-2009, -1970], gap -384 [-400, -365] | price 0.15: 52.72%, -2153 [-2174, -2132], gap -252 [-270, -231] | price 0.38: 59.55%, -2437 [-2459, -2414], gap +99 [+78, +123] | price 0.77: 73.44%, -3011 [-3036, -2985], gap - |
| Progressive symmetric WDT | price 0.00: x4.46, -1539 [-1572, -1506], gap +67 [+63, +71] | price 0.22: x5.41, -1906 [-1943, -1869], gap -5 [-9, -2] | price 0.55: x7.44, -2681 [-2724, -2638], gap -146 [-149, -143] | out of reach |
| Income tax, no loss offset | price 0.00: 25.89%, -2450 [-2458, -2441], gap -844 [-868, -819] | price 0.10: 26.63%, -2512 [-2520, -2503], gap -611 [-638, -582] | price 0.24: 27.82%, -2611 [-2620, -2602], gap -75 [-108, -42] | price 0.48: 29.95%, -2784 [-2793, -2774], gap - |
| Income tax, losses carried forward | price 0.00: 46.21%, -2045 [-2062, -2028], gap -439 [-456, -422] | price 0.15: 49.76%, -2194 [-2212, -2177], gap -293 [-311, -274] | price 0.37: 55.89%, -2449 [-2469, -2430], gap +86 [+64, +109] | price 0.75: 68.33%, -2957 [-2979, -2934], gap - |
| CGT, full deferral (phi 0) | price 0.00: 53.15%, -1585 [-1602, -1564], gap +21 [+5, +37] | price 0.21: 60.38%, -1836 [-1855, -1813], gap +65 [+49, +82] | price 0.53: 74.29%, -2354 [-2377, -2327], gap +182 [+165, +198] | out of reach |
| CGT, 3% of the holding realised a year | price 0.00: 62.63%, -1688 [-1706, -1670], gap -82 [-99, -66] | price 0.20: 72.15%, -1920 [-1939, -1900], gap -19 [-37, -1] | price 0.49: 91.52%, -2376 [-2400, -2352], gap +159 [+140, +178] | out of reach |
| CGT, 10% realised a year | price 0.00: 68.74%, -1904 [-1921, -1889], gap -298 [-317, -281] | price 0.17: 77.48%, -2081 [-2099, -2064], gap -180 [-201, -160] | price 0.41: 94.29%, -2391 [-2412, -2372], gap +144 [+119, +167] | out of reach |
| Stock wealth tax | price 0.00: 1.12%, -2852 [-2852, -2851], gap -1246 [-1278, -1211] | price 0.05: 1.13%, -2872 [-2872, -2871], gap -971 [-1006, -933] | price 0.13: 1.14%, -2904 [-2904, -2903], gap -369 [-411, -326] | price 0.26: 1.17%, -2958 [-2959, -2957], gap - |
| Consumption tax | price 0.00: 24.38%, -2438 [-2438, -2438], gap -832 [-864, -798] | price 0.10: 25.10%, -2510 [-2510, -2510], gap -609 [-644, -572] | price 0.26: 26.26%, -2626 [-2626, -2626], gap -91 [-132, -48] | price 0.52: 28.31%, -2831 [-2831, -2831], gap - |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach | out of reach |

### g0, 3x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 94.01%, -3029 [-3073, -2985], gap +0 [+0, +0] | out of reach | out of reach | out of reach |
| Flat WDT, refunds capped by the envelope | price 0.00: 81.21%, -3330 [-3356, -3302], gap -300 [-320, -278] | price 0.15: 87.89%, -3602 [-3629, -3573], gap - | out of reach | out of reach |
| Progressive symmetric WDT | price 0.00: x8.38, -3023 [-3068, -2979], gap +6 [+5, +6] | out of reach | out of reach | out of reach |
| Income tax, no loss offset | price 0.00: 43.12%, -3780 [-3793, -3769], gap -751 [-784, -719] | price 0.10: 44.46%, -3875 [-3887, -3863], gap - | price 0.24: 46.63%, -4026 [-4038, -4014], gap - | price 0.49: 50.51%, -4287 [-4300, -4274], gap - |
| Income tax, losses carried forward | price 0.00: 78.64%, -3366 [-3390, -3341], gap -337 [-359, -316] | price 0.15: 85.14%, -3619 [-3644, -3592], gap - | price 0.38: 96.49%, -4049 [-4076, -4020], gap - | out of reach |
| CGT, full deferral (phi 0) | price 0.00: 79.72%, -2571 [-2597, -2544], gap +458 [+441, +475] | price 0.23: 91.85%, -3099 [-3129, -3067], gap - | out of reach | out of reach |
| CGT, 3% of the holding realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT, 10% realised a year | out of reach | out of reach | out of reach | out of reach |
| Stock wealth tax | price 0.00: 1.87%, -4295 [-4296, -4295], gap -1266 [-1312, -1221] | price 0.06: 1.88%, -4327 [-4328, -4326], gap - | price 0.14: 1.91%, -4378 [-4379, -4377], gap - | price 0.28: 1.96%, -4463 [-4464, -4462], gap - |
| Consumption tax | price 0.00: 36.57%, -3657 [-3657, -3657], gap -628 [-673, -584] | price 0.11: 37.77%, -3777 [-3777, -3777], gap - | price 0.29: 39.70%, -3970 [-3970, -3970], gap - | price 0.57: 43.16%, -4316 [-4316, -4316], gap - |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach | out of reach |

### g11, 1x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 16.40%, -900 [-910, -889], gap +0 [+0, +0] | price 0.20: 20.34%, -1117 [-1130, -1104], gap +0 [+0, +0] | price 0.50: 29.60%, -1627 [-1645, -1609], gap +0 [+0, +0] | price 1.00: 72.66%, -3914 [-3945, -3882], gap +0 [+0, +0] |
| Flat WDT, refunds capped by the envelope | price 0.00: 15.65%, -1000 [-1008, -992], gap -100 [-104, -96] | price 0.18: 18.64%, -1187 [-1196, -1177], gap -69 [-75, -65] | price 0.45: 24.73%, -1562 [-1574, -1550], gap +65 [+57, +71] | price 0.91: 41.70%, -2573 [-2591, -2555], gap +1342 [+1327, +1355] |
| Progressive symmetric WDT | price 0.00: x0.97, -775 [-786, -764], gap +125 [+123, +127] | price 0.25: x1.41, -1111 [-1126, -1096], gap +6 [+3, +9] | price 0.63: x2.70, -2047 [-2071, -2022], gap -420 [-427, -413] | out of reach |
| Income tax, no loss offset | price 0.00: 10.23%, -1201 [-1205, -1197], gap -301 [-308, -293] | price 0.13: 11.08%, -1294 [-1298, -1290], gap -177 [-186, -167] | price 0.32: 12.51%, -1451 [-1455, -1446], gap +176 [+163, +190] | price 0.63: 15.35%, -1753 [-1758, -1747], gap +2161 [+2135, +2187] |
| Income tax, losses carried forward | price 0.00: 14.96%, -1022 [-1029, -1013], gap -122 [-126, -118] | price 0.18: 17.63%, -1198 [-1206, -1187], gap -80 [-85, -75] | price 0.44: 22.95%, -1541 [-1551, -1528], gap +86 [+80, +94] | price 0.89: 37.24%, -2421 [-2435, -2401], gap +1494 [+1480, +1510] |
| CGT, full deferral (phi 0) | price 0.00: 17.13%, -767 [-773, -760], gap +133 [+129, +138] | price 0.21: 21.41%, -963 [-971, -955], gap +154 [+149, +159] | price 0.53: 31.30%, -1426 [-1438, -1415], gap +201 [+194, +207] | price 1.06: 69.03%, -3341 [-3364, -3317], gap +573 [+564, +582] |
| CGT, 3% of the holding realised a year | price 0.00: 17.67%, -820 [-827, -813], gap +80 [+75, +84] | price 0.21: 22.16%, -1017 [-1026, -1009], gap +100 [+94, +105] | price 0.51: 32.70%, -1465 [-1477, -1453], gap +162 [+155, +168] | price 1.03: 75.73%, -3098 [-3119, -3075], gap +817 [+805, +826] |
| CGT, 10% realised a year | price 0.00: 17.84%, -911 [-917, -904], gap -11 [-16, -7] | price 0.19: 21.99%, -1099 [-1106, -1090], gap +19 [+13, +24] | price 0.48: 31.21%, -1488 [-1498, -1477], gap +139 [+130, +146] | price 0.96: 63.25%, -2594 [-2611, -2576], gap +1320 [+1304, +1334] |
| Stock wealth tax | price 0.00: 0.51%, -1411 [-1411, -1410], gap -511 [-522, -500] | price 0.07: 0.53%, -1443 [-1444, -1443], gap -326 [-340, -313] | price 0.18: 0.55%, -1495 [-1495, -1495], gap +132 [+114, +150] | price 0.36: 0.58%, -1584 [-1584, -1584], gap +2330 [+2298, +2362] |
| Consumption tax | price 0.00: 10.38%, -1038 [-1038, -1038], gap -138 [-149, -127] | price 0.13: 11.24%, -1124 [-1124, -1124], gap -7 [-20, +6] | price 0.32: 12.69%, -1269 [-1269, -1269], gap +358 [+340, +375] | price 0.65: 15.57%, -1557 [-1557, -1557], gap +2358 [+2325, +2388] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | price 0.00: 58.06%, -962 [-969, -953], gap -62 [-66, -57] | price 0.18: 70.47%, -1139 [-1147, -1128], gap -22 [-26, -16] | price 0.46: 98.52%, -1506 [-1517, -1492], gap +121 [+114, +129] | out of reach |
| CGT with death uplift, 10% realised a year | price 0.00: 27.41%, -990 [-997, -982], gap -90 [-94, -86] | price 0.18: 33.03%, -1163 [-1170, -1153], gap -45 [-50, -40] | price 0.45: 45.15%, -1506 [-1516, -1493], gap +121 [+115, +130] | price 0.90: 84.70%, -2402 [-2416, -2383], gap +1513 [+1498, +1529] |

### g11, 2x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 36.00%, -1978 [-1998, -1957], gap +0 [+0, +0] | price 0.20: 44.90%, -2462 [-2486, -2437], gap +0 [+0, +0] | price 0.50: 65.94%, -3573 [-3602, -3542], gap +0 [+0, +0] | out of reach |
| Flat WDT, refunds capped by the envelope | price 0.00: 34.40%, -2145 [-2160, -2129], gap -167 [-174, -160] | price 0.18: 41.18%, -2542 [-2560, -2525], gap -81 [-89, -73] | price 0.45: 55.04%, -3326 [-3347, -3304], gap +247 [+236, +257] | price 0.91: 93.39%, -5260 [-5285, -5234], gap - |
| Progressive symmetric WDT | price 0.00: x2.34, -1796 [-1818, -1773], gap +182 [+178, +185] | price 0.24: x3.40, -2516 [-2544, -2488], gap -54 [-59, -50] | price 0.60: x6.50, -4203 [-4236, -4167], gap -630 [-635, -625] | out of reach |
| Income tax, no loss offset | price 0.00: 22.46%, -2470 [-2477, -2461], gap -492 [-506, -477] | price 0.13: 24.44%, -2660 [-2667, -2651], gap -198 [-215, -180] | price 0.32: 27.83%, -2975 [-2983, -2965], gap +598 [+576, +620] | price 0.64: 34.63%, -3572 [-3581, -3561], gap - |
| Income tax, losses carried forward | price 0.00: 33.13%, -2174 [-2187, -2156], gap -196 [-202, -188] | price 0.18: 39.41%, -2549 [-2564, -2528], gap -87 [-94, -78] | price 0.45: 52.16%, -3274 [-3293, -3250], gap +299 [+290, +311] | price 0.89: 87.60%, -5046 [-5071, -5015], gap - |
| CGT, full deferral (phi 0) | price 0.00: 34.26%, -1568 [-1580, -1555], gap +410 [+401, +418] | price 0.23: 43.59%, -2021 [-2036, -2005], gap +441 [+431, +449] | price 0.57: 65.99%, -3176 [-3197, -3153], gap +397 [+388, +405] | out of reach |
| CGT, 3% of the holding realised a year | price 0.00: 38.21%, -1691 [-1705, -1678], gap +287 [+278, +294] | price 0.22: 49.76%, -2147 [-2164, -2130], gap +315 [+305, +322] | price 0.55: 80.15%, -3250 [-3272, -3227], gap +322 [+312, +330] | out of reach |
| CGT, 10% realised a year | price 0.00: 42.34%, -1912 [-1925, -1898], gap +66 [+57, +73] | price 0.20: 54.68%, -2331 [-2346, -2314], gap +131 [+120, +139] | price 0.50: 86.03%, -3204 [-3223, -3183], gap +369 [+356, +378] | out of reach |
| Stock wealth tax | price 0.00: 1.13%, -2845 [-2846, -2844], gap -867 [-889, -846] | price 0.08: 1.16%, -2914 [-2914, -2913], gap -452 [-477, -427] | price 0.19: 1.21%, -3022 [-3023, -3021], gap +551 [+519, +581] | price 0.38: 1.30%, -3208 [-3209, -3208], gap - |
| Consumption tax | price 0.00: 20.76%, -2076 [-2076, -2076], gap -98 [-119, -77] | price 0.14: 22.61%, -2261 [-2261, -2261], gap +200 [+176, +224] | price 0.35: 25.78%, -2578 [-2578, -2578], gap +994 [+963, +1024] | price 0.70: 32.12%, -3212 [-3212, -3212], gap - |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | price 0.00: 69.72%, -2097 [-2111, -2081], gap -119 [-126, -111] | price 0.18: 88.64%, -2476 [-2491, -2457], gap -14 [-22, -4] | out of reach | out of reach |

### g11, 3x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 60.44%, -3287 [-3316, -3258], gap +0 [+0, +0] | price 0.20: 76.05%, -4084 [-4115, -4051], gap +0 [+0, +0] | out of reach | out of reach |
| Flat WDT, refunds capped by the envelope | price 0.00: 57.87%, -3481 [-3503, -3459], gap -193 [-202, -185] | price 0.18: 69.82%, -4114 [-4137, -4090], gap -30 [-39, -20] | price 0.45: 94.39%, -5306 [-5331, -5280], gap - | out of reach |
| Progressive symmetric WDT | price 0.00: x4.43, -3140 [-3171, -3107], gap +148 [+144, +151] | price 0.23: x6.48, -4193 [-4227, -4158], gap -109 [-112, -106] | out of reach | out of reach |
| Income tax, no loss offset | price 0.00: 37.72%, -3828 [-3837, -3816], gap -540 [-559, -520] | price 0.13: 41.37%, -4119 [-4129, -4107], gap -35 [-56, -12] | price 0.33: 47.69%, -4595 [-4606, -4582], gap - | price 0.66: 60.65%, -5468 [-5480, -5454], gap - |
| Income tax, losses carried forward | price 0.00: 56.35%, -3502 [-3522, -3477], gap -215 [-223, -205] | price 0.18: 67.95%, -4108 [-4130, -4079], gap -23 [-31, -13] | price 0.45: 92.18%, -5249 [-5276, -5219], gap - | out of reach |
| CGT, full deferral (phi 0) | price 0.00: 51.39%, -2411 [-2429, -2393], gap +876 [+864, +887] | price 0.25: 67.09%, -3235 [-3257, -3211], gap +849 [+839, +859] | out of reach | out of reach |
| CGT, 3% of the holding realised a year | price 0.00: 62.73%, -2634 [-2653, -2614], gap +653 [+642, +663] | price 0.24: 86.60%, -3469 [-3492, -3445], gap +615 [+604, +623] | out of reach | out of reach |
| CGT, 10% realised a year | price 0.00: 79.76%, -3048 [-3067, -3028], gap +239 [+227, +249] | out of reach | out of reach | out of reach |
| Stock wealth tax | price 0.00: 1.90%, -4313 [-4314, -4312], gap -1026 [-1056, -997] | price 0.08: 1.96%, -4423 [-4424, -4422], gap -339 [-373, -307] | price 0.20: 2.07%, -4596 [-4597, -4595], gap - | price 0.40: 2.26%, -4892 [-4893, -4891], gap - |
| Consumption tax | price 0.00: 31.14%, -3114 [-3114, -3114], gap +174 [+144, +202] | price 0.15: 34.22%, -3422 [-3422, -3422], gap +662 [+630, +694] | price 0.38: 39.53%, -3953 [-3953, -3953], gap - | price 0.77: 50.36%, -5036 [-5036, -5036], gap - |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach | out of reach |

### g21, 1x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 12.45%, -1012 [-1020, -1004], gap +0 [+0, +0] | price 0.20: 16.35%, -1318 [-1328, -1308], gap +0 [+0, +0] | price 0.50: 26.18%, -2064 [-2079, -2050], gap +0 [+0, +0] | price 1.00: 86.81%, -5817 [-5843, -5795], gap +0 [+0, +0] |
| Flat WDT, refunds capped by the envelope | price 0.00: 12.22%, -1058 [-1066, -1051], gap -46 [-48, -44] | price 0.19: 15.68%, -1344 [-1354, -1336], gap -26 [-29, -24] | price 0.48: 23.57%, -1977 [-1990, -1965], gap +87 [+84, +91] | price 0.96: 52.16%, -4019 [-4039, -4000], gap +1799 [+1793, +1805] |
| Progressive symmetric WDT | price 0.00: x0.62, -839 [-847, -831], gap +173 [+172, +175] | price 0.27: x1.05, -1363 [-1376, -1351], gap -45 [-48, -43] | price 0.67: x2.63, -3005 [-3029, -2984], gap -941 [-950, -933] | out of reach |
| Income tax, no loss offset | price 0.00: 9.06%, -1204 [-1208, -1201], gap -192 [-197, -187] | price 0.15: 10.39%, -1370 [-1374, -1366], gap -52 [-58, -46] | price 0.37: 12.79%, -1661 [-1666, -1657], gap +403 [+393, +413] | price 0.73: 18.15%, -2282 [-2289, -2276], gap +3536 [+3518, +3554] |
| Income tax, losses carried forward | price 0.00: 11.85%, -1076 [-1083, -1069], gap -64 [-66, -61] | price 0.19: 15.01%, -1348 [-1357, -1340], gap -30 [-33, -27] | price 0.47: 22.05%, -1932 [-1944, -1921], gap +132 [+128, +137] | price 0.94: 46.40%, -3726 [-3744, -3708], gap +2092 [+2084, +2099] |
| CGT, full deferral (phi 0) | price 0.00: 12.91%, -745 [-749, -741], gap +267 [+263, +271] | price 0.21: 17.22%, -997 [-1003, -991], gap +321 [+317, +326] | price 0.54: 28.32%, -1653 [-1662, -1644], gap +411 [+406, +417] | price 1.07: 87.60%, -5473 [-5496, -5451], gap +345 [+342, +348] |
| CGT, 3% of the holding realised a year | price 0.00: 13.22%, -814 [-819, -810], gap +198 [+195, +201] | price 0.21: 17.75%, -1080 [-1086, -1073], gap +238 [+235, +242] | price 0.53: 29.75%, -1748 [-1759, -1739], gap +316 [+311, +320] | out of reach |
| CGT, 10% realised a year | price 0.00: 13.43%, -917 [-923, -912], gap +95 [+92, +97] | price 0.20: 17.92%, -1192 [-1199, -1185], gap +126 [+123, +130] | price 0.51: 29.43%, -1829 [-1841, -1820], gap +235 [+229, +239] | price 1.01: 89.43%, -4100 [-4121, -4084], gap +1717 [+1711, +1723] |
| Stock wealth tax | price 0.00: 0.52%, -1402 [-1402, -1401], gap -389 [-398, -381] | price 0.09: 0.54%, -1464 [-1464, -1463], gap -146 [-156, -135] | price 0.22: 0.58%, -1561 [-1561, -1561], gap +503 [+489, +519] | price 0.43: 0.65%, -1733 [-1733, -1733], gap +4084 [+4062, +4111] |
| Consumption tax | price 0.00: 9.09%, -909 [-909, -909], gap +103 [+95, +111] | price 0.15: 10.43%, -1043 [-1043, -1043], gap +275 [+265, +285] | price 0.38: 12.83%, -1283 [-1283, -1283], gap +781 [+767, +796] | price 0.76: 18.17%, -1817 [-1817, -1817], gap +4000 [+3978, +4026] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | price 0.00: 45.23%, -1008 [-1014, -1002], gap +4 [+1, +8] | price 0.19: 57.95%, -1255 [-1263, -1248], gap +63 [+59, +67] | price 0.47: 89.72%, -1813 [-1824, -1803], gap +251 [+246, +257] | out of reach |
| CGT with death uplift, 10% realised a year | price 0.00: 21.30%, -1030 [-1036, -1024], gap -18 [-20, -15] | price 0.19: 27.45%, -1285 [-1293, -1278], gap +32 [+29, +36] | price 0.47: 42.45%, -1844 [-1855, -1834], gap +220 [+215, +225] | out of reach |

### g21, 2x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 27.46%, -2159 [-2174, -2144], gap +0 [+0, +0] | price 0.20: 36.43%, -2803 [-2822, -2786], gap +0 [+0, +0] | price 0.50: 59.32%, -4302 [-4326, -4280], gap +0 [+0, +0] | out of reach |
| Flat WDT, refunds capped by the envelope | price 0.00: 26.99%, -2242 [-2256, -2229], gap -83 [-87, -80] | price 0.19: 34.98%, -2839 [-2856, -2823], gap -36 [-40, -32] | price 0.48: 53.45%, -4102 [-4123, -4083], gap +200 [+195, +205] | out of reach |
| Progressive symmetric WDT | price 0.00: x1.49, -1871 [-1888, -1855], gap +288 [+285, +290] | price 0.26: x2.56, -2944 [-2968, -2924], gap -141 [-146, -137] | price 0.64: x6.59, -5529 [-5556, -5505], gap -1227 [-1230, -1223] | out of reach |
| Income tax, no loss offset | price 0.00: 19.98%, -2483 [-2491, -2477], gap -325 [-334, -316] | price 0.15: 23.13%, -2821 [-2830, -2814], gap -18 [-29, -7] | price 0.37: 28.90%, -3404 [-3414, -3396], gap +898 [+883, +913] | price 0.74: 42.18%, -4590 [-4601, -4580], gap - |
| Income tax, losses carried forward | price 0.00: 26.27%, -2267 [-2281, -2255], gap -108 [-112, -104] | price 0.19: 33.75%, -2836 [-2852, -2821], gap -33 [-38, -28] | price 0.47: 50.89%, -4021 [-4040, -4003], gap +281 [+275, +287] | out of reach |
| CGT, full deferral (phi 0) | price 0.00: 25.81%, -1504 [-1512, -1495], gap +655 [+649, +662] | price 0.23: 35.21%, -2066 [-2078, -2056], gap +737 [+730, +745] | price 0.57: 60.64%, -3645 [-3663, -3627], gap +657 [+651, +664] | out of reach |
| CGT, 3% of the holding realised a year | price 0.00: 28.06%, -1657 [-1667, -1648], gap +502 [+496, +507] | price 0.22: 39.31%, -2250 [-2263, -2238], gap +553 [+548, +559] | price 0.56: 73.38%, -3842 [-3862, -3824], gap +460 [+455, +465] | out of reach |
| CGT, 10% realised a year | price 0.00: 30.81%, -1900 [-1912, -1890], gap +259 [+253, +263] | price 0.21: 43.58%, -2505 [-2519, -2492], gap +299 [+292, +303] | price 0.53: 83.01%, -3919 [-3939, -3903], gap +383 [+377, +388] | out of reach |
| Stock wealth tax | price 0.00: 1.14%, -2839 [-2840, -2839], gap -681 [-696, -664] | price 0.09: 1.20%, -2971 [-2972, -2971], gap -168 [-186, -148] | price 0.23: 1.30%, -3177 [-3178, -3176], gap +1125 [+1102, +1150] | price 0.46: 1.49%, -3540 [-3541, -3540], gap - |
| Consumption tax | price 0.00: 18.19%, -1819 [-1819, -1819], gap +340 [+326, +356] | price 0.16: 21.07%, -2107 [-2107, -2107], gap +696 [+678, +715] | price 0.41: 26.32%, -2632 [-2632, -2632], gap +1670 [+1647, +1694] | price 0.81: 38.27%, -3827 [-3827, -3827], gap - |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | price 0.00: 51.91%, -2155 [-2167, -2144], gap +4 [-0, +8] | price 0.19: 71.44%, -2713 [-2727, -2699], gap +91 [+86, +96] | out of reach | out of reach |

### g21, 3x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 46.46%, -3486 [-3508, -3466], gap +0 [+0, +0] | price 0.20: 62.64%, -4501 [-4526, -4479], gap +0 [+0, +0] | out of reach | out of reach |
| Flat WDT, refunds capped by the envelope | price 0.00: 45.78%, -3597 [-3616, -3579], gap -110 [-115, -106] | price 0.19: 60.31%, -4530 [-4552, -4511], gap -28 [-33, -24] | price 0.48: 94.70%, -6355 [-6377, -6336], gap - | out of reach |
| Progressive symmetric WDT | price 0.00: x2.82, -3169 [-3193, -3147], gap +318 [+314, +321] | price 0.24: x5.01, -4726 [-4754, -4703], gap -225 [-229, -222] | out of reach | out of reach |
| Income tax, no loss offset | price 0.00: 33.80%, -3866 [-3876, -3857], gap -379 [-391, -367] | price 0.15: 39.73%, -4386 [-4398, -4377], gap +115 [+102, +129] | price 0.38: 50.88%, -5260 [-5273, -5250], gap - | price 0.76: 77.91%, -6901 [-6913, -6890], gap - |
| Income tax, losses carried forward | price 0.00: 44.81%, -3619 [-3638, -3602], gap -133 [-138, -128] | price 0.19: 58.84%, -4517 [-4537, -4498], gap -16 [-21, -10] | price 0.48: 92.57%, -6284 [-6305, -6264], gap - | out of reach |
| CGT, full deferral (phi 0) | price 0.00: 38.72%, -2279 [-2291, -2267], gap +1208 [+1199, +1218] | price 0.25: 54.56%, -3258 [-3275, -3242], gap +1243 [+1236, +1252] | out of reach | out of reach |
| CGT, 3% of the holding realised a year | price 0.00: 45.00%, -2536 [-2550, -2523], gap +950 [+944, +957] | price 0.24: 67.18%, -3572 [-3591, -3555], gap +929 [+923, +935] | out of reach | out of reach |
| CGT, 10% realised a year | price 0.00: 55.05%, -2978 [-2995, -2965], gap +508 [+501, +514] | price 0.22: 86.31%, -4014 [-4034, -3998], gap +488 [+482, +493] | out of reach | out of reach |
| Stock wealth tax | price 0.00: 1.93%, -4329 [-4330, -4329], gap -843 [-864, -820] | price 0.10: 2.06%, -4544 [-4545, -4543], gap -43 [-66, -17] | price 0.24: 2.27%, -4878 [-4879, -4877], gap - | price 0.49: 2.67%, -5464 [-5465, -5463], gap - |
| Consumption tax | price 0.00: 27.28%, -2728 [-2728, -2728], gap +758 [+738, +780] | price 0.18: 32.07%, -3207 [-3207, -3207], gap +1294 [+1272, +1319] | price 0.45: 40.95%, -4095 [-4095, -4095], gap - | price 0.89: 61.81%, -6181 [-6181, -6181], gap - |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach | out of reach |

## B. Sensitivity: the same with beta on the untaxed holding's gains: price charged, rate, CEW [95%], gap to the flat WDT

### g0, 1x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 25.85%, -628 [-646, -612], gap +0 [+0, +0] | price 0.20: 29.54%, -734 [-754, -716], gap +0 [+0, +0] | price 0.50: 37.08%, -962 [-986, -940], gap +0 [+0, +0] | price 1.00: 59.79%, -1725 [-1760, -1692], gap +0 [+0, +0] |
| Flat WDT, refunds capped by the envelope | price 0.00: 22.36%, -900 [-910, -890], gap -271 [-281, -261] | price 0.16: 24.19%, -975 [-986, -964], gap -240 [-252, -228] | price 0.40: 27.40%, -1106 [-1118, -1094], gap -144 [-159, -129] | price 0.79: 34.00%, -1378 [-1392, -1363], gap +347 [+325, +371] |
| Progressive symmetric WDT | price 0.00: x1.84, -562 [-578, -545], gap +67 [+63, +70] | price 0.24: x2.26, -709 [-729, -689], gap +25 [+22, +29] | price 0.61: x3.21, -1059 [-1085, -1032], gap -97 [-101, -92] | price 1.21: x6.93, -2490 [-2532, -2448], gap -765 [-773, -757] |
| Income tax, no loss offset | price 0.00: 11.85%, -1195 [-1199, -1190], gap -566 [-579, -554] | price 0.09: 12.17%, -1225 [-1230, -1220], gap -491 [-506, -476] | price 0.23: 12.69%, -1274 [-1279, -1269], gap -312 [-331, -293] | price 0.47: 13.60%, -1360 [-1365, -1355], gap +365 [+337, +395] |
| Income tax, losses carried forward | price 0.00: 20.83%, -943 [-953, -935], gap -315 [-325, -306] | price 0.15: 22.38%, -1012 [-1022, -1003], gap -278 [-289, -267] | price 0.38: 25.04%, -1130 [-1141, -1120], gap -168 [-182, -154] | price 0.76: 30.41%, -1365 [-1378, -1354], gap +360 [+339, +383] |
| CGT, full deferral (phi 0) | price 0.00: 26.57%, -744 [-753, -734], gap -116 [-125, -106] | price 0.21: 30.06%, -848 [-858, -837], gap -114 [-125, -104] | price 0.51: 36.73%, -1052 [-1064, -1038], gap -91 [-103, -78] | price 1.03: 53.21%, -1587 [-1604, -1566], gap +138 [+121, +155] |
| CGT, 3% of the holding realised a year | price 0.00: 27.73%, -787 [-797, -778], gap -159 [-169, -149] | price 0.19: 31.32%, -884 [-895, -874], gap -150 [-162, -139] | price 0.48: 38.22%, -1068 [-1080, -1056], gap -106 [-120, -93] | price 0.97: 55.47%, -1510 [-1526, -1494], gap +215 [+195, +234] |
| CGT, 10% realised a year | price 0.00: 27.06%, -882 [-890, -874], gap -253 [-264, -243] | price 0.17: 29.89%, -962 [-971, -954], gap -228 [-240, -216] | price 0.42: 35.03%, -1104 [-1115, -1095], gap -143 [-158, -128] | price 0.84: 46.62%, -1404 [-1416, -1392], gap +322 [+299, +344] |
| Stock wealth tax | price 0.00: 0.51%, -1421 [-1421, -1421], gap -793 [-809, -775] | price 0.05: 0.52%, -1430 [-1431, -1430], gap -696 [-715, -676] | price 0.12: 0.52%, -1446 [-1446, -1445], gap -484 [-506, -460] | price 0.25: 0.53%, -1472 [-1472, -1471], gap +254 [+220, +289] |
| Consumption tax | price 0.00: 12.19%, -1219 [-1219, -1219], gap -591 [-607, -573] | price 0.10: 12.53%, -1253 [-1253, -1253], gap -519 [-537, -499] | price 0.25: 13.08%, -1308 [-1308, -1308], gap -346 [-368, -322] | price 0.49: 14.05%, -1405 [-1405, -1405], gap +320 [+287, +355] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | price 0.00: 86.97%, -888 [-897, -879], gap -259 [-269, -249] | price 0.17: 96.19%, -966 [-976, -957], gap -232 [-243, -220] | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | price 0.00: 40.12%, -930 [-938, -921], gap -301 [-311, -291] | price 0.15: 43.78%, -1000 [-1010, -992], gap -266 [-278, -255] | price 0.39: 50.36%, -1123 [-1133, -1113], gap -161 [-175, -146] | price 0.77: 64.76%, -1371 [-1383, -1359], gap +354 [+334, +378] |

### g0, 2x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 56.44%, -1606 [-1640, -1574], gap +0 [+0, +0] | price 0.20: 64.65%, -1901 [-1938, -1866], gap +0 [+0, +0] | price 0.50: 81.44%, -2535 [-2578, -2494], gap +0 [+0, +0] | out of reach |
| Flat WDT, refunds capped by the envelope | price 0.00: 48.78%, -1990 [-2009, -1970], gap -384 [-400, -365] | price 0.16: 52.88%, -2160 [-2180, -2139], gap -259 [-277, -238] | price 0.40: 60.02%, -2456 [-2478, -2433], gap +79 [+58, +103] | price 0.80: 74.67%, -3062 [-3087, -3035], gap - |
| Progressive symmetric WDT | price 0.00: x4.46, -1539 [-1572, -1506], gap +67 [+63, +71] | price 0.22: x5.43, -1916 [-1953, -1878], gap -15 [-18, -11] | price 0.56: x7.54, -2717 [-2760, -2674], gap -182 [-184, -179] | out of reach |
| Income tax, no loss offset | price 0.00: 25.89%, -2450 [-2458, -2441], gap -844 [-868, -819] | price 0.10: 26.64%, -2513 [-2522, -2504], gap -612 [-639, -584] | price 0.24: 27.87%, -2614 [-2624, -2605], gap -79 [-112, -46] | price 0.49: 30.05%, -2791 [-2801, -2782], gap - |
| Income tax, losses carried forward | price 0.00: 46.21%, -2045 [-2062, -2028], gap -439 [-456, -422] | price 0.15: 49.89%, -2199 [-2218, -2182], gap -298 [-317, -280] | price 0.39: 56.26%, -2465 [-2485, -2446], gap +70 [+49, +93] | price 0.77: 69.30%, -2996 [-3018, -2973], gap - |
| CGT, full deferral (phi 0) | price 0.00: 53.15%, -1585 [-1602, -1564], gap +21 [+5, +37] | price 0.23: 61.00%, -1858 [-1877, -1835], gap +43 [+27, +60] | price 0.57: 76.37%, -2436 [-2460, -2409], gap +99 [+82, +116] | out of reach |
| CGT, 3% of the holding realised a year | price 0.00: 62.63%, -1688 [-1706, -1670], gap -82 [-99, -66] | price 0.21: 72.95%, -1939 [-1959, -1919], gap -38 [-56, -21] | price 0.53: 94.43%, -2444 [-2468, -2419], gap +92 [+73, +110] | out of reach |
| CGT, 10% realised a year | price 0.00: 68.74%, -1904 [-1921, -1889], gap -298 [-317, -281] | price 0.18: 78.06%, -2092 [-2111, -2075], gap -191 [-212, -171] | price 0.44: 96.24%, -2425 [-2446, -2405], gap +110 [+85, +133] | out of reach |
| Stock wealth tax | price 0.00: 1.12%, -2852 [-2852, -2851], gap -1246 [-1278, -1211] | price 0.05: 1.13%, -2872 [-2872, -2871], gap -971 [-1006, -933] | price 0.13: 1.14%, -2904 [-2905, -2904], gap -369 [-411, -326] | price 0.27: 1.17%, -2959 [-2960, -2959], gap - |
| Consumption tax | price 0.00: 24.38%, -2438 [-2438, -2438], gap -832 [-864, -798] | price 0.11: 25.14%, -2514 [-2514, -2514], gap -613 [-648, -576] | price 0.27: 26.37%, -2637 [-2637, -2637], gap -102 [-143, -59] | price 0.55: 28.55%, -2855 [-2855, -2855], gap - |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach | out of reach |

### g0, 3x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 94.01%, -3029 [-3073, -2985], gap +0 [+0, +0] | out of reach | out of reach | out of reach |
| Flat WDT, refunds capped by the envelope | price 0.00: 81.21%, -3330 [-3356, -3302], gap -300 [-320, -278] | price 0.16: 88.23%, -3616 [-3643, -3587], gap - | out of reach | out of reach |
| Progressive symmetric WDT | price 0.00: x8.38, -3023 [-3068, -2979], gap +6 [+5, +6] | out of reach | out of reach | out of reach |
| Income tax, no loss offset | price 0.00: 43.12%, -3780 [-3793, -3769], gap -751 [-784, -719] | price 0.10: 44.52%, -3880 [-3892, -3868], gap - | price 0.26: 46.81%, -4038 [-4050, -4026], gap - | price 0.51: 50.89%, -4312 [-4325, -4299], gap - |
| Income tax, losses carried forward | price 0.00: 78.64%, -3366 [-3390, -3341], gap -337 [-359, -316] | price 0.16: 85.46%, -3631 [-3657, -3604], gap - | price 0.39: 97.45%, -4085 [-4112, -4056], gap - | out of reach |
| CGT, full deferral (phi 0) | price 0.00: 79.72%, -2571 [-2597, -2544], gap +458 [+441, +475] | price 0.26: 93.39%, -3171 [-3202, -3139], gap - | out of reach | out of reach |
| CGT, 3% of the holding realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT, 10% realised a year | out of reach | out of reach | out of reach | out of reach |
| Stock wealth tax | price 0.00: 1.87%, -4295 [-4296, -4295], gap -1266 [-1312, -1221] | price 0.06: 1.89%, -4328 [-4329, -4328], gap - | price 0.15: 1.92%, -4382 [-4382, -4381], gap - | price 0.29: 1.97%, -4471 [-4471, -4470], gap - |
| Consumption tax | price 0.00: 36.57%, -3657 [-3657, -3657], gap -628 [-673, -584] | price 0.12: 37.88%, -3788 [-3788, -3788], gap - | price 0.31: 40.00%, -4000 [-4000, -4000], gap - | price 0.62: 43.81%, -4381 [-4381, -4381], gap - |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach | out of reach |

### g11, 1x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 16.40%, -900 [-910, -889], gap +0 [+0, +0] | price 0.20: 20.34%, -1117 [-1130, -1104], gap +0 [+0, +0] | price 0.50: 29.60%, -1627 [-1645, -1609], gap +0 [+0, +0] | price 1.00: 72.66%, -3914 [-3945, -3882], gap +0 [+0, +0] |
| Flat WDT, refunds capped by the envelope | price 0.00: 15.65%, -1000 [-1008, -992], gap -100 [-104, -96] | price 0.18: 18.69%, -1189 [-1199, -1180], gap -72 [-77, -67] | price 0.46: 24.89%, -1572 [-1584, -1560], gap +56 [+48, +62] | price 0.92: 42.29%, -2607 [-2625, -2588], gap +1308 [+1293, +1321] |
| Progressive symmetric WDT | price 0.00: x0.97, -775 [-786, -764], gap +125 [+123, +127] | price 0.26: x1.43, -1132 [-1148, -1117], gap -15 [-18, -12] | price 0.66: x2.87, -2162 [-2187, -2136], gap -535 [-542, -528] | out of reach |
| Income tax, no loss offset | price 0.00: 10.23%, -1201 [-1205, -1197], gap -301 [-308, -293] | price 0.13: 11.07%, -1294 [-1298, -1289], gap -177 [-186, -167] | price 0.31: 12.50%, -1450 [-1454, -1444], gap +178 [+164, +192] | price 0.63: 15.32%, -1750 [-1755, -1744], gap +2164 [+2138, +2190] |
| Income tax, losses carried forward | price 0.00: 14.96%, -1022 [-1029, -1013], gap -122 [-126, -118] | price 0.18: 17.65%, -1199 [-1207, -1188], gap -82 [-86, -76] | price 0.45: 23.02%, -1545 [-1556, -1532], gap +82 [+75, +90] | price 0.89: 37.49%, -2435 [-2449, -2415], gap +1479 [+1465, +1495] |
| CGT, full deferral (phi 0) | price 0.00: 17.13%, -767 [-773, -760], gap +133 [+129, +138] | price 0.22: 21.52%, -968 [-977, -960], gap +149 [+143, +154] | price 0.54: 31.80%, -1450 [-1462, -1438], gap +177 [+170, +183] | price 1.08: 72.01%, -3506 [-3529, -3481], gap +408 [+400, +416] |
| CGT, 3% of the holding realised a year | price 0.00: 17.67%, -820 [-827, -813], gap +80 [+75, +84] | price 0.21: 22.28%, -1023 [-1031, -1014], gap +95 [+89, +99] | price 0.53: 33.22%, -1487 [-1499, -1475], gap +140 [+133, +146] | price 1.05: 79.32%, -3222 [-3243, -3198], gap +693 [+681, +701] |
| CGT, 10% realised a year | price 0.00: 17.84%, -911 [-917, -904], gap -11 [-16, -7] | price 0.20: 22.09%, -1103 [-1111, -1095], gap +14 [+8, +19] | price 0.49: 31.64%, -1505 [-1516, -1494], gap +122 [+113, +129] | price 0.98: 65.53%, -2661 [-2678, -2643], gap +1253 [+1237, +1267] |
| Stock wealth tax | price 0.00: 0.51%, -1411 [-1411, -1410], gap -511 [-522, -500] | price 0.07: 0.53%, -1442 [-1443, -1442], gap -325 [-339, -312] | price 0.17: 0.55%, -1493 [-1493, -1492], gap +135 [+116, +152] | price 0.35: 0.58%, -1579 [-1579, -1579], gap +2335 [+2303, +2366] |
| Consumption tax | price 0.00: 10.38%, -1038 [-1038, -1038], gap -138 [-149, -127] | price 0.13: 11.25%, -1125 [-1125, -1125], gap -8 [-22, +4] | price 0.33: 12.74%, -1274 [-1274, -1274], gap +353 [+335, +370] | price 0.66: 15.69%, -1569 [-1569, -1569], gap +2346 [+2313, +2376] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | price 0.00: 58.06%, -962 [-969, -953], gap -62 [-66, -57] | price 0.18: 70.33%, -1137 [-1145, -1126], gap -20 [-24, -14] | price 0.46: 97.94%, -1499 [-1509, -1485], gap +128 [+122, +136] | out of reach |
| CGT with death uplift, 10% realised a year | price 0.00: 27.41%, -990 [-997, -982], gap -90 [-94, -86] | price 0.18: 33.03%, -1163 [-1171, -1153], gap -46 [-50, -40] | price 0.45: 45.16%, -1506 [-1516, -1494], gap +121 [+114, +130] | price 0.90: 84.76%, -2403 [-2418, -2385], gap +1512 [+1497, +1528] |

### g11, 2x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 36.00%, -1978 [-1998, -1957], gap +0 [+0, +0] | price 0.20: 44.90%, -2462 [-2486, -2437], gap +0 [+0, +0] | price 0.50: 65.94%, -3573 [-3602, -3542], gap +0 [+0, +0] | out of reach |
| Flat WDT, refunds capped by the envelope | price 0.00: 34.40%, -2145 [-2160, -2129], gap -167 [-174, -160] | price 0.18: 41.29%, -2549 [-2567, -2531], gap -87 [-96, -79] | price 0.46: 55.44%, -3348 [-3369, -3327], gap +225 [+214, +234] | price 0.92: 94.91%, -5329 [-5354, -5303], gap - |
| Progressive symmetric WDT | price 0.00: x2.34, -1796 [-1818, -1773], gap +182 [+178, +185] | price 0.25: x3.45, -2545 [-2573, -2516], gap -83 [-88, -79] | price 0.62: x6.76, -4319 [-4353, -4284], gap -747 [-752, -742] | out of reach |
| Income tax, no loss offset | price 0.00: 22.46%, -2470 [-2477, -2461], gap -492 [-506, -477] | price 0.13: 24.45%, -2661 [-2668, -2652], gap -199 [-216, -181] | price 0.32: 27.86%, -2978 [-2986, -2968], gap +595 [+573, +617] | price 0.64: 34.71%, -3578 [-3587, -3567], gap - |
| Income tax, losses carried forward | price 0.00: 33.13%, -2174 [-2187, -2156], gap -196 [-202, -188] | price 0.18: 39.48%, -2553 [-2568, -2532], gap -91 [-98, -82] | price 0.45: 52.41%, -3288 [-3307, -3263], gap +285 [+276, +297] | price 0.90: 88.54%, -5088 [-5114, -5058], gap - |
| CGT, full deferral (phi 0) | price 0.00: 34.26%, -1568 [-1580, -1555], gap +410 [+401, +418] | price 0.24: 44.04%, -2043 [-2059, -2027], gap +418 [+409, +427] | price 0.59: 68.03%, -3286 [-3308, -3262], gap +287 [+278, +294] | out of reach |
| CGT, 3% of the holding realised a year | price 0.00: 38.21%, -1691 [-1705, -1678], gap +287 [+278, +294] | price 0.23: 50.31%, -2168 [-2185, -2151], gap +293 [+284, +301] | price 0.57: 83.01%, -3348 [-3370, -3324], gap +225 [+215, +232] | out of reach |
| CGT, 10% realised a year | price 0.00: 42.34%, -1912 [-1925, -1898], gap +66 [+57, +73] | price 0.21: 55.18%, -2347 [-2362, -2330], gap +115 [+104, +123] | price 0.51: 88.49%, -3263 [-3282, -3242], gap +310 [+297, +319] | out of reach |
| Stock wealth tax | price 0.00: 1.13%, -2845 [-2846, -2844], gap -867 [-889, -846] | price 0.07: 1.16%, -2913 [-2913, -2912], gap -451 [-476, -426] | price 0.19: 1.21%, -3020 [-3021, -3019], gap +553 [+521, +583] | price 0.37: 1.30%, -3204 [-3205, -3203], gap - |
| Consumption tax | price 0.00: 20.76%, -2076 [-2076, -2076], gap -98 [-119, -77] | price 0.14: 22.69%, -2269 [-2269, -2269], gap +193 [+169, +217] | price 0.36: 25.99%, -2599 [-2599, -2599], gap +974 [+943, +1003] | price 0.72: 32.64%, -3264 [-3264, -3264], gap - |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | price 0.00: 69.72%, -2097 [-2111, -2081], gap -119 [-126, -111] | price 0.18: 88.87%, -2480 [-2495, -2461], gap -18 [-26, -8] | out of reach | out of reach |

### g11, 3x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 60.44%, -3287 [-3316, -3258], gap +0 [+0, +0] | price 0.20: 76.05%, -4084 [-4115, -4051], gap +0 [+0, +0] | out of reach | out of reach |
| Flat WDT, refunds capped by the envelope | price 0.00: 57.87%, -3481 [-3503, -3459], gap -193 [-202, -185] | price 0.19: 70.06%, -4126 [-4149, -4102], gap -42 [-51, -32] | price 0.46: 95.24%, -5344 [-5369, -5318], gap - | out of reach |
| Progressive symmetric WDT | price 0.00: x4.43, -3140 [-3171, -3107], gap +148 [+144, +151] | price 0.23: x6.52, -4213 [-4247, -4177], gap -129 [-132, -126] | out of reach | out of reach |
| Income tax, no loss offset | price 0.00: 37.72%, -3828 [-3837, -3816], gap -540 [-559, -520] | price 0.13: 41.44%, -4124 [-4134, -4112], gap -40 [-62, -17] | price 0.33: 47.89%, -4609 [-4620, -4597], gap - | price 0.67: 61.16%, -5500 [-5511, -5486], gap - |
| Income tax, losses carried forward | price 0.00: 56.35%, -3502 [-3522, -3477], gap -215 [-223, -205] | price 0.18: 68.13%, -4117 [-4139, -4088], gap -32 [-41, -22] | price 0.46: 92.85%, -5278 [-5305, -5248], gap - | out of reach |
| CGT, full deferral (phi 0) | price 0.00: 51.39%, -2411 [-2429, -2393], gap +876 [+864, +887] | price 0.27: 68.28%, -3300 [-3323, -3276], gap +784 [+774, +793] | out of reach | out of reach |
| CGT, 3% of the holding realised a year | price 0.00: 62.73%, -2634 [-2653, -2614], gap +653 [+642, +663] | price 0.25: 88.45%, -3531 [-3554, -3506], gap +553 [+543, +561] | out of reach | out of reach |
| CGT, 10% realised a year | price 0.00: 79.76%, -3048 [-3067, -3028], gap +239 [+227, +249] | out of reach | out of reach | out of reach |
| Stock wealth tax | price 0.00: 1.90%, -4313 [-4314, -4312], gap -1026 [-1056, -997] | price 0.08: 1.96%, -4424 [-4425, -4423], gap -340 [-374, -308] | price 0.20: 2.07%, -4599 [-4599, -4598], gap - | price 0.41: 2.26%, -4897 [-4898, -4896], gap - |
| Consumption tax | price 0.00: 31.14%, -3114 [-3114, -3114], gap +174 [+144, +202] | price 0.16: 34.41%, -3441 [-3441, -3441], gap +643 [+610, +674] | price 0.41: 40.09%, -4009 [-4009, -4009], gap - | price 0.81: 51.81%, -5181 [-5181, -5181], gap - |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach | out of reach |

### g21, 1x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 12.45%, -1012 [-1020, -1004], gap +0 [+0, +0] | price 0.20: 16.35%, -1318 [-1328, -1308], gap +0 [+0, +0] | price 0.50: 26.18%, -2064 [-2079, -2050], gap +0 [+0, +0] | price 1.00: 86.81%, -5817 [-5843, -5795], gap +0 [+0, +0] |
| Flat WDT, refunds capped by the envelope | price 0.00: 12.22%, -1058 [-1066, -1051], gap -46 [-48, -44] | price 0.19: 15.70%, -1346 [-1355, -1337], gap -28 [-31, -26] | price 0.48: 23.65%, -1984 [-1996, -1972], gap +81 [+77, +84] | price 0.97: 52.62%, -4049 [-4070, -4030], gap +1769 [+1763, +1775] |
| Progressive symmetric WDT | price 0.00: x0.62, -839 [-847, -831], gap +173 [+172, +175] | price 0.28: x1.08, -1398 [-1411, -1385], gap -80 [-83, -77] | price 0.70: x2.88, -3219 [-3244, -3197], gap -1155 [-1164, -1146] | out of reach |
| Income tax, no loss offset | price 0.00: 9.06%, -1204 [-1208, -1201], gap -192 [-197, -187] | price 0.15: 10.38%, -1369 [-1373, -1365], gap -51 [-57, -45] | price 0.36: 12.76%, -1658 [-1663, -1654], gap +406 [+396, +416] | price 0.73: 18.08%, -2274 [-2280, -2268], gap +3544 [+3526, +3562] |
| Income tax, losses carried forward | price 0.00: 11.85%, -1076 [-1083, -1069], gap -64 [-66, -61] | price 0.19: 15.01%, -1348 [-1357, -1341], gap -30 [-33, -28] | price 0.47: 22.07%, -1934 [-1946, -1923], gap +130 [+126, +135] | price 0.94: 46.52%, -3734 [-3753, -3717], gap +2083 [+2075, +2091] |
| CGT, full deferral (phi 0) | price 0.00: 12.91%, -745 [-749, -741], gap +267 [+263, +271] | price 0.22: 17.30%, -1002 [-1007, -996], gap +316 [+312, +321] | price 0.54: 28.73%, -1678 [-1687, -1669], gap +386 [+381, +393] | price 1.09: 91.58%, -5769 [-5792, -5748], gap +49 [+46, +51] |
| CGT, 3% of the holding realised a year | price 0.00: 13.22%, -814 [-819, -810], gap +198 [+195, +201] | price 0.21: 17.83%, -1084 [-1091, -1078], gap +234 [+230, +237] | price 0.53: 30.17%, -1771 [-1781, -1761], gap +293 [+288, +298] | out of reach |
| CGT, 10% realised a year | price 0.00: 13.43%, -917 [-923, -912], gap +95 [+92, +97] | price 0.20: 18.00%, -1196 [-1203, -1189], gap +122 [+118, +125] | price 0.51: 29.79%, -1848 [-1859, -1838], gap +216 [+211, +220] | price 1.02: 92.82%, -4192 [-4213, -4176], gap +1625 [+1619, +1631] |
| Stock wealth tax | price 0.00: 0.52%, -1402 [-1402, -1401], gap -389 [-398, -381] | price 0.08: 0.54%, -1462 [-1462, -1462], gap -144 [-154, -133] | price 0.21: 0.58%, -1556 [-1557, -1556], gap +508 [+494, +523] | price 0.42: 0.65%, -1723 [-1723, -1723], gap +4094 [+4072, +4121] |
| Consumption tax | price 0.00: 9.09%, -909 [-909, -909], gap +103 [+95, +111] | price 0.15: 10.45%, -1045 [-1045, -1045], gap +273 [+263, +283] | price 0.38: 12.90%, -1290 [-1290, -1290], gap +774 [+760, +789] | price 0.77: 18.37%, -1837 [-1837, -1837], gap +3981 [+3959, +4006] |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | price 0.00: 45.23%, -1008 [-1014, -1002], gap +4 [+1, +8] | price 0.18: 57.68%, -1250 [-1258, -1243], gap +68 [+64, +72] | price 0.46: 88.46%, -1792 [-1803, -1783], gap +272 [+266, +278] | out of reach |
| CGT with death uplift, 10% realised a year | price 0.00: 21.30%, -1030 [-1036, -1024], gap -18 [-20, -15] | price 0.19: 27.39%, -1283 [-1291, -1276], gap +35 [+31, +38] | price 0.47: 42.20%, -1836 [-1846, -1826], gap +228 [+223, +234] | out of reach |

### g21, 2x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 27.46%, -2159 [-2174, -2144], gap +0 [+0, +0] | price 0.20: 36.43%, -2803 [-2822, -2786], gap +0 [+0, +0] | price 0.50: 59.32%, -4302 [-4326, -4280], gap +0 [+0, +0] | out of reach |
| Flat WDT, refunds capped by the envelope | price 0.00: 26.99%, -2242 [-2256, -2229], gap -83 [-87, -80] | price 0.19: 35.04%, -2843 [-2860, -2827], gap -40 [-44, -36] | price 0.48: 53.68%, -4117 [-4138, -4098], gap +185 [+180, +190] | out of reach |
| Progressive symmetric WDT | price 0.00: x1.49, -1871 [-1888, -1855], gap +288 [+285, +290] | price 0.27: x2.62, -2994 [-3017, -2973], gap -190 [-195, -186] | price 0.67: x7.03, -5718 [-5745, -5695], gap -1416 [-1419, -1413] | out of reach |
| Income tax, no loss offset | price 0.00: 19.98%, -2483 [-2491, -2477], gap -325 [-334, -316] | price 0.15: 23.14%, -2822 [-2830, -2815], gap -18 [-29, -7] | price 0.37: 28.91%, -3405 [-3414, -3397], gap +897 [+883, +912] | price 0.74: 42.19%, -4591 [-4602, -4582], gap - |
| Income tax, losses carried forward | price 0.00: 26.27%, -2267 [-2281, -2255], gap -108 [-112, -104] | price 0.19: 33.78%, -2838 [-2854, -2823], gap -35 [-40, -30] | price 0.47: 51.01%, -4028 [-4048, -4010], gap +274 [+267, +279] | out of reach |
| CGT, full deferral (phi 0) | price 0.00: 25.81%, -1504 [-1512, -1495], gap +655 [+649, +662] | price 0.24: 35.55%, -2087 [-2098, -2076], gap +716 [+710, +724] | price 0.59: 62.47%, -3762 [-3781, -3745], gap +540 [+534, +546] | out of reach |
| CGT, 3% of the holding realised a year | price 0.00: 28.06%, -1657 [-1667, -1648], gap +502 [+496, +507] | price 0.23: 39.70%, -2270 [-2283, -2258], gap +534 [+528, +539] | price 0.58: 75.88%, -3949 [-3969, -3931], gap +353 [+348, +358] | out of reach |
| CGT, 10% realised a year | price 0.00: 30.81%, -1900 [-1912, -1890], gap +259 [+253, +263] | price 0.22: 43.96%, -2521 [-2536, -2509], gap +282 [+276, +287] | price 0.54: 85.43%, -3989 [-4009, -3973], gap +313 [+307, +318] | out of reach |
| Stock wealth tax | price 0.00: 1.14%, -2839 [-2840, -2839], gap -681 [-696, -664] | price 0.09: 1.20%, -2969 [-2970, -2968], gap -166 [-184, -146] | price 0.22: 1.30%, -3171 [-3172, -3171], gap +1131 [+1108, +1156] | price 0.45: 1.48%, -3528 [-3529, -3528], gap - |
| Consumption tax | price 0.00: 18.19%, -1819 [-1819, -1819], gap +340 [+326, +356] | price 0.17: 21.16%, -2116 [-2116, -2116], gap +687 [+669, +706] | price 0.42: 26.60%, -2660 [-2660, -2660], gap +1641 [+1619, +1666] | price 0.83: 39.11%, -3911 [-3911, -3911], gap - |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | price 0.00: 51.91%, -2155 [-2167, -2144], gap +4 [-0, +8] | price 0.19: 71.44%, -2712 [-2727, -2699], gap +91 [+86, +96] | out of reach | out of reach |

### g21, 3x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | price 0.00: 46.46%, -3486 [-3508, -3466], gap +0 [+0, +0] | price 0.20: 62.64%, -4501 [-4526, -4479], gap +0 [+0, +0] | out of reach | out of reach |
| Flat WDT, refunds capped by the envelope | price 0.00: 45.78%, -3597 [-3616, -3579], gap -110 [-115, -106] | price 0.19: 60.43%, -4537 [-4559, -4517], gap -35 [-40, -31] | price 0.48: 95.20%, -6377 [-6400, -6358], gap - | out of reach |
| Progressive symmetric WDT | price 0.00: x2.82, -3169 [-3193, -3147], gap +318 [+314, +321] | price 0.25: x5.08, -4767 [-4795, -4744], gap -266 [-270, -263] | out of reach | out of reach |
| Income tax, no loss offset | price 0.00: 33.80%, -3866 [-3876, -3857], gap -379 [-391, -367] | price 0.15: 39.78%, -4391 [-4402, -4382], gap +110 [+97, +125] | price 0.38: 51.06%, -5273 [-5286, -5263], gap - | price 0.76: 78.48%, -6929 [-6942, -6919], gap - |
| Income tax, losses carried forward | price 0.00: 44.81%, -3619 [-3638, -3602], gap -133 [-138, -128] | price 0.19: 58.92%, -4522 [-4542, -4503], gap -20 [-26, -15] | price 0.48: 92.95%, -6301 [-6322, -6281], gap - | out of reach |
| CGT, full deferral (phi 0) | price 0.00: 38.72%, -2279 [-2291, -2267], gap +1208 [+1199, +1218] | price 0.26: 55.50%, -3317 [-3334, -3301], gap +1184 [+1177, +1193] | out of reach | out of reach |
| CGT, 3% of the holding realised a year | price 0.00: 45.00%, -2536 [-2550, -2523], gap +950 [+944, +957] | price 0.25: 68.49%, -3630 [-3649, -3613], gap +871 [+866, +877] | out of reach | out of reach |
| CGT, 10% realised a year | price 0.00: 55.05%, -2978 [-2995, -2965], gap +508 [+501, +514] | price 0.23: 87.84%, -4056 [-4077, -4040], gap +445 [+439, +450] | out of reach | out of reach |
| Stock wealth tax | price 0.00: 1.93%, -4329 [-4330, -4329], gap -843 [-864, -820] | price 0.10: 2.06%, -4544 [-4545, -4543], gap -42 [-66, -17] | price 0.24: 2.27%, -4878 [-4878, -4877], gap - | price 0.49: 2.67%, -5463 [-5464, -5462], gap - |
| Consumption tax | price 0.00: 27.28%, -2728 [-2728, -2728], gap +758 [+738, +780] | price 0.19: 32.31%, -3231 [-3231, -3231], gap +1270 [+1248, +1295] | price 0.47: 41.73%, -4173 [-4173, -4173], gap - | price 0.93: 64.23%, -6423 [-6423, -6423], gap - |
| CGT with death uplift, nothing realised (phi 0) | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach | out of reach |
| CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach | out of reach |

## Ranking, one price for all: cheapest first

| case | x | theta | order |
|---|---|---|---|
| g0 | 1 | 0 | Progressive symmetric WDT > Flat symmetric WDT > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > Flat WDT, refunds capped by the envelope > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g0 | 1 | 0.2 | Progressive symmetric WDT > Flat symmetric WDT > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > Flat WDT, refunds capped by the envelope > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g0 | 1 | 0.5 | Progressive symmetric WDT > Flat symmetric WDT > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Flat WDT, refunds capped by the envelope > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g0 | 1 | 1 | CGT, 10% realised a year > CGT with death uplift, 10% realised a year > CGT, 3% of the holding realised a year > CGT, full deferral (phi 0) > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Income tax, no loss offset > Consumption tax > Stock wealth tax > Flat symmetric WDT > Progressive symmetric WDT |
| g0 | 2 | 0 | Progressive symmetric WDT > CGT, full deferral (phi 0) > Flat symmetric WDT > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g0 | 2 | 0.2 | CGT, full deferral (phi 0) > Progressive symmetric WDT > Flat symmetric WDT > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g0 | 2 | 0.5 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Flat symmetric WDT > Progressive symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g0 | 2 | 1 | Income tax, no loss offset > Consumption tax > Stock wealth tax > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope |
| g0 | 3 | 0 | CGT, full deferral (phi 0) > Progressive symmetric WDT > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g0 | 3 | 0.2 | CGT, full deferral (phi 0) > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g0 | 3 | 0.5 | Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g0 | 3 | 1 | Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g11 | 1 | 0 | CGT, full deferral (phi 0) > Progressive symmetric WDT > CGT, 3% of the holding realised a year > Flat symmetric WDT > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g11 | 1 | 0.2 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Progressive symmetric WDT > CGT, 10% realised a year > Flat symmetric WDT > CGT with death uplift, 3% realised a year > Consumption tax > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g11 | 1 | 0.5 | CGT, full deferral (phi 0) > Consumption tax > CGT, 3% of the holding realised a year > CGT, 10% realised a year > CGT with death uplift, 10% realised a year > Income tax, no loss offset > Flat symmetric WDT > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Progressive symmetric WDT > Stock wealth tax |
| g11 | 1 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset > CGT, 10% realised a year > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > CGT, 3% of the holding realised a year > CGT, full deferral (phi 0) > Flat symmetric WDT > Progressive symmetric WDT |
| g11 | 2 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Progressive symmetric WDT > CGT, 10% realised a year > Flat symmetric WDT > Consumption tax > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g11 | 2 | 0.2 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Consumption tax > Progressive symmetric WDT > Flat symmetric WDT > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g11 | 2 | 0.5 | Consumption tax > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Income tax, no loss offset > Stock wealth tax > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Flat symmetric WDT > Progressive symmetric WDT |
| g11 | 2 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset |
| g11 | 3 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Consumption tax > Progressive symmetric WDT > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g11 | 3 | 0.2 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Consumption tax > Progressive symmetric WDT > Flat symmetric WDT > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Income tax, no loss offset > Stock wealth tax |
| g11 | 3 | 0.5 | Consumption tax > CGT, full deferral (phi 0) > Stock wealth tax > Income tax, no loss offset > Income tax, losses carried forward |
| g11 | 3 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset |
| g21 | 1 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Progressive symmetric WDT > Consumption tax > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > Flat symmetric WDT > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g21 | 1 | 0.2 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Consumption tax > CGT, 10% realised a year > Progressive symmetric WDT > CGT with death uplift, 3% realised a year > CGT with death uplift, 10% realised a year > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g21 | 1 | 0.5 | Consumption tax > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Stock wealth tax > CGT, 10% realised a year > Income tax, no loss offset > CGT with death uplift, 3% realised a year > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Flat symmetric WDT > Progressive symmetric WDT |
| g21 | 1 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset > CGT, 10% realised a year > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Flat symmetric WDT > Progressive symmetric WDT |
| g21 | 2 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Consumption tax > Progressive symmetric WDT > CGT, 10% realised a year > CGT with death uplift, 10% realised a year > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g21 | 2 | 0.2 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Consumption tax > CGT, 10% realised a year > Progressive symmetric WDT > CGT with death uplift, 10% realised a year > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g21 | 2 | 0.5 | Consumption tax > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Stock wealth tax > CGT, 10% realised a year > Income tax, no loss offset > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Flat symmetric WDT > Progressive symmetric WDT |
| g21 | 2 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset |
| g21 | 3 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Consumption tax > CGT, 10% realised a year > Progressive symmetric WDT > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g21 | 3 | 0.2 | CGT, full deferral (phi 0) > Consumption tax > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Progressive symmetric WDT > Flat symmetric WDT > Income tax, no loss offset > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Stock wealth tax |
| g21 | 3 | 0.5 | Consumption tax > CGT, full deferral (phi 0) > Stock wealth tax > Income tax, no loss offset > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope |
| g21 | 3 | 1 | Stock wealth tax > Consumption tax |

## Cheapest system over theta 0 to 1, one price for all

| case | x | 259c's ten | the ten with the death uplift in place of its CGT |
|---|---|---|---|
| g0 | 1 | Progressive symmetric WDT 0 to 0.6; Flat symmetric WDT 0.7 to 0.7; CGT, full deferral (phi 0) 0.8 to 0.9; CGT, 10% realised a year 1 to 1 | Progressive symmetric WDT 0 to 0.6; Flat symmetric WDT 0.7 to 0.8; Flat WDT, refunds capped by the envelope 0.9 to 0.9; CGT with death uplift, 10% realised a year 1 to 1 |
| g0 | 2 | Progressive symmetric WDT 0 to 0.1; CGT, full deferral (phi 0) 0.2 to 0.8; Income tax, no loss offset 0.9 to 1 | Progressive symmetric WDT 0 to 0.3; Flat symmetric WDT 0.4 to 0.5; Flat WDT, refunds capped by the envelope 0.6 to 0.6; Income tax, losses carried forward 0.7 to 0.7; Income tax, no loss offset 0.8 to 1 |
| g0 | 3 | CGT, full deferral (phi 0) 0 to 0.3; Income tax, losses carried forward 0.4 to 0.4; Consumption tax 0.5 to 0.9; Income tax, no loss offset 1 to 1 | Progressive symmetric WDT 0 to 0; Flat WDT, refunds capped by the envelope 0.1 to 0.3; Income tax, losses carried forward 0.4 to 0.4; Consumption tax 0.5 to 0.9; Income tax, no loss offset 1 to 1 |
| g11 | 1 | CGT, full deferral (phi 0) 0 to 0.5; Consumption tax 0.6 to 0.9; Stock wealth tax 1 to 1 | Progressive symmetric WDT 0 to 0.3; Consumption tax 0.4 to 0.9; Stock wealth tax 1 to 1 |
| g11 | 2 | CGT, full deferral (phi 0) 0 to 0.4; Consumption tax 0.5 to 0.9; Stock wealth tax 1 to 1 | Progressive symmetric WDT 0 to 0.1; Consumption tax 0.2 to 0.9; Stock wealth tax 1 to 1 |
| g11 | 3 | CGT, full deferral (phi 0) 0 to 0.4; Consumption tax 0.5 to 0.9; Stock wealth tax 1 to 1 | Consumption tax 0 to 0.9; Stock wealth tax 1 to 1 |
| g21 | 1 | CGT, full deferral (phi 0) 0 to 0.3; Consumption tax 0.4 to 0.9; Stock wealth tax 1 to 1 | Progressive symmetric WDT 0 to 0; Consumption tax 0.1 to 0.9; Stock wealth tax 1 to 1 |
| g21 | 2 | CGT, full deferral (phi 0) 0 to 0.3; Consumption tax 0.4 to 0.9; Stock wealth tax 1 to 1 | Consumption tax 0 to 0.9; Stock wealth tax 1 to 1 |
| g21 | 3 | CGT, full deferral (phi 0) 0 to 0.3; Consumption tax 0.4 to 0.9; Stock wealth tax 1 to 1 | Consumption tax 0 to 0.9; Stock wealth tax 1 to 1 |

## Ranking, per-system price (market return): cheapest first

| case | x | theta | order |
|---|---|---|---|
| g0 | 1 | 0 | Progressive symmetric WDT > Flat symmetric WDT > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > Flat WDT, refunds capped by the envelope > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g0 | 1 | 0.2 | Progressive symmetric WDT > Flat symmetric WDT > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > Flat WDT, refunds capped by the envelope > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g0 | 1 | 0.5 | Flat symmetric WDT > Progressive symmetric WDT > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Flat WDT, refunds capped by the envelope > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g0 | 1 | 1 | Income tax, losses carried forward > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, no loss offset > CGT, 10% realised a year > Consumption tax > CGT, 3% of the holding realised a year > Stock wealth tax > CGT, full deferral (phi 0) > Flat symmetric WDT > Progressive symmetric WDT |
| g0 | 2 | 0 | Progressive symmetric WDT > CGT, full deferral (phi 0) > Flat symmetric WDT > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g0 | 2 | 0.2 | CGT, full deferral (phi 0) > Flat symmetric WDT > Progressive symmetric WDT > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g0 | 2 | 0.5 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Flat symmetric WDT > Income tax, no loss offset > Consumption tax > Progressive symmetric WDT > Stock wealth tax |
| g0 | 2 | 1 | Income tax, no loss offset > Consumption tax > Income tax, losses carried forward > Stock wealth tax > Flat WDT, refunds capped by the envelope |
| g0 | 3 | 0 | CGT, full deferral (phi 0) > Progressive symmetric WDT > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g0 | 3 | 0.2 | CGT, full deferral (phi 0) > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g0 | 3 | 0.5 | Consumption tax > Income tax, no loss offset > Income tax, losses carried forward > Stock wealth tax |
| g0 | 3 | 1 | Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g11 | 1 | 0 | CGT, full deferral (phi 0) > Progressive symmetric WDT > CGT, 3% of the holding realised a year > Flat symmetric WDT > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g11 | 1 | 0.2 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Progressive symmetric WDT > Flat symmetric WDT > Consumption tax > CGT with death uplift, 3% realised a year > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g11 | 1 | 0.5 | Consumption tax > CGT, full deferral (phi 0) > Income tax, no loss offset > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Stock wealth tax > CGT with death uplift, 10% realised a year > CGT with death uplift, 3% realised a year > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Flat symmetric WDT > Progressive symmetric WDT |
| g11 | 1 | 1 | Consumption tax > Stock wealth tax > Income tax, no loss offset > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > CGT, 10% realised a year > CGT, 3% of the holding realised a year > CGT, full deferral (phi 0) > Flat symmetric WDT |
| g11 | 2 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Progressive symmetric WDT > CGT, 10% realised a year > Flat symmetric WDT > Consumption tax > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g11 | 2 | 0.2 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Consumption tax > CGT, 10% realised a year > Flat symmetric WDT > CGT with death uplift, 10% realised a year > Progressive symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g11 | 2 | 0.5 | Consumption tax > Income tax, no loss offset > Stock wealth tax > CGT, full deferral (phi 0) > CGT, 10% realised a year > CGT, 3% of the holding realised a year > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Flat symmetric WDT > Progressive symmetric WDT |
| g11 | 2 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope |
| g11 | 3 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Consumption tax > Progressive symmetric WDT > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g11 | 3 | 0.2 | CGT, full deferral (phi 0) > Consumption tax > CGT, 3% of the holding realised a year > Flat symmetric WDT > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Income tax, no loss offset > Progressive symmetric WDT > Stock wealth tax |
| g11 | 3 | 0.5 | Consumption tax > Income tax, no loss offset > Stock wealth tax > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope |
| g11 | 3 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset |
| g21 | 1 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Progressive symmetric WDT > Consumption tax > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > Flat symmetric WDT > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g21 | 1 | 0.2 | CGT, full deferral (phi 0) > Consumption tax > CGT, 3% of the holding realised a year > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > CGT with death uplift, 10% realised a year > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Progressive symmetric WDT > Income tax, no loss offset > Stock wealth tax |
| g21 | 1 | 0.5 | Consumption tax > Stock wealth tax > CGT, full deferral (phi 0) > Income tax, no loss offset > CGT, 3% of the holding realised a year > CGT with death uplift, 3% realised a year > CGT, 10% realised a year > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Flat symmetric WDT > Progressive symmetric WDT |
| g21 | 1 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > CGT, 10% realised a year > CGT, full deferral (phi 0) > Flat symmetric WDT |
| g21 | 2 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Consumption tax > Progressive symmetric WDT > CGT, 10% realised a year > CGT with death uplift, 10% realised a year > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g21 | 2 | 0.2 | CGT, full deferral (phi 0) > Consumption tax > CGT, 3% of the holding realised a year > CGT, 10% realised a year > CGT with death uplift, 10% realised a year > Flat symmetric WDT > Income tax, no loss offset > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Progressive symmetric WDT > Stock wealth tax |
| g21 | 2 | 0.5 | Consumption tax > Stock wealth tax > Income tax, no loss offset > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Flat symmetric WDT > Progressive symmetric WDT |
| g21 | 2 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset |
| g21 | 3 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Consumption tax > CGT, 10% realised a year > Progressive symmetric WDT > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g21 | 3 | 0.2 | Consumption tax > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Income tax, no loss offset > Flat symmetric WDT > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Stock wealth tax > Progressive symmetric WDT |
| g21 | 3 | 0.5 | Consumption tax > Stock wealth tax > Income tax, no loss offset > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope |
| g21 | 3 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset |

## Cheapest system over theta 0 to 1, per-system price (market return)

| case | x | 259c's ten | the ten with the death uplift in place of its CGT |
|---|---|---|---|
| g0 | 1 | Progressive symmetric WDT 0 to 0.3; Flat symmetric WDT 0.4 to 0.7; Flat WDT, refunds capped by the envelope 0.8 to 0.9; Income tax, losses carried forward 1 to 1 | Progressive symmetric WDT 0 to 0.3; Flat symmetric WDT 0.4 to 0.7; Flat WDT, refunds capped by the envelope 0.8 to 0.9; Income tax, losses carried forward 1 to 1 |
| g0 | 2 | Progressive symmetric WDT 0 to 0; CGT, full deferral (phi 0) 0.1 to 0.5; Flat WDT, refunds capped by the envelope 0.6 to 0.6; Income tax, losses carried forward 0.7 to 0.7; Income tax, no loss offset 0.8 to 1 | Progressive symmetric WDT 0 to 0.1; Flat symmetric WDT 0.2 to 0.4; Flat WDT, refunds capped by the envelope 0.5 to 0.6; Income tax, losses carried forward 0.7 to 0.7; Income tax, no loss offset 0.8 to 1 |
| g0 | 3 | CGT, full deferral (phi 0) 0 to 0.2; Flat WDT, refunds capped by the envelope 0.3 to 0.3; Income tax, losses carried forward 0.4 to 0.4; Consumption tax 0.5 to 0.8; Income tax, no loss offset 0.9 to 1 | Progressive symmetric WDT 0 to 0; Flat WDT, refunds capped by the envelope 0.1 to 0.3; Income tax, losses carried forward 0.4 to 0.4; Consumption tax 0.5 to 0.8; Income tax, no loss offset 0.9 to 1 |
| g11 | 1 | CGT, full deferral (phi 0) 0 to 0.3; Consumption tax 0.4 to 1 | Progressive symmetric WDT 0 to 0.2; Consumption tax 0.3 to 1 |
| g11 | 2 | CGT, full deferral (phi 0) 0 to 0.3; Consumption tax 0.4 to 0.9; Stock wealth tax 1 to 1 | Progressive symmetric WDT 0 to 0.1; Consumption tax 0.2 to 0.9; Stock wealth tax 1 to 1 |
| g11 | 3 | CGT, full deferral (phi 0) 0 to 0.2; Consumption tax 0.3 to 0.9; Stock wealth tax 1 to 1 | Consumption tax 0 to 0.9; Stock wealth tax 1 to 1 |
| g21 | 1 | CGT, full deferral (phi 0) 0 to 0.2; Consumption tax 0.3 to 0.9; Stock wealth tax 1 to 1 | Progressive symmetric WDT 0 to 0; Consumption tax 0.1 to 0.9; Stock wealth tax 1 to 1 |
| g21 | 2 | CGT, full deferral (phi 0) 0 to 0.2; Consumption tax 0.3 to 0.8; Stock wealth tax 0.9 to 1 | Consumption tax 0 to 0.8; Stock wealth tax 0.9 to 1 |
| g21 | 3 | CGT, full deferral (phi 0) 0 to 0.1; Consumption tax 0.2 to 0.7; Stock wealth tax 0.8 to 1 | Consumption tax 0 to 0.7; Stock wealth tax 0.8 to 1 |

## Ranking, per-system price (untaxed gains): cheapest first

| case | x | theta | order |
|---|---|---|---|
| g0 | 1 | 0 | Progressive symmetric WDT > Flat symmetric WDT > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > Flat WDT, refunds capped by the envelope > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g0 | 1 | 0.2 | Progressive symmetric WDT > Flat symmetric WDT > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > Flat WDT, refunds capped by the envelope > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g0 | 1 | 0.5 | Flat symmetric WDT > CGT, full deferral (phi 0) > Progressive symmetric WDT > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Flat WDT, refunds capped by the envelope > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g0 | 1 | 1 | Income tax, no loss offset > Income tax, losses carried forward > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > CGT, 10% realised a year > Consumption tax > Stock wealth tax > CGT, 3% of the holding realised a year > CGT, full deferral (phi 0) > Flat symmetric WDT > Progressive symmetric WDT |
| g0 | 2 | 0 | Progressive symmetric WDT > CGT, full deferral (phi 0) > Flat symmetric WDT > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g0 | 2 | 0.2 | CGT, full deferral (phi 0) > Flat symmetric WDT > Progressive symmetric WDT > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g0 | 2 | 0.5 | CGT, 10% realised a year > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Flat symmetric WDT > Income tax, no loss offset > Consumption tax > Progressive symmetric WDT > Stock wealth tax |
| g0 | 2 | 1 | Income tax, no loss offset > Consumption tax > Stock wealth tax > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope |
| g0 | 3 | 0 | CGT, full deferral (phi 0) > Progressive symmetric WDT > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g0 | 3 | 0.2 | CGT, full deferral (phi 0) > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g0 | 3 | 0.5 | Consumption tax > Income tax, no loss offset > Income tax, losses carried forward > Stock wealth tax |
| g0 | 3 | 1 | Income tax, no loss offset > Consumption tax > Stock wealth tax |
| g11 | 1 | 0 | CGT, full deferral (phi 0) > Progressive symmetric WDT > CGT, 3% of the holding realised a year > Flat symmetric WDT > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Consumption tax > Income tax, no loss offset > Stock wealth tax |
| g11 | 1 | 0.2 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Flat symmetric WDT > Consumption tax > Progressive symmetric WDT > CGT with death uplift, 3% realised a year > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g11 | 1 | 0.5 | Consumption tax > Income tax, no loss offset > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Stock wealth tax > CGT with death uplift, 3% realised a year > CGT, 10% realised a year > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Flat symmetric WDT > Progressive symmetric WDT |
| g11 | 1 | 1 | Consumption tax > Stock wealth tax > Income tax, no loss offset > CGT with death uplift, 10% realised a year > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > CGT, 10% realised a year > CGT, 3% of the holding realised a year > CGT, full deferral (phi 0) > Flat symmetric WDT |
| g11 | 2 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Progressive symmetric WDT > CGT, 10% realised a year > Flat symmetric WDT > Consumption tax > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g11 | 2 | 0.2 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Consumption tax > CGT, 10% realised a year > Flat symmetric WDT > CGT with death uplift, 10% realised a year > Progressive symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g11 | 2 | 0.5 | Consumption tax > Income tax, no loss offset > Stock wealth tax > CGT, 10% realised a year > CGT, full deferral (phi 0) > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > CGT, 3% of the holding realised a year > Flat symmetric WDT > Progressive symmetric WDT |
| g11 | 2 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope |
| g11 | 3 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Consumption tax > Progressive symmetric WDT > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g11 | 3 | 0.2 | CGT, full deferral (phi 0) > Consumption tax > CGT, 3% of the holding realised a year > Flat symmetric WDT > Income tax, losses carried forward > Income tax, no loss offset > Flat WDT, refunds capped by the envelope > Progressive symmetric WDT > Stock wealth tax |
| g11 | 3 | 0.5 | Consumption tax > Stock wealth tax > Income tax, no loss offset > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope |
| g11 | 3 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset |
| g21 | 1 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Progressive symmetric WDT > Consumption tax > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > Flat symmetric WDT > CGT with death uplift, 10% realised a year > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g21 | 1 | 0.2 | CGT, full deferral (phi 0) > Consumption tax > CGT, 3% of the holding realised a year > CGT, 10% realised a year > CGT with death uplift, 3% realised a year > CGT with death uplift, 10% realised a year > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Progressive symmetric WDT > Stock wealth tax |
| g21 | 1 | 0.5 | Consumption tax > Stock wealth tax > Income tax, no loss offset > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT with death uplift, 3% realised a year > CGT with death uplift, 10% realised a year > CGT, 10% realised a year > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Flat symmetric WDT > Progressive symmetric WDT |
| g21 | 1 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > CGT, 10% realised a year > CGT, full deferral (phi 0) > Flat symmetric WDT |
| g21 | 2 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Consumption tax > Progressive symmetric WDT > CGT, 10% realised a year > CGT with death uplift, 10% realised a year > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g21 | 2 | 0.2 | CGT, full deferral (phi 0) > Consumption tax > CGT, 3% of the holding realised a year > CGT, 10% realised a year > CGT with death uplift, 10% realised a year > Flat symmetric WDT > Income tax, no loss offset > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Stock wealth tax > Progressive symmetric WDT |
| g21 | 2 | 0.5 | Consumption tax > Stock wealth tax > Income tax, no loss offset > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Flat symmetric WDT > Progressive symmetric WDT |
| g21 | 2 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset |
| g21 | 3 | 0 | CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > Consumption tax > CGT, 10% realised a year > Progressive symmetric WDT > Flat symmetric WDT > Flat WDT, refunds capped by the envelope > Income tax, losses carried forward > Income tax, no loss offset > Stock wealth tax |
| g21 | 3 | 0.2 | Consumption tax > CGT, full deferral (phi 0) > CGT, 3% of the holding realised a year > CGT, 10% realised a year > Income tax, no loss offset > Flat symmetric WDT > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope > Stock wealth tax > Progressive symmetric WDT |
| g21 | 3 | 0.5 | Consumption tax > Stock wealth tax > Income tax, no loss offset > Income tax, losses carried forward > Flat WDT, refunds capped by the envelope |
| g21 | 3 | 1 | Stock wealth tax > Consumption tax > Income tax, no loss offset |

## Cheapest system over theta 0 to 1, per-system price (untaxed gains)

| case | x | 259c's ten | the ten with the death uplift in place of its CGT |
|---|---|---|---|
| g0 | 1 | Progressive symmetric WDT 0 to 0.2; Flat symmetric WDT 0.3 to 0.7; Flat WDT, refunds capped by the envelope 0.8 to 0.8; Income tax, losses carried forward 0.9 to 0.9; Income tax, no loss offset 1 to 1 | Progressive symmetric WDT 0 to 0.2; Flat symmetric WDT 0.3 to 0.7; Flat WDT, refunds capped by the envelope 0.8 to 0.8; Income tax, losses carried forward 0.9 to 0.9; Income tax, no loss offset 1 to 1 |
| g0 | 2 | Progressive symmetric WDT 0 to 0; CGT, full deferral (phi 0) 0.1 to 0.4; CGT, 10% realised a year 0.5 to 0.5; Income tax, losses carried forward 0.6 to 0.7; Income tax, no loss offset 0.8 to 1 | Progressive symmetric WDT 0 to 0.1; Flat symmetric WDT 0.2 to 0.4; Flat WDT, refunds capped by the envelope 0.5 to 0.5; Income tax, losses carried forward 0.6 to 0.7; Income tax, no loss offset 0.8 to 1 |
| g0 | 3 | CGT, full deferral (phi 0) 0 to 0.2; Flat WDT, refunds capped by the envelope 0.3 to 0.3; Income tax, losses carried forward 0.4 to 0.4; Consumption tax 0.5 to 0.6; Income tax, no loss offset 0.7 to 1 | Progressive symmetric WDT 0 to 0; Flat WDT, refunds capped by the envelope 0.1 to 0.3; Income tax, losses carried forward 0.4 to 0.4; Consumption tax 0.5 to 0.6; Income tax, no loss offset 0.7 to 1 |
| g11 | 1 | CGT, full deferral (phi 0) 0 to 0.3; Consumption tax 0.4 to 1 | Progressive symmetric WDT 0 to 0.1; Flat symmetric WDT 0.2 to 0.2; Consumption tax 0.3 to 1 |
| g11 | 2 | CGT, full deferral (phi 0) 0 to 0.3; Consumption tax 0.4 to 0.9; Stock wealth tax 1 to 1 | Progressive symmetric WDT 0 to 0.1; Consumption tax 0.2 to 0.9; Stock wealth tax 1 to 1 |
| g11 | 3 | CGT, full deferral (phi 0) 0 to 0.2; Consumption tax 0.3 to 0.8; Stock wealth tax 0.9 to 1 | Consumption tax 0 to 0.8; Stock wealth tax 0.9 to 1 |
| g21 | 1 | CGT, full deferral (phi 0) 0 to 0.2; Consumption tax 0.3 to 0.8; Stock wealth tax 0.9 to 1 | Progressive symmetric WDT 0 to 0; Consumption tax 0.1 to 0.8; Stock wealth tax 0.9 to 1 |
| g21 | 2 | CGT, full deferral (phi 0) 0 to 0.2; Consumption tax 0.3 to 0.8; Stock wealth tax 0.9 to 1 | Consumption tax 0 to 0.8; Stock wealth tax 0.9 to 1 |
| g21 | 3 | CGT, full deferral (phi 0) 0 to 0.1; Consumption tax 0.2 to 0.7; Stock wealth tax 0.8 to 1 | Consumption tax 0 to 0.7; Stock wealth tax 0.8 to 1 |

## Flip price of the flat WDT against each system (theta where the lead changes, linear interpolation; 'none to x' = no change while both can raise the revenue, up to x)

| case | x | versus | one price (271c) | per-system (market return) | per-system (untaxed gains) |
|---|---|---|---|---|---|
| g0 | 1 | Flat WDT, refunds capped by the envelope | flat leads; 0.856 | flat leads; 0.711 | flat leads; 0.723 |
| g0 | 1 | Progressive symmetric WDT | flat behind; 0.692 | flat behind; 0.328 | flat behind; 0.284 |
| g0 | 1 | Income tax, no loss offset | flat leads; 0.916 | flat leads; 0.796 | flat leads; 0.796 |
| g0 | 1 | Income tax, losses carried forward | flat leads; 0.865 | flat leads; 0.725 | flat leads; 0.733 |
| g0 | 1 | CGT, full deferral (phi 0) | flat leads; 0.755 | flat leads; 0.727 | flat leads; 0.808 |
| g0 | 1 | CGT, 3% of the holding realised a year | flat leads; 0.801 | flat leads; 0.714 | flat leads; 0.761 |
| g0 | 1 | CGT, 10% realised a year | flat leads; 0.840 | flat leads; 0.714 | flat leads; 0.734 |
| g0 | 1 | Stock wealth tax | flat leads; 0.955 | flat leads; 0.877 | flat leads; 0.877 |
| g0 | 1 | Consumption tax | flat leads; 0.945 | flat leads; 0.820 | flat leads; 0.823 |
| g0 | 1 | CGT with death uplift, 3% realised a year | flat leads; none to 0.2 | flat leads; none to 0.2 | flat leads; none to 0.2 |
| g0 | 1 | CGT with death uplift, 10% realised a year | flat leads; 0.858 | flat leads; 0.723 | flat leads; 0.731 |
| g0 | 2 | Flat WDT, refunds capped by the envelope | flat leads; 0.544 | flat leads; 0.431 | flat leads; 0.443 |
| g0 | 2 | Progressive symmetric WDT | flat behind; 0.371 | flat behind; 0.187 | flat behind; 0.167 |
| g0 | 2 | Income tax, no loss offset | flat leads; 0.624 | flat leads; 0.530 | flat leads; 0.532 |
| g0 | 2 | Income tax, losses carried forward | flat leads; 0.551 | flat leads; 0.444 | flat leads; 0.453 |
| g0 | 2 | CGT, full deferral (phi 0) | flat behind; none to 0.7 | flat behind; none to 0.7 | flat behind; none to 0.7 |
| g0 | 2 | CGT, 3% of the holding realised a year | flat leads; 0.251 | flat leads; 0.241 | flat leads; 0.312 |
| g0 | 2 | CGT, 10% realised a year | flat leads; none to 0.4 | flat leads; 0.390 | flat leads; 0.412 |
| g0 | 2 | Stock wealth tax | flat leads; 0.698 | flat leads; 0.630 | flat leads; 0.631 |
| g0 | 2 | Consumption tax | flat leads; 0.634 | flat leads; 0.537 | flat leads; 0.542 |
| g0 | 2 | CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach |
| g0 | 2 | CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach |
| g0 | 3 | Flat WDT, refunds capped by the envelope | flat leads; none to 0 | flat leads; none to 0 | flat leads; none to 0 |
| g0 | 3 | Progressive symmetric WDT | flat behind; none to 0 | flat behind; none to 0 | flat behind; none to 0 |
| g0 | 3 | Income tax, no loss offset | flat leads; none to 0 | flat leads; none to 0 | flat leads; none to 0 |
| g0 | 3 | Income tax, losses carried forward | flat leads; none to 0 | flat leads; none to 0 | flat leads; none to 0 |
| g0 | 3 | CGT, full deferral (phi 0) | flat behind; none to 0 | flat behind; none to 0 | flat behind; none to 0 |
| g0 | 3 | CGT, 3% of the holding realised a year | out of reach | out of reach | out of reach |
| g0 | 3 | CGT, 10% realised a year | out of reach | out of reach | out of reach |
| g0 | 3 | Stock wealth tax | flat leads; none to 0 | flat leads; none to 0 | flat leads; none to 0 |
| g0 | 3 | Consumption tax | flat leads; none to 0 | flat leads; none to 0 | flat leads; none to 0 |
| g0 | 3 | CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach |
| g0 | 3 | CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach |
| g11 | 1 | Flat WDT, refunds capped by the envelope | flat leads; 0.517 | flat leads; 0.396 | flat leads; 0.408 |
| g11 | 1 | Progressive symmetric WDT | flat behind; 0.470 | flat behind; 0.206 | flat behind; 0.182 |
| g11 | 1 | Income tax, no loss offset | flat leads; 0.495 | flat leads; 0.376 | flat leads; 0.375 |
| g11 | 1 | Income tax, losses carried forward | flat leads; 0.504 | flat leads; 0.382 | flat leads; 0.388 |
| g11 | 1 | CGT, full deferral (phi 0) | flat behind; none | flat behind; none | flat behind; none |
| g11 | 1 | CGT, 3% of the holding realised a year | flat behind; none | flat behind; none | flat behind; none |
| g11 | 1 | CGT, 10% realised a year | flat leads; 0.124 | flat leads; 0.092 | flat leads; 0.108 |
| g11 | 1 | Stock wealth tax | flat leads; 0.515 | flat leads; 0.429 | flat leads; 0.428 |
| g11 | 1 | Consumption tax | flat leads; 0.290 | flat leads; 0.207 | flat leads; 0.209 |
| g11 | 1 | CGT with death uplift, 3% realised a year | flat leads; 0.362 | flat leads; 0.266 | flat leads; 0.258 |
| g11 | 1 | CGT with death uplift, 10% realised a year | flat leads; 0.421 | flat leads; 0.315 | flat leads; 0.315 |
| g11 | 2 | Flat WDT, refunds capped by the envelope | flat leads; 0.412 | flat leads; 0.306 | flat leads; 0.318 |
| g11 | 2 | Progressive symmetric WDT | flat behind; 0.355 | flat behind; 0.159 | flat behind; 0.144 |
| g11 | 2 | Income tax, no loss offset | flat leads; 0.388 | flat leads; 0.296 | flat leads; 0.296 |
| g11 | 2 | Income tax, losses carried forward | flat leads; 0.397 | flat leads; 0.297 | flat leads; 0.303 |
| g11 | 2 | CGT, full deferral (phi 0) | flat behind; none to 0.7 | flat behind; none to 0.7 | flat behind; 0.643 |
| g11 | 2 | CGT, 3% of the holding realised a year | flat behind; none to 0.6 | flat behind; none to 0.6 | flat behind; none to 0.5 |
| g11 | 2 | CGT, 10% realised a year | flat behind; none to 0.5 | flat behind; none to 0.5 | flat behind; none to 0.5 |
| g11 | 2 | Stock wealth tax | flat leads; 0.428 | flat leads; 0.354 | flat leads; 0.354 |
| g11 | 2 | Consumption tax | flat leads; 0.106 | flat leads; 0.074 | flat leads; 0.076 |
| g11 | 2 | CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach |
| g11 | 2 | CGT with death uplift, 10% realised a year | flat leads; none to 0.2 | flat leads; none to 0.2 | flat leads; none to 0.2 |
| g11 | 3 | Flat WDT, refunds capped by the envelope | flat leads; 0.312 | flat leads; 0.223 | flat leads; 0.234 |
| g11 | 3 | Progressive symmetric WDT | flat behind; 0.268 | flat behind; 0.117 | flat behind; 0.109 |
| g11 | 3 | Income tax, no loss offset | flat leads; 0.278 | flat leads; 0.210 | flat leads; 0.212 |
| g11 | 3 | Income tax, losses carried forward | flat leads; 0.300 | flat leads; 0.216 | flat leads; 0.223 |
| g11 | 3 | CGT, full deferral (phi 0) | flat behind; none to 0.4 | flat behind; none to 0.4 | flat behind; none to 0.4 |
| g11 | 3 | CGT, 3% of the holding realised a year | flat behind; none to 0.3 | flat behind; none to 0.2 | flat behind; none to 0.2 |
| g11 | 3 | CGT, 10% realised a year | flat behind; none to 0.1 | flat behind; none to 0.1 | flat behind; none to 0.1 |
| g11 | 3 | Stock wealth tax | flat leads; 0.338 | flat leads; 0.277 | flat leads; 0.278 |
| g11 | 3 | Consumption tax | flat behind; none to 0.4 | flat behind; none to 0.4 | flat behind; none to 0.4 |
| g11 | 3 | CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach |
| g11 | 3 | CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach |
| g21 | 1 | Flat WDT, refunds capped by the envelope | flat leads; 0.417 | flat leads; 0.315 | flat leads; 0.325 |
| g21 | 1 | Progressive symmetric WDT | flat behind; 0.405 | flat behind; 0.166 | flat behind; 0.148 |
| g21 | 1 | Income tax, no loss offset | flat leads; 0.350 | flat leads; 0.248 | flat leads; 0.247 |
| g21 | 1 | Income tax, losses carried forward | flat leads; 0.400 | flat leads; 0.292 | flat leads; 0.294 |
| g21 | 1 | CGT, full deferral (phi 0) | flat behind; none | flat behind; none | flat behind; none |
| g21 | 1 | CGT, 3% of the holding realised a year | flat behind; none | flat behind; none to 0.9 | flat behind; none to 0.9 |
| g21 | 1 | CGT, 10% realised a year | flat behind; none | flat behind; none | flat behind; none |
| g21 | 1 | Stock wealth tax | flat leads; 0.366 | flat leads; 0.287 | flat leads; 0.285 |
| g21 | 1 | Consumption tax | flat behind; none | flat behind; none | flat behind; none |
| g21 | 1 | CGT with death uplift, 3% realised a year | flat behind; none to 0.5 | flat behind; none to 0.5 | flat behind; none to 0.5 |
| g21 | 1 | CGT with death uplift, 10% realised a year | flat leads; 0.129 | flat leads; 0.084 | flat leads; 0.081 |
| g21 | 2 | Flat WDT, refunds capped by the envelope | flat leads; 0.369 | flat leads; 0.275 | flat leads; 0.289 |
| g21 | 2 | Progressive symmetric WDT | flat behind; 0.344 | flat behind; 0.143 | flat behind; 0.131 |
| g21 | 2 | Income tax, no loss offset | flat leads; 0.295 | flat leads; 0.208 | flat leads; 0.208 |
| g21 | 2 | Income tax, losses carried forward | flat leads; 0.344 | flat leads; 0.248 | flat leads; 0.252 |
| g21 | 2 | CGT, full deferral (phi 0) | flat behind; none to 0.7 | flat behind; 0.685 | flat behind; 0.634 |
| g21 | 2 | CGT, 3% of the holding realised a year | flat behind; none to 0.6 | flat behind; none to 0.6 | flat behind; none to 0.5 |
| g21 | 2 | CGT, 10% realised a year | flat behind; none to 0.5 | flat behind; none to 0.5 | flat behind; none to 0.5 |
| g21 | 2 | Stock wealth tax | flat leads; 0.322 | flat leads; 0.249 | flat leads; 0.248 |
| g21 | 2 | Consumption tax | flat behind; none to 0.7 | flat behind; none to 0.7 | flat behind; none to 0.7 |
| g21 | 2 | CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach |
| g21 | 2 | CGT with death uplift, 10% realised a year | flat behind; none to 0.3 | flat behind; none to 0.3 | flat behind; none to 0.3 |
| g21 | 3 | Flat WDT, refunds capped by the envelope | flat leads; 0.328 | flat leads; 0.238 | flat leads; 0.251 |
| g21 | 3 | Progressive symmetric WDT | flat behind; 0.296 | flat behind; 0.122 | flat behind; 0.115 |
| g21 | 3 | Income tax, no loss offset | flat leads; 0.226 | flat leads; 0.159 | flat leads; 0.160 |
| g21 | 3 | Income tax, losses carried forward | flat leads; 0.308 | flat leads; 0.216 | flat leads; 0.222 |
| g21 | 3 | CGT, full deferral (phi 0) | flat behind; none to 0.4 | flat behind; none to 0.4 | flat behind; none to 0.4 |
| g21 | 3 | CGT, 3% of the holding realised a year | flat behind; none to 0.4 | flat behind; none to 0.3 | flat behind; none to 0.3 |
| g21 | 3 | CGT, 10% realised a year | flat behind; none to 0.2 | flat behind; none to 0.2 | flat behind; none to 0.2 |
| g21 | 3 | Stock wealth tax | flat leads; 0.270 | flat leads; 0.208 | flat leads; 0.208 |
| g21 | 3 | Consumption tax | flat behind; none to 0.4 | flat behind; none to 0.4 | flat behind; none to 0.4 |
| g21 | 3 | CGT with death uplift, 3% realised a year | out of reach | out of reach | out of reach |
| g21 | 3 | CGT with death uplift, 10% realised a year | out of reach | out of reach | out of reach |
