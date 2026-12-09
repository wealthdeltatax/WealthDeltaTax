# 349: Fund calibration: S on the refunds, L bounded, the cap on

- **Status:** underway
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none; the author ruled 2026-12-09: it gates 288c and the headline runs with the cap flag on
- **Author/date:** K. Ogata with the guru, 2026-12-09
- **Depends on:** 340c (done), 336c (done), 341c
- **Read:** `results/fund-targets/report.md` (section 5, the proposal); `model/model_v3/core/waterfall.py`; `core/fund_design.py`; `model-specs/swf-redesign.md`; `model-specs/fund-cap.md`

## Goal
The author's principle: S is sized to guarantee the refunds and should rarely if ever run dry; L is the leftovers that steady government income; frequent L top-ups of S show S is mis-calibrated; L at many times GDP looks wrong. 340c found S empty at the refunds in 48% of (a) paths, a refund unpaid in 22% of them (29% at N 1), L topping S up in every path in a sixth of years, and L at 9 to 37 times its target. S* = s A uses an A that holds the levy and the spikes of the gains, not the refunds it pays.

## Design
Test the 340c proposal as settings, defaults unchanged, both situations, `line_growth: cohort`, the fixed path, levy N 3, the author's point, 200 paths by three seeds, 300 years, under 341c's `external` anchor if merged (otherwise `arm`, and say so):
1. S sized on the refunds: A3 (mean annual refund over w years) and `s_b` (a multiple of the largest refund of ten years), against A2, at s = 3 and s = 6.
2. L* bounded: the 3 A part taken from A3, or capped at a multiple of GDP (1, 2, 3).
3. The cap flag on (the register central) against off; with it on, where the surplus goes.
Report for each cell: share of paths and years S is below S*, empty at the refunds, L tops S up, refund unpaid; L and S over GDP at years 25, 50, 100, 150, 300; the six and the nine (median, never); political failure. Rank the settings by how rarely S is short and how bounded L is, and give one recommended setting for the headline, labelled the guru's proposal, with the costs.

## Stages
- S1: the driver and the settings (levers only, default unchanged, tests, smoke rows, spec)
- S2: the study, the report, the change report

## Touches
`model/model_v3/core/fund_design.py`, `core/waterfall.py`, `levers.json`, `lever_smoke.json`, tests, `results/fund-calibration/`, `model-specs/swf-redesign.md`.

## Acceptance criteria
- Every new setting is off by default and a default run is byte for byte as before; the tripwire holds.
- The report answers how often S is short and how large L gets, for each setting and both situations.

## Checks to run
The model tests, `tests/project`, the tripwire, the lever smoke.

## Out of scope
The headline run; changing any default (the author rules after reading).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1: lever `l_bound` (off | a3 | multiple of GDP; default off), `waterfall.bound_setting`, wiring, `levers.json`, smoke row, `tests/model/model_v3/test_l_bound.py`, budget rows, spec section 4a in `swf-redesign.md`; driver `results/fund-calibration/run.py`, `tables.py`, workflow `fund-calibration.yml`. S and the cap flag need no new lever: rows I-D8d (A3), I-D8g (s_b), I-D8f (s), I-D8s (E0 or E1), set by the driver.
- **Next:** read the smoke run, then the study (a and b), S2: report, change report.
- **Decisions:** 341c is not merged, so the anchor is `arm`; "cap on" is the extra-cut case E1 (the surplus leaves for extra cuts), off is E0 (it stays); s_b in {1, 2, 3}; L* bound g in {1, 2, 3} x GDP or A3; one levy N 3.
- **Gotchas:** no local runs this time (tripwire hash taken from the CI log).
- **Resume:** `gh run list --branch code/349-fund-calibration`
- **Not run:** everything, started by the push, not read.
- **State:** in progress: smoke started
<!-- progress:end -->
