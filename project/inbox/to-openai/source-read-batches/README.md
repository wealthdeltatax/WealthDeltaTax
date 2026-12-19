# Source-read batches: how to answer

You read; you do not judge. Each batch file (`R01.md` to `R09.md` for register rows, `B01.md` to `B07.md` for bibliography entries) lists rows. For each row, open the source and report what it says. **The model's own values are withheld on purpose** so that your read is independent: do not look for them in the repository, and do not try to match anything. If a source title carries a headline number, that is the source's own title, not a hint.

## One note per batch
File `project/inbox/from-openai/OA-YYYYMMDD-NN-source-read-r01.md` (the batch id in the slug, lower case; no brief number in the name). Header as in `agent-openai.md`: `type: brief-deliverable`, `in-reply-to: 447`, `verified: unverified` (you store nothing and hash nothing), `confidence` for the batch. Then the order the guide gives: **Answer** (counts by the `read` column and the list of rows that are not `found`), **Evidence** (the table), **What I could not check**, **Suggested next step**.

## The table, register batches (R)
`| row | read | quantity as the source labels it | number as stated | unit | period or year | where | quote | URL | date read |`

- `read`, one of: `found` (you opened the source and saw the figure); `not-found` (you opened the source, looked at the cited place and elsewhere, and the quantity is not there); `ambiguous` (more than one candidate: list them in `quote`); `unreachable` (could not open: say the error); `paywalled`; `not-opened` (you did not open it: leave every other cell empty).
- `where`: page, table, figure, cell or section, and whether the page is the primary source or a secondary report of it.
- `quote`: verbatim, at most 30 words: the sentence or the table row and column labels with the cell text. Copy it exactly: no rounding, no correction, no translation of units.
- `number as stated`: the figure exactly as the source prints it, with its unit and period in the next two cells. If the source gives the quantity only as a chart or a range, say so in `quote`.
- Never fill a cell from memory or from a source other than the one in the row. A figure you could not see on the page is `not-found` or `not-opened`. **`not-found` is a good answer and is never penalised.** Do not reconcile, round, convert or "fix" anything.

## The table, bibliography batches (B)
`| row | read | identifier found | title in the record | authors in the record | year | venue (journal, volume, pages, or publisher) | differs from the entry | URL of the record | date read |`

- `read`: `record-found` (the record exists and matches the entry in authors, year, title and venue); `record-differs` (it exists but something differs: say what in `differs from the entry`); `no-record-found` (say where you searched: Crossref, the publisher, a library catalogue, Google Scholar); `unreachable`; `not-opened`.
- DOI batches: resolve the DOI (doi.org or Crossref) and say what it resolves to. If it resolves to a different work, `record-differs` and name that work.
- Entries with no DOI or URL: find the record by title and authors. Give the identifier you found and where; **never invent one.** A book: the publisher's page or a library catalogue entry.
- Do not add anything to the bibliography, and do not propose edits to it beyond naming the difference.

## Order, size, stopping
Do the batches in numeric order; push one note per batch as you finish it. A batch that is too large for one session: stop at a row boundary, say so in the note, and the guru will release the rest.
