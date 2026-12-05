# 271c tables (20000 paths, B = 200, commit 0972aa9; gamma 2, certainty-equivalent wealth over 30 years against no tax, bp; model revenue level 0.476% of wealth a year; theta the price of risk as a share of the market price)

Check: receipts() equals wfr.simulate to 2.2e-16; the 259c `q` convention at theta 1, g11, 1x reproduces its flat WDT -2800, progressive -3059, income -1586, CGT deferral -2110, stock -1402, consumption -1413.

## Taxpayer cost with the state's risk priced (a): CEW bp [95% interval], revenue 1x the model level

### g0, 1x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -628 [-646, -612] | -734 [-754, -716] | -962 [-986, -940] | -1725 [-1760, -1692] |
| Progressive symmetric WDT | -562 [-578, -545] | -679 [-698, -660] | -935 [-959, -911] | -1782 [-1818, -1746] |
| Income tax, no offset | -1195 [-1199, -1190] | -1262 [-1267, -1257] | -1373 [-1378, -1368] | -1579 [-1585, -1573] |
| Income tax, carry-forward | -943 [-953, -935] | -1036 [-1046, -1027] | -1200 [-1212, -1190] | -1549 [-1563, -1536] |
| CGT, full deferral | -744 [-753, -734] | -845 [-855, -834] | -1041 [-1053, -1027] | -1547 [-1564, -1527] |
| CGT, 3% realised | -787 [-797, -778] | -888 [-898, -878] | -1079 [-1091, -1067] | -1546 [-1562, -1529] |
| Stock wealth tax | -1421 [-1421, -1421] | -1462 [-1462, -1462] | -1526 [-1526, -1526] | -1637 [-1637, -1636] |
| Consumption tax | -1219 [-1219, -1219] | -1291 [-1291, -1291] | -1409 [-1409, -1409] | -1631 [-1631, -1631] |
| Flat WDT, envelope | -900 [-910, -890] | -996 [-1007, -985] | -1170 [-1183, -1157] | -1551 [-1567, -1535] |
| CGT, 10% realised | -882 [-890, -874] | -978 [-988, -970] | -1153 [-1164, -1143] | -1538 [-1552, -1525] |

### g11, 1x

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
| Flat WDT, envelope | -1000 [-1008, -992] | -1208 [-1217, -1198] | -1639 [-1651, -1626] | -2858 [-2877, -2839] |
| CGT, 10% realised | -911 [-917, -904] | -1108 [-1115, -1099] | -1521 [-1532, -1510] | -2723 [-2741, -2704] |

### g21, 1x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -1012 [-1020, -1004] | -1318 [-1328, -1308] | -2064 [-2079, -2050] | -5817 [-5843, -5795] |
| Progressive symmetric WDT | -839 [-847, -831] | -1203 [-1215, -1192] | -2140 [-2158, -2123] | -5989 [-6015, -5967] |
| Income tax, no offset | -1204 [-1208, -1201] | -1436 [-1441, -1432] | -1868 [-1874, -1863] | -2866 [-2875, -2859] |
| Income tax, carry-forward | -1076 [-1083, -1069] | -1368 [-1377, -1360] | -2010 [-2022, -1999] | -4060 [-4079, -4042] |
| CGT, full deferral | -745 [-749, -741] | -977 [-983, -972] | -1555 [-1564, -1547] | -4469 [-4490, -4450] |
| CGT, 3% realised | -814 [-819, -810] | -1064 [-1070, -1058] | -1675 [-1685, -1666] | -4471 [-4494, -4452] |
| Stock wealth tax | -1402 [-1402, -1401] | -1548 [-1549, -1548] | -1789 [-1790, -1789] | -2246 [-2247, -2246] |
| Consumption tax | -909 [-909, -909] | -1091 [-1091, -1091] | -1436 [-1436, -1436] | -2282 [-2282, -2282] |
| Flat WDT, envelope | -1058 [-1066, -1051] | -1358 [-1367, -1349] | -2031 [-2044, -2019] | -4261 [-4283, -4242] |
| CGT, 10% realised | -917 [-923, -912] | -1188 [-1195, -1181] | -1814 [-1825, -1804] | -4024 [-4044, -4008] |

## Taxpayer cost with the state's risk priced (a): CEW bp [95% interval], revenue 2x the model level

### g0, 2x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -1606 [-1640, -1574] | -1901 [-1938, -1866] | -2535 [-2578, -2494] | out of reach |
| Progressive symmetric WDT | -1539 [-1572, -1506] | -1870 [-1907, -1833] | -2552 [-2594, -2510] | out of reach |
| Income tax, no offset | -2450 [-2458, -2441] | -2584 [-2593, -2575] | -2802 [-2811, -2792] | -3201 [-3211, -3190] |
| Income tax, carry-forward | -2045 [-2062, -2028] | -2249 [-2268, -2231] | -2610 [-2631, -2590] | -3372 [-3396, -3346] |
| CGT, full deferral | -1585 [-1602, -1564] | -1819 [-1838, -1796] | -2294 [-2317, -2268] | out of reach |
| CGT, 3% realised | -1688 [-1706, -1670] | -1923 [-1943, -1903] | -2388 [-2412, -2364] | out of reach |
| Stock wealth tax | -2852 [-2852, -2851] | -2932 [-2933, -2931] | -3057 [-3058, -3056] | -3272 [-3273, -3271] |
| Consumption tax | -2438 [-2438, -2438] | -2582 [-2582, -2582] | -2818 [-2818, -2818] | -3262 [-3262, -3262] |
| Flat WDT, envelope | -1990 [-2009, -1970] | -2207 [-2227, -2185] | -2595 [-2618, -2571] | -3428 [-3455, -3400] |
| CGT, 10% realised | -1904 [-1921, -1889] | -2121 [-2140, -2104] | out of reach | out of reach |

### g11, 2x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -1978 [-1998, -1957] | -2462 [-2486, -2437] | -3573 [-3602, -3542] | out of reach |
| Progressive symmetric WDT | -1796 [-1818, -1773] | -2375 [-2401, -2347] | -3645 [-3678, -3611] | out of reach |
| Income tax, no offset | -2470 [-2477, -2461] | -2773 [-2781, -2764] | -3297 [-3306, -3287] | -4347 [-4358, -4335] |
| Income tax, carry-forward | -2174 [-2187, -2156] | -2599 [-2615, -2579] | -3447 [-3467, -3422] | out of reach |
| CGT, full deferral | -1568 [-1580, -1555] | -1956 [-1971, -1940] | -2872 [-2893, -2851] | out of reach |
| CGT, 3% realised | -1691 [-1705, -1678] | -2101 [-2117, -2084] | -3045 [-3066, -3022] | out of reach |
| Stock wealth tax | -2845 [-2846, -2844] | -3033 [-3033, -3032] | -3332 [-3333, -3332] | -3867 [-3868, -3867] |
| Consumption tax | -2076 [-2076, -2076] | -2349 [-2349, -2349] | -2837 [-2837, -2837] | -3895 [-3895, -3895] |
| Flat WDT, envelope | -2145 [-2160, -2129] | -2587 [-2605, -2569] | -3481 [-3502, -3459] | out of reach |
| CGT, 10% realised | -1912 [-1925, -1898] | -2334 [-2349, -2317] | -3215 [-3234, -3194] | out of reach |

### g21, 2x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -2159 [-2174, -2144] | -2803 [-2822, -2786] | -4302 [-4326, -4280] | out of reach |
| Progressive symmetric WDT | -1871 [-1888, -1855] | -2663 [-2685, -2644] | -4441 [-4469, -4417] | out of reach |
| Income tax, no offset | -2483 [-2491, -2477] | -2948 [-2957, -2941] | -3786 [-3796, -3778] | -5561 [-5573, -5551] |
| Income tax, carry-forward | -2267 [-2281, -2255] | -2874 [-2889, -2859] | -4160 [-4180, -4142] | out of reach |
| CGT, full deferral | -1504 [-1512, -1495] | -1979 [-1989, -1968] | -3183 [-3199, -3167] | out of reach |
| CGT, 3% realised | -1657 [-1667, -1648] | -2174 [-2186, -2162] | -3462 [-3480, -3445] | out of reach |
| Stock wealth tax | -2839 [-2840, -2839] | -3135 [-3135, -3134] | -3615 [-3616, -3614] | -4504 [-4505, -4503] |
| Consumption tax | -1819 [-1819, -1819] | -2181 [-2181, -2181] | -2871 [-2871, -2871] | -4565 [-4565, -4565] |
| Flat WDT, envelope | -2242 [-2256, -2229] | -2866 [-2883, -2850] | -4203 [-4224, -4184] | out of reach |
| CGT, 10% realised | -1900 [-1912, -1890] | -2469 [-2483, -2457] | -3769 [-3789, -3754] | out of reach |

## Taxpayer cost with the state's risk priced (a): CEW bp [95% interval], revenue 3x the model level

### g0, 3x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -3029 [-3073, -2985] | out of reach | out of reach | out of reach |
| Progressive symmetric WDT | -3023 [-3068, -2979] | out of reach | out of reach | out of reach |
| Income tax, no offset | -3780 [-3793, -3769] | -3979 [-3992, -3967] | -4298 [-4311, -4286] | -4869 [-4883, -4856] |
| Income tax, carry-forward | -3366 [-3390, -3341] | -3708 [-3734, -3681] | out of reach | out of reach |
| CGT, full deferral | -2571 [-2597, -2544] | -3008 [-3037, -2977] | out of reach | out of reach |
| CGT, 3% realised | out of reach | out of reach | out of reach | out of reach |
| Stock wealth tax | -4295 [-4296, -4295] | -4413 [-4414, -4412] | -4596 [-4597, -4595] | -4907 [-4908, -4906] |
| Consumption tax | -3657 [-3657, -3657] | -3872 [-3872, -3872] | -4226 [-4226, -4226] | -4892 [-4892, -4892] |
| Flat WDT, envelope | -3330 [-3356, -3302] | -3690 [-3719, -3661] | out of reach | out of reach |
| CGT, 10% realised | out of reach | out of reach | out of reach | out of reach |

### g11, 3x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -3287 [-3316, -3258] | -4084 [-4115, -4051] | out of reach | out of reach |
| Progressive symmetric WDT | -3140 [-3171, -3107] | -4060 [-4094, -4025] | out of reach | out of reach |
| Income tax, no offset | -3828 [-3837, -3816] | -4281 [-4291, -4268] | -5040 [-5051, -5027] | -6460 [-6472, -6446] |
| Income tax, carry-forward | -3502 [-3522, -3477] | -4182 [-4205, -4154] | -5492 [-5519, -5461] | out of reach |
| CGT, full deferral | -2411 [-2429, -2393] | -3036 [-3057, -3014] | -4602 [-4629, -4572] | out of reach |
| CGT, 3% realised | -2634 [-2653, -2614] | -3310 [-3331, -3286] | out of reach | out of reach |
| Stock wealth tax | -4313 [-4314, -4312] | -4593 [-4594, -4592] | -5036 [-5036, -5035] | -5808 [-5809, -5807] |
| Consumption tax | -3114 [-3114, -3114] | -3523 [-3523, -3523] | -4255 [-4255, -4255] | -5842 [-5842, -5842] |
| Flat WDT, envelope | -3481 [-3503, -3459] | -4184 [-4207, -4160] | out of reach | out of reach |
| CGT, 10% realised | -3048 [-3067, -3028] | out of reach | out of reach | out of reach |

### g21, 3x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -3486 [-3508, -3466] | -4501 [-4526, -4479] | out of reach | out of reach |
| Progressive symmetric WDT | -3169 [-3193, -3147] | -4413 [-4440, -4389] | out of reach | out of reach |
| Income tax, no offset | -3866 [-3876, -3857] | -4565 [-4576, -4555] | -5769 [-5782, -5759] | out of reach |
| Income tax, carry-forward | -3619 [-3638, -3602] | -4568 [-4588, -4549] | -6457 [-6478, -6437] | out of reach |
| CGT, full deferral | -2279 [-2291, -2267] | -3012 [-3028, -2997] | -4935 [-4957, -4915] | out of reach |
| CGT, 3% realised | -2536 [-2550, -2523] | -3349 [-3367, -3332] | out of reach | out of reach |
| Stock wealth tax | -4329 [-4330, -4329] | -4777 [-4778, -4777] | -5498 [-5499, -5497] | -6780 [-6781, -6779] |
| Consumption tax | -2728 [-2728, -2728] | -3272 [-3272, -3272] | -4307 [-4307, -4307] | -6847 [-6847, -6847] |
| Flat WDT, envelope | -3597 [-3616, -3579] | -4570 [-4592, -4550] | -6485 [-6508, -6466] | out of reach |
| CGT, 10% realised | -2978 [-2995, -2965] | -3894 [-3913, -3878] | out of reach | out of reach |

## Taxpayer cost plus the reserve (a + b): CEW minus the cost of a reserve covering 95% of paths, running cost 20 bp (I-D8m central), bp, revenue 1x the model level

### g0, 1x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -745 | -866 | -1125 | -1974 |
| Progressive symmetric WDT | -676 | -811 | -1101 | -2040 |
| Income tax, no offset | -1247 | -1318 | -1433 | -1647 |
| Income tax, carry-forward | -1024 | -1124 | -1301 | -1674 |
| CGT, full deferral | -847 | -961 | -1182 | -1749 |
| CGT, 3% realised | -885 | -997 | -1209 | -1725 |
| Stock wealth tax | -1453 | -1495 | -1561 | -1674 |
| Consumption tax | -1277 | -1352 | -1475 | -1708 |
| Flat WDT, envelope | -983 | -1087 | -1275 | -1685 |
| CGT, 10% realised | -966 | -1072 | -1261 | -1677 |

### g11, 1x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -970 | -1202 | -1744 | -4142 |
| Progressive symmetric WDT | -851 | -1124 | -1778 | -4369 |
| Income tax, no offset | -1245 | -1403 | -1680 | -2260 |
| Income tax, carry-forward | -1084 | -1296 | -1724 | -2878 |
| CGT, full deferral | -847 | -1049 | -1513 | -3282 |
| CGT, 3% realised | -895 | -1103 | -1568 | -3203 |
| Stock wealth tax | -1439 | -1536 | -1690 | -1971 |
| Consumption tax | -1086 | -1229 | -1484 | -2038 |
| Flat WDT, envelope | -1062 | -1282 | -1736 | -3011 |
| CGT, 10% realised | -977 | -1187 | -1627 | -2896 |

### g21, 1x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -1065 | -1384 | -2162 | -6015 |
| Progressive symmetric WDT | -899 | -1286 | -2268 | -6195 |
| Income tax, no offset | -1242 | -1481 | -1925 | -2949 |
| Income tax, carry-forward | -1125 | -1429 | -2096 | -4208 |
| CGT, full deferral | -805 | -1056 | -1680 | -4811 |
| CGT, 3% realised | -872 | -1139 | -1792 | -4756 |
| Stock wealth tax | -1427 | -1577 | -1822 | -2286 |
| Consumption tax | -952 | -1142 | -1503 | -2389 |
| Flat WDT, envelope | -1108 | -1421 | -2120 | -4417 |
| CGT, 10% realised | -971 | -1256 | -1915 | -4216 |

## Taxpayer cost plus the reserve (a + b): CEW minus the cost of a reserve covering 95% of paths, running cost 20 bp (I-D8m central), bp, revenue 2x the model level

### g0, 2x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -1843 | -2167 | -2860 | out of reach |
| Progressive symmetric WDT | -1773 | -2136 | -2878 | out of reach |
| Income tax, no offset | -2551 | -2691 | -2916 | -3328 |
| Income tax, carry-forward | -2203 | -2421 | -2804 | -3606 |
| CGT, full deferral | -1791 | -2051 | -2576 | out of reach |
| CGT, 3% realised | -1882 | -2139 | -2645 | out of reach |
| Stock wealth tax | -2915 | -2997 | -3125 | -3345 |
| Consumption tax | -2553 | -2703 | -2951 | -3416 |
| Flat WDT, envelope | -2155 | -2385 | -2797 | -3674 |
| CGT, 10% realised | -2070 | -2301 | out of reach | out of reach |

### g11, 2x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -2116 | -2626 | -3787 | out of reach |
| Progressive symmetric WDT | -1944 | -2553 | -3875 | out of reach |
| Income tax, no offset | -2555 | -2868 | -3405 | -4481 |
| Income tax, carry-forward | -2294 | -2739 | -3620 | out of reach |
| CGT, full deferral | -1728 | -2153 | -3154 | out of reach |
| CGT, 3% realised | -1841 | -2283 | -3298 | out of reach |
| Stock wealth tax | -2901 | -3093 | -3397 | -3942 |
| Consumption tax | -2172 | -2458 | -2969 | -4076 |
| Flat WDT, envelope | -2266 | -2729 | -3657 | out of reach |
| CGT, 10% realised | -2041 | -2487 | -3411 | out of reach |

### g21, 2x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -2260 | -2928 | -4469 | out of reach |
| Progressive symmetric WDT | -1987 | -2811 | -4634 | out of reach |
| Income tax, no offset | -2557 | -3033 | -3889 | -5692 |
| Income tax, carry-forward | -2362 | -2989 | -4310 | out of reach |
| CGT, full deferral | -1624 | -2136 | -3432 | out of reach |
| CGT, 3% realised | -1772 | -2323 | -3690 | out of reach |
| Stock wealth tax | -2890 | -3190 | -3678 | -4581 |
| Consumption tax | -1903 | -2283 | -3005 | -4777 |
| Flat WDT, envelope | -2339 | -2983 | -4357 | out of reach |
| CGT, 10% realised | -2005 | -2601 | -3953 | out of reach |

## Taxpayer cost plus the reserve (a + b): CEW minus the cost of a reserve covering 95% of paths, running cost 20 bp (I-D8m central), bp, revenue 3x the model level

### g0, 3x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -3395 | out of reach | out of reach | out of reach |
| Progressive symmetric WDT | -3389 | out of reach | out of reach | out of reach |
| Income tax, no offset | -3926 | -4131 | -4459 | -5045 |
| Income tax, carry-forward | -3600 | -3959 | out of reach | out of reach |
| CGT, full deferral | -2880 | -3356 | out of reach | out of reach |
| CGT, 3% realised | out of reach | out of reach | out of reach | out of reach |
| Stock wealth tax | -4389 | -4509 | -4695 | -5012 |
| Consumption tax | -3830 | -4055 | -4426 | -5124 |
| Flat WDT, envelope | -3571 | -3949 | out of reach | out of reach |
| CGT, 10% realised | out of reach | out of reach | out of reach | out of reach |

### g11, 3x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -3490 | -4319 | out of reach | out of reach |
| Progressive symmetric WDT | -3351 | -4304 | out of reach | out of reach |
| Income tax, no offset | -3950 | -4413 | -5187 | -6626 |
| Income tax, carry-forward | -3677 | -4380 | -5725 | out of reach |
| CGT, full deferral | -2651 | -3332 | -5025 | out of reach |
| CGT, 3% realised | -2858 | -3581 | out of reach | out of reach |
| Stock wealth tax | -4396 | -4680 | -5130 | -5914 |
| Consumption tax | -3259 | -3688 | -4453 | -6114 |
| Flat WDT, envelope | -3657 | -4383 | out of reach | out of reach |
| CGT, 10% realised | -3237 | out of reach | out of reach | out of reach |

### g21, 3x

| system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|
| Flat symmetric WDT | -3633 | -4674 | out of reach | out of reach |
| Progressive symmetric WDT | -3333 | -4605 | out of reach | out of reach |
| Income tax, no offset | -3970 | -4682 | -5902 | out of reach |
| Income tax, carry-forward | -3756 | -4727 | -6644 | out of reach |
| CGT, full deferral | -2459 | -3248 | -5309 | out of reach |
| CGT, 3% realised | -2708 | -3571 | out of reach | out of reach |
| Stock wealth tax | -4404 | -4858 | -5588 | -6885 |
| Consumption tax | -2855 | -3425 | -4508 | -7166 |
| Flat WDT, envelope | -3736 | -4732 | -6676 | out of reach |
| CGT, 10% realised | -3132 | -4082 | out of reach | out of reach |

## Gap to the flat WDT with its 95% interval (CEW bp; positive: the system is cheaper than flat WDT)

| case | x | system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |
|---|---|---|---|---|---|---|
| g0 | 1 | Progressive symmetric WDT | +67 [+63, +70] | +55 [+51, +59] | +27 [+23, +31] | -57 [-61, -53] |
| g0 | 1 | Income tax, carry-forward | -315 [-325, -306] | -302 [-313, -291] | -238 [-252, -225] | +176 [+157, +199] |
| g0 | 1 | CGT, 3% realised | -159 [-169, -149] | -153 [-165, -143] | -117 [-131, -104] | +179 [+160, +198] |
| g0 | 1 | Stock wealth tax | -793 [-809, -775] | -727 [-746, -708] | -564 [-587, -540] | +89 [+55, +124] |
| g0 | 1 | Consumption tax | -591 [-607, -573] | -556 [-575, -537] | -447 [-469, -423] | +94 [+61, +129] |
| g11 | 1 | Progressive symmetric WDT | +125 [+123, +127] | +89 [+87, +91] | -12 [-16, -9] | -210 [-213, -207] |
| g11 | 1 | Income tax, carry-forward | -122 [-126, -118] | -106 [-110, -101] | -3 [-9, +5] | +1181 [+1169, +1195] |
| g11 | 1 | CGT, 3% realised | +80 [+75, +84] | +106 [+101, +111] | +188 [+180, +194] | +958 [+946, +968] |
| g11 | 1 | Stock wealth tax | -511 [-522, -500] | -388 [-401, -375] | -30 [-48, -12] | +1983 [+1950, +2014] |
| g11 | 1 | Consumption tax | -138 [-149, -127] | -57 [-71, -45] | +209 [+191, +226] | +1967 [+1935, +1998] |
| g21 | 1 | Progressive symmetric WDT | +173 [+172, +175] | +115 [+112, +117] | -75 [-80, -72] | -172 [-173, -171] |
| g21 | 1 | Income tax, carry-forward | -64 [-66, -61] | -50 [-53, -47] | +54 [+50, +59] | +1757 [+1750, +1764] |
| g21 | 1 | CGT, 3% realised | +198 [+195, +201] | +254 [+250, +258] | +389 [+384, +394] | +1346 [+1341, +1352] |
| g21 | 1 | Stock wealth tax | -389 [-398, -381] | -230 [-241, -220] | +275 [+260, +290] | +3571 [+3549, +3598] |
| g21 | 1 | Consumption tax | +103 [+95, +111] | +227 [+218, +238] | +629 [+615, +644] | +3535 [+3513, +3561] |

## Cheapest system by price of risk (CEW alone), as ranges of theta on the grid (a reserve in a); `-` = none can raise the revenue

| case | x | cheapest, CEW alone | cheapest, with the reserve |
|---|---|---|---|
| g0 | 1 | Progressive symmetric WDT 0 to 0.6; Flat symmetric WDT 0.7 to 0.7; CGT, full deferral 0.8 to 0.9; CGT, 10% realised 1 to 1 | Progressive symmetric WDT 0 to 0.6; CGT, full deferral 0.7 to 0.8; CGT, 10% realised 0.9 to 0.9; Income tax, no offset 1 to 1 |
| g0 | 2 | Progressive symmetric WDT 0 to 0.1; CGT, full deferral 0.2 to 0.8; Income tax, no offset 0.9 to 1 | Progressive symmetric WDT 0 to 0; CGT, full deferral 0.1 to 0.7; Income tax, no offset 0.8 to 1 |
| g0 | 3 | CGT, full deferral 0 to 0.3; Income tax, carry-forward 0.4 to 0.4; Consumption tax 0.5 to 0.9; Income tax, no offset 1 to 1 | CGT, full deferral 0 to 0.3; Consumption tax 0.4 to 0.6; Income tax, no offset 0.7 to 0.9; Stock wealth tax 1 to 1 |
| g11 | 1 | CGT, full deferral 0 to 0.5; Consumption tax 0.6 to 0.9; Stock wealth tax 1 to 1 | CGT, full deferral 0 to 0.4; Consumption tax 0.5 to 0.9; Stock wealth tax 1 to 1 |
| g11 | 2 | CGT, full deferral 0 to 0.4; Consumption tax 0.5 to 0.9; Stock wealth tax 1 to 1 | CGT, full deferral 0 to 0.4; Consumption tax 0.5 to 0.9; Stock wealth tax 1 to 1 |
| g11 | 3 | CGT, full deferral 0 to 0.4; Consumption tax 0.5 to 0.9; Stock wealth tax 1 to 1 | CGT, full deferral 0 to 0.3; Consumption tax 0.4 to 0.9; Stock wealth tax 1 to 1 |
| g21 | 1 | CGT, full deferral 0 to 0.3; Consumption tax 0.4 to 0.9; Stock wealth tax 1 to 1 | CGT, full deferral 0 to 0.3; Consumption tax 0.4 to 0.9; Stock wealth tax 1 to 1 |
| g21 | 2 | CGT, full deferral 0 to 0.3; Consumption tax 0.4 to 0.9; Stock wealth tax 1 to 1 | CGT, full deferral 0 to 0.3; Consumption tax 0.4 to 0.9; Stock wealth tax 1 to 1 |
| g21 | 3 | CGT, full deferral 0 to 0.3; Consumption tax 0.4 to 0.9; Stock wealth tax 1 to 1 | CGT, full deferral 0 to 0.2; Consumption tax 0.3 to 0.9; Stock wealth tax 1 to 1 |

## Rank at each price of risk: cheapest system for the taxpayer (CEW alone; with the reserve in brackets)

| case | x | theta 0 | theta 0.1 | theta 0.2 | theta 0.3 | theta 0.4 | theta 0.5 | theta 0.6 | theta 0.7 | theta 0.8 | theta 0.9 | theta 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| g0 | 1 | Progressive symmetric WDT (Progressive symmetric WDT) | Progressive symmetric WDT (Progressive symmetric WDT) | Progressive symmetric WDT (Progressive symmetric WDT) | Progressive symmetric WDT (Progressive symmetric WDT) | Progressive symmetric WDT (Progressive symmetric WDT) | Progressive symmetric WDT (Progressive symmetric WDT) | Progressive symmetric WDT (Progressive symmetric WDT) | Flat symmetric WDT (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, 10% realised) | CGT, 10% realised (Income tax, no offset) |
| g0 | 2 | Progressive symmetric WDT (Progressive symmetric WDT) | Progressive symmetric WDT (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (Income tax, no offset) | Income tax, no offset (Income tax, no offset) | Income tax, no offset (Income tax, no offset) |
| g0 | 3 | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | Income tax, carry-forward (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Income tax, no offset) | Consumption tax (Income tax, no offset) | Consumption tax (Income tax, no offset) | Income tax, no offset (Stock wealth tax) |
| g11 | 1 | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Stock wealth tax (Stock wealth tax) |
| g11 | 2 | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Stock wealth tax (Stock wealth tax) |
| g11 | 3 | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Stock wealth tax (Stock wealth tax) |
| g21 | 1 | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Stock wealth tax (Stock wealth tax) |
| g21 | 2 | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Stock wealth tax (Stock wealth tax) |
| g21 | 3 | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (CGT, full deferral) | CGT, full deferral (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Consumption tax (Consumption tax) | Stock wealth tax (Stock wealth tax) |

## Flip price: the flat WDT against each system, over theta 0 to 1 (leads = cheaper at theta 0; flip = the theta at which the lead changes, linear interpolation; 'none' = no change while both can raise the revenue; 'to x' = the last theta at which both can)

| case | x | vs | leads at 0 | flip, CEW alone | flip, with reserve |
|---|---|---|---|---|---|
| g0 | 1 | Progressive symmetric WDT | no | 0.692 | 0.655 |
| g0 | 1 | Income tax, carry-forward | yes | 0.865 | 0.771 |
| g0 | 1 | CGT, 3% realised | yes | 0.801 | 0.718 |
| g0 | 1 | Stock wealth tax | yes | 0.955 | 0.853 |
| g0 | 1 | Consumption tax | yes | 0.945 | 0.85 |
| g0 | 2 | Progressive symmetric WDT | no | 0.371 | 0.367 |
| g0 | 2 | Income tax, carry-forward | yes | 0.551 | 0.456 |
| g0 | 2 | CGT, 3% realised | yes | 0.251 | 0.126 |
| g0 | 2 | Stock wealth tax | yes | 0.698 | 0.601 |
| g0 | 2 | Consumption tax | yes | 0.634 | 0.541 |
| g0 | 3 | Progressive symmetric WDT | no | none to 0 | none to 0 |
| g0 | 3 | Income tax, carry-forward | yes | none to 0 | none to 0 |
| g0 | 3 | CGT, 3% realised | out of reach | out of reach | out of reach |
| g0 | 3 | Stock wealth tax | yes | none to 0 | none to 0 |
| g0 | 3 | Consumption tax | yes | none to 0 | none to 0 |
| g11 | 1 | Progressive symmetric WDT | no | 0.47 | 0.426 |
| g11 | 1 | Income tax, carry-forward | yes | 0.504 | 0.463 |
| g11 | 1 | CGT, 3% realised | no | none | none |
| g11 | 1 | Stock wealth tax | yes | 0.515 | 0.467 |
| g11 | 1 | Consumption tax | yes | 0.29 | 0.239 |
| g11 | 2 | Progressive symmetric WDT | no | 0.355 | 0.325 |
| g11 | 2 | Income tax, carry-forward | yes | 0.397 | 0.359 |
| g11 | 2 | CGT, 3% realised | no | none to 0.6 | none to 0.6 |
| g11 | 2 | Stock wealth tax | yes | 0.428 | 0.387 |
| g11 | 2 | Consumption tax | yes | 0.106 | 0.059 |
| g11 | 3 | Progressive symmetric WDT | no | 0.268 | 0.246 |
| g11 | 3 | Income tax, carry-forward | yes | 0.3 | 0.259 |
| g11 | 3 | CGT, 3% realised | no | none to 0.3 | none to 0.3 |
| g11 | 3 | Stock wealth tax | yes | 0.338 | 0.299 |
| g11 | 3 | Consumption tax | no | none to 0.4 | none to 0.4 |
| g21 | 1 | Progressive symmetric WDT | no | 0.405 | 0.369 |
| g21 | 1 | Income tax, carry-forward | yes | 0.4 | 0.373 |
| g21 | 1 | CGT, 3% realised | no | none | none |
| g21 | 1 | Stock wealth tax | yes | 0.366 | 0.336 |
| g21 | 1 | Consumption tax | no | none | none |
| g21 | 2 | Progressive symmetric WDT | no | 0.344 | 0.317 |
| g21 | 2 | Income tax, carry-forward | yes | 0.344 | 0.325 |
| g21 | 2 | CGT, 3% realised | no | none to 0.6 | none to 0.6 |
| g21 | 2 | Stock wealth tax | yes | 0.322 | 0.297 |
| g21 | 2 | Consumption tax | no | none to 0.7 | none to 0.7 |
| g21 | 3 | Progressive symmetric WDT | no | 0.296 | 0.278 |
| g21 | 3 | Income tax, carry-forward | yes | 0.308 | 0.286 |
| g21 | 3 | CGT, 3% realised | no | none to 0.4 | none to 0.4 |
| g21 | 3 | Stock wealth tax | yes | 0.27 | 0.246 |
| g21 | 3 | Consumption tax | no | none to 0.4 | none to 0.4 |

## Reserve sizes (95% and 99% of paths, per unit of wealth, percent of W0) and the receipts' risk, g11, 1x, at theta 0 (the rate is the 259c rate)

| system | rate | B95 % | B99 % | cost of B95 at 5 / 20 / 55 bp, bp | sd/mean of PV receipts | share of paths with net outflow |
|---|---|---|---|---|---|---|
| Flat symmetric WDT | 16.40% | 21.1 | 25.8 | 18 / 70 / 193 | 0.69 | 2.6% |
| Progressive symmetric WDT | 97.05% | 22.8 | 25.8 | 19 / 76 / 208 | 0.91 | 3.8% |
| Income tax, no offset | 10.23% | 13.3 | 16.1 | 11 / 44 / 122 | 0.44 | 0.0% |
| Income tax, carry-forward | 14.96% | 18.5 | 21.7 | 15 / 62 / 169 | 0.62 | 0.0% |
| CGT, full deferral | 17.13% | 24.1 | 26.2 | 20 / 80 / 220 | 0.74 | 0.0% |
| CGT, 3% realised | 17.67% | 22.5 | 25.1 | 19 / 75 / 206 | 0.72 | 0.0% |
| Stock wealth tax | 0.51% | 8.6 | 10.8 | 7 / 29 / 79 | 0.27 | 0.0% |
| Consumption tax | 10.38% | 14.5 | 17.6 | 12 / 48 / 133 | 0.45 | 0.0% |
| Flat WDT, envelope | 15.65% | 18.8 | 21.9 | 16 / 63 / 172 | 0.63 | 0.0% |
| CGT, 10% realised | 17.84% | 19.9 | 22.8 | 17 / 66 / 182 | 0.68 | 0.0% |
