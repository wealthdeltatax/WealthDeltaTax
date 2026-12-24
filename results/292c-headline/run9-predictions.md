# Run 9: predictions (guru, written before any run 9 part is dispatched)

By the guru, 2026-12-13, from run 8, the 389c S2 grid on the rebased pack (`results/389c-pack-rebase/report.md`), 364c, 385c, 386c, 391c, 397c, 398c and 401c. These are guesses to be scored, not results. Each names its measure, axis and cell; a prediction that misses is reported as a miss, not tuned. Basis: situations a and b are never pooled; the rebased pack (nine taxes 30.958% of GDP, six 7.701%); 10,000 paths for the unreactive grid, three seeds of 1,000 for the arms.

| # | Cell | Measure (axis) | Prediction | Why |
|---|---|---|---|---|
| 1 | unreactive, N1, x 40, 50, 70 | political failure, share of paths in breach (persistence/severity) | a: 90 to 95%, 95 to 99%, 99 to 100%. b: 80 to 88%, 90 to 96%, 98 to 100% | a x 30 is 83.0%, b x 30 is 69.4% (389c S2) and both rise with x |
| 2 | unreactive, N1, x 40, 50, 70 | six-first-retired median year | a: 31 to 35, 26 to 29, 19 to 22; b: 26 to 30, 22 to 25, 16 to 19 | a x 30 is 41, b x 30 is 34; the floor is 6 x ceil(100/x) years (18, 12 at x 40, 70) |
| 3 | unreactive, a, any x, N1 vs N2 vs N3 vs constant | breach share ordering | N1 > N2 > N3 > constant at every new x, gaps narrowing as x rises | the same order holds in all 32 run 8 cells |
| 4 | proactive council (lag 1), N1, x 5 to 30, both situations | breach share | under 1% in every cell in a and b; no path with a gap of 20% of GDP or more | 364c's failure collapse; 391c's uncapped council is 0.2% at x 20 |
| 5 | proactive council (lag 1), N1, x 40, 50, 70 | breach share | a: 1 to 4%, 3 to 10%, 8 to 25%; b: under 1%, under 2%, 1 to 5% | the council reinstates taxes but its runway shortens as x grows; a is the harder situation (398c: the fund's return carries the replacement) |
| 6 | council lag 0, 1, 3 | breach share | lag 0 below lag 1 below lag 3 in every cell; the lag 3 minus lag 0 gap grows with x, and is under 3 points below x 30 | an earlier read of the runway gives an earlier correction |
| 7 | council with the threshold as second control | breach share against the council alone | within plus or minus 1 point at x up to 30; a better result (lower) only at x 50 and 70 in a | 386c: the threshold control helps where the council alone runs short |
| 8 | threshold descents (200 years to 600,000; 50 years to 300,000), unreactive, N1, x 7 | breach share against the fixed cell | both worse than fixed in a and b; the 50-year descent worse than the 200-year | 385c: 122 of 128 descents were not better than fixed; the two kept are the least bad |
| 9 | 391c arm: proactive council, cap 2 x GDP, N1, x 10, 20, 30 | breach share | a: 40 to 100%; b: 10 to 80%; cap 5 x GDP at x 20 within 3 points of uncapped (a: about 3%); the 391c release lowers the 2 x cell by at least 10 points in a | 391c: caps at or below 2 x GDP break the council; only 5 x at x 20 stays near uncapped |
| 10 | 397c arm: flat 0.1 curve against the as-built, N1, x 10 and 20 | breach share | the curve family moves breach share by under 3 points in b and 3 to 10 points in a; `k_ln` and the threshold move it more than the curve | 397c control-authority table |
| 11 | the 20-year line, from the output | smallest x at which the six are replaced within 20 years in the median path with breach under 5% | none in the unreactive run (breach near 100% at x 40 and above); with the proactive council: b at x 40, a not before x 70 | x of about 34 is needed for 20 years; the unreactive breach share at that pace is far over 5% |
| 12 | all 32 run 8 cases, rebased pack against run 8 | political failure | the same direction as 389c S2: lower in 27 or more of 32, never higher, mean move under 1.5 points | the rebased base is 0.5 points of GDP smaller |
| 13 | all council cells | year-50 runway, lowest from year 50 | under 5 years in at least 60% of a paths at x 30 and above | 401c: the runway is short even where the breach is small, because the council reinstates retired taxes |
| 14 | all cells | whether the fund's return, not the take, carries the replacement after year 20 | yes in a at every x; the take rises in b | 398c funding decomposition |

## What would change my mind
Predictions 4 and 5 are the ones that matter: if the proactive council breaches in more than 5% of a paths at x 30 or below, the council's reinstatement is weaker than 364c and 391c say, and the paper-level claim about the council has to be rewritten. Prediction 11 decides whether the author's 20-year aim is reachable at all inside the failure definitions.
