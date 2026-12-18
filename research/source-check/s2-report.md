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
