# 508c S1: plan and cost

Written 2026-12-26 from `main` at d5b8778 (511c merged). No study run, and no driver yet. **S2 waits for 516c** (not reported at this commit), and for any fault it finds to be fixed or ruled.

## Arms
| Arm | Levers over today's defaults |
|---|---|
| control | none |
| new-area | `assessment_rule area`, `route_d_timing reset`, `death_waiver any`, `settlement_floor on`, `lien_refunds on`, `refund_form units`, `refund_start low`, `refund_unit_share 0.5`, `refund_cap_shares lower` (shares never sold), `fund_units` {5% GDP, 20 years, 1.75%}, `unit_holders` central, `route_d_resets soft5`, `route_b_payment sale`, `forced_reset_lien off` |
| new-endpoint | new-area with `assessment_rule endpoint` |

`unit_holders` central, as I read the brief's table: `bill_share 0.5`, `vesting_years 5`, `redeem_share 0.5`, `crash_share 0.5`, `crash_return_pct -10` (the code's default).

## Cells
| Block | What | Cell-seeds (1,000 paths) |
|---|---|---|
| Core | 3 arms x 3 policies x 37 scenarios x 3 seeds | 999 |
| Tails | six worst scenarios of new-area, both new arms, seven more seeds (the three core seeds are reused) | 84 |
| Centrals | 21 cells x 2 scenarios x 3 seeds, recommended policy (Fast T2, band 40 to 80) | 126 |

The 21 central cells:
- **Behaviour extremes (13), on new-area:** resets `death`, `fall`; Route B all `lien`; A and B unit share 0, 1; bills in units 0, 1; vesting 0, 10; redemption none (0, 0), all (1, 1), crash rush (0.1, 1); forced-reset lien on.
- **One lever at a time (6), from new-area:** Route D `annual`; `death_waiver none`; `settlement_floor off`; refunds `today` (units and loan go with it); cap `received`; `fund_units off`. The rule is covered by the new-endpoint arm.
- **Auctions (1):** Route D `annual` with a 20% hazard, read against the `annual` cell above (see point 1).
- **Rate (1):** `tau_0` 5.5% on new-area.

## Cost
Seconds per cell-seed are medians from merged rows: 488c 141 (control), 510c `lower-never` about 870, at 10.7 GB peak.

| Block | Runner-hours |
|---|---|
| Core, control | 13 |
| Core, two new arms | 161 |
| Tails | 20 |
| Centrals | 30 |
| **Total** | **about 225** |

- 488c used 12.8. The difference is mostly the lower-of cap: 510c's unit cells with the cap at receipt took about 90 s. No cell has yet run the lower-of cap together with the fund ledger, so S2 times one first.
- One worker a job (memory), at most 12 cell-seeds a job (about 3 hours, limit 355 minutes): about 100 matrix jobs. At 20 jobs at once that is at least 12 hours of wall time (the concurrency figure is assumed, not checked).

## Points for the author or guru before S2
1. **The 20% auction cell does nothing under the new design.** With `route_d_timing reset`, `lam_D` does not enter (`core/kernel.py`, `declare`). 506c's D20 ran under `annual`. Proposal: the `annual` pair above, reported as a test of auctions under annual Route D, not of the new design. Making auctions act under `reset` is a model change and needs its own brief.
2. **Cost.** Proposal: run the brief as written. The cheaper alternative, if wanted, is new-endpoint on the two centrals and the six tail scenarios only; that changes the brief, so it is the author's call.
3. **Loan rate.** The brief says `debt_real_rate_pct` (1.75); 507c ran 1.5. The plan takes 1.75.
4. **Walk wealth base leaves out units** (open entry from 511c in `project/brief-suggestions.md`): the threshold test and payer counts in the new arms read wealth without them. For 516c to rule on.
5. **"Redemption half"** is read as half of vested units each year, and half in a crash year.

## S2 order (after 516c)
1. Driver `run.py`: loads 488c's cells; adds the arm levers, the `tau_0` and hazard wrappers (505c, 506c) and new columns: unit refunds issued per path (for the sales at (1 - d), d = 0, 10, 20, 30%), and the fund's loss on refunds after a crash against unsold shares.
2. Smallest case, then one timed new-area cell on Actions, and a check that each of the 21 cells differs from its comparator.
3. Core and centrals; re-pick the six; tails.
4. Control checked against 488c's and 505c's rows on the same seeds.
