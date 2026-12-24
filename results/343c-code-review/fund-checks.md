# 351c: fund checks before the headline run

Branch `code/351-fund-checks`. Tests are in `tests/model/model_v3/test_fund_checks.py`. Nothing was run locally; every result below is from the Actions runs named at the end.

## 1. Is the safe return gross or net of costs? Gross; the cost `o` is charged once.
`fund_design.mix_return` is `(1 - share) r + share safe` and deducts nothing. The household arm's safe asset is the net financial class return, a market return, not net of any fund fee. The running cost is charged once, in step 3 of `waterfall_fund`, as `o / 10000` times the assets after the year's return and before refunds (the I-D8m wording). So there is no double count and no result moves. The test fixes it: with no flows and zero targets the stock follows `stock x (1 + mixed return) x (1 - o/10000)` each year, and with `o` = 0 it follows the mixed return alone.

## 2. Does fund outflow equal receipts plus return minus the change in stock? Yes, once the planned and extra draws are counted.
With the cap off and an extra cut, `stock = prev (1 + r) + receipts - (paid from S, paid from L, carried refunds, costs, replacement, release) - planned draw - extra draw` holds to rounding (four years, a hook with a planned and an extra draw). Without the last two terms it does not close. The missing terms are outputs, not a double count: `revenue()` books every fund outflow through the closing stock in M1c, so the identity holds in the headline accounting. What is missing is in the views. `waterfall_view`'s `R` (release + replacement + cap cut) leaves out the planned and the extra draw (the extra draw only when the cap is off), and the cash part of the planned draw is not recorded (`dL_plan` is the L part only). Anything that reads `R` as the whole outflow (the `household-vs-legacy` decomp) understates it. I did not change this; it needs an output term if a consumer needs it. Also: a `planned` or `extra` draw larger than cash plus L is cut silently.

## 3. What 339c's `share_paid` and 349c's `s_empty` mean
`share_paid` is the share of the claim the cap admits (now `claim_admitted`), not what the fund paid. Restated as the claim admitted net of the fund failure on it (`refc - U1`, floored at 0), on the representative cells (first seed, 1,000 paths, 300 years), the two readings are the same to the second decimal. The median, 90th percentile and maximum of `share_paid` do not change in any of the 40 cell-point rows (cells a and b, N1, N2, N3 and constant, five capped points); the worst year changes by at most 0.0017 (cell a, constant levy, capped q = 2 deferral: 0.2774 to 0.2757, median). **No 339c reading changes.** The reason is that, in these cells, a path the cap admits is almost always one the fund pays; the fund fails on the claim in few paths, and the 339c columns for those are the refund-failure counts, which were already reported.

`s_empty` is S zero after the refunds with a refund due, which is the L backstop at work, not S short. Renamed `s_zero_after_refunds` (the event, its `_year`, `_n` and `_flag` keys). The 349c sentence "S empty in every path" for A3 and `s_b` should read "S zero after the refunds in every path". The P10 output line id `s_empty` is kept: it is a name in `outputs.yml` and in the output fixtures, and renaming it changes a default run's output. The author decides that rename.

Table (`results/351c-fund-checks/run.py`, run 48483186851):

| cell | point | refund-fail paths | share admitted (median / p90 / max) | share net of fund failure | worst year admitted | worst year net | paths partly unpaid |
|---|---|---:|---|---|---|---|---:|
| a N1 | capped_levy_q1_defer | 173 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| a N1 | capped_levy_q1_lost | 3 | 0.0017 / 0.0051 / 0.0341 | 0.0017 / 0.0051 / 0.0341 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| a N1 | capped_levy_q05_defer | 107 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| a N1 | capped_levy_q2_defer | 278 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| a N1 | capped_share_q05_defer | 283 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.5000 / 0.5000 / 0.5000 | 0.5000 / 0.5000 / 0.5000 | 1000 |
| a N2 | capped_levy_q1_defer | 222 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| a N2 | capped_levy_q1_lost | 2 | 0.0028 / 0.0078 / 0.0627 | 0.0028 / 0.0078 / 0.0627 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| a N2 | capped_levy_q05_defer | 133 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| a N2 | capped_levy_q2_defer | 301 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| a N2 | capped_share_q05_defer | 225 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.5000 / 0.5000 / 0.5000 | 0.5000 / 0.5000 / 0.5000 | 1000 |
| a N3 | capped_levy_q1_defer | 280 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| a N3 | capped_levy_q1_lost | 3 | 0.0036 / 0.0093 / 0.0729 | 0.0036 / 0.0093 / 0.0729 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| a N3 | capped_levy_q05_defer | 190 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| a N3 | capped_levy_q2_defer | 348 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| a N3 | capped_share_q05_defer | 231 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.5000 / 0.5000 / 0.5000 | 0.5000 / 0.5000 / 0.5000 | 1000 |
| a constant | capped_levy_q1_defer | 46 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.1097 / 0.1842 / 0.5897 | 0.1088 / 0.1842 / 0.5897 | 1000 |
| a constant | capped_levy_q1_lost | 12 | 0.5950 / 0.7482 / 0.9938 | 0.5950 / 0.7482 / 0.9938 | 0.1617 / 0.2380 / 0.5897 | 0.1615 / 0.2380 / 0.5897 | 1000 |
| a constant | capped_levy_q05_defer | 14 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0370 / 0.0703 / 0.2809 | 0.0369 / 0.0703 / 0.2809 | 1000 |
| a constant | capped_levy_q2_defer | 97 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.2774 / 0.4506 / 1.0000 | 0.2757 / 0.4504 / 1.0000 | 998 |
| a constant | capped_share_q05_defer | 99 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.5000 / 0.5000 / 0.5000 | 0.5000 / 0.5000 / 0.5000 | 1000 |
| b N1 | capped_levy_q1_defer | 0 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| b N1 | capped_levy_q1_lost | 0 | 0.0000 / 0.0003 / 0.0143 | 0.0000 / 0.0003 / 0.0143 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| b N1 | capped_levy_q05_defer | 0 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| b N1 | capped_levy_q2_defer | 0 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| b N1 | capped_share_q05_defer | 1 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.5000 / 0.5000 / 0.5000 | 0.5000 / 0.5000 / 0.5000 | 1000 |
| b N2 | capped_levy_q1_defer | 0 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| b N2 | capped_levy_q1_lost | 0 | 0.0000 / 0.0005 / 0.0278 | 0.0000 / 0.0005 / 0.0278 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| b N2 | capped_levy_q05_defer | 0 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| b N2 | capped_levy_q2_defer | 2 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| b N2 | capped_share_q05_defer | 0 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.5000 / 0.5000 / 0.5000 | 0.5000 / 0.5000 / 0.5000 | 1000 |
| b N3 | capped_levy_q1_defer | 0 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| b N3 | capped_levy_q1_lost | 0 | 0.0000 / 0.0005 / 0.0376 | 0.0000 / 0.0005 / 0.0376 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| b N3 | capped_levy_q05_defer | 0 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| b N3 | capped_levy_q2_defer | 1 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0000 / 0.0000 / 0.0000 | 0.0000 / 0.0000 / 0.0000 | 1000 |
| b N3 | capped_share_q05_defer | 0 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.5000 / 0.5000 / 0.5000 | 0.5000 / 0.5000 / 0.5000 | 1000 |
| b constant | capped_levy_q1_defer | 0 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0557 / 0.1456 / 1.0000 | 0.0557 / 0.1456 / 1.0000 | 997 |
| b constant | capped_levy_q1_lost | 0 | 0.3956 / 0.6507 / 1.0000 | 0.3956 / 0.6507 / 1.0000 | 0.0911 / 0.1788 / 1.0000 | 0.0911 / 0.1788 / 1.0000 | 997 |
| b constant | capped_levy_q05_defer | 0 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.0208 / 0.0626 / 1.0000 | 0.0208 / 0.0626 / 1.0000 | 999 |
| b constant | capped_levy_q2_defer | 0 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.1419 / 0.3356 / 1.0000 | 0.1419 / 0.3356 / 1.0000 | 988 |
| b constant | capped_share_q05_defer | 0 | 1.0000 / 1.0000 / 1.0000 | 1.0000 / 1.0000 / 1.0000 | 0.5000 / 0.5000 / 0.5000 | 0.5000 / 0.5000 / 0.5000 | 1000 |

## 4. The four bugs
- **B1** (`waterfall.py`, `fund_design.py`): with `s_b` a year of non-positive net receipts is live when either target is positive; other runs keep `A > 0`.
- **B2** (`waterfall.py`): `NoHook.cap_cut` returns no cut and the whole release as the rebate, so `fund_cap` with `replace` and no hook runs.
- **B3** (`levy.py`): a misspelt `corporate_levy` is a `ValueError`, checked before the grid is read.
- **B4** (`waterfall.py`): an int `l_bound` set directly in `cfg` counts as its float.
Defaults are unchanged by construction (B1 branches on `s_b`; B2 to B4 only act where the code raised or ignored a value).

## Runs
Study 48483186851 (read). `standard-checks` 48483250353 was red on three tests: the stale `s_empty_*` keys read by the screening drivers and the budget total (8,427, not 8,428); fixed in the next push.
