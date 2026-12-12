# 395: Re-read the sources behind the data and literature rows of the parameter table

- **Status:** ready
- **Agent:** openai
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 375c (done); 394c (the list of unsourced rows, soft)
- **Read:** `model-specs/parameter-provenance.csv` (columns `sources`, `source_text`, `status`, `date_read`); `data/uk-source-workbooks/`, `data/rates/`; `project/agents/agent-openai.md`

## Goal
375c took each row's source from the register and re-read none, so "data" (141 rows) and "literature" (75 rows) mean only what the register says. The note says, for each source cluster, whether the value in the model is what the source states.

## Design
Work by source, not by row: SH11 (ONS ETB 2023/24, 51 rows), SW7 and ST10 (ONS Wealth and Assets Round 8), ST5 (IFS/OBR revenue composition), SH1 (Civitas), SN1 and SN3, then the remaining sources. For each: open the held file or the cited page, check the cited table and year, and for a sample of at least five rows (all if fewer) compare the model's value and unit with the source; record matches, mismatches (with both numbers), a changed vintage, or a source that cannot be opened (never guessed). A separate section for the household wealth source (SW7), where the model starts at 5.65 x GDP against 6.14 in the register (390c): record what the source says, and leave the reconciliation to 390c. Notes follow the inbox format (`OA-YYYYMMDD-NN`), one note per source cluster; the guru indexes and promotes.

## Touches
Notes under `project/inbox/` on the `inbox/openai` branch only; no repo file.

## Stages
- S1: ETB, Wealth and Assets and the revenue composition clusters. Checkpoint: notes pushed
- S2: the remaining clusters

## Acceptance criteria
Every cluster has a note with its sample, the matches and mismatches, and the date read; a source that could not be opened is named.

## Checks to run
None (research notes); the guru spot-checks two mismatches.

## Out of scope
Changing the table or the register; the not-evidenced rows (394c); new data.

## Open questions
None.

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
