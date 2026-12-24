# 498: Size the short reserve so that refunds rarely reach the long one

- **Status:** ready; agent 4 (guru, 2026-12-24; the author may reassign); mode as the session prompt names it
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24
- **Depends on:** 488c (the driver and cells); 489c (the worst scenarios)
- **Read:** `results/488c-confirmation/{run.py,report.md}`; `results/489c-tails/report.md`; `model/model_v3/core/waterfall.py` (`S* = s A`, `s_b`, the flag `l_backstop`); `model-specs/reserve-targets.md`; `results/479c-council-design/design.md` section 1

## Goal
Tier 1 (L pays a refund, nothing unpaid) happens in 27 to 73% of paths in 488c and 489c. The author's ruling (2026-12-24): not a critical failure, the money is there, but S is probably mis-sized. It stays flagged. Find the size of S that makes tier 1 rare, and what that costs.

## Design
1. **Read first, no run:** from the existing 488c and 489c series, how often, how large and how early the L draws are, and whether they come from a few bad years or many small ones. Report before the grid.
2. **The grid,** recommended policy only (Fast T2, band 40 to 80), on 489c's six scenarios and the two centrals, 3 seeds of 1,000 paths:
   - S size: today's, and larger multiples, plus the stress-based target `s_b`;
   - two ways of paying for it: **added** to today's total reserve, and **moved** from L (the same total).
3. **Read out:** tier 1 (share of paths, years, amount), tier 2, short paths, median retirement year, unfinished, fund at year 100, coverage. S earns 1.46% throughout, set explicitly.
4. Say what S size brings tier 1 under 10%, 5% and 1%, or that none tried does. No level is chosen: the author chooses.

## Touches
`results/498c-reserve-size/`, a workflow named `498c-*`, and for the lever below `model/model_v3/core/waterfall.py`, `levers.json`, the runner, their tests and `model-specs/` rows.

## Ruling (guru, 2026-12-24): add the lever for "moved from L"
S1 found no setting that holds the total target. Add one: the long target falls by a given number of A units, `L* = max(today's L* - k A, 0)`, default `off` (byte-identical). The grid's "moved" arms set `k = s - 6` (today's S is 6 A). Acceptance: off byte-identical on the rough run; a hand case; equal stepped and in passes. It is a study setting, not a proposal for the default. Say in the report what lowering the plan's target does to the retirement year and to the council's pauses. Then run both ways in one grid (about 10 runner-hours).

## Stages and session budget
- S1: the read of existing series, `--plan`. Push. S2: the grid, report, pull request.

## Acceptance criteria
- The control cells equal 488c's rows.
- Every record says `stepped` and shows the lever values.
- A table of tier 1 against its cost for both ways of paying.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
Changing a default or the council's rules; the papers.

## Open questions
None.
