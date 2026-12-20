# 460: Source confirmation, the remainder: applying the rulings

- **Status:** ready; agent 5 for the edits, the guru for the rules; 462r is merged, so nothing blocks it (the author may still release 457r files and 465r later; they are applied in a second pass)
- **Agent:** 5
- **Needs:** none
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
`results/416r-source-check/rulings-454r.md` is the instruction list: 14 register and statement rows and 8 bibliography entries, all decided; W1a and W1b are answered (rulings file: the 11 is the before-tax adjusted gap; the 4.5 is the annualised difference of $2.4 and $1.5): label them accordingly, no open points. Apply them with the apply-without-author table; the C47 statement was already corrected by 416r, so only the ledger value changes there.

## Added after 454r (guru, 2026-12-20, the findings of the rulings applied to the briefs)
- **Step 2, the model briefs that must re-run: none, from 454r.** Of the 14 register and statement rows and 8 bibliography entries, exactly one input is read by model code: `I-T1d` (the median worker's income tax plus employee NICs, 19.4 now, about 19.7 ruled), through `burden.m11` into output OH1b2, a constant per schedule that is the same on every path (`model/model_v3/core/burden.py`, `runner/out_burden.py`). It changes no dynamics and no other output; the tests compare `m11` with the register's central, so they follow the new value. The other ruled rows are reference or comparator rows: the Green Party comparator in M5 reads `I-M5k`/`I-M5l` (not M5m); `m8` takes the model's own revenue (not `I-M8a`/`I-M8b`/`I-M8g`); `I-D7d` is read only by the retired tornado studies and is on the receipts pack's skip list, as `I-W5c` is; `I-W1a`, `I-W1b` and `I-H3f` are read by no code (the pack builds `I-H3k` to `I-H3t`). So no validation run follows from 454r (442c item 12), and 461c is smaller than briefed (see there).
- **Rule for the rest of this brief:** before any row from `apply-without-author-458r.csv` (22 rows) or the 71 agent-held rows is applied, intersect its register id with the ids named in code: `grep -rhoE "I-[A-Z][0-9]+[a-z]?" model/model_v3 --include=*.py --include=*.json` plus the pack's dynamic ids (`I-H1k` to `I-H1t`, `I-H3k` to `I-H3t`, `I-H9` to `I-H11` a to j). A change to an id in that set is listed in the report as "re-run needed" with the output it moves; every other change is "reference row only". The report's list of model briefs to re-run is this intersection, not a judgement.
- **H3f is held:** do not apply it as written. The ruling's £9,600 and £116,600 are original income, not disposable (open point 3 in `rulings-454r.md`). Apply it when the author answers.
- **The statement:** `results/feasibility/statement.md` (section 8, the sovereign-fund sentence) quotes Norway's GPFG as "about 3.81 times GDP [C44]"; the ruling says the statement quotes the range 3.81 to 3.86 with the two GDP vintages named. Edit that sentence, and the same row in `results/feasibility/consistency.md`, in this brief (C47 is already corrected). The CalPERS figures are not in the statement.

## After 462r (2026-12-20 18:10)
- **The apply table is two-part**: `apply-without-author-458r.csv` column `part`: 22 rows from 458r and 8 identifier corrections from 462r (`bib-corrections-462r.md`: Jakobsen, Jorda, Kleven, Shakow, Vickrey, Ross, Saez and Zucman, Lusardi). The guru approves the 30 rows as one table first.
- **Also for this brief (no apply flag):** DiasEtAl2025 (the held arXiv id resolves to another work; the intended one is arXiv:2511.01823, authors to be compared), EuropeanCommission2026 (two volumes: name the volume or cite both), LondonoVelezAvilaMahecha2025 (year 2025 stands), HMRC2025a (record found).
- **After this pass:** open rows are 361 (route 457r 74, 460r 60, agent-held 71, none 156); classification table `classification-462r.csv` (the 458r table plus R12 outcomes).
- **Second pass:** when the author releases files (457r) or the reader returns R13 (465r), the same tools read, hash and update; no new brief needed unless the batch is large.

## Second pass: R13 (2026-12-20 23:50)
The reader note `OA-20261220-16` settles the seven public-page rows: T5a and T7e found; T5d and T6l not on the HMRC commentary (route to a source hunt for the real publication); H5e only the pooled 1.5, not a Frisch value (keep the row not-supportive); T1e ambiguous; BIB-OECD2025 record differs (a bibliography correction: Hourani and Perret, *Taxing capital gains: Country experiences and challenges*, OECD Taxation Working Papers No. 72, 2025, DOI 10.1787/9e33bd2b-en). Ingest after the main pass; hash what can be hashed; the guru approves the bib correction.
