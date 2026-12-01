# The refund floor on the legacy arm (brief 224c)

**No legacy headline output moves by 1% of its value.** The largest single change is 2e-13 relative.

## What changed
`_refund_cash` in `core/kernel.py`: the legacy arm's stake `s * V` (no ledger) is now `max(stake, 0)`, as 223c did for the household ledger's stake. One line; the household branch is untouched. A refund is never a charge in either arm.

## The digest, re-pinned once
`python tests/model/model_v3/test_legacy_digest.py --capture` (numerics path set), then the tripwire baseline hash of `legacy_digest.json` (`3e5b1a10...74b0` to `9bdce7d6...3de03`); `move_tripwire.py --only inputs,legacy` passes.

| seed | old samples digest | new samples digest | groups that moved |
|---|---|---|---|
| 7 | `ce784e0007ff4d3e294fd5c8cef9f58388931e643ef868001b8d6e19e2451ab1` | `22eb32504b34fe464da412587e42a740ff6a036fec3752982adb3a8373a98bdf` | runner, revenue, burden, support |
| 11 | `2fb2487b8fdb253670e186275734d538c25e487309e371d2e33eef43529b5fdd` | `d813dc95e4c0ee0e29ac5292a0fd85bb73dd47a3bccb490317ac4abb225591b3` | support |

## Every moved output
Of the 4,926 arrays of the digest test (seeds 7 and 11, five schedules, 20 paths) 24 move, each in one value only, at the `centre` schedule, in the ids O1, O1c, O2, O8, OM1, OP3, OP4, OP6, OS1, OW3. The move is a rounding-size one, 1e-15 to 2e-13 relative: a walk that met a negative stake once now holds the refund at 0, and the amount it had been charged was a rounding residue. Old and new, per array, with the mean and the largest change: `moved.csv` (made by `dump.py` on each tree and `compare.py`). Examples (mean over 20 paths, old, new): O1 M1 short, seed 7 0.22395 and 0.22395; O1 M1c long 0.026819 and 0.026819; OP4 single -0.82841 and -0.82841; O8 property diff 33.712 and 33.712. No cell of the legacy headline changes at its reported precision.

## Checks
- Household arm byte-identical to main: `cmp` of the rough `outputs.json`, `--run-date 2026-01-01`, passes. The legacy arm at rough is refused (190c); the digest test's run is the smallest legacy run.
- A new test (`test_household_faults.py`, a negative stake on the legacy arm gives refund 0) fails on the old kernel and passes on the new.
- Tripwire passes on the new pin; the model suite and `tests/project` run once, on the pull request.
