# 454: Source confirmation, the remainder (3 of 3): the author's rulings and files

- **Status:** author; 452r and 453r are done (2026-12-20) and the results are below; the author takes it last, after anything else that becomes theirs (2026-12-19)
- **Agent:** author
- **Needs:** none
- **Length:** 2
- **Asks:** the author's ruling on each mismatch; any file the reader could not reach
- **Author/date:** K. Ogata with the guru, 2026-12-19
- **Depends on:** 416r; 452r; 453r
- **Read:** `results/416r-source-check/report.md` and its CSVs; `research/source-check/ledger.csv`; `research/source-check/bib-differences.md`; `project/inbox/reader-results/`; the outputs of 452r and 453r

## Goal
What only the author can decide or supply.

## What is the author's
1. **The 32 register mismatches.** For each: judgement, rounding, error, or wrong locator, with the new value or locator. The list, in order of dependence once 453r extends the ranking: I-W1a, I-D7d, I-W5c, I-M5o, I-M5m, I-M8a, I-M8b, I-W4f, I-M5e, I-M5p, I-M8g (the reader differs); I-D4a, I-D6m, I-D6n, I-D6f, I-M5c, I-M8d, I-M5n, I-M5a (number missing or cited on the wrong pages); I-D10a, I-D10b (the cited years). Where the locator is wrong the locator is fixed, not the claim. The author answers as a table (row, ruling, value); the guru makes the register and ledger edits and names any model brief that must re-run.
2. **The bibliography fixes** (`research/source-check/bib-differences.md` after 452r): decide each correction to `references.bib` (10 wrong DOIs or URLs, 24 field differences, 3 no-record, the year conflicts the reader could settle). The guru or an agent makes the edits once decided.
3. **Files the reader could not reach** (CalPERS, Ofgem workbook, the C46, C48, C49 sources): attach them; agent 5 hashes them.
4. **The derived rows whose recipe did not reproduce the value** (from 453r): the author says which figure is right.
5. **Paper citations (72 mismatch, 45 not checked):** parked until the papers are rewritten.

## Results from 453r and 452r that land here (guru, 2026-12-19; files are in `results/416r-source-check/` (PR 265 merged 2026-12-20))
Final ledger count (990 rows): hashed 323; reader 204 (apart); derived-verified 98 (apart); judgement 77 (apart); mismatch 197; unreachable 6; not found 12; open 73.
1. **Judgement rows (77), `judgement-rows.md`:** confirm each is a judgement (no source to find) or say what its source is.
2. **Mismatch ranking, `mismatch-ranking-453r.csv` (72 register inputs, ranked by dependence):** rule on them in that order; this is item 1 of the list above, now ranked.
3. **Derived values:** the 31 recipes that reproduce only with an operand held in a register note (confirm the operand), the rows not recomputed (D4b, D4c, D9a, D9i, the D6 allocations, M6b, M6c), the one that does not reproduce (H4a), and W5d (attach the Table 3 image).
4. **CalPERS:** the ledger's size 600.2 is a 31 December 2025 figure the reader could not find; the reader finds $650.5bn at 30 June 2026 (a draft annual report) and $637.1bn preliminary. The ten-year return is 8.6% for the fund (8.3% is the policy benchmark). Rule which date and figure the register uses; CalPERS is a scale comparator, not a sovereign fund.
5. **C48 (infrastructure return ranges, 3 to 6% and 4 to 8% real):** no source prints them; the sources mix allowed returns, realised returns, project IRRs and hurdle rates. Keep as a labelled judgement, or give the source, or drop. **C49** stays open (only a secondary page; the Ofgem workbook could not be downloaded: attach it). C46 is confirmed.
6. **R10 rows still open (22):** not-checked 14 (ambiguous reader result: M6e-S21, M6g-S21, M8e-S39, W4e-SW1, T5c-ST7, T5d-ST7; figure not in the quote: W9b-SW8, T1a-ST1, T1e-ST1, T1a-ST2, T1e-ST2, T5a-ST6; null register central: T1b-ST1, H3f-SH2), source-not-found 2, unreachable 4. Also open: D11d-S41, D11d-S42, T5b-ST6, T6k-ST8, T7e-ST3, T7f-ST7, H3g-SH4 and seven oa-claims (ONS household and total net worth, MSCI real estate, Chen 2004, crowding, C44, C49). Many of these are for the reader again, not the author: that second reader round is brief 455r (ready, 2026-12-20); rule on these rows after it, with its proposed-corrections table.
7. **Bibliography (B08):** 9 entries whose record differs (fix or keep), 2 not found, 2 unreachable (with the 45 flagged rows already listed).

## What the guru does (not the author)
The ten rules into `project/agents/agent-research.md` (the 416r report, section 7) and the SN3 source text regenerated from the register; recorded in `decisions.md`.

## Done when
Every row in items 1 to 4 has a ruling or an author note saying why it stays open; the ledger count in the final report is updated.
