# 321c: government spending that does not grow with GDP

Run 48044711875, brief 321c, commit e53ddae7. Both situations, constant levy and tranche N 3, `fund_cost: government`, 200 paths x 3 seeds (every cell pooled over three seeds, 600 paths), 300 years, x 23.7 (a) and 49.4 (b). Full tables: `tables.md`.

**e is assumed, none is estimated.** The model measures how large e would have to be for the result to change. The 310c severity marks are merged and are not in this run.

## Checks (read first)
- e = 1: 0 differences against today in both situations; every 311c lever at 0: 0 differences; e = 1 leaves the base array untouched (F is None); e = 0.5 changes M1d (live).
- Neutral check: the base reproduces 268c (a 236 / 2, b 193 / 0, political / fund failure counts) and 311c's base cell (six 40 / 54 a, 21 / 23 b; nine never 19.5% in a, constant levy).

## What e does
- **The six do not move.** The six's median and P90 are the same at every e from 0.5 to 1.5 (a 40 / 54, b 21 / 23; N3 40 / 55 and 21 / 23). They are set by the pace floor (306c: 6 x ceil(100/x) years, 30 in a, 18 in b), not by the replaced revenue. At e = 1.5 in a, 0.2% (constant) and 0.3% (N3) of paths never finish the six; elsewhere 0.0%.
- **The nine, situation a, move a lot.** Never share, constant levy: 0.0% at e 0.5, 2.0% at 0.7, 6.7% at 0.8, 13.3% at 0.9, 19.5% at 1, 38.8% at 1.25, 58.0% at 1.5. Political failure follows (11.5% at 0.5, 50.5% at 1, 85.2% at 1.5). Situation b: nine never 0.0% up to e 1.1, 0.5% at 1.25, 8.3% at 1.5.
- **The gap** (payers' wealth growth over the replaced revenue's growth, years 25 / 50 / 100): a, 1.01 / 1.35 / 1.77 at e 0.5 against 0.54 / 0.72 / 1.06 at e 1 and 0.06 / 0.08 / 0.34 at e 1.5; b, 3.17 / 3.15 / 2.87 at 0.5 and 2.69 / 2.51 / 2.16 at 1. Below e of about 0.6 in a the payers outgrow the replaced revenue at year 25 and the gap stays above 1 for all of 100 years.

## Break-even e (tables.md section 2; linear interpolation on the grid, never extrapolated)
| | a constant | a N3 | b constant | b N3 |
|---|---|---|---|---|
| e that saves 5 or 10 years on the six | not reached in range | not reached in range | not reached in range | not reached in range |
| six within 25 years in 90% of paths | not reached in range | not reached in range | at base (e = 1) | at base (e = 1) |
| nine never share falls to 10% | e 0.85 | 0.858 | at base (0.0% at e = 1) | at base |
| nine never share falls to 5% | 0.764 | 0.779 | at base | at base |
| e above 1: nine never share reaches 40% | 1.27 | 1.25 | not reached in range (8.3% / 7.7% at 1.5) | not reached in range |

- In a the six stay finishing in every path up to e 1.25 (0.0% never), so at the 40% break-even (e of about 1.25 to 1.27) the six still finish; they fail in 0.2 to 0.3% of paths only at e 1.5.
- In b the nine are already at 0% never at e = 1, so the lower break-evens are "at base"; the upper one is not reached by e 1.5.
- In words: spending would have to grow about 15% slower than GDP (e 0.85) to bring the nine's never share in a down from 19.5% to 10%, and about 24% slower (e 0.76) to 5%. No e in range shortens the six, because the six are bound by the pace floor, not by the replaced revenue.

## The spending package (tables.md section 3)
No e in range saves 5 years, so e* is 0.5 (marked `at max`) and the package rows are e 0.5 with the packages.
- **S1 0.2 + debt 0.5, a constant levy:** nine never 0.0% with e and package, 0.0% with e alone, 8.7% with the package alone (19.5% base). Political failure 3.2% joint, 11.5% e alone, 30.5% package alone (50.5% base).
- **T1 0.75, a constant levy:** six 35 / 47 with e and package and with the package alone (40 / 54 base), so e adds nothing to the six. Nine median 83 vs 84. Political failure 3.8% joint, 34.5% package alone.
- **Overlap and double count.** S1 (a share of the replaced revenue's level) and e (its growth) both lower the replaced revenue, and a package built from both counts the same relief twice if the two single effects are added. They overlap: political failure falls 39.0 points with e alone and 20.0 with S1 + debt alone (sum 59.0, more than the 47.3 points the joint cell shows from a base of 50.5). Nine never share shows the same: e alone already reaches 0.0%, so the package adds nothing. The gap rows are identical for e alone and the joint cell, because S1 and the debt inflow are level effects and the gap is a growth ratio. T1 acts on a different mechanism (shock absorption) and its effect on the six is not changed by e.
- Not a forecast.

## Reading
- Spending growth is a lever for the nine's tail, not for the six. In a, the nine's never share is sensitive to e (about 6 points per 0.1 of e near 1); the six are insensitive. In b, both are insensitive except at e above 1.25.
- The break-evens depend on x (a 23.7, b 49.4; the pace rule steps in x at x = 100/6, and 312c adds a smooth rule); with another x they move.

## Files, layer, budget, tripwire
- Layer: the model layer (`core/replacement.py` the growth factor, `core/effects.py` the lever). Budget rows touched: `core/effects.py` 130 / 150, Core group tests 2,983, Total tests 5,916 (block sums equal Total); `core/replacement.py` 205 of 250 lines. Tripwire: `levers_sha256` re-pinned in `project/restructure/move-tripwire-baseline.json` (levers.json gained `effect_spend_elast`); the tripwire check passes at e = 1.
- Study: `results/321c-effects-spending/{run.py,tables.py,tables.md,breakeven.json,checks.json,report.md}`, `.github/workflows/effects-spending.yml`.
