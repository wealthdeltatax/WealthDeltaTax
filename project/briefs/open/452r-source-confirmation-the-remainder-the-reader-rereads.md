# 452: Source confirmation, the remainder (1 of 3): what the OpenAI reader re-reads

- **Status:** review; the reader pushed R10, B08 (URLs corrected in -34), the R10 cell corrections (-35) and the file checks (-36: CalPERS, WTO C46, C48 sources found; the Ofgem workbook could not be downloaded) on 2026-12-19; agent 5 checks the notes (453r step 7), then 452r retires
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-19
- **Depends on:** 416r (the ledger and the ranked lists); 447r (the reader format and rules)
- **Read:** `results/416r-source-check/report.md` and its CSVs; `research/source-check/ledger.csv`; `research/source-check/bib-differences.md`; `project/inbox/reader-results/`; `project/inbox/to-openai/source-read-batches/README.md` (the answer format)

## Goal
Re-read, with the reader's strength (opening web pages), the rows 416r could not settle. Same rules as 447r: blind (no model value), one verbatim quote of at most 30 words, a locator, a URL, a date; the result is `verified-by-reader`. A short batch with traps, scored by agent 5 before it counts.

## Batches (the guru writes them when 416r merges, from the final ledger)
- **R10, register rows to re-read (24 rows in 14 sources).** Rows where the reader said ambiguous (about 10), not-opened (4) or not-answered (1, now answered), where agent 5's note check failed because the figure's digits were not in the quote (9) or the quote ran over 30 words (1). Each row gets a sharper question (the exact table, page or paragraph the register cites). The two web rows not found in the ledger (I-D4g in S12, I-M8b in S33) go here too.
- **B08, bibliography (20 entries).** The 8 unreachable (HMTreasury2023, IAIS2017, ICMIF2020, OECD2025, OSullivan1998, Zelenak2021, NorwayRevBudget2020, IMF2021Norway), each with the alternative record agent 5 found (a different URL id for IMF, OECD and Norway; a different title for OSullivan and Gangl); the 3 no-record (AviYonahMazzoni2019, Gangl2015b, Harberger1965); the three year conflicts (Dahl1985, Hasen2017, ResolutionFoundation2020: publisher and catalogue pages for the edition cited); and the six agent 5 could not confirm (IVSC2022, Weisbach2000, Levi1988, Tsebelis2002, EuropeanCommission2026, Shaviro2021).
- **Files, tried first (author's wish: the reader opens pages better).** The CalPERS size and ten-year return pages (the ledger rows `OA-WEB-calpers-size`, `-10y`) and the Ofgem allowed-return data; the sources behind C46, C48, C49 (OA-20261217-05, -06). If the reader reaches them, the author need not attach files (454r).

## Steps
1. The guru writes R10, B08 and the files list into `to-openai/source-read-batches/` and a message.
2. The reader does them in order and pushes one note per batch.
3. Agent 5 (453r) runs the note checker, scores the traps and re-reads a 10% sample; the guru unifies the results.

## Done when
Every row listed has a reader answer that the note checker accepts, or an explicit "not reachable" with what was tried.

## Out of scope
Any edit to the register, the bibliography or a paper; ruling on a mismatch (454r).
