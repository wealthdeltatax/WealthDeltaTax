# 223c: two household-arm faults, fixed

2026-12-01, code. Scripts and data are in this folder (`faults.py` is the 221c part A script, copied so its outputs land here, plus three commands: `new_charges`, `wo_probe`; `headline.csv`, `quick_diff.csv`, `new_charges_20.csv`, `survey_20.csv`, `survey_200.csv`, `wo_probe.csv`). No identity and no tolerance was loosened.

## What changed
1. **Remainders are zero** (`runner/arm.py`, `settle`). When a lien settlement leaves a line's non-pension total within the dead-line floor (1e-12, the floor `pre` and `reconcile` already use), every route price is set to 0, as an exact zero sets it. It applies only to lines that had a lien to settle. Same line count (330 of 330).
2. **A refund is never a charge** (`core/kernel.py`, `_refund_cash`). Under the public ledger the stake is held at 0 or above, so a refund is at least zero. One line, same count (616 of 660). `kernel_jit.py` does not exist; nothing duplicates `_refund_cash`.
3. **Not changed:** the account residual (`wo`) and `pre`'s ratio of two remainders (sections 5 and 4). `_restart`'s dead-price test is left as it is (section 4).

## 1. The walks
- The walk that stopped (tau_0 0.04, tau_m 0.9, k_ln 2, ratio 0.25, median_mid, 200 paths) passes; so do the other four (`faults.py survey 200`, `survey_200.csv`).
- **0 of 135 walks stop at 200 paths, and 0 of 135 at 20 paths.** Part A: 5 and 0.
- The survey's "walks with a collapsed price" still counts 92 of 135 at 200 paths: it counts a settlement that leaves a total inside the floor, which still happens; the prices it leaves are now 0, not 1e-34. The largest units held and the largest account residual are in `survey_200.csv` (largest residual 1.5e-9, `median_high`, the case of section 5).

## 2. Tests
`tests/model/model_v3/test_household_faults.py`, three tests. Without the two model changes two of them fail (checked by reverting `arm.py` and `kernel.py`): a settlement that leaves 1e-30 gives prices of exactly 0, and a later restart takes units of about 1 / price (not 1e33) with the family value 1; a settlement that leaves 1e-3 keeps its prices (rescaled to the total); a ledger stake of -5 gives refund 0 (the refund is lost, the envelope untouched, nothing paid), a stake of +2 still caps the refund at 2.

## 3. What moves
**The legacy arm is byte-identical**, and that needed one decision. A first version held the stake at 0 in both arms; the tripwire's legacy digest (`test_the_legacy_digest_equals_the_fixture`) then failed, so the legacy arm also has lines with a negative `s * V` stake. The brief's rule is that the legacy arm equals main, so the floor sits inside the ledger branch only (the household arm); the legacy arm keeps its stake. **For the guru:** the legacy arm has the same fault; repairing it moves the pinned legacy digest, which is an author decision (`project/brief-suggestions.md`, "The refund step can charge the family").

Everything else, main (`6cb6625`+221c merge, `d5c4aba`) against this branch, `--run-date 2026-01-01`, `NPY_DISABLE_CPU_FEATURES=X86_V4`, `cmp`:

| run | result |
|---|---|
| household `rough` (default points) | `outputs.json` identical |
| legacy `rough` | refused on both trees ("rough is for the household arm") |
| household `rough`, points `median_mid` and `min_mid` (today's headline setting) | **42 of 1,431 cells differ** in O1, O1a, O1c, O2, O2b, O2c, O2d, O5, OB1, OM1, OP3, OP4, OP6, OW3: `headline.csv`. They are the 42 cells of part A, and the new values equal part A's "held at zero" values to the last digit: the settlement fix moves nothing here. All are S_high cells or OB1's ratio 0.25 rerun. |
| household `quick` (five points) | **28 of 1,914 cells differ** in O1, O1a, O1c, O2b, O2c, O2d, OB1, OM1, OP3: `quick_diff.csv`. Run header and everything else equal. |

Examples (old, new): O1 M1, S_high, long, p10 -4.977, -4.981; O2b, D6_7, cutoff 5, p10 3.17, 2.95; OB1 B1a, r025, S_central, p10 70.74, 72.00; OW3 M15a, D6_7, S_high, p90 100.0, 50.0.

**Author's note: today's headline changes.** The fixed-gains household headline has 42 cells (rough, two points) and 28 cells (quick) that move, all through the refund step; they move toward the correct side (no refund is charged to the family). The cells of `quick` that move are named in `quick_diff.csv`.

Charges, the part A survey rerun at 20 paths (`charges_20.csv` is part A; `new_charges_20.csv` is this run). Total tax of a walk is `run['tax']` summed, as in part A:

| Setting | Part A: walks with a charge / line-years / largest (£m per adult) | Now: walks with a negative stake (refund held at 0) / line-years | Total tax against part A's "as is" | against part A's "held" |
|---|---|---|---|---|
| Fixed gains | 9 of 135 / 19,420 / 0.092 | 9 of 135 / 2,620 | 7 walks move, -11.6% to 0 | equal in all 135 |
| `paths` on | 135 of 135 / 94,526 / 79.4 | 135 of 135 / 112,216 | all 135 move, -10.4% to +0.05% | 53 move, -0.14% to +0.0009% (the settlement fix) |

"Now" counts the times the refund step meets a negative stake, which it holds at 0 and used to pay as a charge; of the 112,216 `paths` line-years 90,431 have the line's ledger account below zero and 21,785 a route share below zero (fixed gains: 20 and 2,600). **Negative accounts and route shares remain, as the brief asks; they no longer charge anything.** The counts are higher than part A's because lines now keep refunds they would have been charged, so more reach a negative stake later; the 20-path walks are not paired line for line. The pooled envelope `E_cash` stays at or above zero in every walk (`neg_ecash` 0).

**Pins and fixtures: none moves.** The model suite (`-m "not converge and not split"`, smoke ignored as in CI) passes on the final tree: 571 passed. The tripwire passes (legacy digest equal; register and lever hashes unchanged). No fixture holds a household headline cell, so there is nothing to re-pin.

## 4. The other places named in part A
- **`_restart`'s dead-price test** (`sum of prices <= 0`): over 249,451 restarts in the 148c command's two points (`wo_probe.csv`, 54 walks, 200 paths) none starts from a price sum in (0, 1e-12]. With the settlement fix the test never sees such a price. Left as it is.
- **`pre` (the 148c entry's I1 stop).** A ratio of two remainders just outside the floor (opening total -2.02e-12, family value -1.95e-12): it is a different floor (1e-12 against a band above it), not the settlement's. **Reported, not fixed** (the brief says to stop on it). On today's code it does not stop; 17 of 135 walks at 200 paths (`near_floor_alive` in `survey_200.csv`) hold a line alive in the band (1e-12, 1e-9], so it can recur.

## 5. Account residual and `wo`
Not changed. Brief rule: add `wo` only if the 148c half is shown on today's code to be a pure accounting omission with the same value. It is not: in the 148c command's two points at 200 paths (54 walks, `wo_probe.csv`) there are 7 line-years with a write-off `wo` above 1e-12; for 6 the residual is already 0 (the floor term offsets `wo`, `wo` up to 4.2e-4) and for 1 it equals `wo` (1.5e-9). Adding `wo` would put a residual of up to 4.2e-4 on the six. The residual stays at most 1.5e-9 everywhere. A case-wise rule (add `wo` only for a restart) is a different change: the sample separates it no better (3 of 4 restart line-years have residual 0). Open, with the guru.

## 6. Time
Same machine, `NPY_DISABLE_CPU_FEATURES=X86_V4`, one run each: household `rough` 16 s to 17 s; household `quick` 788 s to 805 s (1.02). Ledger row in `results/192c-speedup/ledger.md`. The `quick` Actions budget was not measured here.

## 7. Verification
Final tree: model_v3 `-m "not converge and not split"` 571 passed; `tests/project` 78 (unchanged by this brief); tripwire passes; the new tests 3. CI on the pull request is the pre-merge run.

## Not run
1,000 paths; `paths` with GDP paths or switches on; the `charges` survey at 200 paths; the slow and `converge` tests locally (CI runs the slow ones; convergence on Actions).
