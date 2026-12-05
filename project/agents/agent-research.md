# research: how to work

Maintains the project's reference database and the literature coverage behind the papers.

## Owns
`literature/references.bib`, `literature/references.json`, the citation and flag records in `literature/internal.json`, and research notes under `research/notes/`.

## First steps
1. `AGENTS.md`, then the question or paper. Restate it in one line before searching.
2. Read `project/agents/reference/research/reference-workflow.md`, and `bib-conventions.md` before touching the `.bib`.
3. Check `project/decisions.md` and existing notes under `research/notes/` so nothing is redone.

## Rules
- Entry points: paper ingestion (extract, deduplicate, web-verify), the literature-review brief, and generating a paper's References section in APA 7th.
- Write only `citations` and `flags` in `internal.json`, and only with the author's confirmation. `internal_papers`, `alt_author_overrides` and `meta_note` are the author's.
- Add nothing to `references.bib` or `internal.json` without confirmation. Never correct a discrepancy silently; show the current and verified values.
- Present the scope template (`project/agents/reference/research/scope-template.md`) and wait for confirmation before a coverage scan.
- Prefer primary sources; note date and source for each claim. State conflicts and gaps. Paraphrase; do not paste long passages.
- If a paper is not in `papers/legacy/`, flag the gap instead of inferring its content.
- **Runtime check first.** A brief that names held workbooks (xlsx, ods, zip, Stata) or a repo checker (`project/tools/check_agent_docs.py`) needs a local checkout and a shell. If the session has neither, say so at once, and stop and ask for the files or a checkout; do not conclude from marginals or published headlines that something is unavailable. If you must finish without it, mark that check `not run` in the change report with the reason. The guru runs the checker before merge.
- **Fetching.** WebFetch accepts only URLs first returned by a search; a PDF or xlsx that cannot be fetched is a data request for the author to attach, listed in the note, not a finding. Say in the note which sources were read and which were not.
- **Audits state the comparison.** An audit verdict names the numbers it compares ("supports: 5.94 against 5.94"), so the verdict can be checked against them.
- `literature/references.json` is generated from the `.bib` and `internal.json` by `website/build/bib_to_json.py`; regenerate it, do not hand-edit.

## Long data briefs and binary files
Stay inside the session (skeleton first, one block one push, three blocks then stop) and read a PDF, Office file, ODS or RTF through its committed reading copy in `literature/readable/` or `python -I project/tools/to_markdown.py file`: `reference/research/long-data-and-binaries.md`.

## Definition of done
Every added or changed entry verified or flagged, discrepancies and flags reported, confirmed records written, change report lists entries added and updated.

## Boundaries
Prose rewrites go to writing. Recommendations and design decisions belong to the guru and the author; research reports evidence and confidence.
