# Reader results: the unified table for each batch

The guru's unification of the OpenAI agent's reading notes (brief 447r), so that agent 5's note checker reads one file per batch. One CSV per batch (`R01.csv`, ...). The model's values are **not** here (the reader must stay blind for the batches still to come); the comparison with the register is agent 5's, from the ledger.

**Rules for building a file.** Each row id appears once. Where a later note supersedes an earlier one, the later note's row is used and `supersedes` names the earlier note. The reader's cells are copied unchanged: no rounding, no correction, no filling of a blank. `register_row_is_judgement` is the register's own `judgement` flag (the value is a derivation or the author's judgement, not a figure the source prints); `chart_label_read` is `yes` when the quote is a bare number naming a bar or segment of a figure.

**Columns.** `batch`, `row`, `source_id`, `input_id`, then the reader's `read`, `quantity_label`, `number_stated`, `unit`, `period`, `where`, `quote`, `url`, `date_read`, then `note_id` (the note that supplies the row), `note_blob` (the first 10 characters of the git blob hash of the note as copied, because the OpenAI agent edited some notes after pushing them), `supersedes`, `register_row_is_judgement`, `chart_label_read`, `flags` (the guru's format checks: `judgement`, `chart-label`, `blank:<cells>`, `quote-N-words`, `figure-not-in-quote`, `row-id-error`).

**Built so far (update 2026-12-19, after B07):** `C01.csv` (from OA-20261219-21, which supersedes -12) and `B01.csv` to `B07.csv` (177 bibliography rows: 137 record-found, 29 record-differs, 8 unreachable, 3 no-record-found; B columns: `identifier_found`, `title`, `authors`, `year`, `venue`, `differs`, `url`, `date_read`, then the note columns). **Earlier:** `R01.csv` to `R09.csv` (166 rows, every register row of the web batches). A row the reader answered under another id is `not-answered` with `row-id-error` and the stray answer is dropped (R06: `REG-I-M5q-S29` unanswered, `REG-I-M5n-S29` answered in its place).

**Status mapping and the two special classes: brief 447r, Design 4.**
