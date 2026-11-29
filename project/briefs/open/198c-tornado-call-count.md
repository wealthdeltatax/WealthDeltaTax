# 198: Tornado: fewer calls in the call-bound loop

- **Status:** ready
- **Agent:** 5
- **Needs:** ~195c
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** 151c, 179c (the tornado runs at 3.5 to 4.1x its floor); 189c (array-pass rewrites gave 1 to 4%: do not repeat); 195c (soft: the same loop, so take its profile if it merges first)
- **Read:** `results/speedup/profile-after-154c.md`; `results/speedup/array-passes-189c.md`; `results/speedup/kernel-spike.md` (call overhead: `step_year` 76% of `eval_hh_20`); `model/model_v3/runner/sweeps.py` (tornado); `model/model_v3/runner/arm.py`

<!-- progress:start -->
- **Claimed:** branch `brief/198-tornado-call-count` (from main e1145a4), 2026-11-29. Setup only, as the author asked: nothing is read or built yet.
- **Dependencies:** 151c, 179c, 189c are in `project/briefs/done/` (met). 195c (soft: the same loop) is `ready` and not started, so its profile does not exist yet; take it if it merges first, otherwise proceed on the 179c profile.
- **Done:** claim, this block, the empty findings note `results/speedup/198c-tornado.md`.
- **Next:** block 1: read `results/speedup/profile-after-154c.md` and `array-passes-189c.md`, list per tornado input which parts of the loop it changes (method step 1).
- **Resume:** start from this block; blocks: (1) per-input table, (2) call-count estimates for (a), (b), (c), (3) prototype the best, (4) 2x bar, equality and note.
<!-- progress:end -->

## Goal
The tornado is 352 of 1,942 s at the 179c profile (18%) and it makes 11 headline evaluations per schedule, each rebuilding the whole household loop. The cost is Python call overhead on small arrays. Find a structural reduction of calls (not a micro-rewrite): (a) batch the tornado's inputs along the path or line axis so one year loop serves several inputs (the inputs change parameters, not paths, so the evaluations are independent and shape-compatible?); (b) cache the loop parts that an input does not touch; (c) a lighter evaluation for inputs that only move the headline's tail.

## Method
1. Using the 179c profile, list per input which parts of the loop it changes.
2. Estimate calls saved for (a), (b), (c) before writing code; prototype the best.
3. 2x bar on the tornado; byte-identical or the 171c rule.

## Acceptance criteria
- A report `results/speedup/198c-tornado.md`; if adopted: the tornado ids byte-identical or within the 171c rule, the unit list unchanged, ledger row.

## Out of scope
A compiled or whole-loop rewrite (180c: 1.1x, several days, not briefed); level 1 and O1e (195c).
