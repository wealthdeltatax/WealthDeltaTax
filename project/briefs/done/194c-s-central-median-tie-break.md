# 194: S_central is the median feasible point by M2

- **Status:** done, merged 2026-11-29
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-28
- **Depends on:** 191c (merged: the finding), none else. Best merged before the first official run.
- **Read:** `results/191c-evidence/named-{smoke,quick,final}.json`; `model-specs/architecture.md` 2.8 (the S_central rule has no tie-break); `model/model_v3/runner/` the map and `choose`

## Goal
All 16 feasible grid points have F1 = 100%, so `choose` breaks a 16-way tie by the lowest M2 and S_central = S_low. Author ruling: S_central is the **median feasible point by M2** (for an even count, the lower of the two middle points, so it is a real grid point). Highest F1 still comes first; the median applies within the set tied on F1.

## Method
1. Change `choose` for S_central only; S_low (lowest M2) and S_high unchanged. Break M2 ties by grid order.
2. Write the rule into `architecture.md` 2.8 and the manifest if it names the rule.
3. Run smoke, `quick` and final-size maps (`model/studies/run-cost/named_specs.py`) and report the three named schedules at each size.
4. This changes named schedules and every downstream number. Regenerate pins, list each changed pin, and re-run the validation of `results/final-run/` (181c baseline) to say which numbers moved and whether the three point misses change.
5. Check that 191c's dedupe now finds three distinct specs and the saving it gave is gone (say the `quick` time before and after; do not hide it).

## Acceptance criteria
- The three named specs distinct at smoke, `quick` and final; tests for the median and the tie order; `fast` green; the rule in architecture.md.
- Unit list unchanged in shape (the plan names stay).

## Out of scope
Changing the feasibility rule, F1, or the grid; the o1e draw-unit repetition.

<!-- progress:start -->
- **Done:** `choose` takes S_central as the median by M2 of the points tied on the highest F1; rule in architecture.md 2.8; tests; maps at smoke, `quick`, final; `quick` before and after; a final-size run with the new rule and a same-code final-size run with the old rule; model_v3 suite 468 passed, `fast` green.
- **Next:** author: read the three named specs and the moved cells below; the converge test and `accept.sh` are yours (the named schedules changed under them); merge on request.
- **Resume:** nothing pending in the code.
- **State:** done, not merged
<!-- progress:end -->


## Result
**Change.** `sweeps.choose`: S_central is, among the feasible points tied on the highest F1, the median by M2 (the lower of the two middle points for an even count, so a real grid point; M2 ties in grid order). S_low (lowest M2) and S_high (highest M2) are unchanged. The manifest does not name the rule (`outputs.yml` lists the schedule names only); `architecture.md` 2.8 now does. Test: `test_n5` extended (five and four tied points, an all-tied M2 in grid order, one point, and the highest F1 first with the median inside the tied set only).

**Named schedules (`results/194c-evidence/named-*.json`): the same at smoke (20 paths), `quick` (50) and final (1,000), 16 of 27 grid points feasible, all with F1 = 100%, M2 identical at the three sizes.**
| schedule | tau_0 | tau_m | k_ln | ratio | M2 (% of GDP per year) | was |
|---|---|---|---|---|---|---|
| S_low | 0.04 | 0.5 | 0.5 | 1.0 | 0.186 | the same |
| S_central | 0.04 | 0.7 | 1 | 1.0 | 0.317 | the same as S_low |
| S_high | 0.04 | 0.9 | 2 | 0.25 | 0.731 | the same |

**What moved (same-code comparison, so the rule is the only difference).** `results/194c-final-run/base-main-6fbce5a/outputs.json` is a final-size split run of main `6fbce5a` (the old rule); `results/194c-final-run/outputs.json` is a final-size run of this branch (Actions run 46193582590, sha256 `eaa623258a9b44c0f3e703b963e6fc79ffb7c0c793c9a0bcc6569a248f5016db`, validator PASS, 0 errors, 12 warnings as in 181c; the base is run 46197454313, sha256 `180bdfde047427e20497e0db0959f8f9e4375975dba92621df189240476d6473`, PASS).
- 26 of 41 ids change; the 15 others are byte-equal. **Every changed cell is an S_central cell (199 cells); S_low and S_high cells are byte-equal.** The same on a `quick` pair run here (199 S_central cells, 26 ids).
- **The three point misses do not change:** max_mid (income_tax_gains 0.10600 vs 0.17068), median_low (income_tax_gains 0.02113 vs 0.04049), median_high (consumption_tax 0.15054 vs 0.16461); the whole `run.arm.targets` block is equal, "2 of 5 points met their target" in both. The misses are calibration targets of the points, not of the named schedules.
- **O1e changes:** S_central no longer shares S_low's root. At final, S_central has no sign change on 0 to 15 (the ends are -0.689 and -1.531 at the first point: M1 is negative at both a 0% and a 15% mean return); the old file gave S_central the S_low root 13.31 (0.73 to 14.04); S_low unchanged; S_high no sign change as before. So the O1e range now has one root (S_low) and two flagged cells.
- **Not caused by the rule, found on the way:** the 181c file against the same-code old-rule base differs in 19 S_high cells (p10 of O2, O2b, O2c and O2d at the long horizon, tiny shifts, for example 4.2717 to 4.3699 for one O2b cell). That is 152c's accepted tolerance (the one year loop), merged after 181c; the new baseline for later comparisons is the base file above, not `results/final-run/`. I did not replace `results/final-run/`.

**Pins.** None moved: the `model_v3` suite (468, not converge) passes with the rule changed; no fixture or pin in `tests/` is built from `choose`. Not run: the `converge` tests (`test_converge.py` builds its schedules from `choose`, so what it compares moves; it asserts against its own run, not a stored number, but it is the author's 3.5 h run) and `accept.sh`.

**Check 5, the dedupe.** 191c's `reps` now finds three distinct specs, so its saving is gone: `quick`, workers 1, this machine, run date fixed: **824 s before (main `6fbce5a`, S_low = S_central) and 1,181 s after (+357 s, +43%)**. Hosted runs drew different CPUs (main 434 s on an EPYC 9V74, the branch 644 s on an EPYC 7763), so they are not a pair and I do not give a ratio. Final-size job time was 16,102 s (branch, 36 min wall) against 19,885 s (base, 36 min wall) on whatever CPUs each run drew; not comparable either.

```
Change report
- Task: 194c S_central is the median feasible point by M2
- Files changed: model/model_v3/runner/sweeps.py (`choose`); tests/model/model_v3/test_runner.py (`test_n5` extended); model-specs/architecture.md (2.8 rule text); results/speedup/ledger.md (cost row); results/194c-evidence/ (named specs at three sizes); results/194c-final-run/ (final-size file of this branch and of the old-rule base); this brief
- What is different now: S_central is a distinct, mid-range schedule (tau_m 0.7, k_ln 1) instead of a copy of S_low; 199 S_central cells in 26 ids move, nothing else.
- New or changed interfaces: none (the plan's unit names and the file shape are unchanged: same 41 ids, same cell counts).
- Acceptance criteria: three named specs distinct at smoke, `quick`, final: met. Tests for the median and the tie order: met. `fast` green: met (run 46193582590, `fast` job success). Rule in architecture.md: met. Unit list unchanged in shape: met (the final-size plan and merge ran with no missing unit, same 41 ids and cell counts). Pins: none moved. Validation against `results/final-run/`: done same-code (see above); the three misses are unchanged.
- Deviations from the brief: the comparison to 181c uses a new same-code old-rule final-size run, because main had moved (152c) since 181c and the 181c file differs from it in 19 cells for that reason; the brief asked only for a re-run of the validation. The manifest does not name the rule, so it is unchanged.
- Risks / follow-ups: (1) O1e S_central has no sign change at final: the range has one root: author to read. (2) `quick` costs 43% more than on main (the dedupe saving is gone). (3) `results/final-run/` is stale against main by 152c's tolerance (19 cells); a new baseline needs the author's go. (4) the converge test and `accept.sh` are the author's. (5) leftover remote branches `tmp/194c-base` and `tmp/191c-before` (the proxy refuses branch deletion).
- Instruction friction: none
- Verification: tests/model/model_v3 not converge: 468 passed; map at three sizes; `quick` before/after pair; two final-size split runs read back (hash and validator PASS); byte comparison per cell. Not run: converge, `accept.sh`, `--final`.
- Overview sections likely needing an update: architecture.md 2.8 (done)
- Commit / branch: see below, brief/194c-s-central-tie-break (not merged)
```
