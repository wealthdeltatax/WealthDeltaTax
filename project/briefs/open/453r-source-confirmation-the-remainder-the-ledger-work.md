# 453: Source confirmation, the remainder (2 of 3): the ledger work an agent can finish

- **Status:** ready; assigned to agent 5 (the guru's choice 2026-12-19, the author may swap); 416r merged 2026-12-19; steps 1 to 5 now, step 6 after 452r
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-19
- **Depends on:** 416r; 452r (for the last step)
- **Read:** `results/416r-source-check/report.md` and its CSVs; `research/source-check/ledger.csv`; `research/source-check/bib-differences.md`; `project/inbox/reader-results/`; `project/agents/agent-research.md`

## Goal
Finish the ledger and the checks that need no author judgement, with agent 5's method (stored files, hashes, never a reader's quote promoted).

## Steps
1. **Held-file rows not checked (63):** 26 data-file, 23 local-file, 11 pack-file (one source, the manifest). Check each mechanically; those with no number to find (null central value, not a plain number: about 10) are closed with that reason.
2. **Not-found in a held file** (I-T1d ST1, ST2, ST4; I-T6l ST6; I-W3b SW2; I-H4b ST1): decide whether the figure is absent from the held file or the checker missed it; report each with the page or cell searched.
3. **Judgement rows (about 59 web rows where the register says "judgement (J)" and the reader found nothing or the value is derived from other figures):** close each as `judgement` with the register's own note (if the ledger has no such status, add one with the rule: a judgement row is not an error and is never counted verified). List them for the author in one table.
4. **Derived values (124 mismatch rows plus the 63 not-checked with the same remark):** for each, find the source cells and the operation that give the register value and record the recipe in the ledger; recompute it. A recipe that reproduces the value closes the row as `derived-verified`; one that does not stays open and goes to 454r.
5. **Extend 394c's ranking** (`model-specs/parameter-provenance-ranking.csv`) to the 138 mismatched register inputs, by how much the results depend on each (the count of runs and lever tests that read it), so the author rules on the most-used first.
6. **The R06 correction:** the row `REG-I-M5q-S29` (OA-20261219-31, found, £260bn, equal to the register) is in `reader-results/R06.csv` on main; run the note checker on it and update its ledger row.
7. **452r has reported (OA-20261219-32 to -36, on main):** run the note checker on R10 and B08, score the traps, re-read a seeded 10%, update the ledger, and write the final count (hashed, reader, derived-verified, judgement, mismatch, open).
8. Papers (72 mismatch, 45 not checked) stay listed only.

## Guru's rulings on the S1 report (2026-12-19)
1. **Step 7 starts now.** The reader has finished R10, B08 and the corrections (OA-20261219-32 to -36, on main); the PR stays open for step 7.
2. **The note checker accepts a correction or batch note whose `in-reply-to` is 447, 452 or a `to-openai` message file, and whose `supersedes` names the earlier note** (OA-20261219-31, -34, -35 and -32, -33 are such notes). A correction supersedes only the rows or fields it names; the checker applies it to those and leaves the rest of the earlier note as it was. This is a provenance rule, not a loosened check: the quote, locator, URL and date tests are unchanged. Add a test for each shape and clear the friction-log entry.
3. **The ranking stays in `results/416r-source-check/`** (not `parameter-provenance-ranking.csv`; the builder would fail): accepted; the extension of the builder is a later brief if the author wants one.
4. **The 31 recipes that reproduce only with a register-note operand, the unrecomputed rows and the H4a failure go to 454r** as a table; W5d needs the Table 3 image (the author attaches it, or the reader reads it in a later batch).
5. Deviations accepted (60 held-file rows, 72 mismatched inputs).

## Done when
The ledger has no row not-checked that an agent could have checked; each remaining open row has a reason; the final count is in `results/416r-source-check/` (updated report); the ranking covers the mismatches.

## Out of scope
Ruling on a mismatch, editing the register, the bibliography or a paper (454r); opening web pages (452r).
