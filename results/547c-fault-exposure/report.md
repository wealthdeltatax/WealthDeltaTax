# 547c: which merged results the two unit faults reach

Read at `origin/main` 69a73d5f. Stored files, the code, and one small probe (`probe.py`); no study rerun.

## The two faults

1. **Redemption scaling** (`runner/arm.py` `redeem`, 507c; fixed on `code/508-new-design`, not yet merged). Cash from redeemed units is fitted in by multiplying the line's route prices by (family value + cash) / family value. With next to no family value the factor is unbounded. It runs only where holders redeem: `refund_form units`, `fund_units`, and `unit_holders` with a redemption share above 0 (`core/kernel.py` `step_year`).
2. **Batched walk under `refund_cap_shares lower`** (fixed by 540c, merged): up to 150 paths, with the fund not stepping, changes to the share tranches were dropped.

## Verdicts

| study | unit refunds | paths | redemption fault | batched-walk fault |
|---|---|---|---|---|
| 499c share refunds | run, no `unit_holders` | 1,000 | not exposed: nothing redeems | not exposed: cap `received` |
| 502c checks and smoothing | `area-capfloor`, one holder through the kernel | 1 line | not exposed: no holders | not exposed: not the batched walk |
| 506c tolerant zone | `area-units` cells | 200 | not exposed: no holders | not exposed: cap `received` |
| 507c fund units: `today`, `no-ledger`, `base`, `loan*`, `share*`, `bills-half` | run | 1,000 | not exposed: no redemption share | not exposed: cap `received` |
| **507c, `redeem-part-v0`** (a and b) | run, redeems | 1,000 | **cannot tell; most at risk** | not exposed: cap `received` |
| **507c, the other five redemption cells** (`redeem-part-v5`, `-v10`, `redeem-all-v5`, `redeem-crash-v5`, `all-units-redeem-crash`) | run, redeem | 1,000 | **cannot tell; lower risk** | not exposed: cap `received` |
| 510c rate rules | `units`, `lower-sold3`, `lower-never`; no `unit_holders` | 1,000 | not exposed: nothing redeems | not exposed: more than 150 paths |
| 511c units fixes (`base`, `bills-half`, `share0`) | run, no redemption share | 1,000 | not exposed | not exposed: cap `received` |
| 512c declaration test | kernel by hand, `lower` among the forms | a few lines | not exposed: no holders | not exposed: `step_year` directly, not the batched walk |
| 513c gifting, 515c inheritance deciles | kernel by hand, 510c's forms | a few lines | not exposed: no holders | not exposed: not the batched walk |
| 514c unit take-up | runs nothing; quotes 507c | - | **inherits 507c** where it quotes the redemption cells; the rest is from cells not exposed | not exposed |
| 537c, 540c (time and memory) | 508c's cells, which redeem | up to 1,000 | the code ran; no economic figure is reported | 540c found and fixed it; no published figure moved |

500c ran `lien_refunds` without unit refunds; 516c ran a one-line kernel check with no redemption. Neither is exposed.

## 507c's redemption cells

- **Stored rows:** 90 rows, 1,000 paths each, `unsettled_paths` 0, no blank or infinite value. No column in a redemption cell exceeds ten times its largest value in the cells without redemption. Price factors per line are not stored, so this cannot clear them.
- **Probe:** 507c's own code (`0b870b8`), one seed, **50 paths**, phase by phase. The largest factor applied to a line's prices:

| cell | scenario a | scenario b |
|---|---|---|
| `redeem-part-v0` | 5.4 million (4 line-years above 1 million) | 520 million (10) |
| `redeem-all-v5` | 23 | 14 |
| `redeem-part-v5` | 149 | 4 |
| `redeem-part-v10` | 3 | 2 |
| `redeem-crash-v5` | 15 | 2 |
| `all-units-redeem-crash` | 183 | 28 |

- So the mechanism acts in `redeem-part-v0`. Every probe run completed. A large factor rescales prices and their bases together; 508c saw it turn into a nonsense bill 60 years later in one cell-seed. Whether it moved a 507c figure is not known.
- The 50-path probe covers a twentieth of the paths, so the larger runs may hold larger factors, in the vesting cells too.

## Would need a rerun

- **507c's six redemption cells**, both scenarios, three seeds: 36 cell-seeds, under the fixed `redeem`. Compare with the stored rows. Only then can 507c's redemption figures, and 514c's quotes of them, be cleared.
- **Nothing for the batched walk.**

## For 508c

Its guard treats a family value under 1e-9 of the cash as nothing, so it stops factors above 1,000 million. The probe's factors reach 520 million, just under it. A tighter guard (say 1e-6) would be a model change for the author.

## Not checked

- A unit refund that pays off the pension lien (`lien_refunds`, 507c and 511c) rescales the same way (`arm.py` `_cancel`). The brief does not name it, and it was not probed.
