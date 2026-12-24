# 416r S2: mechanical checks and the canary run

Run on the 74 register rows and 11 pack rows whose source is held in the repo (`project/tools/source_check_run.py check`); hashes of the held files are in `snapshots/manifest.csv`. The other 486 rows (309 register, 177 bib) stay `not-checked` with the reason in the evidence column; the 365 paper-citation rows have no check yet (paper text not read).

## Counts after the checks (936 rows)
| status | rows |
|---|---|
| verified-number | 6 |
| mismatch | 40 (33 against held workbooks, 7 against held PDFs) |
| not-checked | 890 (486 web-only, 365 paper citations, 39 held-source rows the rule could not settle) |

Read the 40 mismatches as "the number is not in the held source as written", not as errors: register values derived from cells (a ratio, an interpolated share, a total in other units) also show this. The author judges each (`ledger.csv`, status `mismatch`, evidence column). Only 6 rows are verified; each has its context text in the evidence column.

## Canary run (20 planted errors)
- **Caught: 13 of 20.** The script caught 9 (3 of 5 wrong numbers; 2 of 4 wrong years; 4 of 4 quotes not in the source). WebSearch caught the 4 fabricated references (no record found; absence of hits is evidence, not proof).
- **Missed: 7.** Two wrong numbers (the planted number occurs elsewhere in the source, so the row stays `not-checked`), two wrong years (the planted year also appears on the front pages), and all 3 real-DOI-wrong-claim canaries (WebSearch does not resolve a DOI to its metadata).
- **No canary was marked verified**: all 7 misses stay `not-checked`, so none passes as checked. The brief asked for 20 of 20; the process does not reach it.
- What would close the gap: a tool that resolves a DOI to its record (Crossref) for the 3; the held-file page text to tie a year to the cited document's own date line for the 2 years; a tighter number-near-claim rule (the claim's own keywords, which the register does not store) for the 2 numbers.

Limits stated plainly: the 6 verified rows are weak evidence for short numbers; the number must sit within 250 characters of 2 (3 for 1 to 2 digit values) claim keywords. Dates (25 September) and contents pages are excluded. `made_by` is still unrecorded.

## Added after S2 (continue with what can be done without the web sources)
Order to rebuild: `source_check.py extract`, `source_check_run.py check`, `source_check_oa.py`, `source_check_papers.py` (extract overwrites the ledger).

**Paper citations (365 rows, `source_check_papers.py`).** Author surname and year must occur together in the paper text. Result: 248 verified-quote, 72 mismatch, 45 not-checked (the Falsification and Governance-appendix papers have no matched text). The text used is `papers/legacy`; the current paper versions that `internal.json` tracks are not in the repo, so a mismatch may only mean the legacy text is older. Read the 72 as "listed in internal.json, not found in the legacy text".

**The OpenAI note OA-20261215-01 (48 rows).** The 21 web figures (ONS, SIFMA, MSCI, the five funds, Dyck and Pomorski, the Dutch cost study, Chen et al., the crowding study) are listed and `not-checked`: not held, not readable verbatim from here. The repo evidence it cites is checked: the formula quote, "One seed" and "not crossed" in the 413c report (verified-quote), the B0, growth and z grids in `run.py` (verified-number), and 36 table cells of median fund share against the stored summaries. **35 of 36 cells match; one differs in the last digit**: situation b, B0 145, z 0.2, year 300 is 15.4 in the stored file, 15.5 in the note.

**413c B0 recovered (model-specs/returns-method.md section 12.1).** B0 = asset base (US$tn, 2025) / world GDP (US$118.5tn, 2025) / the UK's share of world GDP (3.33%, from UK GDP US$4.26tn over world GDP US$128.0tn, both 2026). 40 = listed equity (SIFMA, 157.8tn), 81 = listed equity and bonds (318.5tn), 145 = household wealth in 23 economies (McKinsey Global Institute, US$570tn, a lower bound for the world). The arithmetic reproduces 40.0, 80.8 and 144.5. So the guru's reading holds for 40 and 81, and 145 is McKinsey household wealth, not a UK series. Weaknesses to note: it is a ratio to world GDP, not to UK GDP directly (against UK GDP of 4.26tn the same numerators give 37, 75 and 134); the asset values are 2025 and the UK share is 2026; the UK GDP comes from a secondary page (Wikipedia, as returns-method.md says). All inputs are web-only rows, `not-checked`.

## Update 2026-12-19 (updated brief)
- **Ledger correction applied.** The source tables in `inputs.md` give SH, ST, SW and SN ids: register rows are now 178 held data files, 40 held PDFs, 10 internal (SN3, not-checked), 155 web. SW6 points to `model_v2/wid_out/wid_long.csv`, which is not in the repo: 2 rows `source-not-found`.
- **`verified-by-reader`** is in the status list, the README and the ledger test; 0 rows have it yet (the reader batches are brief 447r).
- **Counts (984 rows):** hashed-verified 306 (verified-quote 251, verified-number 55); verified-by-reader 0 (apart); mismatch 209; source-not-found 2; source-unreachable 0; source-paywalled 0; not-checked 467.
- **Mismatches are mostly derived values.** Of 136 register mismatches, 120 are against held workbooks: the register entry is a share, ratio or total computed from the tables (for example I-D4a 6.14, I-H2a1 63.8 from Table 2.6), so no cell equals it. They are listed for the author, not errors. S4 will rank them by dependence.

## Update 2026-12-19 (guru's five items)
1. **Note checker** `project/tools/source_check_notes.py` run on `R01.csv`: 11 verified-by-reader, 6 judgement (J, not-checked, with range test and recomputation: H3b to H3e and H4d recompute to the register values), 3 chart-label rows pending. This is the expected split. H3a found 23,278, inside the register range 23,179 to 23,412.
2. **Re-read** (`notes/R01-reread.csv`): the 2-row sample (H1f 37.9 per cent, running text p. 8; M5i 'assets over £10 million') agrees with the reader. The 3 chart-label rows (H1h 30.1, H1i 31.8, H4c 3.6) appear only as chart labels in the extracted text; attribution to the bar not confirmed, so they stay not-checked. A WebFetch summary is not a stored snapshot, so no row is promoted to verified-quote.
3. **Status and held rows**: done earlier (178 held data and 40 held PDF register rows; see the 2c update).
4. **C01 built**: 12 rows, 8 genuine (matched to held copies) and 4 asking for a table, page or figure the source does not have. `project/inbox/to-openai/source-read-batches/C01.md` is for the guru to publish; the key is on the separate branch `research/416-c01-key`, not on main. Score a returned C01 with `source_check_c01.py score`.
5. **OA-01 web figures and C44 to C49** (`notes/OA01-agent5-read.csv`): of the 21 figures, 14 read and agree (ONS NITF, SIFMA x2, the GPFG x4, GPIF x2, Temasek, Future Fund x2, Dyck and Pomorski, the Dutch cost study); 2 not reached (CalPERS, fetch failed); 5 not confirmed (ONS 10.8 and 13.3 are 2024 values on the page read; MSCI page has no amount; Chen and the crowding paper abstracts not read). **C47 is wrong**: 1,000^(1/300) - 1 is 2.33% a year, not 0.77 (cited in `results/437w-feasibility/statement.md` line 42). C44's numerator agrees and its ratio follows; C45 not confirmed (the Semafor article gives US$1.2tn, 7.6 x GDP, a wider scope); C46, C48, C49 not reached (the rate limit hit). Reads are by WebFetch, whose quotes are model-extracted.
