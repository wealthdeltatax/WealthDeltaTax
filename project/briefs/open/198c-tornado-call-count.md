# 198: Tornado: fewer calls in the call-bound loop

- **Status:** author; done on `brief/198-tornado-call-count`, pushed, not merged; needs the author to merge
- **Agent:** 5
- **Needs:** ~195c
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** 151c, 179c (the tornado runs at 3.5 to 4.1x its floor); 189c (array-pass rewrites gave 1 to 4%: do not repeat); 195c (soft: the same loop, so take its profile if it merges first)
- **Read:** `results/speedup/profile-after-154c.md`; `results/speedup/array-passes-189c.md`; `results/speedup/kernel-spike.md` (call overhead: `step_year` 76% of `eval_hh_20`); `model/model_v3/runner/sweeps.py` (tornado); `model/model_v3/runner/arm.py`

<!-- progress:start -->
- **Done:** all of it (report below). **Decision (author):** prototype for the quick size; the prototype was not needed: see the finding. **State:** done
<!-- progress:end -->

```
Change report
- Task: 198c Tornado, fewer calls in the call-bound loop
- Files changed: model/model_v3/runner/sweeps.py (`tornado(..., same=())`); model/model_v3/runner/flow_switches.py (`reads_paths(arm)`); model/model_v3/run.py (passes `same` = the return rows when the arm does not read the paths); tests/model/model_v3/test_tornado_same.py (new, 7 tests); results/speedup/198c-tornado.md (note); results/speedup/ledger.md (row); project/lane-plan.html (regenerated); this brief.
- What is different now: under the household arm as the run uses it (`paths`, `fund_return` market and `gdp_paths` off) the three return rows (I-D1a, I-D1b, I-D1b2) give the central result to the last byte, so the tornado does not run them: 5 evaluations a schedule instead of 11. Every number is unchanged (swings computed against central as before).
- New or changed interfaces: `sweeps.tornado(..., same=())`, `flow_switches.reads_paths(arm)`; none on the command line.
- Acceptance criteria: report `results/speedup/198c-tornado.md`: met. Adopted: tornado ids byte-identical: met (rows byte-identical at 50 and 1,000 paths; `quick` outputs.json equal but for `run_date`, Actions run 46244128384, before = main 1536405, after = this branch, forced path). The unit list is unchanged: met (`units` only loses the runs that equal the central). Ledger row: added. 2x bar on the tornado: met at both sizes, 2.07x at 50 paths (16.6 to 8.0 s) and 2.31x at 1,000 (138.1 to 59.8 s), one schedule, 2 cores; `quick` wall on Actions 704 s to 569 s (separate hosted machines).
- Deviations from the brief: the brief's routes (a) batching, (b) caching, (c) a lighter evaluation were all set aside: (b) and (c) have no candidate (every read input changes the whole loop), and (a) stacking would have helped only at quick size (2.2x at 50 paths, none at 1,000, array-bound), which the author chose to prototype; the finding that the return rows are inert made it unnecessary and it was not built.
- Risks / follow-ups: the rule `reads_paths` is structural (the arm's switches); if a later arm switch makes the household run read `g`, its test (`test_the_return_rows_do_move_a_household_arm_that_reads_the_paths`) shows the rows then move, and `reads_paths` must list that switch. The household arm's tornado now reports exactly 0.0 for the three return rows (it already did where the headline was finite and equal); the guru may want to say so in the paper's tornado note, since the arm's tornado never moved with the return assumptions.
- Instruction friction: the tornado does not move with the market-return rows in the household arm, which is a result for the paper's tornado (guru), not only a speed-up.
- Verification: tests above; `fast` and smoke on Actions after this commit (see the branch); the temporary workflow `198c-quick.yml` is removed in this commit.
- Overview sections likely needing an update: the tornado note: the household arm's tornado does not move with the return rows (guru).
- Commit / branch: see the branch head, `brief/198-tornado-call-count`
```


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
