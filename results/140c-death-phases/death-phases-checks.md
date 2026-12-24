### Reproduction check: 6 phases against 140c (`f1_safe_constant_path.csv`), constant path, safe fund

| point | schedule | quantity | this script | 140c stored |  |
|---|---|---|---|---|---|
| median_mid | tm70_k1_r050 | fill year | 7 | 7 | equal |
| median_mid | tm70_k1_r050 | end of short window | 17 | 17 | equal |
| median_mid | tm70_k1_r050 | first year relief < M1d | 13 | 13 | equal |
| median_mid | tm70_k1_r050 | P3 to end of short window | 1.84 | 1.84 | equal |
| median_mid | tm70_k1_r050 | P3 100 y | 43.04 | 43.04 | equal |
| median_mid | tm50_k1_r050 | fill year | 7 | 7 | equal |
| median_mid | tm50_k1_r050 | end of short window | 17 | 17 | equal |
| median_mid | tm50_k1_r050 | first year relief < M1d | 13 | 13 | equal |
| median_mid | tm50_k1_r050 | P3 to end of short window | 2.03 | 2.03 | equal |
| median_mid | tm50_k1_r050 | P3 100 y | 43.08 | 43.08 | equal |
| median_low | tm70_k1_r050 | fill year | 7 | 7 | equal |
| median_low | tm70_k1_r050 | end of short window | 17 | 17 | equal |
| median_low | tm70_k1_r050 | first year relief < M1d | 13 | 13 | equal |
| median_low | tm70_k1_r050 | P3 to end of short window | 3.63 | 3.63 | equal |
| median_low | tm70_k1_r050 | P3 100 y | 99.00 | 99.00 | equal |
| median_low | tm50_k1_r050 | fill year | 7 | 7 | equal |
| median_low | tm50_k1_r050 | end of short window | 17 | 17 | equal |
| median_low | tm50_k1_r050 | first year relief < M1d | 13 | 13 | equal |
| median_low | tm50_k1_r050 | P3 to end of short window | 3.91 | 3.91 | equal |
| median_low | tm50_k1_r050 | P3 100 y | 97.93 | 97.93 | equal |

### Reproduction check: legacy arm, 6 phases, against 083c (`results/083c-f1-diagnostic/f1-diagnostic-report.md`, item 4 and the F1 tables), constant path

| arm | schedule | quantity | this script | 083c report |  |
|---|---|---|---|---|---|
| legacy | tm70_k1_r050 | fill year | 6 | 6 | equal |
| legacy | tm70_k1_r050 | first year relief < M1d | 13 | 13 | equal |
| legacy | tm70_k1_r050 | P3 100 y | 83.74 | 83.74 | equal |
| legacy | tm70_k1_r050 | P3 to end of short window | 2.66 | 2.66 | equal |
| legacy | tm50_k1_r050 | fill year | 6 | 6 | equal |
| legacy | tm50_k1_r050 | first year relief < M1d | 13 | 13 | equal |
| legacy | tm50_k1_r050 | P3 100 y | 81.45 | 81.45 | equal |
| legacy | tm50_k1_r050 | P3 to end of short window | 2.79 | 2.79 | equal |

All equal.
