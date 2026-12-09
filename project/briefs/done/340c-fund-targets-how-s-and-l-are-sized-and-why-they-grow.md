# 340: Fund targets: how S and L are sized, how often S is short, and why L grows to multiples of GDP

- **Status:** done
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-09
- **Depends on:** 336c (done), 207c, 213c, 338c
- **Read:** `model-specs/swf-redesign.md` sections 2 to 5; `model/model_v3/core/fund_design.py`; `model/model_v3/core/waterfall.py`; `model-specs/fund-cap.md`; `results/fund-cap/report-336c.md`; `results/fund-cap/report.md` (207c)

## Goal
The author's principle (2026-12-09): S is sized to guarantee refunds and should rarely if ever run dry; L is the leftovers that stabilise government income where possible. If L has to be raised often to keep S solvent, S is mis-calibrated. 336c found the fund growing to 20 to 300 times GDP by year 300 even with the cap, and its explanation (the target grows with the refund bill) is not checked: in the code A is the mean of the positive part of the net receipts (A2, w = 5), S* = s A (s = 3), L* = max(3 A, n (D_t + Delta_t)), and the cap `C = S* + L*`. The receipts the study reads are 244 and 2,506 % of GDP at year 300 in (a) and (b) (336c `window` rows, cap off): a tax take far above the economy. The author wants to see how this is implemented and whether L* is growing because the receipts (and the wealth base behind them) are, which 335c suggests is partly the lines' growth (persons, not a cohort).

## Design
Read-only diagnostic on the merged model with 338c's `line_growth: cohort` and with `persons`, both situations, the fixed path, levy tranche N 3/2/1, cap off, 200 paths by three seeds, 300 years, the author's point (reserve 0.5%, government pays the running cost for 20 years):
1. **How the targets are built:** a one-page description of A, S*, L*, the cap, the release, the order of the waterfall (refunds first, S restored before L, L tops S up), with the line numbers, written for the author.
2. **How often S is short:** the share of paths and years in which S is below S* after the restoration; in which L tops S up; the amount (% of GDP and as a multiple of S*); in which S is empty and L pays a refund (not a failure but a sign); the first year of each. Median, P10, P90.
3. **Why the fund grows:** by decade (years 10, 25, 50, 100, 150, 200, 300): GDP, the wealth base of the payers over GDP, gross receipts over GDP, A over GDP, S* and L* over GDP, and the two parts of L* (3 A and n (D_t + Delta_t)), S and L over their targets. Say which part of L* grows and what drives it (the base, the rate, the payer set, the descent).
4. **With `persons` and `cohort`:** how much of the growth is the lines' construction (335c).
5. A plain statement of whether the targets are mis-calibrated, in which direction, and what a calibration that keeps S rarely short and L bounded against GDP would look like (a proposal, not a change). If A should be tied to something that does not explode (GDP, or the stage of replacement), say so and with what evidence.

## Note added 2026-12-09
341c (not yet built) will anchor the arm's aggregate wealth growth to the external evidence rate. This diagnostic reads the model as it is (`arm`). Record the payers' wealth over GDP and the arm's aggregate growth by decade so 341c can compare. If the explosion in receipts and L* is explained by the arm's aggregate growth, say so, and do not propose a calibration that hides it.

## Stages
- S1: the driver and the tables (the quantities above recorded per path and year)
- S2: the study, the reading, the report with the one-page description, and the change report

## Touches
`results/fund-targets/` (run, tables, report), a workflow; no model change unless a recorder cannot be added without code (then a recorder only, defaults unchanged).

## Acceptance criteria
- The report answers the five points with numbers for both situations and both line modes.
- No default changes; the tripwire holds.

## Checks to run
The tripwire; the model tests only if code is touched.

## Out of scope
Changing the targets or the cap; the headline run; a calibration (proposed, not made).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 and S2: driver, tables, caller, run 48385009320 (success, both situations) read, `results/fund-targets/report.md` with the one-page description and the five points, tables copied.
- **Next:** the guru reads the report; the follow-up it names (A3 or `s_b` for S*, a bound on the 3 A part of L*, cap flag on) is a new brief if wanted; 341c settles the external growth rate.
- **Decisions:** the author's point as 319c ran it; fixed path; levy N 3, 2, 1 x `persons`, `cohort`; "S short" counted after S first filled; the run's own record for n (3) and the cap flag (off).
- **Gotchas:** the view's `S` is the whole stock; `S_short` is S. `meta.json` of the two situations has one name: the log printed one (situation b); both are in the artifacts; the figures are in `tables_a.md` and `tables_b.md`.
- **Resume:** branch `code/340c-fund-targets`.
- **Not run:** no model code touched; the tripwire passes locally. The levy's own share of A was not recorded.
- **State:** done (merged, retired by the guru 2026-12-09)
<!-- progress:end -->

```
Change report
- Task: 340c Fund targets: how S and L are sized, how often S is short, and why L grows to multiples of GDP
- Files changed: results/fund-targets/ (run.py, tables.py, tables_a.md, tables_b.md, report.md); .github/workflows/fund-targets.yml; this brief. No change under model/.
- What is different now: nothing in the model. Findings (levy N 3, medians, 600 paths): after S first fills it is below S* in 2.7% (a) and 0.1% (b) of path-years but empty at the refunds in 48% (a) and 5.5% (b) of paths, and a refund goes unpaid in 21.8% (a) and 0% (b) of paths; L tops S up in a sixth of the years in every path. L* is bounded by n (D + Delta) at 94% of GDP until about year 250, then follows A to 1,469% (a) and 16,019% (b); L itself stands 9 to 37 (a) and 5 to 207 (b) times L*. The driver is the arm's aggregate wealth growth (3.5% a, 4.1% b a year against GDP 1.57%): all wealth over GDP 5.7 to 595 (a) and 5,862 (b) at year 300. `cohort` lowers the level 14 to 23% and leaves the growth unchanged.
- New or changed interfaces: none.
- Acceptance criteria: the report answers the five points with numbers for both situations and both line modes: met (the proposal in point 5 is not tested: A3 and s_b were not run); no default changes, tripwire holds: met (no model file touched; tripwire PASS locally).
- Deviations from the brief: "S short" is counted after S first filled, with the all-years figures in the tables; the levy's share of A and the single-year distribution of the gross receipts (P10, P90) were not recorded; seeds 20261118 to 20261120 (319c's).
- Risks / follow-ups: single-year gross receipts are spiky with a common year pattern across cells (not investigated); a follow-up run of A3 or s_b, a bounded 3 A part and the cap flag on would test the proposal; 341c for the external growth rate.
- Instruction friction: none new.
- Verification: run 48385009320 read (commit e1595068; tables_a.md sha256 173327f7292573348562c711d003795b0badfa2918a3625bc713c82e5e26a997, tables_b.md 0ae370b66a78eee86832ec1edce6b7b7a47864705780771ec9099f2c71ffb48c; the log's meta.json checksum differs because the two jobs write one name). Commits after the run: the report and brief only, no effect on the run.
- Overview sections likely needing an update: none by code.
- Commit / branch: code/340c-fund-targets, PR below. READY TO MERGE (diff inside Touches).
```
