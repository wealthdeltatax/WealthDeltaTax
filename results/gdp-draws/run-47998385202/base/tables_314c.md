# 314c study (i): the council base cell, constant against history

Seeds [20261118, 20261119, 20261120], 200 paths each, pooled; the same returns in both modes (GDP is the only change). Time = years from the start to 100% of the group (median over paths that get there); never = share of paths that do not.

| situation | GDP | x | six median | six never | nine median | nine never | fund fail | political fail | refund promise broken | severity median | severity max |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| a | constant | 18.6 | 46.0 | 2% | 93.0 | 94% | 33.8% | 26.8% | 33.8% | 0.00 | 6.36 |
| a | history | 18.6 | 45.0 | 1% | 93.0 | 93% | 30.8% | 22.8% | 30.8% | 0.00 | 22.40 |
| b | constant | 39.8 | 22.0 | 0% | 49.0 | 10% | 9.0% | 24.7% | 9.0% | 0.00 | 0.02 |
| b | history | 39.8 | 22.0 | 0% | 49.0 | 7% | 11.2% | 18.7% | 11.2% | 0.00 | 15.61 |

Severity is `refund_total` of out_revenue._severity (310c), over failing paths.
