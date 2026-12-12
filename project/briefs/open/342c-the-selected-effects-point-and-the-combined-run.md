# 342: The selected-effects point and the combined run (after 288c)

- **Status:** ready (380c and 381c merged; the columns for P15 arrive with its run)
- **Agent:** 5
- **Needs:** none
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
- **Done:** S1. `model-specs/selected-effects-point.md`: one row per effect lever (E1, E2, E3, E4, B1, M1, T1, S1, S1d, e) with the range swept, the selected value (all zero, e = 1, so the blank sheet is the reference), mechanism, evidence and note, confidence and overlaps; overlap groups (level E1/E3/E4, growth against level, taxable base B1/M1, fiscal saving S1/S1d/e; capital allocation is read through E3 or E4) and a rulings table. `project/tools/check_selected_effects.py` (+ `--emit selected.json`) fails on a missing lever, a value outside the range swept, a non-zero row without mechanism, note or confidence, and an overlapping non-zero pair without a keep / split / distinct ruling; `tests/model/model_v3/test_selected_effects_sheet.py` (4 pass). Driver `results/headline/run.py --selected FILE --grounded headline.json` runs the 4 point jobs (a, b; x 10, N1... both situations) with the selected effects and writes `selected/point.json`, `selected_head.json` and `selected_vs_grounded.csv` (twelve measures, labelled "the author's judgement, not a forecast"); the grounded point and the zero-effects reference are never touched. Dry run 48971008349 green (job `selected`, dummy file `results/headline/dry_selected_test.json`, labelled TEST ONLY).
- **Next:** S2, after the author fills the sheet and rules on overlaps: run the checker with `--emit`, then dispatch the full-size selected point (chunk 1000, point only) and write the change report. Fans: the P10 to P90 fans are in `selected/point.json` beside the grounded point's; sweep ribbons only if the author asks.
- **Decisions:** the second point is a separate output tree (`selected/`) inside the run folder, not a change to `point.json`. The dry comparison (30 years, 50 paths) is a plumbing test only: its "never finish" shares are horizon artefacts and mean nothing.
- **Gotchas:** the dry csv carries brief 288c and run "dry-run" from the shared head; the real run sets both. No selection exists, so no real number has been produced.
- **Resume:** fill the sheet, `python3 project/tools/check_selected_effects.py model-specs/selected-effects-point.md --emit selected.json`, then ask code for S2.
- **Not run:** S2; no full-size run; no `[run]`.
- **State:** review
<!-- progress:end -->
