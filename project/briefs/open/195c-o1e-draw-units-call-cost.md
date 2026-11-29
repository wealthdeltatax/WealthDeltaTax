# 195: O1e draw units: where the 34,228 job seconds go, and the cheapest cut

- **Status:** ready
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
