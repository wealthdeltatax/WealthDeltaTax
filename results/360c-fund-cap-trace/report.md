# Trace of the `fund_cap` `replace` cells (360c)

Read-only analysis; no `model/` file, default or register row changed. Run 48661634879 on Actions (driver `results/360c-fund-cap-trace/run.py`, 350c's own cell machinery, 50 paths, 30 years, seed 20261118, x 20, both situations; the brief's tiny case is situation a). Every number below is from that run's log, read per job.

## Verdict

**The code does what the spec's rule says, and the rule defeats the spec's own claim. It is a design defect in the `replace` use, not a coding slip.** `fund-cap.md` says "L never falls below L* by a release (c >= 1)". That holds only against the L* of the year of the release. The release X is spent as a cut whose annual cost is X (the water-filling in `replacement.py:_fill` turns `rem` pounds into `rem / base` of the original, so the cut costs `rem` a year, line 170); from the next year that cost is part of D, and L* reads `n x (D + Delta)` (`waterfall.py:191`, n = 3). One release of X therefore raises L* by about 3 X in the next year, while L has just fallen by X. L ends below L*, below the pause level p L* (p 0.75), and the fund then pays D, the revenue of the cuts already made, from L every year until L is 0. Nothing is paid back to the payers (`rebate` 0 in every year) and nothing in the rule stops this, whatever c is. So the `replace` cells are not a bounded fund with a cap; they are a one-off spend of the accumulated surplus on cuts the fund cannot carry.

## The tiny case reproduced

Situation a, x 20, `fund_cap` 3 with `replace`, `l_bound` 2 x GDP (50 paths, 30 years):

| cell | six finish (paths) | political failure | L at year 30, % of GDP |
|---|---|---|---|
| a: replace c 3, `l_bound` 2 (the cell) | 96% (median calendar year 13; start years 7 to 11) | 82% | 0.00 |
| a: replace c 3, `l_bound` off | 96% (13) | 82% | 0.00 |
| a: rebate c 3, `l_bound` 2 | 0% | 2% | 60.15 |
| a: no `fund_cap`, `l_bound` 2 | 0% | 0% | 291.03 |
| a: no `fund_cap`, `l_bound` off | 0% | 0% | 291.03 |
| b: replace c 3, `l_bound` 2 | 100% (13.5) | 64% | 0.00 |
| b: rebate c 3, `l_bound` 2 | 0% | 2% | 81.23 |
| b: no `fund_cap` (either `l_bound`) | 0% | 0% | 360.11 |

The six finish 5 to 6 years after the start in the path below (the 350c report's "1 to 9 years" is the same thing seen at other c and x). With `rebate` the same L is released to the payers, L* does not rise and L stays bounded; with no cap L grows to 291% (a) and 360% (b) of GDP.

## The trace, one path (a, path 0; % of that year's GDP)

L before the release is L after every other step of the year; X is L minus 3 L* (the spec's formula, before the limits that never bind here); "cut" is what the hook bought.

| year | L before release | L* | cap 3 L* | X | cut | D | L end | Phi six | started | paused |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 43.02 | 19.85 | 59.6 | 0 | 0 | 0 | 43.02 | 0.000 | 1 | 0 |
| 10 | 53.99 | 28.22 | 84.7 | 0 | 0 | 0.01 | 53.99 | 0.005 | 1 | 0 |
| 11 | 70.18 | 23.46 | 70.4 | 0 | 0 | 0.04 | 70.18 | 0.010 | 1 | 0 |
| **12** | 74.03 | 23.10 | 69.3 | **4.73** | **4.73** | 0.08 | 69.30 | 0.600 | 1 | 0 |
| **13** | 73.35 | 18.44 | 55.3 | **18.03** | **18.03** | 4.87 | 55.33 | 1.000 | 1 | 0 |
| 14 | 37.22 | **72.10** | 216.3 | 0 | 0 | **23.57** | 37.22 | 1.000 | 1 | **1** |
| 15 | 30.48 | 72.10 | 216.3 | 0 | 0 | 23.57 | 30.48 | 1.000 | 1 | 1 |
| 16 | 9.69 | 72.10 | 216.3 | 0 | 0 | 23.57 | 9.69 | 1.000 | 1 | 1 |
| 17 to 30 | 0.00 | 96.13, then 72.10 | | 0 | 0 | 23.57 | 0.00 | 1.000 | 1 | 1 |

Line by line:
1. Before the start the fund fills and, under E0 (the surplus held in the fund), the residual keeps going into L (`waterfall.py:224-225`), so at the start L is 43 against L* 20 (2.2 times), and 74 against 23 (3.2 times) by year 12. That is why the cap, which only bites above 3 L*, first binds at year 12.
2. Years 12 and 13: X is 4.7 and 18.0 (22.8 in all). `cap_cut` (`replacement.py:182-186`) spends it through `_fill`, which adds `X / (sum of the open taxes' base)` to every open tax's share of the original. Phi six goes from 0.01 to 0.60 to 1.00 and the nine's D reaches 23.57, a year's cost of the cut equal to the 22.8 released.
3. Year 14: L* is `3 x (23.57 + 0.46) = 72.1`, up from 18.4 (the year-13 value) because D entered it; L is 37.2, below p L* = 54 (`paused`, `replacement.py:195`) and far below L*. The pause only stops planned steps; D is still due every year.
4. Years 14 to 17: D (23.6) is paid cash first, then from L (`waterfall.py`, step 5, `replace()`); the fund's cash does not cover it, L runs down 37, 30, 10, 0, and from then the unmet D is the political failure.

The median over paths hides this in the calendar-year table of the run's log: X is large in one or two years of each path and those years differ by path (start years 7 to 11), so the median of X is 0 while Phi six moves from 0 to 1 between years 11 and 14. The path shows it.

## Which line makes L end at 0

`waterfall.py:233-236`: `X_c = max(L - c Lt, 0)` uses the `Lt` read at step 5 of the same year (`waterfall.py:191`, before the cut), and `L = L - cuts - back` (line 236) leaves L at about `c Lt_old`. `replacement.py:170` (`_fill`) makes the cut cost X a year. The next year's `Lt` is `n (D + Delta)` with the new D (`replacement.py:158`, `waterfall.py:191`). L ends the release at about `c Lt_old` (55 after year 13 here) while the next year's L* is about `n` times the annual cost just bought (72), so L is below L* whenever `c Lt_old < n x (the cost bought)`: here 55 against 72, with the surplus built up above 3 L* under E0 (item 1 above) bought in two years. It is the release being spent on cuts that raise L* faster than L fills, as the brief suspected.

## `l_bound`

`l_bound` caps only the `l A` part of L* (`waterfall.py:132-137`; line 137 is `lA = min(lA, g x GDP)`); `Lt = max(lA, n (D + Delta))` (line 191), and the second term is not capped. In the tiny case at x 20 L* without replacement peaks at 68% of GDP in both situations (the reserve unit A at most 22.7% of GDP), below the smallest g tested (1 x GDP = 100%), so the cap never binds; with `replace` L* reaches 126% of GDP but that is the `n (D + Delta)` term. The columns of the traced cells with `l_bound` 2 and off are identical (the cell rows of the table above, and every column of the run's per-year log). So the no-effect in most groups is `l_bound` sitting above `l A`, not a defect. I traced x 20 only: the 350c groups where it differs (a few, mostly in b) come from other x or c and are not explained here; if the author wants that explained, a trace at x 30 in b would do it.

## For 288c's labels

- The `fund_cap` `replace` rows are not "the cap holding L at c L*": label them "the release is spent as cuts that raise L* by n times their cost; L ends at 0, political failure 64 to 100%", and do not read them as a result about a bounded fund.
- The `fund_cap` `rebate` rows are the cap working as specified (L bounded, replacement stalls).
- `l_bound` 1 to 3 x GDP: no effect where L* from the receipts stays under g x GDP; the label is "does not bind", not "tested and null".

## Suggested fix (not made; entered in `project/brief-suggestions.md`)

Price the release with the L* it creates. In `waterfall.py:233`, X should satisfy `L - X >= c x max(lA, n (D + y + Delta))` with `y` the annual cost the cut buys (`y = X`, `replacement.py:170`); with the `n (D + Delta)` term binding that is `X <= (L - c n (D + Delta)) / (1 + c n)`. It needs `cap_cut` (`replacement.py:182`) or a hook method to return D + Delta, or the release can be spent on a cut worth `X / (1 + c n)` a year. The author decides which; `fund-cap.md` must then say that L* is read after the cut. This is a model and spec change, so a brief for the guru, not this one.
