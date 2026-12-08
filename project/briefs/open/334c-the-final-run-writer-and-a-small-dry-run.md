# 334: The final-run writer: write the files the presentation reads, proved on a small dry run

- **Status:** ready
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** `model-specs/lever-register.md` (contract), 333c (signed effects), 313c, 319c, 321c (done)
- **Read:** `model-specs/lever-register.md`; `project/briefs/open/288c-*.md`; `model/model_v3/out/`; `model-specs/architecture.md` (budgets)

## Goal
288c is the one expensive run and the author wants it run as few times as possible. Everything the presentation reads (`point.json`, `fan.csv`, `ribbons.csv`, `cube.csv`, `levers.csv`, the data contract in `model-specs/lever-register.md`) must be written by code that has already been proved on a small run, so 288c does not discover a format fault.

## Design
Build the writer that 288c will call, to the data contract in `model-specs/lever-register.md` (section 'The data contract'): one directory `results/final-run/<run>/`; P10/P50/P90 by year per situation for the six and the nine replaced, fund % GDP, payer share, net WDT, bloc, `half`, `maj50`, unpaid-refund severity, political failure; one-at-a-time ribbons around the point (both sides of every effect lever, since the author wants effects signed); a cube over the chosen three or four axes; a lever table with kind, default, range and evidence. Label the ribbons 'range across the grid, not a probability' and the fans 'across 10,000 paths of this case; not a confidence interval' (author ruling 2026-12-08). Do not run 288c: run the writer on a tiny point (for example 50 paths, 30 years, two cells a ribbon) and load the files back with a reader that checks every column the contract names.

## Stages
- S1: the writer for `point.json`, `fan.csv` and `levers.csv` with a reader test
- S2: `ribbons.csv` and `cube.csv`, both signs, with the label
- S3: the tiny dry run, equality against a direct run, and the change report

## Touches
`model/model_v3/out/` (a `final_run.py` writer, within the budgets) or the file the architecture names for outputs; `tests/model/model_v3/`; a note in `model-specs/lever-register.md` if the contract needs a column added; `results/final-run-dry/` for the dry-run output.

## Acceptance criteria
- The writer produces every file and column the contract names; a reader test fails on a missing column or an empty file.
- A dry run at tiny size writes all five files; the numbers equal a direct run of the same point and seed.
- Both signs of every effect lever appear in `ribbons.csv`; T1, S1 and S1d negative are skipped with a clear label until 333c merges.
- Defaults unchanged; tripwire holds.

## Checks to run
The model test suite, `tests/project`, the tripwire, and the lever smoke where a lever file is touched.

## Out of scope
Any change to a default; any headline run; any claim about the real world (the model maps a space).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** ready
<!-- progress:end -->
