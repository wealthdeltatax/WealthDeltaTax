# 313c: the refund promise for the whole life of the system

run commit eebc4430, brief 313c, paths 1000 per seed, seeds [20261118, 20261125, 20261201], 300 years, c in [0.0, 0.5, 1.0, 1.5, 2.0], reference fall 0.3, jobs 216, skipped 0.

The smallest c with no unpaid refund in any year of the horizon (`none`: no c of the grid holds in some seed). c = 0 is today's rule.

| sit | scenario | cost rule | levy | path | opening seed % GDP | per seed | pooled |
|---|---|---|---|---|---:|---|---|
| a | none | g100 | N1 | fixed | 0.25 | none, none, none | none |
| a | none | g100 | N2 | fixed | 0.25 | none, none, none | none |
| a | none | g100 | N3 | fixed | 0.25 | none, none, none | none |
| a | none | g100 | constant | fixed | 0.00 | none, none, none | none |
| a | none | g50 | N1 | fixed | 0.25 | none, none, none | none |
| a | none | g50 | N2 | fixed | 0.25 | none, none, none | none |
| a | none | g50 | N3 | fixed | 0.25 | none, none, none | none |
| a | none | g50 | constant | fixed | 0.00 | none, none, none | none |
| a | A1 | own | N1 | fixed | 0.25 | none, none, none | none |
| a | A2 | own | N1 | fixed | 0.25 | none, none, none | none |
| a | A3 | own | N1 | fixed | 0.25 | none, none, none | none |
| a | A4 | own | N1 | fixed | 0.25 | none, none, none | none |
| a | none | own | N1 | fixed | 0.25 | none, none, none | none |
| a | none | own | N1 | w10m_n100_log_linear | 0.25 | none, none, none | none |
| a | none | own | N1 | w1m_n20_log_linear | 0.25 | none, none, none | none |
| a | A1 | own | N2 | fixed | 0.25 | none, none, none | none |
| a | A2 | own | N2 | fixed | 0.25 | none, none, none | none |
| a | A3 | own | N2 | fixed | 0.25 | none, none, none | none |
| a | A4 | own | N2 | fixed | 0.25 | none, none, none | none |
| a | none | own | N2 | fixed | 0.25 | none, none, none | none |
| a | none | own | N2 | w10m_n100_log_linear | 0.25 | none, none, none | none |
| a | none | own | N2 | w1m_n20_log_linear | 0.25 | none, none, none | none |
| a | A1 | own | N3 | fixed | 0.25 | none, none, none | none |
| a | A2 | own | N3 | fixed | 0.25 | none, none, none | none |
| a | A3 | own | N3 | fixed | 0.25 | none, none, none | none |
| a | A4 | own | N3 | fixed | 0.25 | none, none, none | none |
| a | none | own | N3 | fixed | 0.25 | none, none, none | none |
| a | none | own | N3 | w10m_n100_log_linear | 0.25 | none, none, none | none |
| a | none | own | N3 | w1m_n20_log_linear | 0.25 | none, none, none | none |
| a | A1 | own | constant | fixed | 0.00 | none, none, none | none |
| a | A2 | own | constant | fixed | 0.00 | none, none, none | none |
| a | A3 | own | constant | fixed | 0.00 | none, none, none | none |
| a | A4 | own | constant | fixed | 0.00 | none, none, none | none |
| a | none | own | constant | fixed | 0.00 | none, none, none | none |
| a | none | own | constant | w10m_n100_log_linear | 0.00 | none, none, none | none |
| a | none | own | constant | w1m_n20_log_linear | 0.00 | none, none, none | none |
| b | none | g100 | N1 | fixed | 2.00 | none, none, none | none |
| b | none | g100 | N2 | fixed | 2.00 | 0.0, none, none | none |
| b | none | g100 | N3 | fixed | 2.00 | 0.0, none, 0.0 | none |
| b | none | g100 | constant | fixed | 0.00 | 0.0, none, 0.0 | none |
| b | none | g50 | N1 | fixed | 2.00 | none, none, none | none |
| b | none | g50 | N2 | fixed | 2.00 | 0.0, none, none | none |
| b | none | g50 | N3 | fixed | 2.00 | 0.0, none, 0.0 | none |
| b | none | g50 | constant | fixed | 0.00 | 0.0, none, 0.0 | none |
| b | A1 | own | N1 | fixed | 2.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | A2 | own | N1 | fixed | 2.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | A3 | own | N1 | fixed | 2.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | A4 | own | N1 | fixed | 2.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | none | own | N1 | fixed | 2.00 | none, none, none | none |
| b | none | own | N1 | w10m_n100_log_linear | 0.50 | 0.0, none, none | none |
| b | none | own | N1 | w1m_n20_log_linear | 0.50 | none, none, none | none |
| b | A1 | own | N2 | fixed | 2.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | A2 | own | N2 | fixed | 2.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | A3 | own | N2 | fixed | 2.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | A4 | own | N2 | fixed | 2.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | none | own | N2 | fixed | 2.00 | 0.0, none, none | none |
| b | none | own | N2 | w10m_n100_log_linear | 0.50 | 0.0, none, none | none |
| b | none | own | N2 | w1m_n20_log_linear | 0.50 | 0.0, none, none | none |
| b | A1 | own | N3 | fixed | 2.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | A2 | own | N3 | fixed | 2.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | A3 | own | N3 | fixed | 2.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | A4 | own | N3 | fixed | 2.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | none | own | N3 | fixed | 2.00 | 0.0, none, 0.0 | none |
| b | none | own | N3 | w10m_n100_log_linear | 0.50 | 0.0, none, 0.0 | none |
| b | none | own | N3 | w1m_n20_log_linear | 0.50 | 0.0, 0.0, 0.0 | 0.0 |
| b | A1 | own | constant | fixed | 0.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | A2 | own | constant | fixed | 0.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | A3 | own | constant | fixed | 0.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | A4 | own | constant | fixed | 0.00 | 0.0, 0.0, 0.0 | 0.0 |
| b | none | own | constant | fixed | 0.00 | 0.0, none, 0.0 | none |
| b | none | own | constant | w10m_n100_log_linear | 0.00 | 0.0, none, 0.0 | none |
| b | none | own | constant | w1m_n20_log_linear | 0.00 | 0.0, 0.0, 0.0 | 0.0 |

## What the rule costs at the pooled c, against c = 0 (cells where c = 0 does not hold and some c does)
Years to replace the six / the nine from the start year, median over the paths that finish (mean of the seeds); never = share of paths unfinished at the horizon (%); reserve = S + L as % of GDP (median path mean); paused = median paused years; political = paths with a political failure (of all seeds).

| sit | scenario | cost rule | levy | path | c | six c=0 | six c | delay six | nine c=0 | nine c | delay nine | never six 0 / c | never nine 0 / c | reserve 0 / c | paused 0 / c | political 0 / c |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---|

## Residual failures with 310c's severity (paths with a refund unpaid in any year; total, peak, share of the amount due and longest run: median / maximum over the failing paths, over the seeds)
Shown at c = 0 and, for a cell no c holds in, at the largest c tried; a cell where the pooled c holds has no residual at that c.

| sit | scenario | cost rule | levy | path | c | paths failing (of all seeds) | first failing years | total % GDP | peak % GDP | peak share of due % | longest run |
|---|---|---|---|---|---:|---:|---|---|---|---|---|
| a | none | g100 | N1 | fixed | 0.0 | 790 of 3000 | 69, 75, 78, 78, 80 | 5.2 / 62.8 | 3.6 / 28.3 | 100.0 / 100.0 | 3.0 / 25.0 |
| a | none | g100 | N1 | fixed | 2.0 | 786 of 3000 | 69, 75, 78, 78, 80 | 5.2 / 62.8 | 3.6 / 28.3 | 100.0 / 100.0 | 3.0 / 25.0 |
| a | none | g100 | N2 | fixed | 0.0 | 631 of 3000 | 79, 84, 87, 89, 90 | 5.1 / 48.5 | 3.4 / 39.3 | 100.0 / 100.0 | 3.0 / 22.0 |
| a | none | g100 | N2 | fixed | 2.0 | 630 of 3000 | 79, 84, 87, 89, 90 | 4.7 / 48.5 | 3.4 / 39.3 | 100.0 / 100.0 | 3.0 / 22.0 |
| a | none | g100 | N3 | fixed | 0.0 | 628 of 3000 | 69, 78, 80, 81, 82 | 4.6 / 45.8 | 3.3 / 28.9 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | none | g100 | N3 | fixed | 2.0 | 626 of 3000 | 69, 78, 80, 81, 82 | 4.4 / 45.8 | 3.3 / 26.4 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | none | g100 | constant | fixed | 0.0 | 267 of 3000 | 80, 94, 97, 103, 104 | 3.1 / 38.6 | 2.3 / 30.2 | 35.6 / 100.0 | 1.0 / 9.0 |
| a | none | g100 | constant | fixed | 2.0 | 265 of 3000 | 80, 94, 97, 103, 104 | 3.2 / 38.6 | 2.4 / 30.2 | 37.9 / 100.0 | 1.0 / 9.0 |
| a | none | g50 | N1 | fixed | 0.0 | 790 of 3000 | 69, 75, 78, 78, 80 | 5.2 / 62.8 | 3.6 / 28.3 | 100.0 / 100.0 | 3.0 / 25.0 |
| a | none | g50 | N1 | fixed | 2.0 | 786 of 3000 | 69, 75, 78, 78, 80 | 5.2 / 62.8 | 3.6 / 28.3 | 100.0 / 100.0 | 3.0 / 25.0 |
| a | none | g50 | N2 | fixed | 0.0 | 631 of 3000 | 79, 84, 87, 89, 90 | 5.1 / 48.5 | 3.4 / 39.3 | 100.0 / 100.0 | 3.0 / 22.0 |
| a | none | g50 | N2 | fixed | 2.0 | 630 of 3000 | 79, 84, 87, 89, 90 | 4.7 / 48.5 | 3.4 / 39.3 | 100.0 / 100.0 | 3.0 / 22.0 |
| a | none | g50 | N3 | fixed | 0.0 | 628 of 3000 | 69, 78, 80, 81, 82 | 4.6 / 45.8 | 3.3 / 28.9 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | none | g50 | N3 | fixed | 2.0 | 626 of 3000 | 69, 78, 80, 81, 82 | 4.4 / 45.8 | 3.3 / 26.4 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | none | g50 | constant | fixed | 0.0 | 267 of 3000 | 80, 94, 97, 103, 104 | 3.1 / 38.6 | 2.3 / 30.2 | 35.6 / 100.0 | 1.0 / 9.0 |
| a | none | g50 | constant | fixed | 2.0 | 265 of 3000 | 80, 94, 97, 103, 104 | 3.2 / 38.6 | 2.4 / 30.2 | 37.9 / 100.0 | 1.0 / 9.0 |
| a | A1 | own | N1 | fixed | 0.0 | 359 of 3000 | 118, 122, 123, 125, 126 | 4.2 / 47.1 | 2.9 / 22.6 | 100.0 / 100.0 | 3.0 / 16.0 |
| a | A1 | own | N1 | fixed | 2.0 | 358 of 3000 | 118, 122, 123, 125, 126 | 4.3 / 47.1 | 3.0 / 22.6 | 100.0 / 100.0 | 3.0 / 16.0 |
| a | A2 | own | N1 | fixed | 0.0 | 402 of 3000 | 107, 109, 110, 111, 113 | 4.8 / 63.3 | 3.5 / 27.4 | 100.0 / 100.0 | 3.0 / 25.0 |
| a | A2 | own | N1 | fixed | 2.0 | 402 of 3000 | 107, 109, 110, 111, 113 | 4.6 / 63.3 | 3.5 / 27.4 | 100.0 / 100.0 | 3.0 / 25.0 |
| a | A3 | own | N1 | fixed | 0.0 | 320 of 3000 | 126, 127, 128, 131, 131 | 3.8 / 33.5 | 2.7 / 16.9 | 100.0 / 100.0 | 3.0 / 20.0 |
| a | A3 | own | N1 | fixed | 2.0 | 320 of 3000 | 126, 127, 128, 131, 131 | 3.8 / 33.5 | 2.7 / 16.9 | 100.0 / 100.0 | 3.0 / 20.0 |
| a | A4 | own | N1 | fixed | 0.0 | 468 of 3000 | 111, 113, 115, 117, 118 | 4.6 / 74.3 | 3.2 / 25.3 | 100.0 / 100.0 | 3.0 / 25.0 |
| a | A4 | own | N1 | fixed | 2.0 | 465 of 3000 | 111, 113, 115, 117, 118 | 4.6 / 74.3 | 3.1 / 25.3 | 100.0 / 100.0 | 3.0 / 25.0 |
| a | none | own | N1 | fixed | 0.0 | 790 of 3000 | 69, 75, 78, 78, 80 | 5.2 / 62.9 | 3.6 / 28.3 | 100.0 / 100.0 | 3.0 / 25.0 |
| a | none | own | N1 | fixed | 2.0 | 786 of 3000 | 69, 75, 78, 78, 80 | 5.2 / 62.9 | 3.6 / 28.3 | 100.0 / 100.0 | 3.0 / 25.0 |
| a | none | own | N1 | w10m_n100_log_linear | 0.0 | 936 of 3000 | 62, 63, 63, 64, 66 | 7.7 / 95.5 | 5.3 / 63.2 | 100.0 / 100.0 | 3.0 / 26.0 |
| a | none | own | N1 | w10m_n100_log_linear | 2.0 | 906 of 3000 | 62, 63, 63, 64, 66 | 7.4 / 95.5 | 5.0 / 63.2 | 100.0 / 100.0 | 3.0 / 26.0 |
| a | none | own | N1 | w1m_n20_log_linear | 0.0 | 944 of 3000 | 63, 66, 69, 69, 72 | 5.8 / 45.8 | 3.8 / 24.6 | 100.0 / 100.0 | 3.0 / 25.0 |
| a | none | own | N1 | w1m_n20_log_linear | 2.0 | 939 of 3000 | 63, 66, 69, 69, 72 | 5.8 / 45.8 | 3.7 / 24.6 | 100.0 / 100.0 | 3.0 / 25.0 |
| a | A1 | own | N2 | fixed | 0.0 | 214 of 3000 | 123, 126, 128, 133, 134 | 3.1 / 37.0 | 2.4 / 19.8 | 100.0 / 100.0 | 3.0 / 14.0 |
| a | A1 | own | N2 | fixed | 2.0 | 213 of 3000 | 123, 126, 128, 133, 134 | 3.1 / 37.0 | 2.5 / 19.8 | 100.0 / 100.0 | 3.0 / 14.0 |
| a | A2 | own | N2 | fixed | 0.0 | 257 of 3000 | 111, 117, 123, 125, 126 | 4.1 / 43.4 | 3.3 / 26.5 | 100.0 / 100.0 | 3.0 / 22.0 |
| a | A2 | own | N2 | fixed | 2.0 | 256 of 3000 | 111, 117, 123, 125, 126 | 4.1 / 43.4 | 3.4 / 26.5 | 100.0 / 100.0 | 3.0 / 22.0 |
| a | A3 | own | N2 | fixed | 0.0 | 184 of 3000 | 147, 153, 153, 154, 157 | 2.8 / 34.6 | 2.2 / 16.6 | 100.0 / 100.0 | 3.0 / 10.0 |
| a | A3 | own | N2 | fixed | 2.0 | 184 of 3000 | 147, 153, 153, 154, 157 | 2.8 / 34.6 | 2.2 / 16.6 | 100.0 / 100.0 | 3.0 / 10.0 |
| a | A4 | own | N2 | fixed | 0.0 | 284 of 3000 | 117, 122, 123, 125, 126 | 4.7 / 55.5 | 2.9 / 24.4 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | A4 | own | N2 | fixed | 2.0 | 284 of 3000 | 117, 122, 123, 125, 126 | 4.7 / 55.5 | 2.9 / 24.4 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | none | own | N2 | fixed | 0.0 | 632 of 3000 | 79, 84, 87, 89, 90 | 5.1 / 48.5 | 3.4 / 39.3 | 100.0 / 100.0 | 3.0 / 22.0 |
| a | none | own | N2 | fixed | 2.0 | 631 of 3000 | 79, 84, 87, 89, 90 | 4.7 / 48.5 | 3.4 / 39.3 | 100.0 / 100.0 | 3.0 / 22.0 |
| a | none | own | N2 | w10m_n100_log_linear | 0.0 | 814 of 3000 | 72, 72, 73, 75, 75 | 7.8 / 104.1 | 5.4 / 49.0 | 100.0 / 100.0 | 3.0 / 22.0 |
| a | none | own | N2 | w10m_n100_log_linear | 2.0 | 803 of 3000 | 72, 72, 73, 75, 75 | 7.6 / 104.1 | 5.2 / 49.0 | 100.0 / 100.0 | 3.0 / 22.0 |
| a | none | own | N2 | w1m_n20_log_linear | 0.0 | 778 of 3000 | 69, 77, 78, 78, 78 | 4.8 / 57.6 | 3.7 / 24.4 | 100.0 / 100.0 | 3.0 / 22.0 |
| a | none | own | N2 | w1m_n20_log_linear | 2.0 | 774 of 3000 | 69, 77, 78, 78, 78 | 4.9 / 57.6 | 3.7 / 24.4 | 100.0 / 100.0 | 3.0 / 22.0 |
| a | A1 | own | N3 | fixed | 0.0 | 134 of 3000 | 153, 156, 160, 162, 165 | 3.3 / 38.4 | 2.4 / 23.8 | 100.0 / 100.0 | 3.0 / 14.0 |
| a | A1 | own | N3 | fixed | 2.0 | 133 of 3000 | 153, 156, 160, 162, 165 | 3.3 / 38.4 | 2.4 / 23.8 | 100.0 / 100.0 | 3.0 / 14.0 |
| a | A2 | own | N3 | fixed | 0.0 | 160 of 3000 | 123, 141, 144, 150, 153 | 4.0 / 38.3 | 3.2 / 25.5 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | A2 | own | N3 | fixed | 2.0 | 159 of 3000 | 123, 141, 144, 150, 153 | 4.0 / 38.3 | 3.2 / 25.5 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | A3 | own | N3 | fixed | 0.0 | 107 of 3000 | 161, 162, 164, 166, 171 | 3.6 / 35.2 | 2.5 / 19.8 | 100.0 / 100.0 | 2.5 / 8.0 |
| a | A3 | own | N3 | fixed | 2.0 | 107 of 3000 | 161, 162, 164, 166, 171 | 3.6 / 35.2 | 2.5 / 19.8 | 100.0 / 100.0 | 2.5 / 8.0 |
| a | A4 | own | N3 | fixed | 0.0 | 167 of 3000 | 123, 146, 150, 150, 153 | 4.0 / 38.6 | 3.2 / 22.3 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | A4 | own | N3 | fixed | 2.0 | 166 of 3000 | 123, 146, 150, 150, 153 | 4.0 / 38.6 | 3.2 / 22.3 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | none | own | N3 | fixed | 0.0 | 628 of 3000 | 69, 78, 80, 81, 82 | 4.6 / 45.9 | 3.3 / 28.9 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | none | own | N3 | fixed | 2.0 | 626 of 3000 | 69, 78, 80, 81, 82 | 4.5 / 45.9 | 3.3 / 26.4 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | none | own | N3 | w10m_n100_log_linear | 0.0 | 816 of 3000 | 63, 69, 72, 73, 75 | 8.2 / 111.2 | 6.1 / 70.6 | 100.0 / 100.0 | 3.0 / 23.0 |
| a | none | own | N3 | w10m_n100_log_linear | 2.0 | 804 of 3000 | 63, 69, 72, 73, 75 | 8.1 / 103.3 | 6.0 / 65.5 | 100.0 / 100.0 | 3.0 / 23.0 |
| a | none | own | N3 | w1m_n20_log_linear | 0.0 | 773 of 3000 | 69, 72, 75, 77, 78 | 4.7 / 41.2 | 3.4 / 21.9 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | none | own | N3 | w1m_n20_log_linear | 2.0 | 763 of 3000 | 69, 72, 75, 77, 78 | 4.7 / 41.2 | 3.5 / 21.9 | 100.0 / 100.0 | 3.0 / 21.0 |
| a | A1 | own | constant | fixed | 0.0 | 42 of 3000 | 171, 180, 187, 195, 200 | 3.0 / 17.0 | 2.3 / 16.5 | 32.7 / 100.0 | 1.0 / 5.0 |
| a | A1 | own | constant | fixed | 2.0 | 42 of 3000 | 171, 180, 187, 195, 200 | 3.0 / 17.0 | 2.3 / 16.5 | 32.7 / 100.0 | 1.0 / 5.0 |
| a | A2 | own | constant | fixed | 0.0 | 52 of 3000 | 166, 171, 174, 177, 180 | 3.3 / 33.7 | 2.7 / 14.4 | 48.9 / 100.0 | 2.0 / 6.0 |
| a | A2 | own | constant | fixed | 2.0 | 52 of 3000 | 166, 171, 174, 177, 180 | 3.3 / 33.7 | 2.7 / 14.4 | 48.9 / 100.0 | 2.0 / 6.0 |
| a | A3 | own | constant | fixed | 0.0 | 34 of 3000 | 180, 189, 198, 199, 199 | 3.2 / 22.6 | 2.8 / 17.9 | 40.8 / 100.0 | 1.0 / 4.0 |
| a | A3 | own | constant | fixed | 2.0 | 34 of 3000 | 180, 189, 198, 199, 199 | 3.2 / 22.6 | 2.8 / 17.9 | 40.8 / 100.0 | 1.0 / 4.0 |
| a | A4 | own | constant | fixed | 0.0 | 59 of 3000 | 153, 166, 171, 177, 177 | 3.2 / 31.3 | 3.0 / 17.6 | 56.4 / 100.0 | 2.0 / 6.0 |
| a | A4 | own | constant | fixed | 2.0 | 59 of 3000 | 153, 166, 171, 177, 177 | 3.2 / 31.3 | 3.0 / 17.6 | 56.4 / 100.0 | 2.0 / 6.0 |
| a | none | own | constant | fixed | 0.0 | 267 of 3000 | 80, 94, 97, 103, 104 | 3.1 / 38.6 | 2.3 / 30.2 | 35.6 / 100.0 | 1.0 / 9.0 |
| a | none | own | constant | fixed | 2.0 | 265 of 3000 | 80, 94, 97, 103, 104 | 3.2 / 38.6 | 2.4 / 30.2 | 37.9 / 100.0 | 1.0 / 9.0 |
| a | none | own | constant | w10m_n100_log_linear | 0.0 | 580 of 3000 | 69, 75, 78, 78, 80 | 6.0 / 105.2 | 5.1 / 67.6 | 95.1 / 100.0 | 2.0 / 12.0 |
| a | none | own | constant | w10m_n100_log_linear | 2.0 | 570 of 3000 | 69, 75, 78, 78, 80 | 5.8 / 95.1 | 4.8 / 54.4 | 95.5 / 100.0 | 2.0 / 12.0 |
| a | none | own | constant | w1m_n20_log_linear | 0.0 | 376 of 3000 | 84, 84, 84, 86, 87 | 3.1 / 37.5 | 2.4 / 22.9 | 41.8 / 100.0 | 1.0 / 7.0 |
| a | none | own | constant | w1m_n20_log_linear | 2.0 | 371 of 3000 | 84, 84, 84, 86, 87 | 3.2 / 37.5 | 2.4 / 22.9 | 43.3 / 100.0 | 1.0 / 7.0 |
| b | none | g100 | N1 | fixed | 0.0 | 4 of 3000 | 96, 98, 129, 156 | 3.8 / 10.0 | 3.8 / 9.9 | 100.0 / 100.0 | 1.0 / 2.0 |
| b | none | g100 | N1 | fixed | 2.0 | 4 of 3000 | 96, 98, 129, 156 | 3.8 / 10.0 | 3.8 / 9.9 | 100.0 / 100.0 | 1.0 / 2.0 |
| b | none | g100 | N2 | fixed | 0.0 | 2 of 3000 | 96, 98 | 6.6 / 9.4 | 6.6 / 9.3 | 100.0 / 100.0 | 1.5 / 2.0 |
| b | none | g100 | N2 | fixed | 2.0 | 2 of 2000 | 96, 98 | 6.6 / 9.4 | 6.6 / 9.3 | 100.0 / 100.0 | 1.5 / 2.0 |
| b | none | g100 | N3 | fixed | 0.0 | 1 of 3000 | 98 | 4.5 / 4.5 | 4.5 / 4.5 | 100.0 / 100.0 | 2.0 / 2.0 |
| b | none | g100 | N3 | fixed | 2.0 | 1 of 1000 | 98 | 4.5 / 4.5 | 4.5 / 4.5 | 100.0 / 100.0 | 2.0 / 2.0 |
| b | none | g100 | constant | fixed | 0.0 | 1 of 3000 | 98 | 2.5 / 2.5 | 1.6 / 1.6 | 49.1 / 49.1 | 2.0 / 2.0 |
| b | none | g100 | constant | fixed | 2.0 | 1 of 1000 | 98 | 2.5 / 2.5 | 1.6 / 1.6 | 49.1 / 49.1 | 2.0 / 2.0 |
| b | none | g50 | N1 | fixed | 0.0 | 4 of 3000 | 96, 98, 129, 156 | 3.8 / 10.0 | 3.8 / 9.9 | 100.0 / 100.0 | 1.0 / 2.0 |
| b | none | g50 | N1 | fixed | 2.0 | 4 of 3000 | 96, 98, 129, 156 | 3.8 / 10.0 | 3.8 / 9.9 | 100.0 / 100.0 | 1.0 / 2.0 |
| b | none | g50 | N2 | fixed | 0.0 | 2 of 3000 | 96, 98 | 6.6 / 9.4 | 6.6 / 9.3 | 100.0 / 100.0 | 1.5 / 2.0 |
| b | none | g50 | N2 | fixed | 2.0 | 2 of 2000 | 96, 98 | 6.6 / 9.4 | 6.6 / 9.3 | 100.0 / 100.0 | 1.5 / 2.0 |
| b | none | g50 | N3 | fixed | 0.0 | 1 of 3000 | 98 | 4.5 / 4.5 | 4.5 / 4.5 | 100.0 / 100.0 | 2.0 / 2.0 |
| b | none | g50 | N3 | fixed | 2.0 | 1 of 1000 | 98 | 4.5 / 4.5 | 4.5 / 4.5 | 100.0 / 100.0 | 2.0 / 2.0 |
| b | none | g50 | constant | fixed | 0.0 | 1 of 3000 | 98 | 2.5 / 2.5 | 1.6 / 1.6 | 49.1 / 49.1 | 2.0 / 2.0 |
| b | none | g50 | constant | fixed | 2.0 | 1 of 1000 | 98 | 2.5 / 2.5 | 1.6 / 1.6 | 49.1 / 49.1 | 2.0 / 2.0 |
| b | none | own | N1 | fixed | 0.0 | 4 of 3000 | 96, 98, 129, 156 | 3.8 / 10.0 | 3.8 / 9.9 | 100.0 / 100.0 | 1.0 / 2.0 |
| b | none | own | N1 | fixed | 2.0 | 4 of 3000 | 96, 98, 129, 156 | 3.8 / 10.0 | 3.8 / 9.9 | 100.0 / 100.0 | 1.0 / 2.0 |
| b | none | own | N1 | w10m_n100_log_linear | 0.0 | 3 of 3000 | 45, 63, 63 | 2.0 / 5.7 | 2.0 / 5.7 | 15.7 / 45.3 | 1.0 / 1.0 |
| b | none | own | N1 | w10m_n100_log_linear | 2.0 | 3 of 2000 | 45, 63, 63 | 2.0 / 5.7 | 2.0 / 5.7 | 15.7 / 45.3 | 1.0 / 1.0 |
| b | none | own | N1 | w1m_n20_log_linear | 0.0 | 4 of 3000 | 96, 98, 111, 129 | 1.1 / 5.8 | 1.1 / 5.8 | 34.1 / 100.0 | 1.0 / 2.0 |
| b | none | own | N1 | w1m_n20_log_linear | 2.0 | 4 of 3000 | 96, 98, 111, 129 | 1.1 / 5.8 | 1.1 / 5.8 | 34.1 / 100.0 | 1.0 / 2.0 |
| b | none | own | N2 | fixed | 0.0 | 2 of 3000 | 96, 98 | 6.6 / 9.4 | 6.6 / 9.3 | 100.0 / 100.0 | 1.5 / 2.0 |
| b | none | own | N2 | fixed | 2.0 | 2 of 2000 | 96, 98 | 6.6 / 9.4 | 6.6 / 9.3 | 100.0 / 100.0 | 1.5 / 2.0 |
| b | none | own | N2 | w10m_n100_log_linear | 0.0 | 2 of 3000 | 45, 63 | 1.6 / 2.4 | 1.6 / 2.4 | 9.6 / 11.8 | 1.0 / 1.0 |
| b | none | own | N2 | w10m_n100_log_linear | 2.0 | 2 of 2000 | 45, 63 | 1.6 / 2.4 | 1.6 / 2.4 | 9.6 / 11.8 | 1.0 / 1.0 |
| b | none | own | N2 | w1m_n20_log_linear | 0.0 | 2 of 3000 | 96, 98 | 2.9 / 5.2 | 2.9 / 5.2 | 59.5 / 100.0 | 1.5 / 2.0 |
| b | none | own | N2 | w1m_n20_log_linear | 2.0 | 2 of 2000 | 96, 98 | 2.9 / 5.2 | 2.9 / 5.2 | 59.5 / 100.0 | 1.5 / 2.0 |
| b | none | own | N3 | fixed | 0.0 | 1 of 3000 | 98 | 4.5 / 4.5 | 4.5 / 4.5 | 100.0 / 100.0 | 2.0 / 2.0 |
| b | none | own | N3 | fixed | 2.0 | 1 of 1000 | 98 | 4.5 / 4.5 | 4.5 / 4.5 | 100.0 / 100.0 | 2.0 / 2.0 |
| b | none | own | N3 | w10m_n100_log_linear | 0.0 | 1 of 3000 | 63 | 1.9 / 1.9 | 1.9 / 1.9 | 6.1 / 6.1 | 1.0 / 1.0 |
| b | none | own | N3 | w10m_n100_log_linear | 2.0 | 1 of 1000 | 63 | 1.9 / 1.9 | 1.9 / 1.9 | 6.1 / 6.1 | 1.0 / 1.0 |
| b | none | own | constant | fixed | 0.0 | 1 of 3000 | 98 | 2.5 / 2.5 | 1.6 / 1.6 | 49.1 / 49.1 | 2.0 / 2.0 |
| b | none | own | constant | fixed | 2.0 | 1 of 1000 | 98 | 2.5 / 2.5 | 1.6 / 1.6 | 49.1 / 49.1 | 2.0 / 2.0 |
| b | none | own | constant | w10m_n100_log_linear | 0.0 | 1 of 3000 | 63 | 0.9 / 0.9 | 0.9 / 0.9 | 2.7 / 2.7 | 1.0 / 1.0 |
| b | none | own | constant | w10m_n100_log_linear | 2.0 | 1 of 1000 | 63 | 0.9 / 0.9 | 0.9 / 0.9 | 2.7 / 2.7 | 1.0 / 1.0 |

## Cells no c holds in: why, and what would hold (a measure, not a recommendation)
Why: at the first failing year of each failing path, the reserve S + L held going into the year and the refund then due, as multiples of that year's liability (the refund owed if every payer line fell by the reference fall) and as % of GDP. A due above 1 times the liability, or a reserve already below the liability going in, is a shock larger than any reserve the rule lets fill. What would hold: the peak unpaid refund, as % of GDP (the size of a stated backstop line or the amount an early refund cap would have to remove), median / maximum over the failing paths; labelled, not chosen here.

| sit | scenario | cost rule | levy | path | reserve going in / liability | refund due / liability | refund due % GDP | reserve going in % GDP | backstop line that would hold: peak unpaid % GDP (median / max) |
|---|---|---|---|---|---:|---:|---:|---:|---|
| a | none | g100 | N1 | fixed | 0.21 | 0.31 | 5.1 | 3.4 | 3.6 / 28.3 |
| a | none | g100 | N2 | fixed | 0.20 | 0.30 | 4.9 | 3.1 | 3.4 / 39.3 |
| a | none | g100 | N3 | fixed | 0.19 | 0.31 | 5.0 | 3.1 | 3.3 / 26.4 |
| a | none | g100 | constant | fixed | 0.31 | 0.35 | 8.2 | 7.5 | 2.4 / 30.2 |
| a | none | g50 | N1 | fixed | 0.21 | 0.31 | 5.1 | 3.4 | 3.6 / 28.3 |
| a | none | g50 | N2 | fixed | 0.20 | 0.30 | 4.9 | 3.1 | 3.4 / 39.3 |
| a | none | g50 | N3 | fixed | 0.19 | 0.31 | 5.0 | 3.1 | 3.3 / 26.4 |
| a | none | g50 | constant | fixed | 0.31 | 0.35 | 8.2 | 7.5 | 2.4 / 30.2 |
| a | A1 | own | N1 | fixed | 0.21 | 0.33 | 3.9 | 2.6 | 3.0 / 22.6 |
| a | A2 | own | N1 | fixed | 0.22 | 0.33 | 4.1 | 2.7 | 3.5 / 27.4 |
| a | A3 | own | N1 | fixed | 0.25 | 0.34 | 3.8 | 2.8 | 2.7 / 16.9 |
| a | A4 | own | N1 | fixed | 0.22 | 0.33 | 4.3 | 2.6 | 3.1 / 25.3 |
| a | none | own | N1 | fixed | 0.21 | 0.31 | 5.1 | 3.4 | 3.6 / 28.3 |
| a | none | own | N1 | w10m_n100_log_linear | 0.22 | 0.30 | 8.0 | 5.6 | 5.0 / 63.2 |
| a | none | own | N1 | w1m_n20_log_linear | 0.20 | 0.31 | 5.6 | 3.6 | 3.7 / 24.6 |
| a | A1 | own | N2 | fixed | 0.23 | 0.33 | 3.9 | 2.7 | 2.5 / 19.8 |
| a | A2 | own | N2 | fixed | 0.21 | 0.32 | 4.3 | 2.5 | 3.4 / 26.5 |
| a | A3 | own | N2 | fixed | 0.20 | 0.34 | 3.6 | 2.2 | 2.2 / 16.6 |
| a | A4 | own | N2 | fixed | 0.22 | 0.32 | 4.4 | 2.9 | 2.9 / 24.4 |
| a | none | own | N2 | fixed | 0.20 | 0.30 | 4.9 | 3.1 | 3.4 / 39.3 |
| a | none | own | N2 | w10m_n100_log_linear | 0.20 | 0.30 | 8.3 | 5.5 | 5.2 / 49.0 |
| a | none | own | N2 | w1m_n20_log_linear | 0.19 | 0.30 | 5.2 | 3.3 | 3.7 / 24.4 |
| a | A1 | own | N3 | fixed | 0.18 | 0.32 | 4.2 | 2.8 | 2.4 / 23.8 |
| a | A2 | own | N3 | fixed | 0.19 | 0.31 | 4.3 | 2.6 | 3.2 / 25.5 |
| a | A3 | own | N3 | fixed | 0.22 | 0.32 | 3.8 | 2.4 | 2.5 / 19.8 |
| a | A4 | own | N3 | fixed | 0.18 | 0.31 | 4.4 | 2.7 | 3.2 / 22.3 |
| a | none | own | N3 | fixed | 0.19 | 0.31 | 5.0 | 3.1 | 3.3 / 26.4 |
| a | none | own | N3 | w10m_n100_log_linear | 0.20 | 0.30 | 9.3 | 6.1 | 6.0 / 65.5 |
| a | none | own | N3 | w1m_n20_log_linear | 0.20 | 0.31 | 5.4 | 3.5 | 3.5 / 21.9 |
| a | A1 | own | constant | fixed | 0.37 | 0.40 | 9.1 | 6.8 | 2.3 / 16.5 |
| a | A2 | own | constant | fixed | 0.28 | 0.36 | 9.0 | 6.2 | 2.7 / 14.4 |
| a | A3 | own | constant | fixed | 0.33 | 0.41 | 9.3 | 7.8 | 2.8 / 17.9 |
| a | A4 | own | constant | fixed | 0.30 | 0.38 | 8.8 | 6.6 | 3.0 / 17.6 |
| a | none | own | constant | fixed | 0.31 | 0.35 | 8.2 | 7.5 | 2.4 / 30.2 |
| a | none | own | constant | w10m_n100_log_linear | 0.27 | 0.35 | 13.2 | 10.0 | 4.8 / 54.4 |
| a | none | own | constant | w1m_n20_log_linear | 0.31 | 0.37 | 8.3 | 7.1 | 2.4 / 22.9 |
| b | none | g100 | N1 | fixed | 0.12 | 0.17 | 8.0 | 5.3 | 3.8 / 9.9 |
| b | none | g100 | N2 | fixed | 0.09 | 0.16 | 9.5 | 5.7 | 6.6 / 9.3 |
| b | none | g100 | N3 | fixed | 0.26 | 0.23 | 15.2 | 17.8 | 4.5 / 4.5 |
| b | none | g100 | constant | fixed | 0.27 | 0.23 | 15.2 | 18.2 | 1.6 / 1.6 |
| b | none | g50 | N1 | fixed | 0.12 | 0.17 | 8.0 | 5.3 | 3.8 / 9.9 |
| b | none | g50 | N2 | fixed | 0.09 | 0.16 | 9.5 | 5.7 | 6.6 / 9.3 |
| b | none | g50 | N3 | fixed | 0.26 | 0.23 | 15.2 | 17.8 | 4.5 / 4.5 |
| b | none | g50 | constant | fixed | 0.27 | 0.23 | 15.2 | 18.2 | 1.6 / 1.6 |
| b | none | own | N1 | fixed | 0.12 | 0.17 | 8.0 | 5.3 | 3.8 / 9.9 |
| b | none | own | N1 | w10m_n100_log_linear | 0.30 | 0.25 | 21.0 | 25.1 | 2.0 / 5.7 |
| b | none | own | N1 | w1m_n20_log_linear | 0.19 | 0.17 | 9.7 | 10.5 | 1.1 / 5.8 |
| b | none | own | N2 | fixed | 0.09 | 0.16 | 9.5 | 5.7 | 6.6 / 9.3 |
| b | none | own | N2 | w10m_n100_log_linear | 0.36 | 0.30 | 19.7 | 24.3 | 1.6 / 2.4 |
| b | none | own | N2 | w1m_n20_log_linear | 0.14 | 0.13 | 10.7 | 11.9 | 2.9 / 5.2 |
| b | none | own | N3 | fixed | 0.26 | 0.23 | 15.2 | 17.8 | 4.5 / 4.5 |
| b | none | own | N3 | w10m_n100_log_linear | 0.37 | 0.30 | 31.8 | 40.3 | 1.9 / 1.9 |
| b | none | own | constant | fixed | 0.27 | 0.23 | 15.2 | 18.2 | 1.6 / 1.6 |
| b | none | own | constant | w10m_n100_log_linear | 0.39 | 0.30 | 31.8 | 41.8 | 0.9 / 0.9 |
