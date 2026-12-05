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
