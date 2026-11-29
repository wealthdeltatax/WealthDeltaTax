# 195: O1e draw units: where the 34,228 job seconds go, and the cheapest cut

- **Status:** done, merged 2026-11-29
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** 151c, 152c, 191c, 194c (merged); 153c (closed: root method is not the lever)
- **Read:** `results/final-run/run-record.md` (unit times); `results/speedup/profile-after-154c.md`; `results/speedup/root-methods.md`; `results/speedup/kernel-spike.md`; `model/model_v3/runner/sweeps.py` (`breakeven_return`, the `o1e:` draw units); `project/agents/reference/code/speedup.md`

## Goal
O1e draw units are 80% of the first full run (34,228 of 43,054 job seconds; 603 roots, 200 draws of 1,000 paths, 13 evaluations per root). They are call-bound (small array operations), so no root method or compiled kernel helped. Find out, with a profile and not a guess, what a root costs, and whether any of these gives 2x or more: (a) fewer paths per draw for the roots (what do the root values need?); (b) reuse of work between the 13 evaluations of one root (same seed, same draws, only the mean return changes: is anything in the year loop independent of the return level, and can it be computed once per root?); (c) vectorising the 200 draws of a batch into the line axis (fewer, bigger calls).

## Method
1. Profile one O1e draw unit at final size on the hosted runner or a 2-core machine: time per evaluation, per `core_run`, per function (as in 179c).
2. For each of (a), (b), (c): estimate the saving from the profile, then prototype only the one with the largest estimate. Check against the 2x bar.
3. For (a): study the noise of the root value against path count (as 190c and 187c did) before any change; the O1e range is an output, so a change in its sampling noise needs the author's ruling.
4. Stop rule (176c): under 2x, or an output change that is not byte-identical or within the 171c rule, stop and write the report.

## Acceptance criteria
- A report `results/speedup/195c-o1e-draws.md` with the profile, the three estimates and the prototype's measured saving.
- If a lever is adopted: byte-identical (or tolerance rule), unit list unchanged, ledger row, final-size projection of the saving.

## Out of scope
Changing which draws exist or the 200-draw count; the root tolerance (signed at 1e-2); the compiled kernel (180c stopped).

<!-- progress:start -->
- **Done:** profile (data-bound: 3% fixed per evaluation); (c) and (b) at most 3%, dismissed; (a) noise studied, an output change, not taken; new lever (e) adopted: `runner.short_m1` and `make_ev(m1=True)` walk 30 years not 100 for the O1e roots, bit-identical (168 of 168 at 250 paths, 18 of 18 at 1,000), one root 145.4 s to 41.1 s (3.54x), `quick` O1e outputs byte-equal; tests; ledger row; report `results/speedup/195c-o1e-draws.md`.
- **Next:** author: merge on request; a hosted `final-size` run would measure the factor on the runners (about 36 min wall).
- **Resume:** nothing pending in the code.
- **State:** done, not merged
<!-- progress:end -->

## Implementation notes
```
Change report
- Task: 195c O1e draw units: where the 34,228 job seconds go, and the cheapest cut
- Files changed: model/model_v3/runner/runner.py (short_m1, make_ev m1 option); model/model_v3/run.py (o1e_unit evaluator uses m1=True); tests/model/model_v3/test_short_m1.py (7 tests, outside the budget); model-specs/architecture.md (runner.py row 382 to 396, group and totals, note; outside the brief's Touches, budget bookkeeping); results/speedup/195c-o1e-draws.md (report); results/speedup/ledger.md (one row); model/studies/run-cost/o1e_short.py, o1e_noise.py (studies); results/195c-evidence/ (identity-250, identity-1000, noise)
- What is different now: the O1e roots read the short window of M1 only, so the evaluator walks the first 30 years (60, then 100 if a path has not filled or its window ends later) instead of 100. The outputs are unchanged. The unit list is unchanged.
- New or changed interfaces: runner.short_m1(ctx, theta, spec, g, gdp_g, seq, key, steps); runner.make_ev(..., m1=False)
- Acceptance criteria: report with profile, three estimates and measured saving: met. Lever adopted: byte-identical: met (per-path M1 bit-equal in 186 cases, quick O1e outputs.json byte-equal, 474 tests pass, 4 split tests pass); unit list unchanged: met; ledger row: met; final-size projection: met, from this machine only (34,228 to about 9,500 O1e job seconds, not measured on hosted runners). The 2x bar: met by (e) (3.54x), not by the brief's (a), (b), (c) (about 3% for b and c; a changes output noise).
- Deviations from the brief: the adopted lever (e) is not among the brief's (a) to (c); it is the cheapest cut the profile showed. architecture.md edited for the budget rows, outside the brief's Touches.
- Risks / follow-ups: the truncation rests on the walk being forward-causal and on gdp_paths off; checked by bit equality, not proved in code; the escalation to 60 and 100 is exercised by a unit test only, not on model data (my 100-path study of late-filling specs crashed on an invalid spec and was not repeated). The 34,228 figure is from the old rule (S_low = S_central); since 194c only S_low has roots, so the real saving is smaller in seconds. Factor not measured on hosted runners. Lever (a) is the author's ruling if more is wanted: roots from 250 paths differ from 1,000-path roots by up to about 0.4 and lose more draws to no sign change.
- Instruction friction: none
- Verification: test_short_m1 7 passed; model_v3 suite 474 passed (not converge, not split); split-marked 4 passed; test_budget passes; identity sweeps and end-to-end compare as above. Not run: converge tests, accept.sh, a hosted final-size run.
- Overview sections likely needing an update: none
- Commit / branch: see below, brief/195c-o1e-draw-units, not merged
```
