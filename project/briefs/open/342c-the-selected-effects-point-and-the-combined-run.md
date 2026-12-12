# 342: The selected-effects point and the combined run (after 288c)

- **Status:** ready (S2 setup merged, PR 166; dispatch the bracket and write the change report)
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

## Author rulings for S2 (2026-12-12): a mirror-image bracket, no central selection
The author chose the bracket: two selected points, each beside the zero-effects reference (never instead of it), each labelled "the author's judgement, not a forecast", both illustrative scenarios from OA-20261211-04 section 5 (Packages 1 and 2) and not evidence-led. Run the second-point mode twice, two sheets, two output trees (`selected_up/`, `selected_adverse/`), the 4 point jobs each, chunk 1000.
- **Upside:** E3 +0.5; B1 +0.25; T1 +0.25; S1 +0.05. All else the reference (E1 0, E2 0, E4 0, M1 0, S1d 0, e 1).
- **Adverse (the exact mirror):** E3 -0.5; B1 -0.25; T1 -0.25; S1 -0.05. All else the reference.
- **Rulings (the author):** the level gain is carried by E3 only (E1 and E4 are 0: `keep E3`); S1 is kept and e stays 1 (`keep S1`, `e` 1).
- **Guru defaults, for the author to object to:** E2 is 0 in both (the note's -0.1 growth drag in Package 2 is dropped so the pair stays a mirror and the growth-against-level overlap needs no ruling: `keep E3`); B1 is kept and M1 is 0 (the same channel: `keep B1`); S1d is 0 (`keep S1`). Each non-zero row gets its mechanism, evidence and note, and confidence `low`, copied from OA-20261211-04's rows; the note is the source.
- A and K are not built and are not passed.
- Output: the change report beside the zero-effects point for both packages (the twelve measures of `selected_vs_grounded.csv`), the P10 to P90 fans, and one line each on how much the failure map moves. This is the first answer to 379c's gate (does the failure map move across a signed range?).

## Author ruling on failure reporting (2026-12-12)
Reports and pages use the three axes of 382c (`results/failure-archetypes/report.md`), not the old flags: **severity** (maximum gap: under 5, 5 to 10, 10 to 20, 20% of GDP or more), **persistence** (years in breach: 1 to 9, 10 to 49, 50 to 99, 100 or more) and **lowest runway from year 50** (30 or more, 20 to 30, 10 to 20, 5 to 10, under 5 years), each as a share of paths, with a breach at 0.01% of GDP. The old flags (political failure, the 1e-9 fund flag, never finish) are retired from reports and headline pages and stay in the csv as labelled numerical diagnostics; earlier records (run 8, the predictions) are not rewritten. A figure that needs one number uses the share of paths in a stated tier, with the tier named. Censoring at 300 years is stated.

## Guru instructions (2026-12-12)
S2 setup is merged (PR 166). Dispatch `headline-selected.yml` for both sheets now: the author chose the bracket and asked for S2 (the guru reads that as the word to run; it is about 20 point chunks each, one job each). Then write the change report: the twelve measures and the three failure axes for the upside and the adverse point, each beside the zero-effects point, the P10 to P90 fans, and one line each on how much the failure map moves: this is the first answer to 379c's gate (does the failure map move across a small signed range?). State plainly if it barely moves. Labelled "the author's judgement, not a forecast"; the zero-effects reference is never touched.

## Implementation notes
<!-- progress:start -->
- **Done:** S1. `model-specs/selected-effects-point.md`: one row per effect lever (E1, E2, E3, E4, B1, M1, T1, S1, S1d, e) with the range swept, the selected value (all zero, e = 1, so the blank sheet is the reference), mechanism, evidence and note, confidence and overlaps; overlap groups (level E1/E3/E4, growth against level, taxable base B1/M1, fiscal saving S1/S1d/e; capital allocation is read through E3 or E4) and a rulings table. `project/tools/check_selected_effects.py` (+ `--emit selected.json`) fails on a missing lever, a value outside the range swept, a non-zero row without mechanism, note or confidence, and an overlapping non-zero pair without a keep / split / distinct ruling; `tests/model/model_v3/test_selected_effects_sheet.py` (4 pass). Driver `results/headline/run.py --selected FILE --grounded headline.json` runs the 4 point jobs (a, b; x 10, N1... both situations) with the selected effects and writes `selected/point.json`, `selected_head.json` and `selected_vs_grounded.csv` (twelve measures, labelled "the author's judgement, not a forecast"); the grounded point and the zero-effects reference are never touched. Dry run 48971008349 green (job `selected`, dummy file `results/headline/dry_selected_test.json`, labelled TEST ONLY).
- **Next:** the author's word to dispatch `headline-selected.yml` (sheets up and adverse, about 20 point chunks each, one job each, no merge needed), then the change report (twelve measures + the three axes, the fans, one line each on how the failure map moves: the first answer to 379c's gate).
- **S2 built (not run):** `model-specs/selected-effects-up.md` and `-adverse.md` (the rulings of 2026-12-12; checker passes both), `results/headline/selected_up.json` and `selected_adverse.json` (emitted), `--tree`, `--grounded-axes`; the driver writes the 382c axes (severity, persistence, lowest runway from year 50, shares of all paths, breach above 0.01% of GDP, censored at the horizon; runway per path is new in `extract`) and the old flags are labelled retired numerical diagnostics; the point's fans and csvs move into the tree beside the grounded run; `.github/workflows/headline-selected.yml` (dispatch only; its publish step writes only `results/288c-342-<run>` branches). Dry run 48975002401 green; `tests/model/model_v3/test_headline_axes.py` hand-checks the tiers.
- **Decisions:** the second point is a separate output tree (`selected/`) inside the run folder, not a change to `point.json`. The dry comparison (30 years, 50 paths) is a plumbing test only: its "never finish" shares are horizon artefacts and mean nothing.
- **Gotchas:** the dry csv carries brief 288c and run "dry-run" from the shared head; the real run sets both. No selection exists, so no real number has been produced.
- **Resume:** fill the sheet, `python3 project/tools/check_selected_effects.py model-specs/selected-effects-point.md --emit selected.json`, then ask code for S2.
- **Not run:** S2; no full-size run; no `[run]`.
- **Ran:** run 48978048272 (dispatch from main, both sheets green, ~12 minutes each; results branch `results/288c-342-48978048272`); outputs and `report.md` in `results/final-run/2026-12-12-selected-bracket/`. Result: the failure map moves modestly and not in kind (situation a ever-breach 15.86% -> 13.30% up, 17.78% adverse; situation b about 1% throughout).
- **State:** review
<!-- progress:end -->
