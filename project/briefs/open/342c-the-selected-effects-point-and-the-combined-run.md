# 342: The selected-effects point and the combined run (after 288c)

- **Status:** ready (priority set by the author and the guru, 2026-12-12): after 380c and 381c
- **Agent:** 5
- **Needs:** 380c, 381c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-09 (from OpenAI note OA-20261209-03)
- **Depends on:** 288c, 334c (the writer), `model-specs/hand-picked-point-draft.md`, `model-specs/lever-register.md`
- **Read:** `project/inbox/from-openai/OA-20261209-03-288c-and-selected-effects-workflow.md`; `project/inbox/from-openai/OA-20261209-02-capital-allocation-channel.md`; `model-specs/effects.md`

## Goal
288c is the grounded, effects-zero reference with the sweeps around it. The author's method is then to read the sweeps, argue from the evidence for the likely combined effects, and run that selected combination once, against the reference. This brief plans and runs that, and adds no model change.

## Design
1. **The selection sheet:** a table the author fills in, one row per effect lever: the mechanism, the range swept, the selected value, the evidence and note, the confidence, and the overlap with another lever (E3 and E4; capital allocation and E3 or E4; e and S1).
2. **Overlap check:** before the run, mark any two selected effects that count the same economic gain and require the author to keep one or split the value.
3. **The combined run:** the selected values go to the final-run writer (334c) as a second point; regenerate at least the point record and the P10 to P90 fans (10,000 paths), the comparison with the grounded point, and the sweep ribbons only if the author asks.
4. **The display:** the combined point shown against the original sweeps and never replacing the zero-effects reference; labelled 'the author's judgement, not a forecast'.

## Stages
- S1: the selection sheet, the overlap check and the second-point input to the writer
- S2: the run, the comparison, the change report

## Touches
`model-specs/selected-effects-point.md`, `results/final-run/<run>/` (a second point), the writer if it cannot take a second point (288c S0 asks for that now).

## Acceptance criteria
- The sheet has every effect lever; each non-zero selection has a mechanism, a note and a confidence.
- No two selected effects count the same gain without the author's ruling.
- The combined point's fans are written beside the grounded point's.

## Out of scope
Any new lever; a forecast.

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
