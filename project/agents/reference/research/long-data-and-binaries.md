# Research: long data briefs, and reading binaries (moved from agent-research.md, 275c)

## Long data briefs: stay inside the session
- **Skeleton first.** Block 0: create the research note with every section marked pending, update the progress block (`project/progress/<NNN><lane>.md`), push the branch. Do this before opening any source.
- **One block, one push.** A block is one source group or one variable group. After it: run its script, append rows, fill the matching note section, update the progress block (Done, Next, Resume), commit, push. Never hold finished work unpushed.
- **Keep output out of context.** Scripts write CSVs and print one summary line (rows, checks, failures). Do not cat, head or print large files; read a slice with Read offset and limit, or query it with a one-line script.
- **Reuse, do not re-derive.** Start from the committed phase 1 data and notes; extract from a binary only when no derived file holds the figure.
- **Stop rule.** After three blocks, or when a quarter of the budget is left, write the note from what exists, push and stop. List unfinished groups under Next in the progress block.
- **Resuming.** Check out the named branch, rebase on main, read the progress block and the note skeleton, run nothing already marked done.

## Reading PDFs, Office files, ODS and RTF
Do not open a binary research file with Read. Convert it first and read the Markdown: `python -I project/tools/to_markdown.py file.pdf` (Microsoft markitdown; also docx, pptx, xlsx, xls, html; needs `pip install 'markitdown[pdf]'`, plus `--break-system-packages` in the cloud shell). Output goes to the git-ignored scratch folder (scratch/converted). A conversion is a reading aid: quote numbers from the source file, not from the text, because tables and multi-column layouts can garble and scanned PDFs come out empty. ODS and RTF are not read by markitdown: convert them first (`soffice --headless --convert-to xlsx` for ODS; pandoc or `striprtf` for RTF), say which route you used, then proceed.
Every binary file under `literature/` and `data/` has a committed reading copy under `literature/readable/` (index and status in `literature/readable/readable-copies-index.md`): read that, not the binary. A new binary file is committed with its copy: `python -I project/tools/to_markdown.py --readable <file>` (spreadsheets are capped at 300 rows a table, with a visible note; `--rows` changes it). `project/tools/check_agent_docs.py` warns when a copy is missing. A copy is generated, never hand-edited.
