# Source check (416r)

`ledger.csv`: one row per checkable claim; the status column is never blank (`not-checked` is a status). `canaries.csv`: the 20 planted errors for the scratch run. Built by `project/tools/source_check.py` (`extract`, `canaries`, `counts`); nothing in S1 fetches a source.

Claim types in S1: `register-source` (each input x each cited S-id), `pack-file`, `bib-entry`, `paper-citation` (read-only: the papers are not updated). Held back for S1b: the OA notes, the specs and findings digest, `decisions.md` and report figures traced to files, and lever rows (they cite the lever register, an internal file).

Check method per row: `local-file` (a PDF with a readable copy in `literature/readable/`), `data-file` (a held xlsx or csv), `web-only` (not held; this session's shell cannot reach the host and WebFetch returns a model summary, so a verbatim match cannot be made), `paper-text`.

## Statuses (brief 416r, rule change 2026-12-19)
`verified-quote`, `verified-number` (hashed snapshot in `snapshots/manifest.csv` and a matching string or number), `verified-by-reader` (a web-reading agent's verbatim quote, locator, URL and date, brief 447r, passing the note check; nothing stored or hashed; weaker; promoted only when agent 5 re-reads the source and stores the hash), `mismatch`, `source-unreachable`, `source-paywalled`, `source-not-found`, `not-checked`. Retrieval-failure labels (458r): the evidence of a not-checked, source-not-found or source-unreachable row starts with `[label] tried: <page or cell>`, where the label is `source-absent`, `retrieval-failed`, `extraction-failed`, `item-absent`, `found-not-supportive`, `judgement` or `derived` (`project/tools/source_check_458.py apply`; statuses unchanged). `python3 -I project/tools/source_check.py report` prints the counts with the hashed-verified line and the `verified-by-reader` line apart; the two are never added together.

## Rebuild order
`source_check.py extract` (overwrites the ledger), `source_check_run.py check`, `source_check_oa.py`, `source_check_papers.py`, `source_check_run.py manifest`.

## Ledger correction (guru, 2026-12-19)
The register's source ids are not only S1 to S43: the tables in `model-specs/inputs.md` and `parameter-provenance.md` add SH, ST, SW and SN ids. `source_check.py` now reads them: 178 register rows are on held data files, 40 on held PDFs, 10 internal (SN3), 155 genuinely web. SW3, SW4 and SW5 restate S5, S4 and S6, so they use those held PDFs (11 rows the guru counted as web).

R12 (462r): `python3 -I project/tools/source_check_462.py claims|build|apply` writes the R12-C claim rows, the 462r classification (`results/416r-source-check/classification-462r.csv`, no row on route 459r), the two-part apply table and report section 11; the ledger totals there are recomputed from the ledger by the script.
