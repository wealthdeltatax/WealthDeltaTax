# 237: Sensitivity: wealth that outgrows GDP (screening rerun, no model change)

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 235c and 236r (both retired)
- **Read:** `results/rate-trace/report.md`; `research/notes/` note from 236r; `results/screening/sweep.py`; `model-specs/inputs.md` (return and consumption rows)

## Goal
Test whether L still empties if private wealth over GDP rises at the rate recent UK history suggests. The author's question is whether the receipts side is too pessimistic.

## Design
**Settled by 235c and 236r (guru, 2026-12-02).** In the household arm wealth grows by the real holding gain (property 1.65%, net financial and pension 0.94%, physical 0) plus saving and pension accrual; **c (I-D14c) and the return mean (I-D1a) do not drive wealth over GDP in this arm** (235c), so do not vary them. The financial yield (4.26%) is not reinvested. The cases come from OpenAI's evidence note (`research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md`): wealth over GDP grows by **0%** (flat, as now), **1.1%** (central, half the OBR's historical pace) and **2.1%** a year (the full historical pace; 3/4 of the past rise was revaluation). 235c's arithmetic gives the extra real gain needed on every class: about 0.16 pp for 0%, 1.26 pp for 1.1%, 2.26 pp for 2.1% a year (rounded from its table: 0.66 for 0.5%, 1.16 for 1.0%, 2.16 for 2.0%); calibrate each case so the realised median payer-wealth growth over GDP growth equals its target, and state the extra gain used. Implement it through the existing property and financial holding-gain inputs as a driver override (no `model/` change); also run the alternative of reinvesting a share of the yield (10%, 25%) as a second route to the same growth, to see whether the route matters.
Use the parameters 235c names (return mean, c, saving) to set, through the existing inputs only (no code change), three wealth-growth cases from 236r: flat (as now), central and high. Rerun the household base point and x of 1, 2, 5, 10% at E0, 200 paths, saving the series of 233c plus wealth over GDP. Report by case: wealth over GDP by decade, M1a, receipts, D, M1, L at years 10, 25, 50, 100, share of paths with L at zero, the political success share, and the boundary x at 75%. State plainly how much of the political failure is the receipts side.

## Touches
`results/wealth-growth/`; nothing under `model/`.

## Acceptance criteria
- Three cases, all five x, the base point detail, one table of boundary x by case.
- The report says whether the L drain remains in the high case and at what wealth growth it stops.
- Equality of the flat case with 217c (a count of differences, expected 0).

## Checks to run
`tests/project`; the equality check.

## Out of scope
Any model change; a new schedule; legacy arm.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** Block 0: branch `brief/237-wealth-growth`, report skeleton `results/wealth-growth/report.md`; read `results/rate-trace/report.md` and the 236r note (OA-20261202-03).
- **Next:** Block 1: read `results/screening/sweep.py` and the return and consumption rows of `model-specs/inputs.md`; write the driver `results/wealth-growth/run.py` with the calibration of the extra holding gain per case. Block 2: runs. Block 3: report.
- **Decisions:** none yet.
- **Gotchas:** shallow clone: set `NPY_DISABLE_CPU_FEATURES=X86_V4` before numpy; run each test suite as its own process.
- **Resume:** `git checkout brief/237-wealth-growth`; continue at Block 1.
- **Not run:** everything (no code yet).
- **State:** in progress (block 0)
<!-- progress:end -->
