# Does the household arm need 1,000 level 1 paths? (brief 192c) -- STOPPED at the proof: it does not hold for every output

**Result: not identical for every output, so nothing is changed.** The brief's stop rule applies (an output that differs for a reason other than the path count as such). No model, test or architecture file is touched. Method: the real split-run units, `--size quick --parts level1,map --unit point:P --paths N` at N = 1, 20 and 1,000 for the 5 `quick` grid points (one plan made once), the whole body of each partial (outputs, run info, cap records) compared leaf by leaf (`model/studies/run-cost/path_count_proof.py`). 2 cores, `NPY_DISABLE_CPU_FEATURES=X86_V4`, seed 20261118, main `b71eacd`.

## 1. All-output comparison (each point: about 9,100 leaves; the same differences at every point)
| id or record | differs at 1, 20 or 1,000 paths? | why |
|---|---|---|
| every other output id (about 60: O1 to O6, OH, OL, OR, the O2 family, O3, O4, O5, O8 and the rest) | no at the value level, but see the last-bit row | the household arm without market paths is a scenario constant on every path (`arm.py` 327-328) |
| **O7** (reserve and M7; 6 leaves per point) | **yes**: e.g. hi 1.047 at 1 path, 1.129 at 1,000; lo 0.927 at 1, 0.892 at 1,000 | the group reads the AR return paths `raw.g` (`U.declaration_runs`): a distribution over return paths by definition |
| **OD1** (declaration curve; 126 leaves) | **yes**: e.g. lo 0.28 at 1 path, -3.08 at 1,000 | same: `declaration_curve(declaration_runs(raw.rate, raw.g[:b.G + 1], ...))` |
| **OW2** (CGT lock-in, M14; 81 leaves) | **yes**: mean -161.5 at 1, -48.8 at 20, -33.95 at 1,000 | years drawn from the pack's returns with `env.rng('support')`, shape (n, P): a draw per path |
| O2c at `median_high` (6 leaves), cap records `income_tax_gains` at `max_mid` and `median_low` | **last bit only** (3.36220687707e-05 against 3.36220687706e-05; f:0x1.b230d349b4072p-4 against ...73p-4) | the sum order changes with the array length (paths folded into the line axis); not a path count as such, and not a draw |
| `run.paths`, `unfilled_paths` | scale with n as such | `unfilled_paths` is 0 in every case here; `paths` is the count |

The identity holds for the nine ids 190c named (they do not use the return paths) and fails for the three that do. 190c did not test O7, OD1 or OW2.

## 2. The map and F1
The map reads the 50 tornado draws (`n2p`), never level 1 paths, and its per-path values are identical on every path (P3 9.3e-15, M2 0.18599, M4a 6.915 at S_central, 20 and 50 paths: one unique value each; the last digit of M2 changes with n: 0.18598679038920288 at 1 path, ...302 at 20). F1 is `p3 <= CLOSED` per path, so over identical paths it is 0% or 100%, and the 75% rule (`closure_share_pct`) is a yes or no for the household arm. A finding for the author; the rule is not changed. The map's cost is fixed (about 59 s at 50 paths, 56 s at 20: 186c, 190c), so shrinking its paths gains little.

## 3. Where the switch is on
`a.get('paths')` true (market paths) draws return risk: every path differs and n stays. In this run's household configuration it is off, and O7, OD1 and OW2 read the return paths anyway; so "the arm is deterministic" is true of the arm's own account and false of the three support-group ids.

## 4. Time
Level 1 of one `quick` point (3 schedules): 14.4 to 15.0 s at 1 path, 187 to 202 s at 1,000 (seconds from the unit meta; `quick` serial level 1 was 1,465 s for five points in 179c's split). The `support` group alone (O7, OD1 and the rest of that group), one evaluation, 1,000 paths: 31.6 s; the three other groups together: 49.0 s; the full evaluation 91 s.

Options, with the cost (all need the author):
| option | level 1 per point at `quick` | what changes |
|---|---|---|
| A. everything at 1 path | about 15 s (13x) | O7, OD1 and OW2 become single-path values: they are no longer distributions; not acceptable as outputs |
| B. the `support` group at n paths, every other group at 1 path (`evaluate(only=)` twice per unit) | about 3 x (31.6 s support + about 5 s) = 110 s, 1.7x | O7, OD1 and OW2 unchanged in value; the other ids move in the last bit (sum order); the pins need regenerating (171c's absolute 1e-9 rule would hold them) |
| C. B with the support group at fewer paths (200) | about 45 s | O7, OD1 and OW2 change by sampling noise: a ruling on their noise first (the 190c-style study) |

## 5. Questions for the author
1. Does the "O7, OD1 and OW2 are distributions over return paths even for the household arm" reading stand? If yes, option A is out and B or C is the lever (1.7x or about 4x on level 1).
2. Is a last-bit change in the other ids acceptable (171c's tolerance), given that no count other than 1,000 gives bytes equal to the 1,000-path file?
3. `architecture.md` section 3 says the convergence test "may raise them, never lower them" (N1, N2, N2P); a deterministic-arm rule lowers N1 for part of the outputs: the line needs amending whichever option.
4. F1 over identical paths is 0% or 100%: should the 75% rule stay a yes/no for the household arm, or become a margin test?
