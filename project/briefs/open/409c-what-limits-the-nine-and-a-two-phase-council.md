# 409: What limits the nine: the early-years decomposition and a two-phase council

- **Status:** unassigned; Staged (author, 2026-12-14): the author wants every open brief finished and 407c done before any of this starts. Staged after 407c. Nothing here is released until the guru says so.
- **Agent:** none
- **Needs:** 408c, 407c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-14
- **Depends on:** 398c; 392c; 399c; 400c
- **Read:** `project/briefs/done/398c-what-funds-the-replaced-taxes-by-decade.md` and `results/funding-decomposition/`; `results/headline/run9-report.md`; `model-specs/pace.md`

## Goal
Under the proactive council the breach ends but the nine is slow (a 178 years at x 20, 270 at x 30; b about 100). Find what limits it, so the next lever targets the right thing.

## Design
(1) Decompose years 1 to 50 on the run 9 council cells as 398c did by decade: what funds the replaced taxes, how much comes from the levy, the fund's take, the return, the pace; and what the binding constraint is each decade. (2) A two-phase council as a candidate: a fast-pace phase to reach the fund's size, then a slower phase to hold it, with the switch as a swept lever (year or fund-to-GDP). Run on the 14 cells, headline from launch. A held-out set of shock paths, as 400c.
Report years to six, years to nine and never-nine, breach, payers at year 100, against the single-phase council.

## Touches
`results/limits-of-the-nine/` (new); the council rule in `model/model_v3` only if the switch is a new lever (then the 407c Touches checklist); a workflow caller `.github/workflows/409c-limits-of-the-nine.yml`.

## Stages and session budget
- S1: the decomposition, no new lever. Checkpoint: report pushed; check: the decade sums equal the run totals.
- S2: the two-phase switch as a lever, off by default, with the neutral test (off equals today byte for byte). Checkpoint: pushed; check: the lever's test and the tripwire.
- S3: the run. Checkpoint: report pushed.

## Acceptance criteria
S1 names the binding constraint by decade. S3 says whether the two-phase council shortens the nine without raising the breach above 5%.

## Checks to run
`standard-checks`; the S3 run on Actions (`[dry]` then `[run]`).

## Out of scope
Effects, the corporate levy and the spending side (their own briefs).

## Open questions
none

## Implementation notes
<!-- progress:start -->
- **Done:** none. **Next:** wait for the Needs line to clear, then the guru sets Status to ready and names the agent. **State:** not started.
<!-- progress:end -->
