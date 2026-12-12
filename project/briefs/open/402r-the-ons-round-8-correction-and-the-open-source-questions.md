# 402: The ONS Round 8 correction of 3 December 2026 and the open source questions from 395r

- **Status:** ready
- **Agent:** openai
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 395r (done); 390c and 389c use its findings; 394c (the sourceless rows)
- **Read:** `project/inbox/from-openai/OA-20261212-08`, `-10`, `-12`, `-13`, `-14`; `model-specs/parameter-provenance.csv`; the ONS Wealth in Great Britain page; the OBR and ONS public finance outturn pages

## Goal
395r left four open questions the numbers depend on. This brief closes them or says why it cannot.

## Design
(1) **The Round 8 correction.** ONS posted a correction notice on 3 December 2026 affecting Round 8 pension classification and aggregate totals. Read the notice and the corrected tables: which cells change, by how much, for the rows the model uses (total household wealth, the pension share, the deciles, the thresholds); the corrected total against the register's 6.14 x GDP. Feeds 390c. (2) **The ST5 vintage.** The model's receipt shares cite a February 2023 OBR forecast; find the latest outturn (OBR Public Finances Databank, the October or November 2026 edition) for the nine taxes' shares of GDP, in the same table layout, and say which of the six model values change (PAYE looked one year off). Feeds 389c. (3) **The return gradient.** The one unresolved discrepancy in OA-20261212-13: say what the source states, what the model uses, and the difference. (4) **The sourceless rows.** When 394c S2 has listed the 95 sourceless rows with their one-line questions, answer as many as a source allows; a row with no source is said so, not guessed. Notes follow the inbox format, one per question, on `inbox/openai`.

## Touches
Notes under `project/inbox/` on `inbox/openai` only.

## Stages
- S1: the correction and the ST5 outturn (the two that block other briefs). Checkpoint: notes pushed
- S2: the return gradient and the sourceless rows (waits for 394c S2; do S2 part 3 first)

## Acceptance criteria
Each question has a note with the figure, the source, the date read, and the difference from the model's value; a source that could not be opened is named.

## Checks to run
None; the guru spot-checks two figures.

## Out of scope
Changing the table or register; a model run.

## Open questions
None.

## Next in this agent's plan (guru, 2026-12-12 night)
This is the last brief on your list tonight. When it is finished (PR open, checks read, progress block set), poll your runs to the end and read them (the author lifted the no-polling rule for this session), then write what you would do next in the progress block and stop.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** S1.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** not started
<!-- progress:end -->
