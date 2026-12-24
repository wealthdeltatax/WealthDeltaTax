# 219c: fund running cost as a share of fund assets

Status: built; early check run (legacy arm, `median_mid`, 200 paths, seed 20261118); the stop rule did not trigger.

## 1. Build

`o` in `model/model_v3/core/waterfall.py` is now **basis points of fund assets a year** (default 0). The year's cost is

`cost_t = o / 10,000 x (S + L)` at the **start of the year, after the year's revaluation and before refunds are paid**.

This placement is the guru's and is **Proposed**; it is stated in the code (docstring, step 3) and here. The rest of step 3 is unchanged: the cost is paid from cash, then L (S is for refunds only); what neither pays is a fund failure (`cost_unpaid`) and is carried to the next year, where it is paid first from cash, then L, and is not charged again as a percentage. **An empty fund (S + L = 0) has no new cost.** `gdp` is no longer needed when `o > 0` (the refusal is removed); the argument is kept for callers and unused. No other step of the year, no return and nothing in the runner or the household arm is touched.

Register row **I-D8m** is the same row, unit changed to basis points of fund assets a year, low / central / high **5 / 20 / 55**, labelled **(J)**, a guess; source note OA-20261130-09 (NBIM 3.9 bp, NZ Super 26 bp, Somerset 41 to 49 bp, Alaska 55 bp; the high case includes external manager and performance fees). No new row: the register stays at 324 inputs. Regenerated: `inputs.json`, the display spec (`unit: bp`), page cards, the outputs fixture; the `inputs.json` hash in `project/restructure/move-tripwire-baseline.json` is re-pinned (the legacy digest and the other baselines are unchanged).

## 2. Early check

`early_check.py` (this folder; output `early_check.json`). Legacy arm, `median_mid`, 200 paths, seed 20261118, the 208c settings: waterfall `n` 3, replacement rule p 0.75, x 5% a year, extra cut E1, the 207c schedule. L is the median over paths, pounds billions, real. "Fill" is the year both reserves are first at target (paths that never fill: 0 in every row).

| Setting | o (bp) | Median fill year | Paths with unpaid refund | Paths with unpaid cost | L year 25 | L year 100 |
|---|---:|---:|---:|---:|---:|---:|
| With replacement | 0 | 6 | 4 | 0 | 12.6 | 0.0 |
| With replacement | 5 | 6 | 4 | 0 | 13.5 | 0.0 |
| With replacement | 20 | 6 | 4 | 0 | 14.1 | 0.0 |
| With replacement | 55 | 7 | 5 | 0 | 7.0 | 0.0 |
| Waterfall alone | 0 | 6 | 0 | 0 | 512.0 | 866.3 |
| Waterfall alone | 5 | 6 | 0 | 0 | 512.0 | 866.3 |
| Waterfall alone | 20 | 6 | 0 | 0 | 512.0 | 866.3 |
| Waterfall alone | 55 | 6 | 0 | 0 | 512.0 | 866.3 |

**Stop rule:** 20 bp moves the median fill year by 0 years (6 to 6); the limit is 2. Not triggered.

Readings (numbers only from the table). With the replacement rule L at year 100 is 0 in the median at every `o`, so by then L is spent on replacement; the cost is not what empties it. L at year 25 is higher at 5 and 20 bp than at 0 (12.6, 13.5, 14.1) and lower at 55 (7.0); I did not trace why the small costs raise it (a plausible cause is that the cost slows the cuts, which keeps L larger, but this was not tested). No path has an unpaid cost at any `o`. Waterfall alone: L is the same to the last digits across `o`, because the cost is met from the year's cash before the surplus is released, and the cap releases the rest. So in that setting the cost reduces what is released, not L.

## 3. Are the returns already net of fees?

The legacy arm's fund return is the path's market return, drawn from the JST real total return on wealth (I-D1a, I-D1b, I-D1b2, source `data/rates/JSTdatasetR6.xlsx`). That is an asset-class total return built from index price and yield data. Nothing in the register or the specs says it is net of fund management fees, and an index series is normally gross of them. So on the legacy arm `o` is **not** a visible double count. **It cannot be told for the household arm's `safe` fund return** (the net financial class return, I-D1i and the `fund_return` axis): its description does not say whether fees are inside. Reported as a **possible double count** on that setting. No return was changed.

## 4. Acceptance

- `o` = 0 identical to main: waterfall result arrays hashed (sha256 over every array key) on 60 years x 200 paths of random receipts, refunds, returns and GDP, **without hook** (`4becaa51b7fa`) and **with the replacement hook** at E3, n 3 (`ca3a304eae07`): equal to the hash from `origin/main`'s `waterfall.py`, with `o` absent and with `o` = 0. Switch-off outputs: the tripwire passes (legacy digest, pack, evaluation hashes unchanged).
- Hand-number test (`test_running_cost_is_basis_points_of_assets_at_the_start_of_the_year_after_the_return`): 100 bp of S 12 + L 12 is 0.24; with a 10% return first it is 0.264; zero at `o` 0; an empty fund has no cost.
- Unpayable cost (`test_a_cost_cash_and_l_cannot_pay_is_a_fund_failure_and_is_carried`): 1,000 bp of a 1,000 S with no cash and empty L is a `cost_unpaid` of 100 in year 1, carried; next year L (refilled to 12) pays 12 of the carried 100 plus 2.4, leaving 90.4; cash pays it when there is enough.
- Early-check table: section 2. Register checklist: section 1.

## 5. Readings and a note for the guru

- The placement at the start of the year, after revaluation, charges the cost on the year's grown assets; it is a convention, not tested against the end-of-year or the average balance (the note suggested average assets).
- The household early check for 208c still waits for 214c.
