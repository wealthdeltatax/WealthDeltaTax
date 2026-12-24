# 498c: the size of the short reserve (S1; no grid run yet)

## Stopped: "moved from L" has no lever
The long target is `L* = max(l A, n (D + Delta))` (`model/model_v3/core/waterfall.py`, `Lt = np.maximum(lA[t], n * (D + Delta))`), with l = 3 and n = 3 in these runs. Holding the total target when S goes up needs `L*` minus the added S. No setting does that: lowering l only moves it in years when the floor binds (and runs out at s = 9), and lowering n does not give the same total. The brief says to report and stop. The "added" way is built and ready.

Proposal (for the guru): a lever, default off, that takes `(s - 6) A` off `L*`, floored at 0, with a neutrality test; it needs `model/` in Touches. The other choice is to run "added" alone. With the cap flag off, surplus already stays in L above target, so the two ways differ only in the target L is filled to and the pause reads, not in the rule for cash above it. How much that changes the results is not measured.

## The read of the existing 488c and 489c results
- **The series do not hold the L draws** (no `dL_refund` column, and no tier 1 years), so how often, how large and how early S runs out cannot be read from them. The driver records these from each walk.
- **Today's S is 6 A**, not the register's 3 (`results/headline/run.py`, `FUND`); L's floor is 3 A.
- Tier 1 by scenario (489c, 10,000 paths): X5-y30-a 72.5%, res10-a 56.8 to 65.4%, X2-y30-a 39.8%, X1-1929-y5-a 26.6%.
- Refunds are lumpy (all refunds, not only L's; % of GDP; 489c, average over ten seeds, at report years 5, 10, 30, 60, 100, 200): the median path has almost none in a given year; P90 reaches 4.2 and P99 12.8 (X1-1929-y5-a, year 30). This points to rare large years rather than many small ones, but does not show it.

## Plan (`run.py --plan`, 140 s a cell-seed from 488c)
| grid | cell-seeds | runner-hours |
|---|---|---|
| added: s = 6 (control), 9, 12, 18, 24 and s_b 1.5; 8 scenarios, 3 seeds | 144 | 5.6 |
| the same plus "moved" for the five other arms, once the lever exists | 264 | about 10 |

`s_b` 1.5 (`S*` = 1.5 x the largest refund of the last 10 years, row I-D8g) is the brief's stress-based target. It replaces `s A`, so it can be smaller than today's S.

The driver sets s and s_b through the fund rows; a smoke run at 20 paths showed both take effect and that walks are stepped with S at 1.46%.
