# 340: Fund targets: how S and L are sized, how often S is short, and why L grows to multiples of GDP

- **Status:** ready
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
- **Done:** S1: driver `results/fund-targets/run.py`, `tables.py`, caller `.github/workflows/fund-targets.yml`. No model change: `waterfall_fund` already returns S (`S_short` in the view), L, the targets, A, D, the event flags and `dL_S`. A local smoke run (20 paths, 100 years, both situations) wrote and read all series. S2 run pushed with `[run]`.
- **Next:** read the run (`gh run view <id> --log > run.log`, `python -I project/tools/decode_read.py run.log outdir`); write `results/fund-targets/report.md` with the one-page description of A, S*, L*, cap, release and the waterfall order (line numbers of `core/waterfall.py` and `core/fund_design.py`), the five points, and the change report here; PR via `gh api`.
- **Decisions:** the author's point as 319c ran it (reserve 0.5%, government grant 20 years, carry on, etb), fixed path, levy N 3, 2, 1 x `persons` and `cohort`, three seeds 20261118 to 20261120 (319c's), 200 paths, 300 years. "S short" is counted after S first filled (the opening years are the fill); the all-years figures are printed beside. The run's own record gives n, o, s, l: n is 3 in the run (the brief's formula L* = max(3 A, n (D + Delta)) has n 3 at this point), o 20.
- **Gotchas:** the view's `S` is the whole stock (S + L); the short reserve is `S_short`. Payers' wealth is `run['wbase']` (the wealth of the payers at the start of the year, bn); all wealth is `fl['w0']` weighted by `fl['wt']` times adults.
- **Resume:** branch `code/340c-fund-targets`.
- **Not run:** the study (started, not read). Nothing else needed: no model code touched.
- **State:** wip
<!-- progress:end -->
