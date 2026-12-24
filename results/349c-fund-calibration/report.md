# 349c: the fund's calibration: S on the refunds, L bounded, the cap on (report)

Study run 48396531806 (read), brief 349c, commit 037c0e5a, 210 jobs per situation (70 cells by three seeds), 0 failed. 268c council, `line_growth: cohort`, fixed threshold, tranche levy N 3, `fund_cost: government`, 200 paths by three seeds (20261118 to 20261120), 300 years. The wealth anchor is the arm's own: 341c is not merged. Full tables with every cell: `tables_a.md`, `tables_b.md`; the setting and its spec: `model-specs/swf-redesign.md` section 4a. A model result; no default changed. Shares are of 600 paths; "years" are the share of path-years after S first reached its target; S and L are medians over paths, percent of GDP (100 = one GDP).

Cells: S sized by A2 (receipts' mean, today) at s 3 or 6, A3 (mean refund) at s 3 or 6, or s_b 1, 2, 3 (times the largest refund of ten years); the l A part of L* as today, from A3, or at most 1, 2, 3 x GDP (the new lever `l_bound`); the cap flag off (extra case E0: the surplus stays in the fund) or on (E1, the register central: the surplus leaves, first for extra cuts).

## 1. How often S is short, and how big L gets (base: A2, s 3, L* as today, cap off)
| | S below S* | S empty at the refunds | L tops S up | refund unpaid | political failure | six / nine (never nine) | L / GDP at 25, 50, 100, 150, 300 |
|---|---|---|---|---|---|---|---|
| a | 53% of paths, 2.9% of years | 48%, 0.4% | 100%, 16.6% | 22% | 52% | 37 / 88 years (24%) | 226, 523, 905, 656, 12,980 |
| b | 32%, 0.3% | 9%, 0.0% | 100%, 15.6% | 1% | 41% | 18 / 41 (0%) | 306, 445, 1,373, 4,556, 302,000 |

S is rarely empty in years (0.4% or less of path-years) but is empty at least once in half the paths of a; L tops S up in every path in a sixth of the years; L is 130 times GDP at year 300 in a and 3,020 times in b (340c's finding, reproduced).

## 2. Sizing S on the refunds does not make S safer
| S sized (cap off, L* as today) | a: S empty paths / years | a: unpaid paths | a: political | b: S empty paths | b: unpaid paths | S / GDP at 300 (a) |
|---|---|---|---|---|---|---|
| A2 s 3 (base) | 48% / 0.4% | 22% | 52% | 9% | 1% | 1,213 |
| A2 s 6 | 20% / 0.1% | 8% | 47% | 0% | 0% | 2,392 |
| A3 s 3 | 100% / 26.7% | 61% | 61% | 100% | 39% | 0 |
| A3 s 6 | 100% / 20.3% | 61% | 61% | 100% | 37% | 0 |
| s_b 1 | 100% / 13.3% | 55% | 56% | 100% | 32% | 0 |
| s_b 2 | 100% / 7.5% | 55% | 55% | 100% | 26% | 1 |
| s_b 3 | 100% / 5.4% | 53% | 54% | 100% | 22% | 1 |
- A3 and s_b make S* small (1% of GDP or less from year 25, and 0 to 1% at year 300 against 12 to 24 times GDP with A2) because the refunds are small in most years and vanish when the taxes are replaced. S is then empty in every path and a refund goes unpaid in 22 to 61% of paths: the opposite of the aim. A3's S* is zero wherever the five-year mean refund is zero (my reading, not separately measured), so a spike would meet an empty S. s_b is the better of the two (the largest refund of ten years keeps a memory of the spike) and gets better as s_b rises, but at s_b 3 it still fails in 53% (a) and 22% (b).
- The best S is today's unit with a larger multiple: **A2 with s 6** halves S empty (48% to 20% of paths in a, 9% to 0% in b), cuts unpaid refunds from 22 to 8% (a) and from 1 to 0% (b), and does not slow the six or the nine (38 / 89 years against 37 / 88). The cost is a bigger S: 24 times GDP at year 300 against 12 (the receipts-based unit carries the arm's base growth; 341c's question), 46 against 23% of GDP at year 25.
- Not looked at: in which years the A3 and s_b failures fall. The S-empty share of path-years for them includes the late years when S* has gone to zero and L pays the refunds, so read the unpaid column, not the empty column, as the measure.

## 3. Bounding L*
- With the cap off, a bound of 1, 2 or 3 x GDP changes nothing at any year: the rows are identical to the unbounded ones (L* only sets the pause and the release, and, I infer, the l A part is below 1 GDP until the late years: not separately measured). L stays at 130 times GDP (a) at year 300.
- `a3` (the l A part from the mean refund) lowers L at year 100 from 905 to 288 and at year 300 from 12,980 to 5,925 (a), from 302,000 to 221,575 (b), and costs the promise a little (a: unpaid 22 to 27%, political 52 to 62%; b: 1 to 2%, 41 to 53%). It does not bound L.
- With the cap on, L is bounded exactly as set: 100, 200, 300% of GDP at year 300 for 1, 2, 3 x GDP (A3: 94 to 100%). Before year 300 it is 0.

## 4. The cap flag on
- It does what it is for and more: the surplus leaves at once, L is 0 at years 25 to 150, the six are replaced in 2 years (a and b) against 37 and 18 off, and the nine in 138 to 183 years in a (88 off) with the never-nine share down from 24% to 12 to 21%.
- It costs the promise: political failure in 100% of paths in both situations (52 and 41% off) and S below S* in 98 to 100% of paths; refunds unpaid in 55% of paths in a (22% off) and 9% in b (1% off); with A3 or s_b on top, 100%.
- Where the surplus goes (median path, run total, percent of GDP-years), A2 s 3: a released 635, of which 31 went to extra cuts; b released 17,969, 31 to extra cuts. Once the six are replaced there is nothing for extra cuts to buy, so 95% (a) to 99.8% (b) of the release leaves the fund unused; the model books it as leaving and gives it to no one (336c's rebate does give it to payers). This is the same behaviour 336c found: a cap spends the fund in the first years and the promise is met late.

## 5. Ranking and the proposal
Ranked by unpaid refunds, then years with S empty, then L at year 300 (`tables_a.md`, section 2): the best cells are A2 with s 6, whichever L* bound, cap off; the cells with the cap on are at best at 22% unpaid in a, and the A3 and s_b cells are worse than the base. No setting tested has both S rarely short and L bounded: L is bounded only with the cap on, which empties it and puts political failure at 100%.

**Proposal for the guru, not a change:** for the headline, S on **A2 with s 6** (a lever file row, `I-D8f`, no new code), the l A part of L* as today (the bound is a no-op while the cap is off and `a3` only trims L), and the cap flag a decision for the author. Costs: S is 24 and 12 times GDP at year 300 in a and b with the arm's growth; L stays 130 and 3,000 times GDP with the cap off; with the cap on the six come in 2 years and the promise fails in half the paths in a. What would test the middle path is 336c's `fund_cap` (a multiple of L*, which keeps the 313c floor and the refund promise) with L* bounded at a few times GDP: not run here. 341c's anchor is the other lever on the growth of A and L: rerun this under `external` when it merges.

## Limits
The anchor is the arm's. One levy (N 3), one point, one opening reserve (0.5% of year-1 GDP). `l_bound` multiples 1, 2, 3 only. Percent of GDP uses the same year's GDP. The "refund unpaid" count is any unpaid refund in any year, not weighted by size (310c's severity marks are not in this study). The tests of the new lever and the budget ran on Actions; no checks were run by hand for this brief.
