# 398c: what funds the replaced taxes

## The answer to the premise

The premise is that private wealth outgrowing GDP is what makes the WDT feasible. In this model the take does not carry the replaced revenue for long, and the fund's net income does.

- **Situation a (x 10):** the individual take (M1a) falls from 4.21% of GDP in years 1-10 to 1.63% in years 201-300, although payers' wealth over GDP rises 3.4 times (5.05 to 16.98). The take carries 32% of D in years 91-100 and 5% in years 191-200.
- **Situation b (x 10):** the take rises with wealth until about year 200 (5.64 to 12.68% of GDP), then falls to 5.95%. Even so, its share of D is 89% in years 91-100 and 26% in years 191-200.
- **Fund net income (M1c):** it turns positive at about year 61-70 in a (22% of D) and carries 97% of D in years 91-100 and 213% in years 191-200. In b it turns positive at about year 81-90.
- **What the result rests on:** the fund's return (4.74% a year at a fixed rate, run 8's setting) on an L that reaches 1,810% of GDP at year 100 in a and 3,140% in b. Whether that return holds at that size is what 401c tests. This report does not say it will.

Run 8's reference point is x 10, N1, the unreactive council, one seed (20261118), 1,000 paths, 300 years. Tables: `tables.md` in the run's artifact; the printed tables are in the logs of runs 49077627515 (six jobs, read) and 49077266609 (the first run, same numbers, read).

## What was run, and the rerun

Two runs, both on Actions, both with six jobs (a and b, x 5, 10 and 30) and 0 failures:

- **49077266609:** the first run. It carried the sources identity but no check of the 383c stock identity, which the brief's check names.
- **49077627515:** the rerun, result in doubt only in that sense. It adds the stock identity and a column for F4. Every number the first run printed is unchanged.

Checks, all six cells in the rerun:

- **Sources identity:** M1a + M1b + M1c - M1d = M1, residual 0 % of GDP. This holds by construction (M1 is built this way), so it is a bookkeeping check and not a test of the model.
- **383c stock identity:** the change in L equals the signed terms (return, receipts, refunds, costs, replacement, release and repayment, cap cut and rebate, planned draw). Largest residual 3.5e-08 to 4.7e-08 % of GDP in a and b at x 5 and 10, 6.0e-09 and 1.7e-08 at x 30. Bound 1e-6.
- **M1c re-derived** from the stock change and the return: residual 0.
- **Gain reconstruction** (payers' gain rebuilt as `results/235c-rate-trace` does): relative error 5e-16 or less.

## Test 1: does the take rise, fall or hold with private wealth?

The take M1a is identical at x 5, 10 and 30 within a situation (the pace does not change it). Median over paths, by window:

| window | a: take % GDP | a: payer wealth / GDP | a: adults paying % | a: net rate on gains | b: take % GDP | b: payer wealth / GDP | b: adults paying % | b: net rate on gains |
|---|---|---|---|---|---|---|---|---|
| 1-10 | 4.21 | 5.05 | 50.0 | 0.293 | 5.64 | 5.30 | 50.0 | 0.296 |
| 11-50 | 3.61 | 5.07 | 52.9 | 0.205 | 6.49 | 7.16 | 61.5 | 0.248 |
| 51-100 | 3.04 | 5.89 | 57.5 | 0.131 | 9.75 | 11.55 | 72.6 | 0.236 |
| 101-200 | 1.94 | 8.75 | 62.8 | 0.066 | 12.68 | 24.66 | 80.6 | 0.114 |
| 201-300 | 1.63 | 16.98 | 72.8 | 0.028 | 5.95 | 93.21 | 89.0 | 0.015 |

The take factorises as 235c does: payers' wealth over GDP (F1) times the average rate on gains (F2) times gain over wealth (F3) times the net settlement (F4, the net take over the gross rate-times-gain).

- **a:** F1 rises 3.4 times, F2 first falls (0.200 to 0.146) then rises to 0.328, and F3 is steady (0.0285 to 0.037). What falls is F4, from 1.47 to 0.078. The net rate on gains (F2 times F4) falls from 0.293 to 0.028, which outweighs the wealth growth.
- **b:** the same drift in F4 (1.42 to 0.023), but F1 rises 17.6 times and F2 doubles, so the take rises to year 200 and falls after.
- **Why F4 falls:** I read its fall from the run's records. I did not trace its cause inside the model; 235c's drift is the place to do that.

Answer: the take falls with wealth in a, and rises then falls in b. It does not hold.

## Test 2: the steady-state identity

L/GDP = (D - take) / (r - g), with the take as M1a + M1b, compared with each path's L/GDP over the ten years ending at year 100 and at year 200. The identity is defined for 83% of paths at year 100 and 81% at year 200 (r above g).

| cell | year | L median (% GDP) | identity median | paths with L at or above it | breach paths: share below it | no-breach paths: share below it |
|---|---|---|---|---|---|---|
| a x 5 | 100 / 200 | 2,159 / 27,239 | -51 / 174 | 100% / 99% | 2 paths | 0% / 1% |
| a x 10 | 100 / 200 | 1,810 / 16,623 | 85 / 549 | 94% / 86% | 18% / 82% (158 paths) | 3% / 2% |
| a x 30 | 100 / 200 | 30 / 17 | 469 / 505 | 23% / 22% | 91% / 94% (821 paths) | 13% / 3% |
| b x 5 | 100 / 200 | 3,691 / 49,953 | -262 / 53 | 100% / 100% | no breach paths | 0% / 0% |
| b x 10 | 100 / 200 | 3,140 / 36,186 | -14 / 477 | 98% / 98% | 6 paths | 2% / 2% |
| b x 30 | 100 / 200 | 118 / 306 | 364 / 480 | 44% / 54% | 77% / 64% (697 paths) | 11% / 4% |

A breach is a shortfall above 0.01% of GDP in some year. Answer: a failure is a path whose L stays under the identity's value. Where breaches are common (x 30), 64-94% of breach paths sit below the identity, and 2-13% of no-breach paths do. Where they are rare (x 5), too few paths for a share. At x 10 in a the share below the identity grows from 18% to 82% between years 100 and 200, so the paths that fail are the ones that fall behind late.

## Test 3: the share of D the fund return carries

The gross return is many times D, because most of it is retained. The net income M1c is the part that reaches D.

| cell | year | return share of D, median (P10-P90) | fund net share of D | take share | D % GDP |
|---|---|---|---|---|---|
| a x 10 | 50 | 1,566% (-393% to 5,260%) | -108% | 202% | 1.35 |
| a x 10 | 100 | 807% (-271% to 4,060%) | 100% | 32% | 8.39 |
| a x 10 | 200 | 1,594% (-559% to 26,850%) | 218% | 3% | 26.09 |
| b x 10 | 50 | 1,351% (-313% to 4,600%) | -185% | 301% | 2.10 |
| b x 10 | 100 | 865% (-307% to 4,601%) | 39% | 98% | 12.27 |
| b x 10 | 200 | 3,296% (-1,231% to 41,583%) | 291% | 20% | 31.46 |
| a x 30 | 100 / 200 | 6% / 4% (median) | 11% / 6% | 11% / 4% | 24.15 / 24.57 |
| b x 30 | 100 / 200 | 22% / 30% | 15% / 42% | 46% / 20% | 31.46 / 31.46 |

(For a x 5 and b x 5 the same table is in the run's output; the fund net share is -514%/129%/602% in a x 5 and -741%/-126%/794% in b x 5 at years 50/100/200; the take share is 586%/132%/9% and 900%/419%/50%.) Before about year 60 the net income is negative: the take carries D and also feeds the fund. D is small until about year 40.

A share above 100% means the source exceeds D; the excess builds L. Shares are n/m (not meaningful) where the decade's mean D is under 0.05% of GDP.

## What this does not say

- **One seed.** The point values are one seed's 1,000 paths, not a spread over seeds.
- **x 30 reads differently.** At x 30 L stays low (30% of GDP at year 100 in a), and the take, levy and fund net income together cover only a fraction of D (a: 11% + 4% + 11% of D at year 100). The rest is the shortfall, which is why 82% of a paths and 70% of b paths breach. The result above is the x 5 and x 10 reading.
- **The fixed return.** The 4.74% return is run 8's setting. The premise result depends on it at L above 1,000% of GDP.
- **Medians are not additive.** Decade medians of the shares do not sum to 100%. The exact P10, P50 and P90 paths in `tables.md` do.
- **The unreactive council.** No reaction to the fund or the shortfall.
- **Not run:** other seeds, the proactive council, the other levies, any setting other than run 8's.
- **Source of the numbers.** Read from the run logs. The artifact files could not be downloaded.

## Files

`run.py` (driver), `tables.py`, `.github/workflows/funding-decomposition.yml`. No model file changed.
