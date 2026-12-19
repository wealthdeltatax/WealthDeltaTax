# 452: Source confirmation: the remainder (unreachable, missing and judged rows)

- **Status:** hold; the author takes it by hand or with another agent's help (2026-12-19); starts when 416r merges
- **Agent:** none
- **Needs:** 416r
- **Length:** 3
- **Asks:** the author's judgement on each mismatch; files to attach (CalPERS PDF, Ofgem allowed-return workbook, C48 and the other unreached C44 to C49 sources)
- **Author/date:** K. Ogata with the guru, 2026-12-19
- **Depends on:** 416r (the ledger, the S4 report, the ranked lists); 447r (the reader pipeline)
- **Read:** `results/416r-source-check/report.md` and its four CSVs (`mismatches-ranked.csv`, `not-checked-ranked.csv`, `derived-value-mismatches.csv`); `research/source-check/ledger.csv`; `research/source-check/bib-differences.md`; `research/source-check/README.md`; `project/inbox/reader-results/`

## Goal
416r checked most of the cited facts: 308 rows against a stored hash, 194 by the reader, with 264 mismatches, 10 unreachable, 11 not found and 203 not checked. This brief closes what is left, by the author or an agent the author assigns. Nothing here edits a paper; the old papers stay as they are (we are building fresh).

## The remainder, by group
1. **Unreachable and not found (21 rows).** Unreachable: bibliography HMTreasury2023, IAIS2017, ICMIF2020, OECD2025, OSullivan1998, Zelenak2021, NorwayRevBudget2020, IMF2021Norway; the CalPERS size and ten-year return (`OA-WEB-calpers-size`, `-10y`). Not found: bibliography AviYonahMazzoni2019, Gangl2015b, Harberger1965; register rows I-D4g (S12), I-M8b (S33), I-W3b (SW2), I-T1d (ST1, ST2, ST4), I-T6l (ST6), I-H4b (ST1). Agent 5's own searches found a likely record for several (a different URL id for IMF, OECD, Norway; a different title for Gangl and OSullivan); a person with a browser settles each.
2. **Files to attach (author).** The CalPERS PDF, the Ofgem allowed-return workbook, and the sources behind C46, C48 and C49 (OA-20261217-05, -06). Once attached, agent 5's method hashes them and the rows can reach verified-quote.
3. **Not checked (203 rows).** The ranked list is `not-checked-ranked.csv`. By type: 139 register rows, 45 paper citations, 11 pack-file rows and 8 OpenAI-note claims (the pack-file rows sit on one source, `manifest`; S10, SH10, S21, ST6 and SH1 have the most register rows). Many are judgement rows (J) with no source to read, and 63 carry the "derived value" remark. Work down the list by rank; a row that needs no source (a judgement) is closed as `judgement` with the author's note.
4. **Real mismatches in the register (32 rows).** The author decides, row by row, whether the register value is a judgement, a rounding or an error, and where the locator is wrong the locator is fixed, not the claim: I-W1a, I-D7d, I-W5c, I-M5o, I-M5m, I-M8a, I-M8b, I-W4f, I-M5e, I-M5p, I-M8g (reader differs); I-D4a, I-D6m, I-D6n, I-D6f, I-M5c, I-M8d, I-M5n, I-M5a (number not found in the held file or cited pages wrong); I-D10a and I-D10b (cited years not on the first pages). A correction is a change to the register and the ledger with its own note; the guru records it.
5. **The stale source text (SN3, rows I-H2a1 to I-H2a10).** The register's source description still quotes the pre-refit adult share and threshold; regenerate it from the register (rule 10 below).
6. **Derived values (124 rows).** Each needs its recipe (the cells and the operation) recorded so the checker can recompute it; until then they stay "derived, not checked".
7. **Bibliography (45 flagged rows).** `bib-differences.md`: 10 DOIs or URLs that point to another work, 24 field differences, 3 no-record, 8 unreachable. The author decides each fix to `references.bib`; the three year conflicts (Dahl1985, Hasen2017, ResolutionFoundation2020) and the six rows agent 5 could not confirm (IVSC2022, Weisbach2000, Levi1988, Tsebelis2002, EuropeanCommission2026, Shaviro2021) need a person with the book or the publisher's page.
8. **Paper citations (72 mismatch, 45 not checked)** were read against the legacy paper text only. They matter when the papers are rewritten, not now; list only.
9. **The proposed rules (10, in the 416r report, section 7).** The guru reviews them and writes them into `project/agents/agent-research.md`: a quote and locator before a conclusion; "recalled" labelled; a register row with no ledger row fails the build; a derived value records its recipe; fix the locator not the claim; readers supply quote, locator, URL, date and are never added to the hashed count; DOIs resolve and the title is compared; sources a shell cannot reach are flagged when the row is written; a register row records who made it (936 of 990 rows do not); a source description that quotes a value is generated from the register.
10. **394c's ranking** covers none of the 138 mismatched register inputs; extend it so a corrected row is ranked by how much the results depend on it.

## Steps
- A. The author closes groups 1, 2 and 7 by hand or hands agent 5 the attached files (a short brief per file).
- B. The author's rulings on group 4 go to the guru as a table (row, ruling, new value or locator); the guru makes the register and ledger edits and, where a model input changes, names the briefs that must re-run.
- C. Groups 3 and 6 by an agent under the 416r method, in rank order, only after A.
- D. The guru writes group 9 into `agent-research.md` and extends the ranking (group 10).

## Done when
Every row in groups 1 to 4 has a status other than unreachable, not-found or not-checked, or an author note saying why it stays; the rules are in `agent-research.md`; a new ledger count (hashed, reader, mismatch with a ruling, open) is in the report.

## Out of scope
Editing the old papers; re-running any model study (a changed input is briefed separately).
