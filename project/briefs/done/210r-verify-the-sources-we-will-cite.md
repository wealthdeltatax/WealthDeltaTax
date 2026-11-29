# 210: Verify the sources the papers will cite (research lane)

- **Status:** done, merged 2026-11-29
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** 185r, 204r, 205r, 206r (done; the OpenAI notes' web figures are `unverified`)
- **Read:** `project/agents/agent-research.md` (owns the `.bib`; adds nothing without the author's confirmation; never corrects silently), `project/agents/reference/research/reference-workflow.md`, `bib-conventions.md`, `research/notes/OA-20261127-01` to `03`, `OA-20261129-01`, `02`, `07`, `09`, `174r-retired-tax-trends.md`, `206r-nine-taxes-and-wealth.md`

## Goal
The author will cite this research in papers. Check every figure and claim in the notes against the page it came from, say which hold, and prepare reference entries for the ones to cite. A note is not citable until its row says `holds`.

## Method
1. Make one table per note: figure or claim (as the note states it), source (URL, page or table), what the page says (copy the number), verdict `holds` / `differs` (give both values) / `not found` / `not read` (page could not be fetched; say why). Prioritise the figures a paper would quote: the 204r rate paths and step sizes, the 204r funding and trigger statements (North Carolina statute, Estonia suspension, Kansas repeal, Sweden proposition), the 205r volatility figures (Norway SSB table 10722 and Norges Bank, France ISF table, Spain tables V.81 and V.82, Swiss FFA tables, OECD buoyancy tables 2.1 and 2.2), the 205r refund rules (Dutch Box 3, Canada PBO loss carry-back), and the 185r fund rules (Botswana, FDIC, Alaska, Norway, Chile).
2. Re-derive every number the notes marked `derived` (steps as a share of the preceding rate, sd of annual changes, the France 2008-09 ratio of the receipts fall to the taxable-wealth fall, Norway's 42.5% against 12.4%). Show the arithmetic.
3. Fetching: WebFetch accepts only URLs that a search returned, and some PDFs and xlsx cannot be fetched; list those as data requests for the author (attach the file), not findings. Say which sources were read and which were not.
4. For the sources that hold and that a paper would plausibly cite, prepare `.bib` entries in the repository's convention and show them in the note for the author's confirmation. Do not write to `literature/references.bib` or `internal.json` without it. Where a discrepancy is found, show the current and verified values; do not correct the note.
5. Wording for the novelty claims: check that "no fund in our survey holds a stock cap with an automatic sweep of the excess" is the most the evidence supports, and give the survey list so the claim can be reproduced.

## Output
`research/notes/210r-source-verification.md`: the verdict tables, the re-derivations, the list of data requests, the proposed `.bib` entries (not added), and one line per note: citable, citable with corrections, or not yet. A short list of notes or figures to correct.

## Acceptance criteria
- Every figure a paper would quote has a verdict with both numbers copied from the page.
- Every `derived` figure re-derived with its arithmetic.
- No change to the `.bib`, `internal.json`, or the existing notes; `check_agent_docs.py` clean.

## Out of scope
New research questions; changing any decision; the `.bib` edit itself (after the author's confirmation, a short follow-up).

## Implementation notes
<!-- progress:start -->
- **Done:** all sections of `research/notes/210r-source-verification.md` (verdicts 1 to 5, re-derivations 6.1 to 6.3, novelty wording and survey list 7, data requests 8, proposed `.bib` 9, corrections 10, sources read and not read); scripts in `research/tables/210r-evidence/`.
- **Next:** author: attach the files in section 8 (A to M) so the `not read` rows can be settled; confirm the section 9 entries before a follow-up adds them to the `.bib`; decide the novelty wording (section 7, correction 20).
- **Decisions:** none taken; no decision or existing note changed. Not merged: open author questions remain.
- **Gotchas:** WebFetch accepts only URLs a search returned; several primary PDFs and workbooks could not be fetched (data requests, not findings). Row 4.37 now holds (Before the Fall, repo PDF).
- **Resume:** branch brief/210-verify-sources; read the note's header and section 8.
- **Not run:** re-check of the 174r CSV against the primary HMRC and OBR workbooks.
- **State:** done, NEEDS THE AUTHOR
<!-- progress:end -->

```
Change report
- Task: brief 210r, verify the sources the papers will cite
- Files changed: research/notes/210r-source-verification.md (new: verdict tables, re-derivations, novelty wording, data requests, proposed .bib, corrections); research/tables/210r-evidence/rederive.py and check_174r_table.py (new: reproduce the re-derivations); this brief (progress block and report)
- What is different now: each note has a verdict line (citable / citable with corrections / not yet) and a 20-item corrections list; the novelty claim is narrowed to the seven surveyed funds
- New or changed interfaces: none (two scripts, run with python -I)
- Acceptance criteria: (1) every figure a paper would quote has a verdict: partly met; rows not readable are `not read` with data requests A to M. (2) every derived figure re-derived: met (rederive.py ok; one known difference, 1.01^50 = 1.6446 against the note's 1.65). (3) no change to the .bib, internal.json or existing notes: met (git diff against origin/main is empty for them). check_agent_docs.py: clean.
- Deviations from the brief: none
- Risks / follow-ups: the .bib entries (section 9) need the author's confirmation, several fields marked CONFIRM; data requests A to M; the 174r CSV was not rechecked against the primary workbooks
- Instruction friction: none new
- Verification: check_agent_docs.py rc 0; rederive.py ok; check_174r_table.py 88 comparisons, 0 differences; not run: primary-source recheck of the 174r CSV
- Overview sections likely needing an update: none until the author decides the novelty wording (decisions.md, STATUS.md)
- Commit / branch: see git log, brief/210-verify-sources
```
