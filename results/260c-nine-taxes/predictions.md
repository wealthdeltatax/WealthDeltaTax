# 448c: predictions (agent 6, 2026-12-19, written before any run)

Guesses to be scored, not results. Basis: 444c's report (council shape, level 8%, x 34, rho 1, situation a: block 47% at year 30 and 90% at year 100; the three's completion is slow, the six's median year 67); the per-tax table (design.md section 1): corporation tax is 10.7% of the nine's pounds and 48% of the six's; its gross-income shape puts 26.9% on D10, almost the same as NICs (26.5%) and unlike VAT (17.7%). The marginal households (those whose sign decides the block) are the wealth lines D6 to D10a, whose bills are small beside their relief. Block = adults, cut 0 unless said, a and b never pooled; "points" are percentage points of the block.

| # | Measure | Prediction | Why |
|---|---|---|---|
| 1 | Case A reproduces 444c | identical to 1e-12 on the series; year 30 and 100 means within the seed range of 47% and 90% (a) | the same code and weights: a test, not a finding |
| 2 | Shapley sums | the nine contributions sum to v(all) - v(none) to 1e-12; IHT and CGT are 0 | by construction |
| 3 | Ranking by Shapley at year 100, rho 1, a | income tax first, then NICs and VAT; corporation tax fourth; each within 40% of its share of the pounds | the pounds dominate once the three have retired |
| 4 | Corporation tax's Shapley share of v(all) - v(none) at year 30, rho 1, a, cut 0 | 20 to 40% (its pounds share among the six is 48%) | at year 30 only the six have retired; its gross-income shape sends 27% of the pool to D10, who are mostly payers, so each pound counts for less |
| 5 | Leave-one-out of corporation tax, block points | year 30 a: 8 to 20; year 100 a: 0 to 4; year 100 b: 0 to 8 | the block near 47% at year 30 is steep in the relief; at year 100 the three carry the relief |
| 6 | Interaction residual of the leave-one-out values | at year 100 the sum of the leave-one-out values is under 40% of v(all) - v(none) (each tax alone is not decisive); at year 30 it is 60 to 110% | saturation at year 100; at year 30 the six are all needed |
| 7 | Cut 2,500 against cut 0 | corporation tax's Shapley share at cut 2,500 is above its share at cut 0 | its pounds are large per household at the top of the income range |
| 8 | rho 0.4 against rho 1 | the three's Shapley shares at year 100 fall by 25 to 60% of their rho 1 value; corporation tax's share rises | the cap lowers the three's pounds only |
| 9 | Case C (employee-NICs shape) against A | within 1 point at years 30 and 100 | the shapes differ by under 2 points in every decile except D1 |
| 10 | Case C' (VAT shape) against A | within 3 points, sign not predicted | flatter: more to D1 to D6, less to D7 to D10; the marginal lines are D6 to D10a |
| 11 | Case B (all capital, by wealth line) against A | year 30 a: -2 to -10 points; year 100: -2 to +1 | D1 to D8 lines hold little equity and lose the relief they had under A; D9, D10a gain it; D10b and above stay out (their bill is £115,000 a year an adult and more) |
| 12 | D10b and the Rich List in the block | out in every case, every year | the capital pool per D10b household (about £40,000) is under their yearly bill |
| 13 | Case E, foreign leakage f = 0.4 on B | block 5 to 18 points below A at year 30 (a), up to 5 below at year 100 | 60% of the capital leg lost, and B already moves relief away from the middle lines |
| 14 | Spread over the D grid | at year 100 (a, rho 1, cut 0) the largest minus the smallest case within 3 points; at year 30 within 15 | the three carry the relief late; early the six, of which corporation tax is half |
| 15 | Situation b | the same signs as a; the year-100 effects of a case are no larger than 1.5 times a's | b's block is lower but its marginal lines are the same |
| 16 | Seeds | the range over three seeds under 1.5 points for every block | 444c: seed ranges under 1 point |
| 17 | Leakage identity | the corporation-tax relief lost at f = 0.4 equals 0.6 x K x the pool, exactly | a test: the pool is conserved except by E |

## What would change my mind
3, 4 and 11 rest on the equity proxy for wealth lines (design.md Q3); a proxy that puts more equity in D6 to D8 would move 11 toward 0. 10 rests on the marginal lines being D6 to D10a, which is read from 434c's by-line table at 8%, not from this arm at year 30.

## Disclosure
After this file was written a 20-path, one-seed smoke of the driver was run to test the code and its tables were looked at once (case A at rho 1, situation a: stamp duties led the year-30 Shapley values). No prediction was changed. The smoke is not a result.
