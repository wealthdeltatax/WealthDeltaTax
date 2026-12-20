# 462r: Ingest the third reader round (R12) into the ledger

- **Status:** done; PR 272 merged and retired 2026-12-20 (the ledger and the apply table had LF line endings; the guru restored CRLF on the branch before merging); R12 ingested, 67 rows of route 459r settled or routed; report section 11
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-20
- **Depends on:** 459r (the reader's notes, done); 458r (the classification); 455r and 453r (how earlier rounds were ingested)
- **Read:** `project/inbox/from-openai/OA-20261220-08-source-read-r12-a.md`, `-09-...-r12-b.md`, `-10-...-r12-c.md`, `-11-...-r12-a-correction.md`; `project/inbox/to-openai/source-read-batches/R12.md`; `project/briefs/done/455r-*.md` and `project/briefs/done/453r-*.md` (how R11 and R06 were ingested); `project/tools/source_check_notes.py`, `source_check_unify.py`, `source_check_458.py`; `results/416r-source-check/report.md` (sections 8 to 10); `results/416r-source-check/bib-corrections-455r.md`

## Goal
Write what OpenAI's R12 answered into the source-confirmation ledger the way R11 was, and refresh the routes, so that what is left for the author is a short, exact list.

## What came back (the guru's reading, 2026-12-20)
- R12-A (43 register rows), as corrected by note -11: **10 found, 13 not-found, 1 unreachable, 19 not-opened**; the two rows corrected are REG-I-T1b-ST1 (found: the 8% primary rate on weekly earnings from 242.01 to 967 in Deloitte 2026/27 p.16) and REG-I-T7f-ST7 (found: CAGE Briefing 40 p.5, gains forgiven on death).
- R12-B (18 bibliography entries): eight **identifier corrections** (Jakobsen DOI qjz032 not qjz040; Jorda qjz012 not qjy032; Kleven et al. is JEP 34(2) 2020 not 2024; Shakow 10.2307/3312007 not 3311978; Vickrey 10.1086/255390; Ross 10.1017/S0007123404000031; Saez and Zucman pandp.20221055; Lusardi et al. Brookings Spring 2011 pp.83 to 134, NBER w17072); European Commission 2026 is Volume I and Volume II (two records); HMRC2025a record found; Dias et al. intended work found (arXiv 2511.01823); no record for Avi-Yonah and Mazzoni 2019 and Harberger 1965; HM Treasury 2023 unreachable; OECD 2025, O'Sullivan 1998 and Zelenak2021 not opened.
- R12-C (6 quantities): only the ONS household net worth level found (10.8 trillion pounds, 2025); the other five (ONS total net worth vintages, MSCI return series, Chen coefficient, the crowding pair, Ofgem cell) not established.

## Steps
1. **The header rule.** Widen `source_check_notes.py` so a note whose in-reply-to is 459 or 459r (with or without the r), or whose `supersedes` begins with an existing note id (note -11 supersedes `OA-20261220-08 for the count and rows ...`), is accepted. Quote, locator, URL and date tests unchanged. A test for each accepted and each rejected header.
2. **Ingest** R12 into the unified reader table (`project/inbox/reader-results/`), run the checker, write the ledger. The correction note -11 replaces -08's count and those two rows. The checker's results stand: a row the reader answered but the checker cannot match (a derived value, a different quantity) goes to the class `checker-limit` or `definition-or-vintage` as 458r classed them, not to `mismatch` by default.
3. **Bibliography.** For the eight identifier corrections: confirm each from the reader's record URL and the held identifier (the held DOI resolves to a different work: say which, as the reader did), write `results/416r-source-check/bib-corrections-462r.md` (held, found, evidence, whether it is a field correction the author need not rule on), and add them to the apply-without-author table (`apply-without-author-458r.csv` becomes a two-part table, 458r rows and 462r rows). `references.bib` and the papers are not edited (460r).
4. **Re-run the classification** (`source_check_458.py`, or a 462r successor) for the rows R12 touched: the 67 rows of route 459r are now settled, still open (route 457r: a file only the author has; route 454r: a choice) or confirmed. Update the report (a new section 11) with the new counts, the ledger totals, and the list for 457r (exact file, why) and 454r (exact choice, with the evidence).
5. **The ledger totals** in the README and report are recomputed by script; the tests pass.

## Done when
Every R12 row has a ledger result and a route; the apply-without-author table covers the identifier corrections; section 11 states what is left for the author in 454r and 457r; `check_agent_docs.py`, `build_lane_plan.py --check` and `pytest -q tests/project` pass.

## Out of scope
Opening web pages; editing `references.bib`, the register or the papers (460r); rulings (the author's 454r); a fourth reader round (the guru and the author decide that from section 11).
