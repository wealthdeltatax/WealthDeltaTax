# 257: Robustness set for the corrected headline cases and the council

- **Status:** done; retired 2026-12-04 (PR 45; high-overlap boundary 3.19 and 4.88; G1 beats passive in 54 of 54 pairs; 10,000 paths 3.29 and 5.29)
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 255c, 254c, 252c, 241c
- **Read:** `results/headline-corrected/report.md`, `results/council-corrected/report.md` ("Not run" and the checks paragraph), `results/double-count/report.md` (the low 0.1333 and high 1.0 readings), `results/gap/report.md`

## Goal
Before any paper, the author wants confidence in the numbers. 255c ran one reading of the saving overlap, one council seed, G2 and G3 at 200 paths only, and left one difference unexplained. Close those.

## Design
1. **The high overlap reading** (254c: the saving rule retains the whole of the yield on net financial, share 1.0 against the 0.1333 run): recalibrate s to 1.1% and 2.1% growth, then the headline boundary at 1,000 paths and three seeds as in 255c. State how much the boundary and the corrected s depend on the reading; give the low and high side by side.
2. **Council seeds:** P0 and G1 at the same x and scenarios as 255c stage 2, with two further seeds (20261125, 20261202); the two-by-two with the three-seed pooled intervals.
3. **G2 and G3 at 1,000 paths** at the x nearest each boundary, none and A1 and A2; say whether the 255c result (no better than passive) holds.
4. **The four-field difference at s = 0:** 255c found the P0 s = 0 run differs from the stored 217c run in four fields (dL_S, dL_repl, cost_paid, D_over_3A_max), one value each, likely the 241c floor. Prove it: run the same path at the commit before 241c (read-only checkout under a scratch directory) or reason from the changed line, and say which paths and why. If it is not 241c, stop and say so.
5. **All classes at 2.1%:** 255c found no boundary up to x 10 (97.9% success at x 10). Extend x to 12, 15, 20 and find where it fails, or say it does not; report the share of paths at L zero and the rate trace there so the reader can see why.
6. **Path count:** one 10,000-path run (a split run, as run 5) at each of the two net financial and pension boundaries, to check that 1,000 paths and three seeds do not mislead (boundary within the interval, success at the boundary x).
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow to print the artifact in a log), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green. Nothing under `model/` changes unless the brief says so.

## Touches
`results/robustness/` (driver, report, csv) and workflows under `.github/workflows/`. Nothing under `model/`.

## Acceptance criteria
- Items 1 to 6 each answered with a number or a stated reason; the low and high overlap readings shown together.
- A paragraph on what moved: which headline numbers (3.27, 5.31, 5.34, the council gains) change and by how much.
- The unexplained difference explained or flagged.

## Out of scope
Council rules not in 253c/255c (256c); changing the model or the register; papers.

## Report back
Change report as in `AGENTS.md`, with the Actions run ids.

## Implementation notes
<!-- progress:start -->
- **Done:** drivers, tables, workflows; study run 47293043610 and read run 47307692707 read; `results/robustness/report.md` and `tables.md` written
- **Next:** merge when `standard-checks` is green on the head commit
- **Decisions:** item 6 is ten independent 1,000-path chunks (seeds 20261118 + 7k) pooled; item 5 grid 5 and 10 to 30; G2 and G3 on all three seeds
- **Gotchas:** the 300-path test of s above 100% at 2.1% did not hold: 1,000 paths gives 98.66%
- **Resume:** branch brief/257-robustness
- **Not run:** rough, model suites (nothing under model/)
- **Runs:** study 47293043610 (read), read run 47307692707 (read)
- **State:** done, waiting for standard-checks
<!-- progress:end -->

### Change report
- Task: 257c, robustness set for the corrected headline cases and the council
- Files changed: `results/robustness/` (rob.py, rob_council.py, tables.py, tables.md, report.md, item4 json); `.github/workflows/robustness.yml`, `robustness-read.yml`; this brief
- What is different now: a study; nothing under `model/`
- New or changed interfaces: none
- Acceptance criteria: (1) high overlap reading boundary 3.19 (3.08 to 3.30) at 1.1% and 4.88 (4.71 to 5.06) at 2.1% against 3.27 and 5.34, s 71.52% and 98.66% (below 100%); (2) G1 above P0 in 54 of 54 pairs on three seeds, +2.0 to +11.7 points, median 8.3; (3) G2k3 +0.7 to +1.5 and G3 +0.1 to +0.5 points over P0 at x 3 and 5; (4) the four-field difference is the 241c floor line (0 fields at 41f6f97, same 4 with only the floor changed); (5) all classes at 2.1%: 97.9% at x 10, 75% boundary 16.27, L-zero share 0.0 to 1.0% to x 30; (6) 10,000 paths: 3.29 (3.23 to 3.36) and 5.29 (5.17 to 5.41), both inside the 255c intervals
- Deviations from the brief: item 6 as ten 1,000-path chunks, not one 10,000-path draw
- Risks / follow-ups: three-seed realised growth of the high reading misses its target by 0.016 and 0.038 pp; item 4 only at 200 paths
- Instruction friction: none new
- Verification: no local tests (AGENTS.md Tests rule 2); study and read runs read; `check_agent_docs.py` and `build_lane_plan.py --check` run; `standard-checks` started by the pull request, not read
- Overview sections likely needing an update: none
- Commit / branch: brief/257-robustness; merge pending `standard-checks`
