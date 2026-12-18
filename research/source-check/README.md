# Source check (416r)

`ledger.csv`: one row per checkable claim; the status column is never blank (`not-checked` is a status). `canaries.csv`: the 20 planted errors for the scratch run. Built by `project/tools/source_check.py` (`extract`, `canaries`, `counts`); nothing in S1 fetches a source.

Claim types in S1: `register-source` (each input x each cited S-id), `pack-file`, `bib-entry`, `paper-citation` (read-only: the papers are not updated). Held back for S1b: the OA notes, the specs and findings digest, `decisions.md` and report figures traced to files, and lever rows (they cite the lever register, an internal file).

Check method per row: `local-file` (a PDF with a readable copy in `literature/readable/`), `data-file` (a held xlsx or csv), `web-only` (not held; this session's shell cannot reach the host and WebFetch returns a model summary, so a verbatim match cannot be made), `paper-text`.
