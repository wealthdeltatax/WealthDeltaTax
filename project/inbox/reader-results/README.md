# Reader results: the unified table for each batch

The guru's unification of the OpenAI agent's reading notes (brief 447r), so that agent 5's note checker reads one file per batch. One CSV per batch (`R01.csv`, ...). The model's values are **not** here (the reader must stay blind for the batches still to come); the comparison with the register is agent 5's, from the ledger.

**Rules for building a file.** Each row id appears once. Where a later note supersedes an earlier one, the later note's row is used and `supersedes` names the earlier note. The reader's cells are copied unchanged: no rounding, no correction, no filling of a blank. `register_row_is_judgement` is the register's own `judgement` flag (the value is a derivation or the author's judgement, not a figure the source prints); `chart_label_read` is `yes` when the quote is a bare number naming a bar or segment of a figure.

**Columns.** `batch`, `row`, `source_id`, `input_id`, then the reader's `read`, `quantity_label`, `number_stated`, `unit`, `period`, `where`, `quote`, `url`, `date_read`, then `note_id` (the note that supplies the row), `supersedes`, `register_row_is_judgement`, `chart_label_read`.

**Status mapping and the two special classes: brief 447r, Design 4.**
