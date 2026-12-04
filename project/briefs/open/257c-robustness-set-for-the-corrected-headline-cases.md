# 257: Robustness set for the corrected headline cases and the council

- **Status:** ready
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
- **Done:** drivers `results/robustness/rob.py` (items 1, 4, 5, 6) and `rob_council.py` (items 2, 3), `tables.py`, workflow `robustness.yml` (items 1, 2, 3, 5, 6 as parallel jobs, then tables); item 4 run in the session and committed (`item4_*.json`): 4 fields differ on main (path 59), 0 at the commit before 241c (41f6f97), and the same 4 return when only the floor line is changed to 1e-7 in that checkout
- **Next:** read the study run (run id below) with a `-read` workflow modelled on `council-corrected-read.yml`; write `report.md` and the change report; merge when `standard-checks` is green
- **Decisions:** item 6 is ten independent 1,000-path chunks (seeds 20261118 + 7k) pooled, x* - 0.5, x*, x* + 0.5, not one 10,000-path draw; item 5 grid 5 and 10 to 30; G2 and G3 on all three seeds
- **Gotchas:** the high reading may need s above 100% for 2.1% (300-path test gave 100.75%); the report must say so if the 1,000-path solve does too
- **Resume:** branch brief/257-robustness
- **Not run:** rough, model suites (nothing under model/)
- **Runs:** study run 47293043610 (items 1, 2, 3, 5, 6 as parallel jobs, then the tables job), started, not read; artifacts `rob-item1` .. `rob-item6b` and `robustness-tables`
- **State:** study run started, not read
<!-- progress:end -->
