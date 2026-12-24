# 401c: how much of the result is the fixed return

## The answer

The failure pattern and the size of L both depend on the fixed return, strongly. Where the return falls with the fund's size, the unreactive council fails in most paths unless the return stays at or above about 3.1% (halfway to the 4.74% mean) at the scale of household wealth or above. The proactive council keeps the failures small in size and short in time, but not rare when the return falls to the safe real rate.

This is a stress, not a forecast. No M is chosen. The unreactive fixed-return cells reproduce 398c's cells to the digit (a: 15.8% of paths in breach, fund 1,810% of GDP at year 100; b: 0.6%, 3,140%), so the baseline is run 8's.

Run 49106169073 (four jobs, 17 cells each, 0 failures, read from the logs; one seed, 20261118; 1,000 paths; 300 years; the reference point x 10, tranche levy N1). The full tables, every cell, are in `tables.md`.

## What was set

The lever `return_size_effect` (401c S1): the year's return is r_floor + (r - r_floor) / (1 + (K / (M x GDP))^q), with K the opening fund S + L.

- **M** (a multiple of GDP): 0.84 (the UK listed market, about 84% of GDP), 1.68 (twice it), 5.65 (household wealth at the run's start, 390c), 11.3 (twice it).
- **r_floor:** 1.46% (the real return on bills and safe assets, S10) and 3.10% (halfway to the 4.74% mean I-D1a).
- **q:** 1 and 2.
- **Council:** unreactive, and 364c's proactive control (`base_lag1`, a labelled choice).
- **Situations** a and b. Failure is read on the three axes of 382c: a breach is the replaced revenue not raised above 0.01% of GDP in a year, censored at the 300-year horizon.

The drawn return's spread falls with the fund as well as its mean, because the formula scales the draw's distance from the floor. This is in the lever note.

## Result by situation and council

Share of paths in breach (q 1 / q 2 in each cell). The fixed return is the baseline of each block.

| situation, council | fixed return | floor 1.46%: M 0.84 | 1.68 | 5.65 | 11.3 | floor 3.10%: M 0.84 | 1.68 | 5.65 | 11.3 |
|---|---|---|---|---|---|---|---|---|---|
| a, unreactive | 15.8% | 100 / 100 | 100 / 100 | 97 / 99 | 70 / 74 | 64 / 85 | 42 / 71 | 19 / 21 | 16 / 13 |
| a, proactive | 0.5% | 0.8 / 0.7 | 1.6 / 1.7 | 10 / 13 | 10 / 17 | 2.4 / 2.4 | 2.1 / 4.9 | 1.2 / 2.6 | 0.9 / 0.4 |
| b, unreactive | 0.6% | 97 / 97 | 94 / 97 | 66 / 80 | 14 / 33 | 0 / 0 | 0.1 / 0 | 0.1 / 0.1 | 0.2 / 0.2 |
| b, proactive | 0.0% | 25 / 20 | 29 / 25 | 25 / 29 | 3.7 / 11 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

- **Severity and persistence (unreactive):** where breaches are common they are also large and long. In a at the safe floor, 92% of paths are in breach for 100 years or more (M 0.84, q 1), and in b at M 0.84, 91% of paths have a gap of 20% of GDP or more at its worst. The proactive council has no path with a gap of 20% of GDP or more in a, and 0.6% or fewer in b. No path in a is in breach for 100 years or more.
- **Runway:** the lowest runway from year 50 is under 5 years in 100% of a paths at the safe floor with M 0.84 (unreactive), and in 65% of b paths (proactive). Under the proactive council the runway is short but the breach is small, because the council reinstates retired taxes.
- **Situation b at the 3.10% floor:** the pattern holds at every M and q (breach 0 to 0.2%, runway 30 years or more in 98 to 99.8% of paths).
- **Situation a at the 3.10% floor and M of 5.65 or more:** the breach share (19 to 21%, 13 to 16% at 11.3) is close to the fixed return's 15.8%. At M of 0.84 or 1.68 it is 42 to 85%.

## L's growth

The fund (S + L) over GDP, median over paths:

| | fixed return | floor 1.46% (q 1 / q 2), M 0.84 | M 5.65 | M 11.3 | floor 3.10%, M 0.84 | M 5.65 | M 11.3 |
|---|---|---|---|---|---|---|---|
| a, year 100 | 1,810% | 329 / 247% | 741 / 778% | 966 / 1,152% | 813 / 722% | 1,215 / 1,245% | 1,403 / 1,560% |
| a, year 300 (unreactive) | 183,947% | 21 / 21% | 21 / 21% | 31 / 25% | 54 / 29% | 9,863 / 5,240% | 17,801 / 13,034% |
| b, year 100 | 3,140% | 632 / 515% | 1,158 / 1,085% | 1,489 / 1,590% | 1,423 / 1,293% | 1,925 / 1,845% | 2,221 / 2,279% |
| b, year 300 (unreactive) | 445,577% | 46 / 46% | 91 / 49% | 1,869 / 828% | 11,776 / 8,712% | 24,824 / 17,453% | 35,124 / 26,254% |

- **Fixed return:** the fund reaches 18 times GDP (a) and 31 times (b) at year 100, and 1,839 and 4,456 times at year 300.
- **Return falling with size:** at year 100 the fund is 1.2 to 7 times smaller than at the fixed return (a, floor 1.46%, M 0.84: 5.5 times). At year 300 most safe-floor cells in the unreactive run have a median fund of 21 to 91% of GDP (b at M 11.3: 828 to 1,869%); their breach shares are 66 to 100%, except b at M 11.3 (14% and 33%).
- **Earned return:** in the fixed-return cell the median earned return is 4.7% to 5.0%. With the lever it is 1.5% to 3.9% at year 100, and rises again at year 300 where the fund has shrunk (a, M 0.84, floor 1.46%, q 1: 2.17% at year 100, 3.85% at year 300).

## What this does not say

- **No M is chosen.** The result says what happens at each M, not which is right. Whether a fund of 10 times GDP earns 3.1% is not tested here.
- **One seed.** Every share is one seed's 1,000 paths; nothing here measures the spread between seeds.
- **The spread of the draw also falls** with the fund in this formula (stated in the lever note). A form that leaves the spread alone would differ.
- **Why a lower return can reduce breaches.** In a, M 11.3 at the 3.10% floor has fewer breaches (13% to 16%) than the fixed return (15.8%). I did not test why.
- **The proactive council is one setting** (`base_lag1`). Other settings of 364c's variants were not run.
- **The three axes** use the shortfall rule of 382c; the retired flags are not read.
- **Not run:** other seeds, other levies and paces, the reference point's 10,000 paths, any other M, floor or q.

## Checks

- The lever's identity tests (S1, `standard-checks` green, run 49103935702): off equals run 8's cell; a very large M equals off within 1e-9.
- The fixed-return cells equal 398c's cells (a: 15.8%, 1,810%; b: 0.6%, 3,140%).
- All 68 cells ran in the four jobs; the logs have no traceback.

Files: `run.py`, `tables.py`, `tables.md`, `.github/workflows/return-size.yml`.
