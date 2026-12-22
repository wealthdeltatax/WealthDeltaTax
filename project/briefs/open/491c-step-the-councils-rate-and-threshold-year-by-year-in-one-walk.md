# 491: Step the council's rate and threshold year by year in one walk

- **Status:** underway; agent 3 (author, 2026-12-22); S3 run 51160549639 started, not read; mode as the session prompt names it
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-22
- **Depends on:** 386c, 399c (the fixed point), 481c (the priority rule), 484c (the timings)
- **Read:** `model/model_v3/runner/runner.py` (`_controlled`, `_core_pass`); `model/model_v3/core/{threshold,council_policy,replacement,waterfall,revenue}.py`; `results/484c-pilot/report.md` (on `code/484-council-runs` until merged); `results/479c-council-design/design.md` section 6 (B7); `project/agents/reference/code/speedup.md`; `results/speedup/ledger.md`

## Goal
A walk-side cell (rate, threshold or levy under the council) costs about what a pace-only cell costs, with the same numbers. It takes 3 to 17 full walks today (690 s against 110 to 185 s), and 486c to 489c are mostly such cells.

## The problem
`_controlled` runs the walk over all years, then reads the runway the fund produced, sets every year's levels and walks again until nothing moves. The level of year t reads only years before t, so the fixed point is what a year-by-year loop would give. The walk (revenue) and the waterfall (fund) are separate loops over all years, so stepping needs them interleaved: that is the work, and it may be large.

## Stages
- **S1, design and measure (no model change; report, stop).** Profile one walk-side cell by part. Show where the two loops must meet, with file and line, and every state either carries from year to year. Compare: (a) interleaved year stepping; (b) cheaper passes (restart from the first year whose level changed, or walk only the paths that moved). For each: expected speed-up with how it was measured or estimated, files and budgets touched, risk to equality. Recommend one. `results/491c-year-stepping/design.md`.
- **S2, build** the recommended one behind a switch, default off (today's passes). Push.
- **S3, prove and time.** Equality tests and a study run on a runner; report. The switch becomes the default only on the author's word.

## S1 ruling (guru, 2026-12-22; `results/491c-year-stepping/design.md` on `code/491-year-stepping`)
1. Build a2 (death phases in lockstep). The line budgets of `core/revenue.py`, `core/waterfall.py`, `runner/runner.py` and the new `core/stepping.py` may rise by what is needed, with the report saying why.
2. Equality leaves out `passes`, time and memory columns. Everything else stays exact.
3. An unsupported setting falls back to passes and the record says so.
4. First in S2: time a2 at 1,000 paths on a runner (pace cell, time and peak memory). Stop if lockstep costs more than about 40%. Timings run on Actions (`AGENTS.md` Tests rule 1), not in the session.
The peak-memory criterion below is judged on walk-side cells.

## Author approval (2026-12-22)
The author approves the speed-up if it is safe. Guru's reading: once S3's equality tests pass on a runner and peak memory is not above today's, `council_stepping` may become the default and 488c uses it. A difference or a higher peak goes back to the author. This is the author's word that Stages S3 asks for.

Added later the same day (author): future code runs are to use the speed-up. If both conditions hold, S3 turns the default on in the same pull request, so 487c, 488c and 489c get it.

## Acceptance criteria
- Off: byte-identical to today.
- On: every level series (threshold, rate, levy) equal exactly, and every output row and array equal, on cells with rate alone, threshold alone, calendar, both, the priority rule and Light, on paths today's loop settles. Any difference is reported with its size and cause, never tolerated silently.
- Time: a combined cell at most 1.5 times a pace-only cell at 1,000 paths on a runner, or the measured figure and why not.
- Peak memory not above today's.
- A lever smoke file `model/model_v3/lever_smoke/491c-year-stepping.json`; `standard-checks` green.

## Touches
`model/model_v3/runner/runner.py`, `runner/fund_switches.py`, the `core/` modules S1 names, `levers.json`, `model-specs/{architecture,lever-register}.md`, tests under `tests/model/model_v3/`, `results/491c-year-stepping/`, a study caller under `.github/workflows/`. `runner.py` is at 619 of 625 budget lines: plan where new code goes.

## Out of scope
Any change to what the council does; the pace control (already inside the waterfall); the burden pair; size presets.

## Open questions
None before S1.

## Implementation notes
Progress and change reports: `project/progress/491c.md`. Branch `code/491-year-stepping`.
