# 221c part A: the I1 stop on household market paths

2026-12-01, code. No model file changed; no identity loosened. Data and commands are in this folder.

## Answer
1. **Reproduced.** The walk passes at 50 paths and stops at 200: the book's family value is -3.5047e13 against a class total of 0.00228 (millions of pounds per adult). The gap is 3.5e20 times the tolerance of 1e-7.
2. **Cause.** A lien settlement leaves a rounding remainder in place of zero. The hook rescales every unit price by it, the line later restarts at that near-zero price with about 1e33 units, and a second restart loses the value 1 in rounding.
3. **148c entry.** It holds two failures. Its I1 stop is the same family (a drained line's rounding remainder treated as a value) on a different code path. Its account residual is a different thing: a written-off lien that `account()` leaves out. Neither occurs on today's code.
4. **A second fault, found on the way (section 5).** The refund step can return a negative refund, so the family is charged. It passes every identity, and it also happens in today's headline setting (fixed gains).

## 1. Reproduction
From the repository root, with `NPY_DISABLE_CPU_FEATURES=X86_V4` (`model_v3.run` sets it if unset):

```
python -I results/234c-household-headline/part_a.py repro     # 50 passes, 200 fails
python -I results/234c-household-headline/part_a.py trace     # the failing line, year by year: trace.csv
python -I results/234c-household-headline/part_a.py probe     # the causal check of section 3
```

Walk: tau_0 0.04, tau_m 0.9, k_ln 2, ratio 0.25, tornado stream, median saving, mid regime, `paths` on, switches and GDP paths off. It stops at path 193, line D9, in the second of the ten phases, year 97.

## 2. Cause
The non-pension book is units times prices. Its family value must equal the class total (I1). The failing line:

| Year, step | Class total | Family value | Price, route A | Units | What happened |
|---|---|---|---|---|---|
| 38, post | 3.6e-18 | 0 | 0.265 | A 0 | line empty |
| 66, before settlement | 0.0107 | 0.0107 | 0.159 | A 0 | line alive again after a restart |
| 66, settle | 6.0e-36 | 6.0e-36 | 8.9e-35 | A 0 | the lien takes all but a rounding remainder |
| 67, restart | 6.0e-36 | 1 | 8.9e-35 | A 5.6e33 | units = 1 / price |
| 96, before settlement | 8.8e-5 | 8.8e-5 | 1.2e-34 | Cv 3.5e30 | passes with huge units |
| 96, settle | 0 | 0 | 0 | Cv 3.5e30 | exact zero: all prices 0 |
| 97, restart | 0 | -3.5e13 | 0.5 | A -2.8e29, Cv 3.5e30 | prices restored, old units revalued |

The steps, in `model/model_v3/runner/arm.py`:
- **`settle` (year 66).** Every route price is multiplied by (class total after) / (family value before) = 6.0e-36 / 0.0107 = 5.6e-34. An exact zero would set the price to 0. A remainder does not, although it is far inside the model's own floor of 1e-12.
- **`_restart` (year 67).** Its test for a dead price is "sum of prices <= 0". 1.8e-34 is above 0, so the prices are kept and the line buys 5.6e33 units so that its value is 1.
- **`settle` (year 96).** This time the remainder is exactly 0, and every price goes to 0.
- **`_restart` (year 97).** Prices are restored to the opening mix (A 0.5, B 0.25, C 0.08, D 0.17; Cv at C's). The old Cv units, 3.5e30, are now worth 2.8e29. The other routes are set to -2.8e29 units to offset them. At that size the spacing between floating-point numbers is 3.5e13, so the 1 that should remain is lost: the family value is -2^45.

## 3. Causal check (a probe, not a fix)
`probe` sets the prices to 0, as an exact zero would, whenever a settlement leaves a total within 1e-12. The same walk then passes at 200 paths: 15,204 line settlements met that condition, the largest holding is 333 units and the largest account residual 1.3e-10. The probe patches the hook inside the script's process only.

## 4. How far it reaches
27 grid schedules at each of the 5 points, `paths` on (`survey 200`, `survey_200.csv`; about 6 minutes).

**5 of 135 walks stop at 200 paths; 0 of 135 at 20 paths** (`survey_20.csv`).

| Point | tau_m, k_ln, ratio | Path, line | Year | Gap | Gap / tolerance | Collapse year, total left | Largest units |
|---|---|---|---|---|---|---|---|
| median_mid | 0.9, 2, 0.25 | 193, D9 | 97 | 3.5e13 | 3.5e20 | 66, 6.0e-36 | 1.3e33 |
| max_mid | 0.9, 2, 0.25 | 160, D10a | 94 | 6.6e-6 | 66 | 63, 1.3e-21 | 1.5e18 |
| max_mid | 0.9, 2, 0.5 | 12, D10b | 100 | 1.1e-6 | 11 | 69, 1.6e-19 | 1.2e16 |
| median_low | 0.9, 2, 0.25 | 31, D10b | 97 | 9.5e-4 | 9,500 | 66, 4.3e-19 | 5.7e16 |
| median_high | 0.9, 2, 0.25 | 157, D7 | 88 | 5.7e-5 | 570 | 57, 8.7e-19 | 7.2e16 |

All five have the same history: a settlement leaves a remainder, the line's units grow to between 1e16 and 1e33, it empties, and it stops on restarting. All five pass under the probe (`classify 200`, `failures_200.csv`). `min_mid` has no failure.

**Passing does not mean unaffected.** 87 further walks at 200 paths (83 at 20) have a settlement of this kind and pass. At 20 paths the probe changes a yearly flow by more than 1e-6 bn in 56 of the 135 walks, by more than 1 bn in 52 and by more than 100 bn in 6; the largest change is 35,331 bn of tax in one year of one path (`compare 20`, `compare_20.csv`). That case runs through the second fault.

## 5. Second fault: the refund step charges the family
`kernel._refund_cash` refunds `min(rest, E_cash, stake)`. Under the ledger, `stake` is the ledger's value times the route's share of the state's units. Nothing holds the result at zero or above, so a negative `stake` moves value from the family to the state, even when no refund is owed. It is booked as tax and every identity still holds. `model-specs/kernel-wiring-design.md` ("Refunds") and `model-specs/public-ledger.md` give the cap; I found nothing there on a third term below zero.

`stake` goes negative in two ways: the line's ledger account is below zero, or one route's units times price are below zero while the total is positive.

27 schedules, 5 points, 20 paths (`charges 20`, `charges_20.csv`). "Held" is the same walk with the refund held at zero or above, a probe.

| Setting | Walks with a charge | Line-years (account below 0 / route share below 0) | Largest charge, £m per adult | Total tax, as is against held |
|---|---|---|---|---|
| Fixed gains (today's run) | 9 of 135 (`min_mid`, ratio 0.25) | 19,420 (18,620 / 800) | 0.092 | 0% to +13.1% |
| `paths` on | 135 of 135 | 94,526 (88,239 / 6,287) | 79.4 | -0.05% to +11.6% |
| `paths` on, with the section 3 probe | 135 of 135 | 94,412 (88,239 / 6,173) | 79.4 | -0.05% to +11.6% |

- **Fixed gains.** `min_mid`, ratio 0.25: total tax is 5.6% to 6.3% higher at k_ln 0.5, 12.9% to 13.1% at k_ln 1, and at most 0.001% at k_ln 2. In a traced line (tau_m 0.5, k_ln 1, phase 10, path 0, line D4) a refund at a death in year 60 (-0.0170) exceeds the line's account (+0.0050). The account stays below zero and the line is charged about 0.012 a year with nothing owed, carried into its lien.
- **Largest change to a flow, `paths` on.** `median_high`, tau_m 0.5, k_ln 1, ratio 0.5, path 13, line D8, phase 2, year 74. The line holds about £11,000 of non-pension wealth and is owed 0.025. Route B's units times price are negative while the total nearly cancels (0.0001) against a ledger of 2.13, giving a stake of -67.8. The family pays **£67.8m**. Total tax in that walk (100 years, 20 paths) is 544,052 bn, against 508,413 bn held. Under the probe the charge does not occur.
- So the charges are mostly independent of the section 2 fault (row three, same largest single charge), but this largest flow change depends on it.
- 214c's finding that fixed gains have no refunds is about the yearly refund series, which this does not contradict.

**Headline effect today.** The rough run at `median_mid` and `min_mid`, fixed gains, `--run-date 2026-01-01`, as is against held (`headline DIR`, `headline.csv`): **42 of 1,431 cells differ**, in O1, O1a, O1c, O2, O2b, O2c, O2d, O5, OB1, OM1, OP3, OP4, OP6 and OW3. All are S_high cells or OB1's ratio 0.25 rerun. Most are small. Examples (as is, then held):

| Cell | As is | Held |
|---|---|---|
| O1 M1, S_high, long, p10 | -4.977 | -4.981 |
| O2b, D6_7, cutoff 5, p10 | 3.17 | 2.95 |
| OB1 B1a, r025, S_central, p10 | 70.74 | 72.00 |
| OB1 B1c, r025, S_central, p90 | 0.057 | 0.000 |
| OW3 M15a, D6_7, S_high, p90 | 100.0 | 50.0 |

The charges are inside `run['tax']`, so they also enter what 216c reads from it.

## 6. The 148c entry
Command: `run_grid.py --paths 200 --points min_mid,median_high --no-legacy --market-paths --gdp-paths indep`.

**On today's code** (`model/studies/household-arm-run/`, AVX-512 on and off) neither point stops and the largest account residual is 3.4e-11. At the recording commit, `99170cf4`, both failures reproduce with `part_a_148c.py` (its header gives the worktree steps).

| | (a) `median_high` I1 stop | (b) `min_mid` account residual |
|---|---|---|
| Where | path 89, line D8, year 95 | path 48, line D5, year 99 |
| Size | gap 6.2e-5 against 1e-7 (620 times) | 3.4901e-4 |
| Seen | only with AVX-512 on | with AVX-512 off (the setting rerun here) |
| Cause | the opening total (-2.02e-12) and family value (-1.95e-12) are both remainders, just outside the dead-line floor. `pre` applies the year's flow as a ratio: family = 0.001668 x 0.9628 | the line is dead in year 98 and restarts in year 99; the residual equals the lien written off, to 9e-19 |
| Same as section 2? | same family, different code path (`pre`, not `settle` and `_restart`); that code is unchanged | no |

For (a), "unchanged" is from reading today's `pre`; the stop itself no longer occurs in this command, and no search for it elsewhere was made.

**(b) on today's code.** `account()`'s residual omits `wo`. On a dead line that restarts, the residual equals `wo` (checked to 1e-16 on `median_high`, tau_m 0.5, k_ln 1 and 2, ratio 0.25, 200 paths; largest 1.5e-9). On a dead line that does not restart, the floor term offsets it (`min_mid`, tau_m 0.7, k_ln 1 and 2: `wo` up to 1.7e-4, residual 4e-16).

## 7. For the guru
- Places a fix would act, none tested as a fix: the price rescale in `settle` on a remainder; `_restart`'s dead-price test and Cv revaluation; the dead-line floor against the `reconcile` threshold in `pre`; `wo` in the account residual.
- Refund step: whether to refuse a charge (hold at zero) or to forbid the ledger or a route share going below zero is a rule choice. Held at zero only measures the effect.
- Part B at 20 paths would not stop today, but sections 4 and 5 show that passing walks have flows that depend on these two faults.

## Not run
- 1,000 paths; any survey with GDP paths or switches on; other streams or seeds.
- `compare` and `charges` at 200 paths; the `headline` comparison with `paths` on, at quick size or at the other three points.
- No model tests: no model file changed.
