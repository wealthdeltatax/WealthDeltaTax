# 416: Source confirmation: every cited fact checked against its source, and failures made obvious

- **Status:** underway; agent 5; S1 and S2 pushed on `research/416-source-check` (started at the author's word before 437w merged; 437w merged 2026-12-19, so the Needs line is clear); S3 waits on the web evidence: 166 web register rows and 177 bibliography entries are read by the OpenAI agent under 447r (new status `verified-by-reader`, below); the 131 held-file rows are agent 5's mechanical check
- **Agent:** 5
- **Needs:** none
- **Length:** 4
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-14
- **Depends on:** 395r; 394c; 402r
- **Read:** `model-specs/parameter-provenance.md` and the curated and sourceless csv; `model-specs/source-map.md`; `literature/` (the bib and internal.json) and `project/agents/agent-research.md`; `project/inbox/index.md`; the guru's `reference/guru/` notes on checking numbers

> **Remainder (author, 2026-12-19):** what 416r leaves (unreachable, missing and not-checked rows, the judged mismatches, the bibliography fixes, the rules) is three held briefs: 452r (the OpenAI reader's re-reads), 453r (agent 5's ledger work) and 454r (the author's rulings, last); 416r retires when PR 263 merges.

## Goal
AI agents hallucinate facts and sometimes cite sources they did not read. Before the papers are written, check that every fact the project rests on is really in the source it cites, and make any failure, and any check that could not be done, clear and obvious. Also leave rules and tools that make the same failures hard to repeat.

## Decisions (author, 2026-12-14)
No source of truth is assumed in advance. The checker reports what it finds; the author judges each mismatch.

## Added 2026-12-15 (author, with 422r closed)
Verify the sources of the OpenAI note `project/inbox/from-openai/OA-20261215-01-fund-return-size-and-asset-base-evidence.md` (ONS 10.8tn and 13.3tn, SIFMA 157.8tn and 160.7tn, MSCI 13.5tn, the GPFG's 1.5% of listed companies, Dyck and Pomorski, Chen et al., the Dutch pension cost study, the crowding study) and recover what 413c's B0 of 40, 81 and 145 UK GDPs mean (the guru's reading: 40 about global equity, 81 equity plus bonds at a UK GDP of about GBP 2.9tn; 145 unknown).

## Design
**1. The claim ledger.** One row per checkable claim, in `research/source-check/ledger.csv`: id, where the claim is made (file and line), the claim (number, quote or statement), the cited source (URL, document, page, table or cell), who made it (agent, date), and the check: `verified-quote`, `verified-number`, `verified-by-reader` (added 2026-12-19; see the rule change below), `mismatch`, `source-unreachable`, `source-paywalled`, `source-not-found`, `not-checked`. No row may be blank on the check column; "not checked" is a status, not an absence.
**2. What is in scope.** The register inputs with a source id (375 rows) and the provenance table (446 rows); the bibliography and `internal.json`; every number in the model specs and the findings digest that cites an outside source; the OpenAI notes' conclusions (`OA-*`); every figure in a `decisions.md` entry or a report that cites a stored file (trace it to the file); the papers' citations (read-only: the old papers are not updated, so only report).
**3. The mechanical checks (no judgement).** (a) The source is fetched by a tool, never recalled, and a snapshot with its date and hash is stored (small, under `research/source-check/snapshots/`; large files by hash and URL only). (b) A quoted string must occur verbatim in the snapshot; a number must occur in the snapshot with the same units and year, and the check records the surrounding text. (c) A dead or blocked source is marked `source-unreachable`, never `verified`. (d) A claim that cites a page the checker did not open is `not-checked`. (e) **Reader-supplied evidence (2026-12-19):** where the shell cannot reach the host, a web-reading agent may supply the quote and locator (brief 447r); that earns `verified-by-reader`, never `verified-quote` (see the rule change below).
**4. Independent verification.** The checking agent is not the agent that made the claim and does not see the claim's author's reasoning, only the claim and the source. A second agent, blind to the first's result, re-checks a random 10% sample; disagreements are listed.
**5. Canaries.** Before the real run, plant 20 known wrong citations (a wrong number, a wrong year, a quote that is not in the source, a real URL for the wrong claim, a fabricated reference) in a scratch copy and measure how many the process catches. The catch rate is reported; the process is changed until it catches all 20, or the report says it does not.
**6. Making failure obvious.** The report starts with the counts by status and the list of every `mismatch`, `source-unreachable` and `not-checked` claim, ordered by how much the model depends on the claim (the 394c ranking). The provenance table gets a column with the check status. STATUS shows the counts.
**7. Rules to stop it recurring (proposals the guru reviews, then writes).** A claim in a note or brief carries a quote and a locator (page, table, cell) before it carries a conclusion; a number without a stored source is labelled recalled; "could not check" is stated in the same place as the claim; the checker's tooling is a script that fails the build for a register row whose source id has no ledger row after this brief.

## Touches
`research/source-check/` (new: ledger, scripts, snapshots, report); `model-specs/parameter-provenance*.csv` (a status column, via the generator); `project/agents/agent-research.md` (the proposed rules, after the guru reads them); a check script under `project/tools/`.

## Stages and session budget
- S1: the ledger schema, the extraction of claims from the files in scope, the canary set. Checkpoint: pushed with row counts; check: every claim in the sampled files has a row.
- S2: the mechanical checks and the canary run. Checkpoint: pushed; the canary catch rate reported.
- S3: the real run over the ranked claims, highest dependence first. Checkpoint: ledger and report pushed in parts, each part by rank.
- S4: the blind sample re-check, the proposed rules, and the report. Checkpoint: pushed.

## Acceptance criteria
Every in-scope claim has a status. The canary catch rate is stated. The report lists every mismatch with the claim, the source text and the agent that made the claim. No claim is marked `verified-quote` or `verified-number` without a stored snapshot and a matching string or number; `verified-by-reader` needs a reader's verbatim quote, a locator, a URL and a date, and a passing note check. The report, the ledger counts and STATUS show the three groups apart (hashed-verified, `verified-by-reader`, the rest) and never add `verified-by-reader` into a single "verified" total.

## Checks to run
`standard-checks`; the canary run; the sample re-check agreement rate.

## Out of scope
Deciding which side is right when a claim and its source disagree (the author); rewriting the papers; new research for sources that do not exist (listed, not invented).

## Open questions
Whether to store snapshots in the repo or by hash only for licensed data (the guru will ask at S1).

## Implementation notes
Progress and change reports: `project/progress/416r.md` (the agent's file, 407c).

## Rule change (author and guru, 2026-12-19): `verified-by-reader`
The shell cannot reach ONS and similar hosts and WebFetch returns only a model summary, so no web row could ever reach `verified-quote`. A row whose quote, locator, URL and date come from a web-reading agent (the OpenAI agent, brief 447r) and that passes the note check (447r Design 4) is `verified-by-reader`. It is weaker than `verified-quote`: nothing is stored or hashed. Rules: (1) reported beside, never inside, the hashed counts; (2) promoted to `verified-quote` only when agent 5 re-reads the source through its own fetch, stores the snapshot and hash, and finds the quote verbatim; (3) a batch fails its 10% sample re-read, or its reader fails the check batch, and its rows go back to `not-checked`; (4) a reader never checks a claim its own agent made (OA-20261215-01's web figures and C44 to C49 go to agent 5). Agent 5 adds the status to `project/tools/source_check.py` and the README of `research/source-check/` and to the ledger's valid-status check. **Ledger correction:** the 309 `web-only` register rows were counted from the wrong table (243 have blank source text): 131 are rows of held files and go to the mechanical check, 10 are internal (SN3), 2 point at a missing file (SW6), and 166 in 49 sources are genuinely web (447r Design 1).

## Run 11 items (author, 2026-12-18)
The audits feed run 11 (brief 442c), a tweak and source-check run after 416r to 418c: the refreshed GBR receipts pack (fuel duty, total receipts, PAYE and self-assessment still at the March 2023 forecast; `data/country-packs/GBR/receipts.csv`), the re-pin of the 268c stored counts, and any ledger or register corrections the audits find. Run 10 is accurate enough to move on; run 11 repeats it on the corrected inputs.
