# 441: The death-phase timing sensitivity: how many phases does the headline need

- **Status:** underway; S1 approved by the guru 2026-12-18 (rulings below); S2 may start; agent 5
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-18 (coverage ruling 9; OA-20261218-01)
- **Depends on:** 149c (the static phase comparison); 415c; 433c
- **Read:** `model-specs/limitations.md` (the six-phase convention); `results/` for 149c (M1a at 6, 10, 15, 30 phases: 11.1, 6.7, 4.6, 1.0 pp of GDP swing, static); `project/coverage-gaps.md`; `model-specs/assumptions-ledger.md` N12, N17, N18

## Goal
Deaths are lumped into six 30-year phases. The static M1a comparison (149c) moved the swing by 11.1, 6.7, 4.6 and 1.0 points of GDP at 6, 10, 15 and 30 phases, but the effect was never measured on a headline. The author wants a death-phase timing sensitivity **before the papers**. This brief measures it on run 10's calibrated base and says whether the six-phase convention can stand. Spouse transfers and defined-benefit schemes stay out of scope.

## Design
1. **S1: inventory (read only).** How the phases enter the code (the household arm's death settlement, the pension lien, refunds); what changes when the phase count changes; which outputs to read; the cells; the cost. Stop for the guru.
2. **S2: the paired study.** The current six-phase convention against 10, 15 and 30 phases; same paths, seeds and settings; situations a and b; x 10 and 34; the proactive council at lag 1, lien on (the base 415c uses). Report: annual household-arm receipts and refunds; the pension-lien settlement; the combined funding condition T_t + p_t F_t >= D_t; fund and refund headlines; the block at the 8% target; the nine's completion year with its seed range.
3. **S3: the report.** For each measure the range across phase counts, the verdict (the six-phase convention stands, or the headline moves by X), a one-line statement the papers can carry; a range, not a single value.

## Touches
`results/death-phases/` (new: driver, report, tables, workflow `441c death phases`); no model change unless the phase count is not already a setting (then a labelled switch, default unchanged).

## Stages and session budget
S1 (stop for approval), S2, S3; each ends with a push.

## Acceptance criteria
The six-phase cell reproduces run 10's base to the digit; a range on every headline above; a stated verdict; no default moved.

## Checks to run
`check_agent_docs.py`; `build_lane_plan.py --check`; the tests for the new driver.

## Out of scope
Spouse transfers; defined-benefit schemes; changing the death convention.

## Guru's rulings on S1 (2026-12-18; S2 may start)
`results/death-phases/inventory.md` is approved. The agent was right: the household arm runs **10** death phases (`switches.N_PHASE`; the legacy arm keeps 6), so the six in the brief's wording and in `limitations.md` was a documentation error (the guru has corrected the limitations row and the coverage table). The brief's "six-phase convention" reads "the household arm's 10 phases".
1. **Baseline:** accepted. The headline is 10 phases; compare 6, 15 and 30; the acceptance line is "the 10-phase cell reproduces run 10's base cell to the digit".
2. **Paces:** x 10 and **x 30** (run 10 has a cell there, so the reproduction is to the digit); 433c and 431c's x 34 is not used here.
3. **The count** is a driver patch (default untouched), not a lever. Say in the report that `N_PHASE` is the setting.
4. **The block:** confirmed: the 8% target, council shape (cap 1.0) and proportional, a and b, 200 paths as 434c. For 443c's smoothing window, report the phase spacing for each count (30/n years) so 443c can follow it.
5. **The verdict rule:** accepted: "stands" when each headline's range across counts is within 1.5 times the seed range of the 10-phase cell (points for breach and never shares, years for the six and nine, a ratio for the fund); otherwise state the range as the effect. A range either way (the author's rule).
6. **Take lumpiness (from 435c S5):** the take reads 0.1 to 0.5% of GDP in most years and 190 to 580% in a few; this was not traced. With the phase count varying, report the take's year-to-year dispersion (the share of years with a take below the replacement, and the ratio of the largest year to the median) at each count: it shows how much of the lumpiness is the death-phase convention.
