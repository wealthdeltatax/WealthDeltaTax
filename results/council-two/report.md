# 253c: a council that does more than cut the rate (the 2 by 2)

Status: driver and tables written; the study runs on GitHub Actions (`.github/workflows/council-two.yml`). **Results and the plain statements per economic case are not in yet** (they are written after the artifact is read; see "How to read the results").
Directional only: household arm, `median_mid`, the 217c schedule, seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, case E0, x of 2, 3, 4, 5, 6, 8, s (share of the yield reinvested) of 50 and 85 through the 247c override.

## Design (driver `council_two.py`)
Nothing under `model/` changes. The council is a subclass of the 208c replacement hook put in the model's place for the run. It decides each year's step from that year's L (after step 6), the residual cash and the targets only; the step taken is the schedule's step times g in [0, 1], so a rule only slows or stops and is never faster than x. L* keeps the passive target, so L over L* means the same in every case (G3 changes n and p on purpose).

| case | rule |
|---|---|
| P0 | passive: no council |
| G1 | g = 1 when L/L* >= 1.5 and the projected L three years ahead stays above p L*, else 0; rises back by 0.25 a year. Projected L = L + 3c - 6d (c residual cash after step 6, d the full next step in pounds; returns and growth ignored) |
| G2 k 2, k 3 | pause when L/L* has fallen k years running and is under 1.5; resume after k years of rising |
| G3 | projected L below 0.9 L*: n 3 to 5 (by inflating the reported Delta, since n is a scalar in the waterfall) and p 0.75 to 0.9; back when L/L* reaches 1.5 |
| G4, G4+G1 | the surplus above 3 L* is released as extra replacement (E1, water-filled), paid through the planned draw (cash, then L) |
| G5 | G1 plus the 249c rate rule limited to L/L* above 3: mu x 0.98 after 3 years above 3, no rise, floor 0.25, cap 1.111 (the cap is not reached: the rule only lowers mu) |

G1 to G4 are one pass each. G5 needs L, which the waterfall computes after the receipts, so it uses the 249c truncated replay (a run on the first Y rows gives L for years 1 to Y - 1). G5 runs at x of 3, 5, 8 (adverse at x 5) for cost.
Adverse scenarios (a driver override of `HouseholdHook._gn` and of the fund's return, every case and x except G5 at x 5 only): **A1** wealth growth zero in years 30 to 49 (every class gain and the fund's asset return 0); **A2** a one-off 30% fall in the value of every class and of the fund's assets in year 40. The fall hits the taxed base and the fund together; the fund's asset return is held at its modelled path in the other years.

Measures per case, s, x and scenario: political success, fund failure, share of the six taxes replaced at years 30, 50, 100 against the schedule (x a year from the path's fill year) and the area ratio, years to complete the six, deferrals (years and size in steps), reversals (a stop after a step was made while taxes remain open; count per path), L over L* and over GDP by decade with the share at zero, refunds due and paid, P14a to P14d, and the share of paths at the rule's floor (g = 0; hardened for G3; released for G4; mu floor for G5). Delivered replacement stands beside every success figure in `tables.md`.

## Checks (run first on Actions; also run once by hand on the driver before pushing)
Local run of the checks block at 200 paths: P0 at s 50 against the stored 247c point: **0 fields differ at x of 2, 3, 4, 5, 6, 8 and no aggregate measure differs** (the 247c points were stored after 241c). P0 at s 0, x 5 against the 217c point: 4 per-path fields differ on one path, the known 241c change (see `results/council-rule/report.md`). A constant mu of 0.5 equals the halved schedule: 0 differences; a truncated run's rows equal the full run's: 0; each rule set never to bind (G1 hi 0, G2 k 10^6, G3 never short, G4 threshold 10^18) equals P0 at x 5 for s 50 and 85: 0 differences. No stored s = 85 point exists, so the s = 85 base is covered by the never-binding checks. The Actions run repeats them (`tables.md`, "Checks").

## How to read the results
`tables.md` (all tables) and `table_all.csv`; `results.json` has every measure. Read the artifact with `council-two-read.yml` (the agent cannot reach the artifact store).

## Results and plain statements
Pending the Actions run (written by the restarted agent after reading the artifact).
