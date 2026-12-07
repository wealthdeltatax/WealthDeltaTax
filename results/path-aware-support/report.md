# 303c: the bloc and the burden follow the threshold path

Study run 47778027079 (brief 303c, commit `ec9e32f7`, 200 paths, 268c council, situation a, scenario none, seed 20261118; artifact sha256 `a758da85bd2555d2a1cb37b4ce888152da39150b3e3ad0d0ced3a2dd4d00fc7d`, `tables.md` sha256 `97c1c52e823e51d99d0066cc4692f8f2a6e39c2f9ffd7ae09703265d0fd48cb5`). Every figure below is from that `tables.md`. Later commits touch documents only: no effect on the run.

## What changed, and what the audit found

`support.bloc` and `support.burden` take the payer flag of each year (years x lines, or years x lines x paths) instead of the launch flag; a launch flag is repeated, so a fixed threshold is the same arithmetic as before. The flag of a year is "start-of-year wealth at or above `w_min x idx x phase(t)`", and a line that pays WDT in the year is a payer in it. Both functions also return the share of households in payer lines in each year.

The audit (brief notes) found that the bloc and M17's year-by-year shares were already right along a path, because a line below the threshold pays exactly 0 and a payer with 0 and a non-payer have the same position. What the launch flag got wrong is the payer group of the burden statistics (`peak`, `year`, `cum`, `before`, `never_pos`, `peaks`, `never`, `payers`), which counted every line above the end threshold as a payer from launch. Today the table shows the group of the path is 100% of households in every case, so those statistics are unchanged here; the new content is the payer share by year and the threshold-year outputs.

## Checks (all met)

- With the launch flag the payer group and the payers statistic equal the pre-303c reading in 0 cells, in all five cases (`fixed` and four descending paths).
- The flag's adult share equals the walk's own payer count: largest gap 4.4e-16 in every case (year 1: 50.00 / 50.00 for `fixed`, 0.00 / 0.00 for 67x, 1.00 / 1.00 for 20x).
- The household weights sum to 1 by construction (`hw` is normalised); the check is recorded in `meta.json`.
- Not done: a re-run of 296c's and 300c's 1,000-path stored runs. The launch-flag path is compared inline instead (above).

## The bloc and the burden as the payer share passes 1, 10 and 50% (six retired taxes, median path)

The payer share moves in steps (1, 10, 20, 50, 60, 65, 70, 95, 100%) because it is a step function of 14 lines, so the 1% and 10% marks land on 10% and 20% in most cases.

| case | mark | year | payers % | bloc % | in burden % | burden, £ a household a year |
|---|---:|---:|---:|---:|---:|---:|
| fixed | 50% | 12 | 60 | 0.0 | 60 | 4,361 |
| 67x, N 20 | 1% | 14 | 10 | 90.0 | 10 | 768 |
| 67x, N 20 | 10% | 16 | 20 | 80.0 | 20 | 829 |
| 67x, N 20 | 50% | 21 | 60 | 52.0 | 48 | 2,955 |
| 67x, N 60 | 1% | 35 | 10 | 90.9 | 9.1 | 824 |
| 67x, N 60 | 10% | 39 | 20 | 86.9 | 13.1 | 1,055 |
| 67x, N 60 | 50% | 53 | 60 | 76.2 | 23.8 | 3,094 |
| 20x, N 20 | 1% | 11 | 10 | 0.0 | 10 | 783 |
| 20x, N 20 | 50% | 21 | 60 | 50.0 | 50.0 | 3,179 |
| 20x, N 60 | 1% | 28 | 10 | 90.0 | 10 | 1,010 |
| 20x, N 60 | 50% | 51 | 60 | 75.1 | 24.8 | 2,840 |

How the bloc changes: while the payer share is small the bloc is whatever the retired taxes have replaced so far. Until about year 10 no tax is replaced, so the non-payers' position is exactly zero and the bloc is 0%, not near 100% (a position of zero is neither in the bloc nor in burden; the burden is the payers' share). As replacement proceeds the bloc jumps to about 80 to 99% (from about year 15, with a payer share of 1 to 20%), because nearly everyone has a saving and almost no one pays WDT. It then falls as the payers enter: to 52 to 62% when half the households pay (year 20 to 21, N 20) and 76% at year 53 (67x, N 60), and settles at 76 to 83% at year 100 once all lines pay and the retired taxes are mostly replaced (`fixed` ends at 83.6%, N 60 at 76%). The longer the descent, the later the bloc falls and the lower it ends; the share in burden is the mirror, 10 to 24% at the 50% mark and 16 to 24% at year 100. With nine taxes retired the bloc is higher and the burden lower in every case (year 100: 94.9 to 98.5% bloc).

The year each decile's non-payer share first falls below 50% is the year the payer share passes 50%: 12 (`fixed`), 21 (67x and 20x, N 20), 53 (67x, N 60), 51 (20x, N 60); the same in all ten deciles (independence), reached in 99% of paths. `fixed` is already at 50% payers in year 1 and passes the 50% mark in year 12 only because the count moves from 50% to 60%.

## Treatment of exit

A line that falls below the threshold in a year pays and is refunded nothing (298c audit: the schedule returns 0 below the threshold), so its WDT in the year is 0 and its flag is off unless it still pays in that year (the flag is OR-ed with `wdt > 0`): it is a non-payer again from that year with a position equal to its decile's saving, and nothing from before is carried (the kernel rebases the basis every year; no lien, no back refund). The median payer share only rises (to 100% by year 100); individual paths were not checked for a line leaving, so how often exit occurs here is not measured.

## Limits

The pack has no joint income-by-wealth table, so wealth and income are independent, every decile holds the same payer share and the deciles do not differ in when they cross 50%. The payer set is a step function of 14 lines. The flag is built from the start-of-year wealth of the walk; it equals the walk's payer count to 4e-16.
