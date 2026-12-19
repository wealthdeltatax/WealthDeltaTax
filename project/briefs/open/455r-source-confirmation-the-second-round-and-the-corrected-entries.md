# 455: Source confirmation, the second round: the reader's re-reads and the corrected entries

- **Status:** underway; part 2 pushed on `research/455-second-round` (no PR yet); the guru's rulings below (2026-12-20); agent 5 applies them, writes the ledger, opens the PR
- **Agent:** openai
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-20
- **Depends on:** 452r, 453r (retired); 447r (the reader format)
- **Read:** `results/416r-source-check/report.md` (sections 8 and 9); `project/inbox/to-openai/source-read-batches/README.md`; `project/briefs/open/454r-*` (the list of what stays open)

## Goal
Close, with the reader's strength (opening web pages), what an agent can still check before the author rules in 454r, and give the author proposed corrected bibliography entries rather than a list of differences.

## Part 1: the reader (OpenAI)
Batches `R11` (35 register rows in five groups, plus seven web claims) and `B09` (four bibliography entries: two unreachable, two with no record), with the message `to-openai/20261219-08-r11-b09.md`. Blind; the answer format and rules as before.

## Part 2: agent 5 (after the reader's notes arrive; the guru copies them to main)
1. Run the note checker on the notes (the 452r provenance rule applies), unify them (`source_check_unify.py`), update the ledger and the final count, and re-read a seeded 10% (at least 2 rows a group; a WebFetch summary is not stored).
2. **The proposed corrections table for the author** (from B08 and B09): for each of the nine entries whose record differs (ICMIF2020, Zelenak2021, Gangl2015b, Harberger1965, Hasen2017, ResolutionFoundation2020, Weisbach2000, EuropeanCommission2026, Shaviro2021) and any B09 entry that resolves: the entry as held, the proposed entry (authors, year, title, venue, identifier), the evidence (URL, quote), and whether the claim it supports in the papers still fits the real work. It proposes; the author decides in 454r; `references.bib` is not edited.
3. For the null-central rows (group E), tabulate what each source states beside the register's range, so the author sees whether the range is inside the source's.
4. Write the new final count into `results/416r-source-check/report.md` (a new section) and list what is still open for 454r.

## Guru's rulings on part 2 (2026-12-20)
1. **The header.** Widen `header_problem` (a provenance rule, the quote, locator, URL and date tests are unchanged): `in-reply-to` may be a reading brief (447, 452 or 455, with or without the `r`), an existing `to-openai` message file, or the id of the note the correction names in `supersedes`. Tests for each shape. The reader's four notes stay as they are (they follow the message they were sent; it said "in reply to 455r").
2. **Then run `source_check_notes.py` on R11.csv and B09.csv and write the ledger**, with the three cautions you found: (a) T1b-ST1, T7e-ST3, T7f-ST7: the reader read a page other than the cited one: the rows stay not-checked with that reason, not verified; (b) D4g-S12: a ratio read against a figure in pounds trillion is a unit difference, not a mismatch: mark it `unit-differs` in the evidence (no new status) and leave it open for 454r; (c) W4e-SW1 verified-by-reader only for the subgroup figure 7.4, saying so in the evidence.
3. Update the final count (the right-hand column of section 10 becomes the ledger's) and say so in the report.
4. The corrections table and the group E table are accepted as the author's input for 454r; `references.bib` is not edited. Gangl2015b merges into Gangl2015a if the author agrees (454r).
5. Open the PR after the ledger is written and the checks pass.

## Done when
Every row in R11 and B09 has a reader answer the checker accepts or an explicit "not reachable" with what was tried; the corrections table and the group E table exist; the final count is updated.

## Out of scope
Any edit to the register, the ledger values' meaning, `references.bib` or a paper (454r); the paper citations (parked); a model change.
