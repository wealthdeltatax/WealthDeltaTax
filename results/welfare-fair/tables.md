# 429c tables (run 49755706624, commit d2b123d8; 20,000 paths, 30 years, gamma 2 unless stated; certainty-equivalent wealth against no tax, bp; negative = worse for the taxpayer)

## Early check

89 cells against the stored 259c, 271c, 281c and council figures: 0 differ; largest difference 1.1e-12 bp. 281c one-price flips at g11 1x: 11 of 11 equal.

## 1. Equal robustness: theta 0, h 0 [95% paired bootstrap]; rank among all systems

| system | a-model (0.476%) | a-council (0.764%) | b-model (0.476%) | b-council (1.194%) |
|---|---|---|---|---|
| Flat WDT | -900 [-910, -889] (4) | -1587 [-1602, -1571] (5) | -1012 [-1020, -1004] (7) | -2913 [-2929, -2899] (7) |
| Flat WDT, refunds capped (envelope) | -1000 [-1008, -992] (8) | -1704 [-1716, -1692] (9) | -1058 [-1066, -1051] (9) | -2980 [-2995, -2966] (8) |
| Progressive WDT | -775 [-786, -764] (2) | -1394 [-1410, -1377] (3) | -839 [-847, -831] (3) | -2495 [-2513, -2479] (5) |
| Income tax, no loss offset | -1201 [-1205, -1197] (11) | -1965 [-1971, -1959] (11) | -1204 [-1208, -1201] (11) | -3191 [-3199, -3184] (10) |
| Income tax, losses carried forward | -1022 [-1029, -1013] (9) | -1729 [-1740, -1715] (10) | -1076 [-1083, -1069] (10) | -3000 [-3014, -2986] (9) |
| CGT, all taxed at year 30 | -767 [-773, -760] (1) | -1241 [-1250, -1232] (1) | -745 [-749, -741] (1) | -1814 [-1821, -1807] (1) |
| CGT, 3% realised a year, rest at year 30 | -820 [-827, -813] (3) | -1341 [-1350, -1331] (2) | -814 [-819, -810] (2) | -2045 [-2054, -2036] (2) |
| CGT, 10% realised a year, rest at year 30 | -911 [-917, -904] (5) | -1508 [-1518, -1498] (4) | -917 [-923, -912] (5) | -2409 [-2421, -2399] (4) |
| CGT, 3% realised, rest forgiven (death uplift) | -962 [-969, -953] (6) | -1614 [-1624, -1601] (7) | -1008 [-1014, -1002] (6) | out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | -990 [-997, -982] (7) | -1663 [-1673, -1650] (8) | -1030 [-1036, -1024] (8) | -2819 [-2831, -2807] (6) |
| Stock wealth tax | -1411 [-1411, -1410] (12) | -2276 [-2276, -2275] (12) | -1402 [-1402, -1401] (12) | -3592 [-3593, -3591] (11) |
| Consumption tax | -1038 [-1038, -1038] (10) | -1605 [-1605, -1605] (6) | -909 [-909, -909] (4) | -2087 [-2087, -2087] (3) |

## 2. The same hazard h for every system, theta 0: CEW bp

### a-model (0.476%)

| system | h 0% | h 0.5% | h 1% | h 2% | h 3.5% | h 5% |
|---|---|---|---|---|---|---|
| Flat WDT | -900 | -918 | -936 | -977 | -1045 | -1122 |
| Flat WDT, refunds capped (envelope) | -1000 | -1021 | -1043 | -1089 | -1163 | -1242 |
| Progressive WDT | -775 | -796 | -819 | -868 | -954 | -1053 |
| Income tax, no loss offset | -1201 | -1221 | -1241 | -1284 | -1353 | -1426 |
| Income tax, losses carried forward | -1022 | -1043 | -1064 | -1109 | -1181 | -1258 |
| CGT, all taxed at year 30 | -767 | -779 | -794 | -835 | -947 | -1230 |
| CGT, 3% realised a year, rest at year 30 | -820 | -835 | -853 | -897 | -991 | -1144 |
| CGT, 10% realised a year, rest at year 30 | -911 | -930 | -950 | -997 | -1082 | -1187 |
| CGT, 3% realised, rest forgiven (death uplift) | -962 | -980 | -998 | -1040 | out of reach | out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | -990 | -1008 | -1028 | -1071 | -1145 | -1230 |
| Stock wealth tax | -1411 | -1433 | -1457 | -1507 | -1586 | -1670 |
| Consumption tax | -1038 | -1056 | -1077 | -1136 | -1295 | -1673 |

### a-council (0.764%)

| system | h 0% | h 0.5% | h 1% | h 2% | h 3.5% | h 5% |
|---|---|---|---|---|---|---|
| Flat WDT | -1587 | -1631 | -1679 | -1784 | -1969 | -2189 |
| Flat WDT, refunds capped (envelope) | -1704 | -1752 | -1802 | -1911 | -2094 | -2298 |
| Progressive WDT | -1394 | -1447 | -1505 | -1635 | -1869 | -2143 |
| Income tax, no loss offset | -1965 | -2011 | -2059 | -2163 | -2337 | -2531 |
| Income tax, losses carried forward | -1729 | -1776 | -1825 | -1932 | -2111 | -2311 |
| CGT, all taxed at year 30 | -1241 | -1272 | -1311 | -1423 | -1778 | out of reach |
| CGT, 3% realised a year, rest at year 30 | -1341 | -1378 | -1422 | -1535 | -1813 | out of reach |
| CGT, 10% realised a year, rest at year 30 | -1508 | -1553 | -1604 | -1722 | -1953 | out of reach |
| CGT, 3% realised, rest forgiven (death uplift) | -1614 | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | -1663 | -1707 | -1756 | -1865 | out of reach | out of reach |
| Stock wealth tax | -2276 | -2327 | -2382 | -2499 | -2693 | -2907 |
| Consumption tax | -1605 | -1648 | -1701 | -1852 | -2315 | -3887 |

### b-model (0.476%)

| system | h 0% | h 0.5% | h 1% | h 2% | h 3.5% | h 5% |
|---|---|---|---|---|---|---|
| Flat WDT | -1012 | -1035 | -1058 | -1109 | -1195 | -1290 |
| Flat WDT, refunds capped (envelope) | -1058 | -1083 | -1109 | -1165 | -1256 | -1357 |
| Progressive WDT | -839 | -863 | -888 | -945 | -1047 | -1169 |
| Income tax, no loss offset | -1204 | -1229 | -1254 | -1309 | -1399 | -1498 |
| Income tax, losses carried forward | -1076 | -1100 | -1126 | -1181 | -1271 | -1370 |
| CGT, all taxed at year 30 | -745 | -755 | -768 | -801 | -888 | -1082 |
| CGT, 3% realised a year, rest at year 30 | -814 | -830 | -847 | -890 | -981 | -1124 |
| CGT, 10% realised a year, rest at year 30 | -917 | -938 | -961 | -1013 | -1109 | -1232 |
| CGT, 3% realised, rest forgiven (death uplift) | -1008 | -1028 | -1049 | -1097 | out of reach | out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | -1030 | -1051 | -1074 | -1124 | -1211 | -1316 |
| Stock wealth tax | -1402 | -1430 | -1460 | -1523 | -1626 | -1737 |
| Consumption tax | -909 | -923 | -939 | -984 | -1101 | -1363 |

### b-council (1.194%)

| system | h 0% | h 0.5% | h 1% | h 2% | h 3.5% | h 5% |
|---|---|---|---|---|---|---|
| Flat WDT | -2913 | -3042 | -3185 | -3519 | -4170 | -5056 |
| Flat WDT, refunds capped (envelope) | -2980 | -3112 | -3258 | -3593 | -4234 | -5076 |
| Progressive WDT | -2495 | -2640 | -2805 | -3208 | -4029 | -5055 |
| Income tax, no loss offset | -3191 | -3320 | -3461 | -3787 | -4403 | -5204 |
| Income tax, losses carried forward | -3000 | -3130 | -3274 | -3607 | -4242 | -5079 |
| CGT, all taxed at year 30 | -1814 | -1873 | -1948 | -2169 | -2948 | out of reach |
| CGT, 3% realised a year, rest at year 30 | -2045 | -2124 | -2219 | -2479 | out of reach | out of reach |
| CGT, 10% realised a year, rest at year 30 | -2409 | -2519 | -2646 | -2971 | out of reach | out of reach |
| CGT, 3% realised, rest forgiven (death uplift) | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | -2819 | -2942 | -3081 | out of reach | out of reach | out of reach |
| Stock wealth tax | -3592 | -3731 | -3884 | -4230 | -4873 | -5681 |
| Consumption tax | -2087 | -2160 | -2253 | -2527 | -3474 | -8835 |

## 3. One price theta for every system, h 0: CEW bp

### a-model (0.476%)

| system | theta 0 | theta 0.1 | theta 0.2 | theta 0.3 | theta 0.4 | theta 0.5 | theta 0.6 | theta 0.7 | theta 0.8 | theta 0.9 | theta 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flat WDT | -900 | -999 | -1117 | -1257 | -1424 | -1627 | -1878 | -2195 | -2605 | -3153 | -3914 |
| Flat WDT, refunds capped (envelope) | -1000 | -1096 | -1208 | -1334 | -1477 | -1639 | -1823 | -2033 | -2273 | -2547 | -2858 |
| Progressive WDT | -775 | -889 | -1028 | -1194 | -1395 | -1640 | -1940 | -2314 | -2782 | -3374 | -4124 |
| Income tax, no loss offset | -1201 | -1274 | -1353 | -1438 | -1527 | -1621 | -1721 | -1827 | -1940 | -2058 | -2184 |
| Income tax, losses carried forward | -1022 | -1116 | -1223 | -1343 | -1478 | -1630 | -1801 | -1994 | -2212 | -2457 | -2733 |
| CGT, all taxed at year 30 | -767 | -851 | -950 | -1068 | -1206 | -1372 | -1572 | -1817 | -2120 | -2501 | -2990 |
| CGT, 3% realised a year, rest at year 30 | -820 | -907 | -1011 | -1131 | -1273 | -1439 | -1638 | -1876 | -2165 | -2519 | -2956 |
| CGT, 10% realised a year, rest at year 30 | -911 | -1002 | -1108 | -1228 | -1365 | -1521 | -1701 | -1906 | -2142 | -2413 | -2723 |
| CGT, 3% realised, rest forgiven (death uplift) | -962 | -1052 | -1156 | -1276 | -1413 | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | -990 | -1081 | -1185 | -1303 | -1435 | -1585 | -1755 | -1948 | -2165 | -2409 | out of reach |
| Stock wealth tax | -1411 | -1457 | -1505 | -1554 | -1605 | -1657 | -1709 | -1763 | -1818 | -1875 | -1932 |
| Consumption tax | -1038 | -1103 | -1174 | -1251 | -1332 | -1418 | -1511 | -1609 | -1715 | -1827 | -1947 |

### a-council (0.764%)

| system | theta 0 | theta 0.1 | theta 0.2 | theta 0.3 | theta 0.4 | theta 0.5 | theta 0.6 | theta 0.7 | theta 0.8 | theta 0.9 | theta 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flat WDT | -1587 | -1774 | -1998 | -2263 | -2580 | -2964 | -3435 | -4023 | -4766 | out of reach | out of reach |
| Flat WDT, refunds capped (envelope) | -1704 | -1885 | -2094 | -2331 | -2602 | -2909 | -3259 | -3656 | -4105 | -4607 | -5164 |
| Progressive WDT | -1394 | -1618 | -1888 | -2209 | -2590 | -3041 | -3572 | -4192 | -4902 | out of reach | out of reach |
| Income tax, no loss offset | -1965 | -2100 | -2245 | -2400 | -2565 | -2740 | -2926 | -3122 | -3329 | -3547 | -3777 |
| Income tax, losses carried forward | -1729 | -1904 | -2105 | -2332 | -2589 | -2879 | -3208 | -3579 | -3997 | -4466 | -4986 |
| CGT, all taxed at year 30 | -1241 | -1390 | -1569 | -1783 | -2041 | -2356 | -2747 | -3242 | -3883 | -4750 | out of reach |
| CGT, 3% realised a year, rest at year 30 | -1341 | -1499 | -1688 | -1912 | -2180 | -2503 | -2897 | -3387 | -4008 | out of reach | out of reach |
| CGT, 10% realised a year, rest at year 30 | -1508 | -1677 | -1873 | -2099 | -2360 | -2661 | -3008 | -3408 | out of reach | out of reach | out of reach |
| CGT, 3% realised, rest forgiven (death uplift) | -1614 | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | -1663 | -1832 | -2028 | -2250 | -2503 | -2789 | out of reach | out of reach | out of reach | out of reach | out of reach |
| Stock wealth tax | -2276 | -2361 | -2450 | -2542 | -2635 | -2731 | -2829 | -2930 | -3032 | -3136 | -3243 |
| Consumption tax | -1605 | -1720 | -1846 | -1982 | -2128 | -2286 | -2455 | -2638 | -2835 | -3046 | -3274 |

### b-model (0.476%)

| system | theta 0 | theta 0.1 | theta 0.2 | theta 0.3 | theta 0.4 | theta 0.5 | theta 0.6 | theta 0.7 | theta 0.8 | theta 0.9 | theta 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flat WDT | -1012 | -1152 | -1318 | -1518 | -1762 | -2064 | -2446 | -2941 | -3601 | -4513 | -5817 |
| Flat WDT, refunds capped (envelope) | -1058 | -1197 | -1358 | -1547 | -1769 | -2031 | -2341 | -2710 | -3145 | -3660 | -4261 |
| Progressive WDT | -839 | -1002 | -1203 | -1451 | -1758 | -2140 | -2617 | -3215 | -3962 | -4884 | -5989 |
| Income tax, no loss offset | -1204 | -1315 | -1436 | -1568 | -1712 | -1868 | -2037 | -2221 | -2420 | -2635 | -2866 |
| Income tax, losses carried forward | -1076 | -1211 | -1368 | -1550 | -1762 | -2010 | -2301 | -2643 | -3045 | -3514 | -4060 |
| CGT, all taxed at year 30 | -745 | -851 | -977 | -1131 | -1320 | -1555 | -1855 | -2245 | -2761 | -3467 | -4469 |
| CGT, 3% realised a year, rest at year 30 | -814 | -928 | -1064 | -1228 | -1428 | -1675 | -1985 | -2380 | -2890 | -3563 | -4471 |
| CGT, 10% realised a year, rest at year 30 | -917 | -1042 | -1188 | -1361 | -1567 | -1814 | -2110 | -2468 | -2898 | -3413 | -4024 |
| CGT, 3% realised, rest forgiven (death uplift) | -1008 | -1131 | -1275 | -1446 | -1651 | -1898 | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | -1030 | -1157 | -1305 | -1479 | -1683 | -1924 | -2209 | -2546 | -2943 | out of reach | out of reach |
| Stock wealth tax | -1402 | -1474 | -1548 | -1626 | -1706 | -1789 | -1875 | -1964 | -2055 | -2149 | -2246 |
| Consumption tax | -909 | -996 | -1091 | -1195 | -1310 | -1436 | -1574 | -1727 | -1894 | -2079 | -2282 |

### b-council (1.194%)

| system | theta 0 | theta 0.1 | theta 0.2 | theta 0.3 | theta 0.4 | theta 0.5 | theta 0.6 | theta 0.7 | theta 0.8 | theta 0.9 | theta 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flat WDT | -2913 | -3358 | -3880 | -4493 | -5209 | -6038 | -6977 | out of reach | out of reach | out of reach | out of reach |
| Flat WDT, refunds capped (envelope) | -2980 | -3421 | -3931 | -4519 | -5190 | -5942 | -6763 | out of reach | out of reach | out of reach | out of reach |
| Progressive WDT | -2495 | -3048 | -3703 | -4458 | -5291 | -6158 | -7002 | out of reach | out of reach | out of reach | out of reach |
| Income tax, no loss offset | -3191 | -3543 | -3927 | -4343 | -4791 | -5268 | -5771 | -6294 | -6827 | -7360 | -7878 |
| Income tax, losses carried forward | -3000 | -3431 | -3930 | -4504 | -5160 | -5901 | -6717 | out of reach | out of reach | out of reach | out of reach |
| CGT, all taxed at year 30 | -1814 | -2109 | -2470 | -2918 | -3487 | -4226 | -5219 | -6649 | out of reach | out of reach | out of reach |
| CGT, 3% realised a year, rest at year 30 | -2045 | -2375 | -2779 | -3278 | -3907 | -4718 | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT, 10% realised a year, rest at year 30 | -2409 | -2794 | -3256 | -3812 | -4484 | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT, 3% realised, rest forgiven (death uplift) | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | -2819 | -3227 | -3710 | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach | out of reach |
| Stock wealth tax | -3592 | -3826 | -4071 | -4326 | -4592 | -4867 | -5150 | -5441 | -5738 | -6040 | -6344 |
| Consumption tax | -2087 | -2332 | -2606 | -2914 | -3259 | -3647 | -4082 | -4572 | -5122 | -5741 | -6438 |

## 4. Which comparisons are unchanged and which flip: WDT variant against each rival

Along theta (h 0), along the same h (theta 0), and over the whole theta x h grid (share of the reachable points where the WDT variant is cheaper).

### a-model (0.476%)

| WDT variant | rival | along theta | along h | cheaper on the grid |
|---|---|---|---|---|
| Flat WDT | Income tax, no loss offset | WDT cheaper, flips at 0.495 | WDT cheaper throughout | 48% of 60 |
| Flat WDT | Income tax, losses carried forward | WDT cheaper, flips at 0.504 | WDT cheaper throughout | 50% of 60 |
| Flat WDT | CGT, all taxed at year 30 | WDT dearer throughout | WDT dearer, flips at 4.21% | 13% of 52 |
| Flat WDT | CGT, 3% realised a year, rest at year 30 | WDT dearer throughout | WDT dearer, flips at 4.56% | 6% of 49 |
| Flat WDT | CGT, 10% realised a year, rest at year 30 | WDT cheaper, flips at 0.124 | WDT cheaper throughout | 32% of 53 |
| Flat WDT | CGT, 3% realised, rest forgiven (death uplift) | WDT cheaper, flips at 0.362 | WDT cheaper throughout (to 2%, then out of reach) | 92% of 13 |
| Flat WDT | CGT, 10% realised, rest forgiven (death uplift) | WDT cheaper, flips at 0.421 | WDT cheaper throughout | 60% of 43 |
| Flat WDT | Stock wealth tax | WDT cheaper, flips at 0.515 | WDT cheaper throughout | 55% of 60 |
| Flat WDT | Consumption tax | WDT cheaper, flips at 0.29 | WDT cheaper throughout | 45% of 60 |
| Flat WDT, refunds capped (envelope) | Income tax, no loss offset | WDT cheaper, flips at 0.474 | WDT cheaper throughout | 45% of 66 |
| Flat WDT, refunds capped (envelope) | Income tax, losses carried forward | WDT cheaper, flips at 0.416 | WDT cheaper throughout | 41% of 66 |
| Flat WDT, refunds capped (envelope) | CGT, all taxed at year 30 | WDT dearer, flips at 0.926 | WDT dearer throughout | 25% of 52 |
| Flat WDT, refunds capped (envelope) | CGT, 3% realised a year, rest at year 30 | WDT dearer, flips at 0.922 | WDT dearer throughout | 16% of 49 |
| Flat WDT, refunds capped (envelope) | CGT, 10% realised a year, rest at year 30 | WDT dearer throughout | WDT dearer throughout | 2% of 53 |
| Flat WDT, refunds capped (envelope) | CGT, 3% realised, rest forgiven (death uplift) | WDT dearer throughout (to 0.4, then out of reach) | WDT dearer throughout (to 2%, then out of reach) | 0% of 13 |
| Flat WDT, refunds capped (envelope) | CGT, 10% realised, rest forgiven (death uplift) | WDT dearer throughout (to 0.9, then out of reach) | WDT dearer throughout | 0% of 43 |
| Flat WDT, refunds capped (envelope) | Stock wealth tax | WDT cheaper, flips at 0.514 | WDT cheaper throughout | 50% of 66 |
| Flat WDT, refunds capped (envelope) | Consumption tax | WDT cheaper, flips at 0.117 | WDT cheaper throughout | 45% of 66 |
| Progressive WDT | Income tax, no loss offset | WDT cheaper, flips at 0.488 | WDT cheaper throughout | 48% of 60 |
| Progressive WDT | Income tax, losses carried forward | WDT cheaper, flips at 0.49 | WDT cheaper throughout | 47% of 60 |
| Progressive WDT | CGT, all taxed at year 30 | WDT dearer throughout | WDT dearer, flips at 3.56% | 12% of 52 |
| Progressive WDT | CGT, 3% realised a year, rest at year 30 | WDT cheaper, flips at 0.152 | WDT cheaper throughout | 27% of 49 |
| Progressive WDT | CGT, 10% realised a year, rest at year 30 | WDT cheaper, flips at 0.352 | WDT cheaper throughout | 45% of 53 |
| Progressive WDT | CGT, 3% realised, rest forgiven (death uplift) | WDT cheaper throughout (to 0.4, then out of reach) | WDT cheaper throughout (to 2%, then out of reach) | 100% of 13 |
| Progressive WDT | CGT, 10% realised, rest forgiven (death uplift) | WDT cheaper, flips at 0.443 | WDT cheaper throughout | 60% of 43 |
| Progressive WDT | Stock wealth tax | WDT cheaper, flips at 0.507 | WDT cheaper throughout | 52% of 60 |
| Progressive WDT | Consumption tax | WDT cheaper, flips at 0.347 | WDT cheaper throughout | 48% of 60 |

### a-council (0.764%)

| WDT variant | rival | along theta | along h | cheaper on the grid |
|---|---|---|---|---|
| Flat WDT | Income tax, no loss offset | WDT cheaper, flips at 0.39 | WDT cheaper throughout | 49% of 45 |
| Flat WDT | Income tax, losses carried forward | WDT cheaper, flips at 0.41 | WDT cheaper throughout | 49% of 45 |
| Flat WDT | CGT, all taxed at year 30 | WDT dearer throughout (to 0.8, then out of reach) | WDT dearer throughout (to 3.5%, then out of reach) | 6% of 36 |
| Flat WDT | CGT, 3% realised a year, rest at year 30 | WDT dearer throughout (to 0.8, then out of reach) | WDT dearer throughout (to 3.5%, then out of reach) | 0% of 31 |
| Flat WDT | CGT, 10% realised a year, rest at year 30 | WDT dearer throughout (to 0.7, then out of reach) | WDT dearer throughout (to 3.5%, then out of reach) | 0% of 29 |
| Flat WDT | CGT, 3% realised, rest forgiven (death uplift) | WDT cheaper throughout (to 0, then out of reach) | WDT cheaper throughout (to 0%, then out of reach) | 100% of 1 |
| Flat WDT | CGT, 10% realised, rest forgiven (death uplift) | WDT cheaper, flips at 0.27 | WDT cheaper throughout (to 2%, then out of reach) | 65% of 17 |
| Flat WDT | Stock wealth tax | WDT cheaper, flips at 0.419 | WDT cheaper throughout | 60% of 45 |
| Flat WDT | Consumption tax | WDT cheaper, flips at 0.0252 | WDT cheaper throughout | 33% of 45 |
| Flat WDT, refunds capped (envelope) | Income tax, no loss offset | WDT cheaper, flips at 0.366 | WDT cheaper throughout | 40% of 57 |
| Flat WDT, refunds capped (envelope) | Income tax, losses carried forward | WDT cheaper, flips at 0.308 | WDT cheaper throughout | 32% of 57 |
| Flat WDT, refunds capped (envelope) | CGT, all taxed at year 30 | WDT dearer, flips at 0.861 | WDT dearer throughout (to 3.5%, then out of reach) | 14% of 37 |
| Flat WDT, refunds capped (envelope) | CGT, 3% realised a year, rest at year 30 | WDT dearer throughout (to 0.8, then out of reach) | WDT dearer throughout (to 3.5%, then out of reach) | 0% of 31 |
| Flat WDT, refunds capped (envelope) | CGT, 10% realised a year, rest at year 30 | WDT dearer throughout (to 0.7, then out of reach) | WDT dearer throughout (to 3.5%, then out of reach) | 0% of 29 |
| Flat WDT, refunds capped (envelope) | CGT, 3% realised, rest forgiven (death uplift) | WDT dearer throughout (to 0, then out of reach) | WDT dearer throughout (to 0%, then out of reach) | 0% of 1 |
| Flat WDT, refunds capped (envelope) | CGT, 10% realised, rest forgiven (death uplift) | WDT dearer throughout (to 0.5, then out of reach) | WDT dearer throughout (to 2%, then out of reach) | 0% of 17 |
| Flat WDT, refunds capped (envelope) | Stock wealth tax | WDT cheaper, flips at 0.416 | WDT cheaper throughout | 47% of 57 |
| Flat WDT, refunds capped (envelope) | Consumption tax | WDT dearer throughout | WDT dearer, flips at 2.31% | 22% of 55 |
| Progressive WDT | Income tax, no loss offset | WDT cheaper, flips at 0.389 | WDT cheaper throughout | 48% of 46 |
| Progressive WDT | Income tax, losses carried forward | WDT cheaper, flips at 0.399 | WDT cheaper throughout | 46% of 46 |
| Progressive WDT | CGT, all taxed at year 30 | WDT dearer throughout (to 0.8, then out of reach) | WDT dearer throughout (to 3.5%, then out of reach) | 6% of 36 |
| Progressive WDT | CGT, 3% realised a year, rest at year 30 | WDT dearer throughout (to 0.8, then out of reach) | WDT dearer throughout (to 3.5%, then out of reach) | 0% of 31 |
| Progressive WDT | CGT, 10% realised a year, rest at year 30 | WDT cheaper, flips at 0.18 | WDT cheaper throughout (to 3.5%, then out of reach) | 34% of 29 |
| Progressive WDT | CGT, 3% realised, rest forgiven (death uplift) | WDT cheaper throughout (to 0, then out of reach) | WDT cheaper throughout (to 0%, then out of reach) | 100% of 1 |
| Progressive WDT | CGT, 10% realised, rest forgiven (death uplift) | WDT cheaper, flips at 0.332 | WDT cheaper throughout (to 2%, then out of reach) | 82% of 17 |
| Progressive WDT | Stock wealth tax | WDT cheaper, flips at 0.413 | WDT cheaper throughout | 54% of 46 |
| Progressive WDT | Consumption tax | WDT cheaper, flips at 0.171 | WDT cheaper throughout | 40% of 45 |

### b-model (0.476%)

| WDT variant | rival | along theta | along h | cheaper on the grid |
|---|---|---|---|---|
| Flat WDT | Income tax, no loss offset | WDT cheaper, flips at 0.35 | WDT cheaper throughout | 39% of 59 |
| Flat WDT | Income tax, losses carried forward | WDT cheaper, flips at 0.4 | WDT cheaper throughout | 39% of 59 |
| Flat WDT | CGT, all taxed at year 30 | WDT dearer throughout | WDT dearer throughout | 6% of 52 |
| Flat WDT | CGT, 3% realised a year, rest at year 30 | WDT dearer throughout | WDT dearer throughout | 0% of 49 |
| Flat WDT | CGT, 10% realised a year, rest at year 30 | WDT dearer throughout | WDT dearer throughout | 0% of 52 |
| Flat WDT | CGT, 3% realised, rest forgiven (death uplift) | WDT dearer throughout (to 0.5, then out of reach) | WDT dearer throughout (to 2%, then out of reach) | 0% of 18 |
| Flat WDT | CGT, 10% realised, rest forgiven (death uplift) | WDT cheaper, flips at 0.129 | WDT cheaper throughout | 29% of 41 |
| Flat WDT | Stock wealth tax | WDT cheaper, flips at 0.366 | WDT cheaper throughout | 41% of 59 |
| Flat WDT | Consumption tax | WDT dearer throughout | WDT dearer, flips at 4.35% | 14% of 59 |
| Flat WDT, refunds capped (envelope) | Income tax, no loss offset | WDT cheaper, flips at 0.328 | WDT cheaper throughout | 34% of 65 |
| Flat WDT, refunds capped (envelope) | Income tax, losses carried forward | WDT cheaper, flips at 0.331 | WDT cheaper throughout | 34% of 65 |
| Flat WDT, refunds capped (envelope) | CGT, all taxed at year 30 | WDT dearer, flips at 0.948 | WDT dearer throughout | 17% of 53 |
| Flat WDT, refunds capped (envelope) | CGT, 3% realised a year, rest at year 30 | WDT dearer, flips at 0.932 | WDT dearer throughout | 6% of 49 |
| Flat WDT, refunds capped (envelope) | CGT, 10% realised a year, rest at year 30 | WDT dearer throughout | WDT dearer throughout | 0% of 52 |
| Flat WDT, refunds capped (envelope) | CGT, 3% realised, rest forgiven (death uplift) | WDT dearer throughout (to 0.5, then out of reach) | WDT dearer throughout (to 2%, then out of reach) | 0% of 18 |
| Flat WDT, refunds capped (envelope) | CGT, 10% realised, rest forgiven (death uplift) | WDT dearer throughout (to 0.8, then out of reach) | WDT dearer throughout | 0% of 41 |
| Flat WDT, refunds capped (envelope) | Stock wealth tax | WDT cheaper, flips at 0.356 | WDT cheaper throughout | 37% of 65 |
| Flat WDT, refunds capped (envelope) | Consumption tax | WDT dearer throughout | WDT dearer, flips at 4.94% | 15% of 65 |
| Progressive WDT | Income tax, no loss offset | WDT cheaper, flips at 0.372 | WDT cheaper throughout | 39% of 59 |
| Progressive WDT | Income tax, losses carried forward | WDT cheaper, flips at 0.403 | WDT cheaper throughout | 41% of 59 |
| Progressive WDT | CGT, all taxed at year 30 | WDT dearer throughout | WDT dearer throughout | 6% of 52 |
| Progressive WDT | CGT, 3% realised a year, rest at year 30 | WDT dearer throughout | WDT dearer throughout | 0% of 49 |
| Progressive WDT | CGT, 10% realised a year, rest at year 30 | WDT cheaper, flips at 0.172 | WDT cheaper throughout | 23% of 52 |
| Progressive WDT | CGT, 3% realised, rest forgiven (death uplift) | WDT cheaper, flips at 0.294 | WDT cheaper throughout (to 2%, then out of reach) | 67% of 18 |
| Progressive WDT | CGT, 10% realised, rest forgiven (death uplift) | WDT cheaper, flips at 0.327 | WDT cheaper throughout | 51% of 41 |
| Progressive WDT | Stock wealth tax | WDT cheaper, flips at 0.377 | WDT cheaper throughout | 41% of 59 |
| Progressive WDT | Consumption tax | WDT cheaper, flips at 0.0913 | WDT cheaper throughout | 22% of 59 |

### b-council (1.194%)

| WDT variant | rival | along theta | along h | cheaper on the grid |
|---|---|---|---|---|
| Flat WDT | Income tax, no loss offset | WDT cheaper, flips at 0.224 | WDT cheaper throughout | 52% of 27 |
| Flat WDT | Income tax, losses carried forward | WDT cheaper, flips at 0.318 | WDT cheaper throughout | 63% of 27 |
| Flat WDT | CGT, all taxed at year 30 | WDT dearer throughout (to 0.6, then out of reach) | WDT dearer throughout (to 3.5%, then out of reach) | 0% of 25 |
| Flat WDT | CGT, 3% realised a year, rest at year 30 | WDT dearer throughout (to 0.5, then out of reach) | WDT dearer throughout (to 2%, then out of reach) | 0% of 20 |
| Flat WDT | CGT, 10% realised a year, rest at year 30 | WDT dearer throughout (to 0.4, then out of reach) | WDT dearer throughout (to 2%, then out of reach) | 0% of 15 |
| Flat WDT | CGT, 3% realised, rest forgiven (death uplift) | out of reach | out of reach | none reachable |
| Flat WDT | CGT, 10% realised, rest forgiven (death uplift) | WDT dearer throughout (to 0.2, then out of reach) | WDT dearer throughout (to 1%, then out of reach) | 0% of 6 |
| Flat WDT | Stock wealth tax | WDT cheaper, flips at 0.253 | WDT cheaper throughout | 56% of 27 |
| Flat WDT | Consumption tax | WDT dearer throughout (to 0.6, then out of reach) | WDT dearer, flips at 3.73% | 4% of 27 |
| Flat WDT, refunds capped (envelope) | Income tax, no loss offset | WDT cheaper, flips at 0.197 | WDT cheaper throughout | 39% of 28 |
| Flat WDT, refunds capped (envelope) | Income tax, losses carried forward | WDT cheaper, flips at 0.19 | WDT cheaper throughout | 39% of 28 |
| Flat WDT, refunds capped (envelope) | CGT, all taxed at year 30 | WDT dearer throughout (to 0.6, then out of reach) | WDT dearer throughout (to 3.5%, then out of reach) | 0% of 26 |
| Flat WDT, refunds capped (envelope) | CGT, 3% realised a year, rest at year 30 | WDT dearer throughout (to 0.5, then out of reach) | WDT dearer throughout (to 2%, then out of reach) | 0% of 20 |
| Flat WDT, refunds capped (envelope) | CGT, 10% realised a year, rest at year 30 | WDT dearer throughout (to 0.4, then out of reach) | WDT dearer throughout (to 2%, then out of reach) | 0% of 15 |
| Flat WDT, refunds capped (envelope) | CGT, 3% realised, rest forgiven (death uplift) | out of reach | out of reach | none reachable |
| Flat WDT, refunds capped (envelope) | CGT, 10% realised, rest forgiven (death uplift) | WDT dearer throughout (to 0.2, then out of reach) | WDT dearer throughout (to 1%, then out of reach) | 0% of 6 |
| Flat WDT, refunds capped (envelope) | Stock wealth tax | WDT cheaper, flips at 0.242 | WDT cheaper throughout | 54% of 28 |
| Flat WDT, refunds capped (envelope) | Consumption tax | WDT dearer throughout (to 0.6, then out of reach) | WDT dearer, flips at 3.75% | 4% of 28 |
| Progressive WDT | Income tax, no loss offset | WDT cheaper, flips at 0.266 | WDT cheaper throughout | 50% of 28 |
| Progressive WDT | Income tax, losses carried forward | WDT cheaper, flips at 0.326 | WDT cheaper throughout | 61% of 28 |
| Progressive WDT | CGT, all taxed at year 30 | WDT dearer throughout (to 0.6, then out of reach) | WDT dearer throughout (to 3.5%, then out of reach) | 0% of 26 |
| Progressive WDT | CGT, 3% realised a year, rest at year 30 | WDT dearer throughout (to 0.5, then out of reach) | WDT dearer throughout (to 2%, then out of reach) | 0% of 20 |
| Progressive WDT | CGT, 10% realised a year, rest at year 30 | WDT dearer throughout (to 0.4, then out of reach) | WDT dearer throughout (to 2%, then out of reach) | 0% of 15 |
| Progressive WDT | CGT, 3% realised, rest forgiven (death uplift) | out of reach | out of reach | none reachable |
| Progressive WDT | CGT, 10% realised, rest forgiven (death uplift) | WDT cheaper throughout (to 0.2, then out of reach) | WDT cheaper throughout (to 1%, then out of reach) | 100% of 6 |
| Progressive WDT | Stock wealth tax | WDT cheaper, flips at 0.274 | WDT cheaper throughout | 54% of 28 |
| Progressive WDT | Consumption tax | WDT dearer throughout (to 0.6, then out of reach) | WDT dearer, flips at 3.69% | 4% of 28 |

## 5. h differing, theta 0: the highest hazard on the flat WDT at which it is still cheaper than the rival

Columns: the rival's own hazard. Linear interpolation on the h grid. 'never' = dearer even with h_WDT 0; '> 5%' = cheaper over the whole grid.

### a-model (0.476%)

| rival | rival h 0% | rival h 0.5% | rival h 1% | rival h 2% | rival h 3.5% | rival h 5% |
|---|---|---|---|---|---|---|
| Income tax, no loss offset | > 5% | > 5% | > 5% | > 5% | > 5% | > 5% |
| Income tax, losses carried forward | 3% | 3.5% | 3.9% | 4.8% | > 5% | > 5% |
| CGT, all taxed at year 30 | never | never | never | never | 1.3% | > 5% |
| CGT, 3% realised a year, rest at year 30 | never | never | never | never | 2.3% | > 5% |
| CGT, 10% realised a year, rest at year 30 | 0.3% | 0.82% | 1.3% | 2.4% | 4.2% | > 5% |
| CGT, 3% realised, rest forgiven (death uplift) | 1.6% | 2.1% | 2.5% | 3.4% | rival out of reach | rival out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | 2.3% | 2.7% | 3.1% | 4% | > 5% | > 5% |
| Stock wealth tax | > 5% | > 5% | > 5% | > 5% | > 5% | > 5% |
| Consumption tax | 3.3% | 3.7% | 4.1% | > 5% | > 5% | > 5% |

### a-council (0.764%)

| rival | rival h 0% | rival h 0.5% | rival h 1% | rival h 2% | rival h 3.5% | rival h 5% |
|---|---|---|---|---|---|---|
| Income tax, no loss offset | 3.5% | 3.8% | 4.1% | 4.8% | > 5% | > 5% |
| Income tax, losses carried forward | 1.5% | 1.9% | 2.3% | 3.2% | 4.5% | > 5% |
| CGT, all taxed at year 30 | never | never | never | never | 1.9% | rival out of reach |
| CGT, 3% realised a year, rest at year 30 | never | never | never | never | 2.2% | rival out of reach |
| CGT, 10% realised a year, rest at year 30 | never | never | 0.19% | 1.4% | 3.4% | rival out of reach |
| CGT, 3% realised, rest forgiven (death uplift) | 0.31% | rival out of reach | rival out of reach | rival out of reach | rival out of reach | rival out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | 0.83% | 1.3% | 1.7% | 2.7% | rival out of reach | rival out of reach |
| Stock wealth tax | > 5% | > 5% | > 5% | > 5% | > 5% | > 5% |
| Consumption tax | 0.21% | 0.68% | 1.2% | 2.6% | > 5% | > 5% |

### b-model (0.476%)

| rival | rival h 0% | rival h 0.5% | rival h 1% | rival h 2% | rival h 3.5% | rival h 5% |
|---|---|---|---|---|---|---|
| Income tax, no loss offset | 3.6% | 4% | 4.4% | > 5% | > 5% | > 5% |
| Income tax, losses carried forward | 1.3% | 1.8% | 2.3% | 3.3% | 4.7% | > 5% |
| CGT, all taxed at year 30 | never | never | never | never | never | 1.5% |
| CGT, 3% realised a year, rest at year 30 | never | never | never | never | never | 2.3% |
| CGT, 10% realised a year, rest at year 30 | never | never | never | 0.019% | 2% | 4.1% |
| CGT, 3% realised, rest forgiven (death uplift) | never | 0.35% | 0.81% | 1.8% | rival out of reach | rival out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | 0.39% | 0.85% | 1.3% | 2.3% | 3.8% | > 5% |
| Stock wealth tax | > 5% | > 5% | > 5% | > 5% | > 5% | > 5% |
| Consumption tax | never | never | never | never | 1.8% | > 5% |

### b-council (1.194%)

| rival | rival h 0% | rival h 0.5% | rival h 1% | rival h 2% | rival h 3.5% | rival h 5% |
|---|---|---|---|---|---|---|
| Income tax, no loss offset | 1% | 1.4% | 1.8% | 2.6% | 3.9% | > 5% |
| Income tax, losses carried forward | 0.33% | 0.81% | 1.3% | 2.2% | 3.6% | > 5% |
| CGT, all taxed at year 30 | never | never | never | never | 0.13% | rival out of reach |
| CGT, 3% realised a year, rest at year 30 | never | never | never | never | rival out of reach | rival out of reach |
| CGT, 10% realised a year, rest at year 30 | never | never | never | 0.22% | rival out of reach | rival out of reach |
| CGT, 3% realised, rest forgiven (death uplift) | rival out of reach | rival out of reach | rival out of reach | rival out of reach | rival out of reach | rival out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | never | 0.11% | 0.63% | rival out of reach | rival out of reach | rival out of reach |
| Stock wealth tax | 2.2% | 2.5% | 2.8% | 3.6% | 4.7% | > 5% |
| Consumption tax | never | never | never | never | 1.9% | > 5% |

## 6. Risk aversion, theta 0, h 0: CEW bp at gamma 1 / 2 / 4

| system | a-model (0.476%) | a-council (0.764%) | b-model (0.476%) | b-council (1.194%) |
|---|---|---|---|---|
| Flat WDT | -1151 / -900 / -372 | -1926 / -1587 / -859 | -1201 / -1012 / -623 | -3243 / -2913 / -2207 |
| Flat WDT, refunds capped (envelope) | -1204 / -1000 / -620 | -1992 / -1704 / -1140 | -1229 / -1058 / -724 | -3291 / -2980 / -2332 |
| Progressive WDT | -1052 / -775 / -270 | -1775 / -1394 / -656 | -1060 / -839 / -445 | -2890 / -2495 / -1705 |
| Income tax, no loss offset | -1296 / -1201 / -1020 | -2107 / -1965 / -1693 | -1294 / -1204 / -1034 | -3374 / -3191 / -2829 |
| Income tax, losses carried forward | -1214 / -1022 / -665 | -2003 / -1729 / -1195 | -1237 / -1076 / -764 | -3299 / -3000 / -2381 |
| CGT, all taxed at year 30 | -910 / -767 / -456 | -1434 / -1241 / -805 | -834 / -745 / -533 | -1961 / -1814 / -1455 |
| CGT, 3% realised a year, rest at year 30 | -979 / -820 / -496 | -1561 / -1341 / -875 | -923 / -814 / -575 | -2237 / -2045 / -1610 |
| CGT, 10% realised a year, rest at year 30 | -1079 / -911 / -589 | -1747 / -1508 / -1034 | -1047 / -917 / -655 | -2652 / -2409 / -1896 |
| CGT, 3% realised, rest forgiven (death uplift) | -1140 / -962 / -611 | -1865 / -1614 / -1099 | -1143 / -1008 / -726 | out of reach / out of reach / out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | -1167 / -990 / -652 | -1915 / -1663 / -1162 | -1172 / -1030 / -745 | -3087 / -2819 / -2255 |
| Stock wealth tax | -1402 / -1411 / -1427 | -2263 / -2276 / -2301 | -1394 / -1402 / -1418 | -3574 / -3592 / -3627 |
| Consumption tax | -1038 / -1038 / -1038 | -1605 / -1605 / -1605 | -909 / -909 / -909 | -2087 / -2087 / -2087 |

## 7. The state's receipts valued at the fund's return (theta 0, h 0): CEW bp. 1% is section 1

### a-model (0.476%)

| system | safe 1% | fund 3.5% | fund 4.74% | fund 5.5% |
|---|---|---|---|---|
| Flat WDT | -900 | -891 | -887 | -884 |
| Flat WDT, refunds capped (envelope) | -1000 | -974 | -961 | -953 |
| Progressive WDT | -775 | -805 | -820 | -829 |
| Income tax, no loss offset | -1201 | -1190 | -1185 | -1182 |
| Income tax, losses carried forward | -1022 | -998 | -986 | -979 |
| CGT, all taxed at year 30 | -767 | -1085 | -1308 | -1475 |
| CGT, 3% realised a year, rest at year 30 | -820 | -1049 | -1187 | -1281 |
| CGT, 10% realised a year, rest at year 30 | -911 | -1034 | -1097 | -1137 |
| CGT, 3% realised, rest forgiven (death uplift) | -962 | -1026 | -1062 | -1085 |
| CGT, 10% realised, rest forgiven (death uplift) | -990 | -1026 | -1046 | -1059 |
| Stock wealth tax | -1411 | -1398 | -1392 | -1388 |
| Consumption tax | -1038 | -1456 | -1745 | -1958 |

### a-council (0.764%)

| system | safe 1% | fund 3.5% | fund 4.74% | fund 5.5% |
|---|---|---|---|---|
| Flat WDT | -1587 | -1559 | -1547 | -1539 |
| Flat WDT, refunds capped (envelope) | -1704 | -1652 | -1626 | -1611 |
| Progressive WDT | -1394 | -1438 | -1459 | -1472 |
| Income tax, no loss offset | -1965 | -1934 | -1920 | -1911 |
| Income tax, losses carried forward | -1729 | -1679 | -1655 | -1641 |
| CGT, all taxed at year 30 | -1241 | -1752 | -2112 | -2382 |
| CGT, 3% realised a year, rest at year 30 | -1341 | -1714 | -1941 | -2094 |
| CGT, 10% realised a year, rest at year 30 | -1508 | -1706 | -1807 | -1868 |
| CGT, 3% realised, rest forgiven (death uplift) | -1614 | out of reach | out of reach | out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | -1663 | -1709 | -1735 | -1751 |
| Stock wealth tax | -2276 | -2241 | -2224 | -2215 |
| Consumption tax | -1605 | -2240 | -2678 | -3001 |

### b-model (0.476%)

| system | safe 1% | fund 3.5% | fund 4.74% | fund 5.5% |
|---|---|---|---|---|
| Flat WDT | -1012 | -1003 | -998 | -995 |
| Flat WDT, refunds capped (envelope) | -1058 | -1040 | -1030 | -1024 |
| Progressive WDT | -839 | -881 | -903 | -917 |
| Income tax, no loss offset | -1204 | -1193 | -1188 | -1184 |
| Income tax, losses carried forward | -1076 | -1058 | -1049 | -1043 |
| CGT, all taxed at year 30 | -745 | -1031 | -1227 | -1372 |
| CGT, 3% realised a year, rest at year 30 | -814 | -1031 | -1162 | -1252 |
| CGT, 10% realised a year, rest at year 30 | -917 | -1042 | -1108 | -1149 |
| CGT, 3% realised, rest forgiven (death uplift) | -1008 | -1072 | -1107 | -1131 |
| CGT, 10% realised, rest forgiven (death uplift) | -1030 | -1067 | -1088 | -1102 |
| Stock wealth tax | -1402 | -1389 | -1383 | -1379 |
| Consumption tax | -909 | -1253 | -1489 | -1662 |

### b-council (1.194%)

| system | safe 1% | fund 3.5% | fund 4.74% | fund 5.5% |
|---|---|---|---|---|
| Flat WDT | -2913 | -2828 | -2789 | -2766 |
| Flat WDT, refunds capped (envelope) | -2980 | -2876 | -2827 | -2798 |
| Progressive WDT | -2495 | -2574 | -2614 | -2638 |
| Income tax, no loss offset | -3191 | -3102 | -3061 | -3038 |
| Income tax, losses carried forward | -3000 | -2897 | -2849 | -2820 |
| CGT, all taxed at year 30 | -1814 | -2482 | -2943 | -3283 |
| CGT, 3% realised a year, rest at year 30 | -2045 | -2574 | -2895 | -3113 |
| CGT, 10% realised a year, rest at year 30 | -2409 | -2712 | -2866 | -2960 |
| CGT, 3% realised, rest forgiven (death uplift) | out of reach | out of reach | out of reach | out of reach |
| CGT, 10% realised, rest forgiven (death uplift) | -2819 | -2857 | -2881 | -2898 |
| Stock wealth tax | -3592 | -3497 | -3453 | -3428 |
| Consumption tax | -2087 | -2842 | -3357 | -3732 |

## Cheapest system over theta (columns) and the same h (rows)

### a-model (0.476%): 259c comparators

| h \ theta | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0% | CGT0 | CGT0 | CGT0 | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Cons | Stock |
| 0.5% | CGT0 | CGT0 | CGT0 | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Cons | Stock |
| 1% | CGT0 | CGT0 | CGT0 | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Stock | Stock |
| 2% | CGT0 | CGT0 | CGT0 | CGT0 | CGT0 | Cons | Cons | Stock | Stock | Stock | Stock |
| 3.5% | CGT0 | CGT0 | CGT0 | CGT3 | CGT10 | Inc | Stock | Stock | Stock | Stock | Stock |
| 5% | WDT prog | WDT prog | WDT prog | WDT | Inc CF | Inc | Stock | Stock | Stock | Stock | Stock |

### a-model (0.476%): CGT with death uplift

| h \ theta | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0% | WDT prog | WDT prog | WDT prog | WDT prog | Cons | Cons | Cons | Cons | Cons | Cons | Stock |
| 0.5% | WDT prog | WDT prog | WDT prog | WDT prog | Cons | Cons | Cons | Cons | Cons | Cons | Stock |
| 1% | WDT prog | WDT prog | WDT prog | WDT prog | Cons | Cons | Cons | Cons | Cons | Stock | Stock |
| 2% | WDT prog | WDT prog | WDT prog | WDT prog | Cons | Cons | Cons | Stock | Stock | Stock | Stock |
| 3.5% | WDT prog | WDT prog | WDT prog | WDT prog | Up10 | Inc | Stock | Stock | Stock | Stock | Stock |
| 5% | WDT prog | WDT prog | WDT prog | WDT | Inc CF | Inc | Stock | Stock | Stock | Stock | Stock |

### a-council (0.764%): 259c comparators

| h \ theta | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0% | CGT0 | CGT0 | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Cons | Cons | Stock |
| 0.5% | CGT0 | CGT0 | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Cons | Stock | Stock |
| 1% | CGT0 | CGT0 | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Stock | Stock | Stock |
| 2% | CGT0 | CGT0 | CGT0 | CGT0 | Cons | Cons | Stock | Stock | Stock | Stock | Stock |
| 3.5% | CGT0 | CGT3 | WDT prog | Inc CF | Inc | Stock | Stock | Stock | Stock | Stock | Stock |
| 5% | WDT prog | WDT prog | Inc CF | Inc | Inc | Stock | Stock | Stock | Stock | Stock | Stock |

### a-council (0.764%): CGT with death uplift

| h \ theta | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0% | WDT prog | WDT prog | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Stock |
| 0.5% | WDT prog | WDT prog | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Stock | Stock |
| 1% | WDT prog | WDT prog | Cons | Cons | Cons | Cons | Cons | Cons | Stock | Stock | Stock |
| 2% | WDT prog | WDT prog | Cons | Cons | Cons | Cons | Stock | Stock | Stock | Stock | Stock |
| 3.5% | WDT prog | WDT prog | WDT prog | Inc CF | Inc | Stock | Stock | Stock | Stock | Stock | Stock |
| 5% | WDT prog | WDT prog | Inc CF | Inc | Inc | Stock | Stock | Stock | Stock | Stock | Stock |

### b-model (0.476%): 259c comparators

| h \ theta | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0% | CGT0 | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Cons | Cons | Cons | Stock |
| 0.5% | CGT0 | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Cons | Cons | Cons | Stock |
| 1% | CGT0 | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Cons | Cons | Stock | Stock |
| 2% | CGT0 | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Cons | Stock | Stock | Stock |
| 3.5% | CGT0 | CGT0 | CGT0 | CGT0 | Cons | Cons | Stock | Stock | Stock | Stock | Stock |
| 5% | CGT0 | CGT3 | CGT3 | CGT10 | Stock | Stock | Stock | Stock | Stock | Stock | Stock |

### b-model (0.476%): CGT with death uplift

| h \ theta | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0% | WDT prog | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Stock |
| 0.5% | WDT prog | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Stock |
| 1% | WDT prog | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Stock | Stock |
| 2% | WDT prog | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Stock | Stock | Stock |
| 3.5% | WDT prog | Cons | Cons | Cons | Cons | Cons | Stock | Stock | Stock | Stock | Stock |
| 5% | WDT prog | WDT prog | WDT prog | Inc | Stock | Stock | Stock | Stock | Stock | Stock | Stock |

### b-council (1.194%): 259c comparators

| h \ theta | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0% | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Stock |
| 0.5% | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Cons | Cons | Cons | Stock | Stock |
| 1% | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Cons | Cons | Stock | Stock | Stock |
| 2% | CGT0 | CGT0 | CGT0 | Cons | Cons | Cons | Stock | Stock | Stock | Stock | Stock |
| 3.5% | CGT0 | CGT0 | Cons | Stock | Stock | Stock | Stock | Stock | Stock | Stock | Stock |
| 5% | WDT prog | Inc | Stock | Stock | Stock | Stock | Stock | Stock | Stock | Stock | Stock |

### b-council (1.194%): CGT with death uplift

| h \ theta | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0% | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Stock |
| 0.5% | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Stock | Stock |
| 1% | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Cons | Stock | Stock | Stock |
| 2% | Cons | Cons | Cons | Cons | Cons | Cons | Stock | Stock | Stock | Stock | Stock |
| 3.5% | Cons | Cons | Cons | Stock | Stock | Stock | Stock | Stock | Stock | Stock | Stock |
| 5% | WDT prog | Inc | Stock | Stock | Stock | Stock | Stock | Stock | Stock | Stock | Stock |
