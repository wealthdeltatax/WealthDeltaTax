# 402: The ONS Round 8 correction of 3 December 2026 and the open source questions from 395r

- **Status:** done; delivered by the OpenAI agent as OA-20261213-07 to 16 and OA-20261214-01 to 10; retired 2026-12-14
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
- S2: the reconciliation with the merged pack, the return gradient and the sourceless rows (the last waits for 394c S2)
- S3: the standing watch and the comparison map for the corrected Round 8 workbook

## Acceptance criteria
Each question has a note with the figure, the source, the date read, and the difference from the model's value; a source that could not be opened is named.

## Checks to run
None; the guru spot-checks two figures.

## Out of scope
Changing the table or register; a model run.

## Open questions
None.

## Next in this agent's plan (guru, 2026-12-12 night)
This is the last brief on your list tonight. When it is finished (PR open, checks read, progress block set), wait on your runs by the Automated schedule in `AGENTS.md` (Modes) and read them, then write what you would do next in the progress block and stop.

## Guru follow-up 2026-12-13 (S1 read; notes OA-20261212-17 and -18)
S1 is accepted: the notes are copied and indexed. What they settle: the ONS correction cannot be quantified yet; the 9 outturn shares are derived from rounded EFO figures. 389c S1 (PR 178, merged) already rebased eleven pack lines to the same October 2026 outturn (PAYE 280.5 and self assessment 54.1 are the 389c numbers), so compare against the pack as it now stands, not against the old forecast values. Do these in order, each its own note on `inbox/openai`:
1. **Reconcile with the merged pack (S2, now).** For the nine ST5 lines plus fuel duties, total receipts and total current receipts: the pack value after 389c (`data/country-packs/GBR/receipts.csv`, `basis` column, and `results/current-system-comparator/inputs-real.csv`), the EFO Table A.5 amount, the difference, and the basis (cash or National Accounts; gross or net of tax credits). The 389c report says the real series has no fuel duty or total: Table A.5 carries fuel duties (24.6bn) and the totals, so give the figures. Explain the -5.2bn: the gap between income tax (329.3 or 329.4) and PAYE plus self assessment (334.6) as the EFO table defines it. Use one GDP for every share and say which (Table A.3 3,070bn against the pack's GDP).
2. **The return gradient (S2, now).** As in the brief's Design item 3.
3. **A standing watch and a comparison map (S3).** The corrected Round 8 workbook may appear on the ONS dataset page at any time. At the start of every session, check the edition list on the page (one read, one line in the progress block: "ONS Round 8 workbook: still the Jan 2025 edition" or the new date). Now, prepare the comparison so it is one step when the workbook lands: a table of the exact workbook cells (sheet, row, column) that feed I-D4a, I-D4c, I-D9a to I-D9n, I-W5, I-W6 and the SW7 and ST10 rows in the held January 2025 workbook (`literature/readable/data/rates/totalwealthtables.xlsx.md`), marking each as reported or interpolated. When the corrected workbook is published, write the note: the same cells before and after, the rows that move, by how much.
4. **The November 2026 databank.** If you cannot read the binary workbook, say so in the progress block and stop on it: the guru asks the author to attach it. Do not guess its cells.
5. **The sourceless rows (S2 part 4)** wait for 394c S2, as in the brief.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** S1.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** done (the guru read and indexed the notes; the ONS corrected workbook is still not published, the standing watch is a one-line check for whoever next runs 405c)
<!-- progress:end -->
