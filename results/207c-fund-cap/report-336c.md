# 336c: a cap on the fund above its target (report)

Brief 336c, study run 48261180373 (read), commit e61c5b64, 200 paths per seed, seeds 20261118, 20261125, 20261201, 300 years. Specification `model-specs/fund-cap.md`. All numbers are medians over paths, then over seeds, from `tables.md` (the full tables) and `runs.jsonl.gz` (one row per cell and seed). The 207c report of the same folder is `report.md`; this one is separate. The model is a model: nothing here is a claim about the real world, and no default changed.

Setup: the cap holds L at or under c times L*. What sits above it is released, never below L*, never what the 313c cover floor or the deferred refunds need. `replace` buys faster tax cuts with the release (when no tax is left to cut, the rest goes back to payers as a rebate); `rebate` returns it to payers at once. Situation a is the slow one, b the fast one. c = 2, 3, 5, 10.

![The fund on a log axis](fund-log.png)

Figure (fund-log.png): fund, % of GDP, median path, to year 300, log axis. Run 48261180373, brief 336c, commit e61c5b64.

## 1. Where the cap binds
- It binds on 100% of paths in every cell. The first year is 8 (c = 2), 11 (3), 14 to 17 (5) and 23 to 27 (10), the median over paths.
- With the cap off the fund is huge: year 50 median 427% of GDP in a and 581% in b; year 300 is 1.64e4 in a and 3.38e5 in b.
- With the cap on, year 50 is 15 to 16% (a, `replace`), 43 to 154% (a, `rebate`), 70 to 233% (b, `replace`), 147 to 431% (b, `rebate`). L over L* in the last year is 0.69 to 0.95, below 1: after the taxes are all replaced the rule has released what it could, and the fund then follows the target, not the cap.
- The cap does not stop the growth. After about year 150 the fund still rises without bound in every cell (year 300: 2.0e3 to 2.6e3 in a, 2.3e4 to 2.6e4 in b), only about eight times smaller than with the cap off in a, and about thirteen times in b. The run has no limit on the target itself; the cap limits the surplus over it, and the target keeps growing with the model's refund bills. This is a result about the model, not a defect I can see in the release code.

## 2. The six and the nine (years to replace, median)
| | off | replace c=2 / 3 / 5 / 10 | rebate c=2 / 3 / 5 / 10 |
|---|---|---|---|
| a, six | 46.8 | 5.0 / 6.3 / 10.0 / 17.8 | 88.2 / 56.3 / 49.0 / 47.0 |
| a, nine | 109.7 | 156.7 / 147.0 / 147.2 / 23.3 | 274 / 247 / 236 / 194 |
| b, six | 22.0 | 4.7 / 6.3 / 11.0 / 21.0 | 33.7 / 22.0 / 22.0 / 22.0 |
| b, nine | 49.3 | 55.7 / 55.8 / 31.8 / 29.3 | 97.5 / 69.8 / 57.3 / 49.3 |

- `replace` brings the six forward a lot (a: from 46.8 years to 5 to 18; b: from 22 to 5 to 21). The release is spent in years 1 to 20 (see section 6).
- `replace` does not help the nine in a for c = 2 to 5 (147 to 157 against 110 off), and the share that never reaches nine stays about the same as off (21 to 30% against 25%); only c = 10 gives 23 years.
- `rebate` slows both: in a the six take 88 years at c = 2 (47 off), and the nine are never reached on 97% of paths at c = 2 (25% off), 63% at c = 3, 49% at c = 5, 44% at c = 10. In b the six are unchanged from c = 3, the nine slower (49 to 98 years).

## 3. The burden
- WDT before the rebate is identical in every cell (a: 4.29, 5.66, 7.68% of GDP for the ten years to 50, 100, 150; b: 16.77, 21.36, 20.93). The cap changes the use of the fund, not the tax collected.
- Net of the rebate: `replace` is at off's level in a (4.14 to 4.28 against 4.29 at year 50). `rebate` lowers it: a, c = 2, year 50 is -0.28% of GDP (rebate 4.80%); c = 3, 1.37; c = 5, 1.55; c = 10, 1.68. In b `rebate` c = 2 is 6.20 against 16.77 off.
- The rebate in year 300 is large in b (246 to 321% of GDP in the last ten years) because the base has grown to hundreds of times GDP; read it with the fund, not as a flow to plan on.

## 4. The severity marks
- Paths with unpaid refunds, out of 600: a, off 170, `rebate` 225 to 268, `replace` 360 to 386; b, off 5, `rebate` 11 to 18, `replace` 14 to 37.
- Paths with political failure: a, off 322, `rebate` 561 to 598, `replace` 590 to 600; b, off 184, `rebate` 363 to 577, `replace` 420 to 600.
- Severity (310c marks) where refunds fail: a, the median peak is 3.95% of GDP off, 2.84 to 3.64 `rebate`, 4.61 to 4.88 `replace`, with a worst case up to 28.39 (`replace`) against 19.80 off; the total unpaid up to 87.91 against 42.25. In b the median peak is 0.41 off and 0.71 to 3.24 with the cap.
- So the cap costs safety. Releasing the surplus leaves the fund thinner when the refunds come, and `replace` (which also cuts the tax base sooner) fails more often than `rebate`. The floor and the backstop hold the books (tests, I1 and the rest), but the promise is met late more often.

## 5. What it says
In this model the cap with `replace` is a fast way to the six (years instead of decades) and pays for it with more unpaid refunds and more political failure; `rebate` is a weak lever that slows the replacement and also raises both. The large cap c = 10 is the mildest on every mark and still raises the failure counts. Neither use stops the fund from growing late. Which trade is acceptable is a design decision for the author; I make no default change.

## 6. Limits
- The tables' windows start at year 50, so the table "Cap release spent on cuts" reads 0.00 in every row: the spend on cuts happens in years 1 to 20 (a check at 20 paths, one seed, a, `replace`, c = 2, 100 years: 0.52% of GDP a year in years 1 to 10, 0.42 in years 11 to 20, 0 after; every path). I did not change the study for it; a window from year 1 would need a new run.
- Three seeds of 200 paths; the medians of seed rows differ by a few percent in the long-run cells.
- The cap-off run is byte for byte main's (checked locally against main, outputs equal except `levers_sha256` and the listed override).
