# 274: Make the declaration runs match the model's wealth lines (consumption, verification hazard, Route A share)

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-04 (author accepted the 267c recommendation)
- **Depends on:** 267c (done)
- **Read:** `results/tolerant-zone/report.md` (section 1 and the proposal), `results/tolerant-zone/zone.py` (`runs`, a copy of the change); `model/model_v3/core/support.py` `declaration_runs`; `runner/out_support.py` line 106; `model-specs/outputs.yml` O7, OD1; `model-specs/inputs.md` I-D14a, I-D14c

## Goal
O7 and OD1 are computed on a bare Route C line with no consumption and no verification, so they measure something different from the model's wealth lines (267c). Give `declaration_runs` the consumption, the verification hazard and the Route A share, so the tolerant zone in the final runs describes the model's own taxpayers.

## Design
In `core/support.py` give `declaration_runs(rate_fn, g, V0, alphas, consumption=0.0, lam_C=0.0, v0_share_C=1.0, **book_kw)`; pass them to `K.run_lines`; build V0 as `{'C': q*V0}` plus `{'A': (1-q)*V0}` when q < 1. Wire `out_support.py` to pass the runner's consumption (I-D14c, 3.5%), hazard (I-D14a, 5%) and Route A share. Defaults leave current outputs unchanged. Add a test that the defaults equal the old output exactly, and a test that the changed settings equal `results/tolerant-zone/zone.py`'s `runs` on 50 paths. Report the new O7 and OD1 for the final-run settings beside the old ones.

## Rulings after review (author, 2026-12-05; they override Design where they differ)
Pull request 62 failed `standard-checks`: `test_legacy_digest` moved (runs 47501583494, 47501450558; 594 other tests of the model suite passed). Likely cause, from the diff: `out_support.per_path` passes the new settings on both arms.
1. **Legacy arm unchanged.** The new settings apply on the household arm only; the legacy arm keeps the bare line. No recapture of the digest.
2. **Headline O7 and OD1:** Route C share 100%, with consumption (I-D14c) and the verification hazard (I-D14a): O7 is defined on a Route C line. The I-D13c share (8%) is shown beside it as the whole-holding view, in `results/tolerant-zone/274c-comparison.md` only (no new output id). `declaration_runs` keeps `v0_share_C`.
3. Update the runner test and the comparison to match; finish by `AGENTS.md` Finishing a brief on the same pull request, with the change report below.

## Touches
`model/model_v3/core/support.py`, `model/model_v3/runner/out_support.py`, `tests/model/model_v3/`, `results/tolerant-zone/` (comparison), this brief file. Register and outputs.yml only if a row definition changes (say so first).

## Acceptance criteria
- Defaults give identical outputs (0 differences); the new settings equal `zone.py` on 50 paths.
- Old and new O7 and OD1 side by side for the run-5 schedules.
- The legacy digest test passes without recapture; the household O7 and OD1 equal the share-100% column (`c_lam`) of the comparison.
- The unit-test suite, `standard-checks` and `timing-check` pass on Actions (Tests rule 2).

## Out of scope
Reproducing v1's zone; papers; changing the verification rule itself.

## Report back
Change report as in `AGENTS.md`.

## Implementation notes

```
Change report
- Task: brief 274c, declaration runs with consumption and hazard (with the author's rulings of 2026-12-05)
- Files changed:
  - model/model_v3/core/support.py: declaration_runs takes consumption, lam_C, v0_share_C (defaults 0, 0, 1) and book_kw; V0 is {'C': q*V0} plus {'A': (1-q)*V0} when q < 1.
  - model/model_v3/runner/out_support.py: per_path passes consumption (raw.c, I-D14c) and lam_C (I-D14a) on the household arm only; the legacy arm keeps the bare line (ruling 1); the Route C share stays 100%, not wired (ruling 2).
  - tests/model/model_v3/test_support.py: defaults equal a frozen copy of the old function exactly; the settings equal zone.py's runs on 50 paths (q 1, 0.5, 0.08); book rules reach the kernel.
  - tests/model/model_v3/test_out_support.py: the legacy arm's M7c is the bare line.
  - tests/model/model_v3/test_arm_switch.py: the household arm's M7c carries consumption and hazard on an all-Route-C line and differs from the bare line.
  - results/tolerant-zone/compare_274c.py, 274c-comparison.json, 274c-comparison.md: old and new O7 and OD1; the headline column is c_lam; the 8% I-D13c share and C and D (25%) sit beside it.
  - project/agents/friction-log.md: one entry (the double dispatch; the guru has since fixed AGENTS.md).
  - this brief: the change report.
- What is different now: on the household arm O7 and OD1 are read on an all-Route-C line with consumption 3.5% (I-D14c) and the verification hazard 5% (I-D14a). The legacy arm and the defaults are unchanged, so the legacy digest does not move.
- New or changed interfaces: declaration_runs(rate_fn, g, V0, alphas, consumption=0.0, lam_C=0.0, v0_share_C=1.0, **book_kw). No register row, outputs.yml row or manifest change; no new output id.
- Acceptance criteria:
  - Defaults give identical outputs: test written (exact array equality against a frozen copy of the old body); started, not read.
  - New settings equal zone.py on 50 paths: test written (bit-exact, q 1, 0.5, 0.08); started, not read.
  - Old and new O7 and OD1 side by side for the run-5 schedules: MET, results/tolerant-zone/274c-comparison.md. The old column reproduces run 5's own cells (S_central 0.772 to 1.253 against 0.773 to 1.254).
  - The legacy digest test passes without recapture: by construction (the legacy arm calls declaration_runs at its defaults, as before; test_274c_the_legacy_arm_curve_stays_the_bare_line); standard-checks started, not read.
  - The household O7 and OD1 equal the c_lam column: by construction (test_274c_the_household_declaration_curve_carries_consumption_and_hazard compares the runner's M7c with the same call); the comparison's c_lam is that call on the screening paths; test started, not read.
  - Unit-test suite, standard-checks, timing-check: started, not read (below).
- O7, mean lower to upper edge, 10,000 paths of the 217c screening paths (driver compare_274c.py, brief 274c, tree of commit 19833fa; the labels changed after, the numbers equal the first run's):

  | schedule | old (bare; legacy arm) | headline (c, hazard, share 100%) | whole 8% (I-D13c, not an output) | share 25% (not an output) |
  |---|---|---|---|---|
  | S_low | 0.595 to 1.709 | 0.700 to 2.044 | 0.500 to 4.994 | 0.504 to 4.353 |
  | S_central | 0.772 to 1.253 | 0.828 to 1.372 | 0.501 to 4.346 | 0.612 to 2.520 |
  | S_high | 0.896 to 1.129 | 0.890 to 1.204 | 0.527 to 3.250 | 0.710 to 1.846 |

  OD1 M7c mean at alpha 0.75 and 1.25, S_central: old -1.02 and 2.18; headline 4.42 and -2.92. With consumption (units sold) the sign of M7c flips and its size grows. Full OD1 in the md file. The next final run shows these household-arm values; they are not comparable with runs 1 to 5 (those used the bare line).
- Deviations from the brief: none; the rulings of 2026-12-05 override the Design where they differ (legacy arm unchanged; Route C share 100%).
- Risks / follow-ups: the Route D line (corrective auction, I-D14b) is not in declaration_runs, as in 267c. Register drift for the guru: the I-D14c row lists M1a and M2 as readers, not M7; model-specs/metrics.md M7 still describes a bare Route C line. Not edited (no row definition changed).
- Instruction friction: one entry in project/agents/friction-log.md (two dispatches on one branch cancel the first run's standard-checks job).
- Verification: check_agent_docs.py and build_lane_plan.py --check pass locally (exit 0); no test run locally (Tests rule 1). rough-run: run 47516615422, job read: success. timing-check: run 47516683399, started, not read. standard-checks (the unit-test suite): run 47516610127 on the pull request, started, not read; it restarts on this report's push. The first pull request run, 47501583494, failed on test_legacy_digest (the cause the ruling names); this commit set is the fix, not yet read. Budgets by line count: out_support.py 138 of 150 (code), test_out_support.py 76 of 80, core/support.py 260 of 520, test_support.py 208 of 300.
- Overview sections likely needing an update: the support module row (O7 and OD1 on the household arm carry consumption and hazard); metrics.md M7.
- Commit / branch: code/274c-declaration-runs, pull request 62.
```
