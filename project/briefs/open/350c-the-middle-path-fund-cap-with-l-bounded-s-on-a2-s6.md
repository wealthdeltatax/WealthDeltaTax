# 350: The middle path: fund cap with L* bounded, S on A2 at s 6

- **Status:** hold (Needs 341c; the author to rule whether it gates 288c)
- **Agent:** none
- **Needs:** 341c
- **Length:** 2
- **Asks:** the author: does 350c gate 288c
- **Author/date:** K. Ogata with the guru, 2026-12-09 (follow-up named by 349c)
- **Depends on:** 349c (done), 336c (done), 341c
- **Read:** `results/fund-calibration/report.md` (section 5); `results/fund-cap/report-336c.md`; `model-specs/fund-cap.md`; `model-specs/swf-redesign.md` section 4a

## Goal
349c found no setting with both S rarely short and L bounded: S on A2 at s 6 is the best S (a: unpaid refunds 22 to 8%, b: 1 to 0%, pace unchanged) but L is then 130 times GDP (a) at year 300 with the cap off; the cap flag on bounds L but empties it, brings the six in in 2 years and puts political failure at 100%, and 95 to 99.8% of the release goes to no one. The middle path is 336c's `fund_cap` (a multiple of L*, keeps the 313c floor and the refund promise) with L* bounded at a few times GDP, S on A2 at s 6, under 341c's `external` anchor.

## Design
Both situations, `line_growth: cohort`, fixed path, levy N 3, the author's point, 200 paths by three seeds, 300 years, under `line_anchor: external` (341c): S on A2 at s 6; `fund_cap` at 1, 2, 3 and 5 times L*, release `replace` and `rebate`; `l_bound` 1, 2, 3 x GDP; cap flag off for these cells. Compare with the base and with the cap flag on. Report as 349c (S short, S empty, L tops S up, unpaid, L and S over GDP at years 25 to 300, the six and the nine, political failure) and where the release goes. Say which cell keeps S rarely short, L bounded and the political failure no worse than the base, and give one proposed headline fund setting, labelled the guru's.

## Stages
- S1: the driver (no new levers if the three exist; else levers only, default unchanged)
- S2: the study, the report, the change report

## Touches
`results/fund-middle-path/` (new), a workflow; model code only if a lever is missing.

## Acceptance criteria
- A table of the cells above for both situations with run id, brief and commit; a default run unchanged; the tripwire holds.

## Checks to run
The tripwire; the model tests if code is touched.

## Out of scope
The headline run; changing a default.

## Open questions
Whether it gates 288c.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** hold
<!-- progress:end -->
