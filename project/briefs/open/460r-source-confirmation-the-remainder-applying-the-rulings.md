# 460: Source confirmation, the remainder: applying the rulings

- **Status:** hold; agent 5 for the edits, the guru for the rules; after 462r (the author's rulings 454r are done)
- **Agent:** 5
- **Needs:** 462r
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-20
- **Depends on:** 454r (the rulings); 457r; 458r (the rows proposed for application without the author)
- **Read:** `results/416r-source-check/report.md` (sections 1 to 10); `results/416r-source-check/group-e-455r.md`; `results/416r-source-check/bib-corrections-455r.md`; `research/source-check/ledger.csv`; `project/inbox/from-openai/OA-20261220-05-source-audit-human-agent-boundary.md` (why the split); `project/agents/agent-research.md`

## Goal
Make every change the rulings call for, through the project workflow, and report the exact result for review. The author should not do these mechanical tasks.

## Steps (agent 5 unless marked)
1. **Rows 458r proposed to apply without the author** (locator errors, rounding, high confidence): apply them (register and ledger edits, the corrected locator, the note); the guru approves the table first.
2. **The author's rulings from 454r:** the register value, definition or vintage and its source description; the ledger row; any receipts-pack or provenance row that cites it; the model briefs that must re-run when an input changes (the guru names them; run 11 is provisional until then, 442c item 12).
3. **Bibliography:** `references.bib` entries corrected as ruled (Gangl2015b into Gangl2015a, Weisbach2000, the DOIs and fields), the citation keys and the papers' references untouched (the old papers are not updated; a list of the paper uses of each changed key is produced for when they are rewritten).
4. **Derived recipes:** the author's choice of the right figure applied; the ledger recomputed.
5. **Consistency check:** every changed row appears in the ledger, the register, the provenance table and the dashboard inputs, the tests pass, the count is updated in the report.
6. **The guru:** the ten rules into `project/agents/agent-research.md` (the 416r report, section 7), adding OA-20261220-05's: the three limits (access, evidence, authority) are reported apart; bibliographic identity is established before claim fit; the retrieval-failure vocabulary; the SN3 source text regenerated from the register.

## Done when
No ruling is unapplied; the final count and the list of model briefs to re-run are in the report; the rules are in `agent-research.md`.

## Out of scope
Rulings; editing the old papers; re-running any model study (briefed separately).

## Added after 458r (guru, 2026-12-20)
- **Apply-without-author table:** `results/416r-source-check/apply-without-author-458r.csv` (22 rows: 10 SN3 source descriptions, a locator correction on D4d, M5p and M8b, and 9 bibliography field corrections). The guru approves it as a table first; agent 5 then applies it with the author's rulings.
- **Agent-held rows (71):** recipes for derived values, the checker mapping fix for the 82 `checker-limit` rows, and re-tests: agent 5 does these here, on held files only, with no web page opened.
- **Rows with route none (106):** accepted judgements and annotations; nothing to apply.
- **The 45 paper rows** stay parked until the papers are rebuilt; the list of paper uses per changed citation key is produced for then.

## The author's rulings (2026-12-20 14:23)
`results/416r-source-check/rulings-454r.md` is the instruction list: 14 register and statement rows and 8 bibliography entries, all decided; open points W1a (the measure behind 11) and W1b (the derivation of 4.5) are the author's to supply and do not block. Apply them with the apply-without-author table; the C47 statement was already corrected by 416r, so only the ledger value changes there.
