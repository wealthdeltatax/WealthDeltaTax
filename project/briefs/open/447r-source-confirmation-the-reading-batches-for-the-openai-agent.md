# 447: Source confirmation, the reading batches: 166 register rows and 177 bibliography entries read by the OpenAI agent

- **Status:** review; the reader finished everything asked (R01 to R09, C01, B01 to B07, all unified in `project/inbox/reader-results/`); C01 scored PASS and the note checker run on all batches by agent 5 (416r, 2026-12-19); one correction outstanding: R06 row `REG-I-M5q-S29` (asked 2026-12-19, `to-openai/20261219-06-r06-correction.md`); then 447r retires
- **Agent:** openai
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-19
- **Depends on:** 416r (S3 and S4 take this brief's notes as their web evidence)
- **Read:** `project/agents/agent-openai.md`; `project/inbox/to-openai/source-read-batches/README.md` (the answer format) and the batch files in the same folder; `project/inbox/to-openai/20261219-01-source-read-batches.md`

## Goal
416r cannot verify the web-only rows from a shell that gets 403 on ONS and similar hosts. The OpenAI agent can read those pages and the bibliographic records. Its notes give, for each row, the figure the source prints with a verbatim quote and a locator; agent 5 then checks the notes mechanically and by a sample re-read. The reads are blind: the model's own values are withheld.

## Decisions (author and guru, 2026-12-19)
- **A new status, `verified-by-reader`** (rule change to 416r; Design 3). A reader's quote and locator, not hashed and not stored, can never earn `verified-quote`; without a status of its own, none of the web rows could ever be verified. It is reported beside, never added into, the hashed counts.
- **Independence.** The reader does not see the model's value; the checker (agent 5) did not make the claims and does not judge a mismatch (the author does). Notes the OpenAI agent wrote itself are not checked by the OpenAI agent: OA-20261215-01's 21 web figures and C44 to C49 of the feasibility claims ledger (from OA-20261217-05 and -06) go to agent 5 (WebSearch and WebFetch), or to the author when it cannot reach them.

## Design
**1. Who reads what.** The 309 web-only register rows in the 416r ledger were counted by looking sources up in the wrong table (243 rows carry blank source text), so they are re-sorted:
| Rows | What | Goes to |
|---|---|---|
| 166 rows, 49 sources | genuinely web sources | OpenAI: batches R01 to R09 |
| 177 entries | bibliography: 81 with a DOI, 51 with a URL, 45 with neither | OpenAI: batches B01 to B07 |
| 131 rows | a file held in the repo: SH11 (56, `data/uk-source-workbooks/etbreferencetablesfye202324final.xlsx`); ST10 (22), SW7 (17) and SN1 (10), all `data/rates/totalwealthtables.xlsx`; ST12 (17, `results/current-system-comparator/inputs-real.csv`); SH10 (9, `data/rates/JSTdatasetR6.xlsx`) | agent 5, mechanical check (move from `web-only` to `data-file`) |
| 10 rows | SN3: rows of `model-specs/inputs.md` itself (internal) | agent 5: trace to the file |
| 2 rows | SW6: `model_v2/wid_out/wid_long.csv` is not in the repository | agent 5: `source-not-found`, listed for the author |
| 21 + 6 figures | OA-20261215-01's web figures; C44 to C49 | agent 5 (not OpenAI: its own notes) |
| 365 rows | paper citations | agent 5 (legacy text; the current paper versions are not in the repo) |
(166 + 131 + 10 + 2 = 309.)

**2. The reading.** As `source-read-batches/README.md`: per row `found`, `not-found`, `ambiguous`, `unreachable`, `paywalled` or `not-opened`, the figure as printed, unit, period, locator, a verbatim quote of at most 30 words, the URL and the date read. Bibliography: `record-found`, `record-differs`, `no-record-found`, `unreachable`, `not-opened`, with what the record says. One note per batch, `type: brief-deliverable`, `in-reply-to: 447`.

**3. The rule change (also written into 416r).** `verified-by-reader`: the quote and locator come from a web-reading agent and are not hashed. It is **not** `verified-quote` and is never counted with it: the report, the ledger counts and STATUS show `verified-quote` and `verified-number` (stored snapshot and hash) apart from `verified-by-reader`. A row is promoted to `verified-quote` only when agent 5 re-reads the source through its own fetch, stores the snapshot and hash, and finds the quote verbatim.

**4. What agent 5 does with each note** (a script, `project/tools/source_check_notes.py`, on `research/416-source-check`): the header is present and well formed; every row id of the batch appears exactly once; a `found` row has a figure, unit, period, locator, quote, URL and date; the figure occurs in the quote with the same digits and unit; the quote is at most 30 words; no row says "recalled" or "from memory". A row that fails is `not-checked` with the reason. A row that passes is compared with the model's value: equal (same digits and unit, after the register's stated rounding) gives `verified-by-reader`; different gives `mismatch` (the author judges). Mapping: `not-found` to `source-not-found`; `unreachable` to `source-unreachable`; `paywalled` to `source-paywalled`; `ambiguous` and `not-opened` to `not-checked` with the candidates listed; bibliography `record-found` to `verified-by-reader`, `record-differs` to `mismatch`, `no-record-found` to `source-not-found` (no record found is evidence, not proof).

**4a. Two classes the status mapping must not treat as ordinary (guru, 2026-12-19, from R01).**
- **Judgement rows.** 66 of the 166 register rows (6 of R01's 20) have `judgement: true` in `data/input-register/inputs.json`: the value is a derivation or the author's judgement (for example a gross income recomputed from a tax amount and a percentage), not a figure the source prints. A reader's `not-found` on such a row is the expected answer and is **not** `source-not-found`. Rule: the row stays `not-checked` with the reason `judgement (J)`; if the reader found a figure, it is recorded beside the register's low to high range and reported as inside or outside; if the row derives from other rows, agent 5 recomputes it from them and writes the result in the evidence column (`recomputed from I-H1b and I-H1g: matches` or not). Judgement rows are counted and reported as their own group, never inside `verified-by-reader` or `mismatch`.
- **Chart-label reads.** A quote that is only a bare number naming a bar or segment of a figure (R01: 3 rows) is an image read, and R01 shows the failure: the first note gave the total-indirect-tax bar (7.5%) for the VAT bar (3.6%) and corrected it in a second note. Rule: every chart-label row is re-read by agent 5 (not a 10% sample), and a chart-label row never reaches `verified-by-reader` on the reader's word alone: it needs agent 5's own read of the same figure, or the same number in a table or a sentence of the source.

**5. Honesty controls.**
- **Sample re-read.** Agent 5 re-reads a random 10% of the `found` rows of every batch through its own fetch (WebFetch, WebSearch or a held copy). If the quote is not at the stated place for more than one sampled row in ten, that batch's rows are demoted to `not-checked` and the batch is listed in the report.
- **Check batch C01.** Agent 5 builds one extra batch of 12 rows, 4 of them with a locator that does not exist in the source, and keeps the key on its own branch, not on `main`. The guru publishes C01 as the second task, after R01. A reader that gives a figure for a locator that does not exist fails: all its notes are demoted to `not-checked` and the batches move to agent 5.
- A reader that says `not-found` where agent 5's sample finds the figure is a finding for the report, not a failure of the reader.

**6. Order.** R01 to R09, then B01 to B07; the batches were packed greedily with the largest sources first (a proxy for dependence: the ledger's `dep_rank` is empty for 983 of 984 rows). Agent 5 replaces the order with the 394c ranking when it has joined it to the rows, and tells the guru which batch to release next.

## Hand-over to agent 5 (guru, 2026-12-19, after R01)
**Update (after R09):** the reader finished R02 to R09 and all nine tables exist. The guru's format checks over all 166 rows: every row answered once (R06 has one row-id error); 90 `found`, 57 `not-found` (49 on the 66 register judgement rows, which is expected; 8 on ordinary rows, the real `source-not-found` candidates), 14 `ambiguous`, 4 `not-opened` (R04, an ONS workbook), 1 `not-answered`; 3 chart-label rows (all R01); 8 `figure-not-in-quote` rows (multi-figure rows such as rate schedules, plus a one-figure elasticity) and 1 quote over 30 words (R02 `REG-I-T5a-ST6`); on the 48 non-judgement `found` rows of R02 to R09 that could be compared, the reader's figure equals or falls inside the register's low to high range in 42, and 6 fall outside: 2 are unit differences (`REG-I-T4g-ST6`, `REG-I-M5o-S29`), 1 a sign convention (`REG-I-M8g-S31`), and 3 are for the author to judge (`REG-I-M5m-S28`, `REG-I-M5p-S29`, `REG-I-D7d-S43`); all 14 non-judgement `found` rows of R01 agree. The batches were read in about 30 minutes, so the sample re-read and C01 are not optional. The reader also edited several notes after pushing them (against its guide); each table row records the version copied.

What exists on `main`: the 16 batches (`project/inbox/to-openai/source-read-batches/`); the R01 notes `project/inbox/from-openai/OA-20261219-01-source-read-r01.md` (superseded) and `-02-source-read-r01-correction.md` (the one to use), indexed in `project/inbox/index.md`; the unified table `project/inbox/reader-results/R01.csv` (20 rows: 15 found, 5 not-found; 6 judgement rows; 3 chart-label rows). The guru's dry run of the note checks on R01 (header, each row once, a figure in every `found` quote, quotes under 31 words, a locator, URL and date on every `found` row): **all pass**. Of the 15 `found` rows, 14 equal the register after its stated rounding (the guru compared privately; the values are not on `main`) and one, `REG-I-H3a-SH1`, is a judgement row that falls inside the register's range.
In order:
1. **Run your note checker on `R01.csv`** (write `project/tools/source_check_notes.py`; Design 4 and 4a). Expect 20 rows to split as: 11 `verified-by-reader`; 6 judgement rows `not-checked (J)` (`REG-I-H3a..e`, `REG-I-H4d`); 3 chart-label rows pending your own read (`REG-I-H1h-SH1`, `REG-I-H1i-SH1`, `REG-I-H4c-SH1`). If your script disagrees, the script is wrong or the guru is; say which.
2. **Re-read** the 3 chart-label rows and a random 10% of the other `found` rows (at least 2) through your own fetch; store snapshots and hashes; promote to `verified-quote` where the quote is verbatim.
3. **Add the status** `verified-by-reader` to `source_check.py`, the README and the ledger validity check; move the 131 held-file rows from `web-only` to `data-file`, mark SN3 (10) as internal, SW6 (2) as `source-not-found`; give the guru the 4 `REG-I-H3b..e` and `REG-I-H4d` judgement rows' recomputation as the first example of 4a.
4. **Build C01** (12 rows, 4 with a locator that does not exist; key on your branch only) and hand it to the guru to publish. The reader may carry on with R02 and later in the meantime; those notes count only once C01 passes.
5. **OA-01's 21 web figures and C44 to C49** are yours to read (WebSearch and WebFetch); then S4.

## Touches
`project/inbox/to-openai/source-read-batches/` (the batches, main); the notes `project/inbox/from-openai/OA-*-source-read-*.md` on `inbox/openai` (the guru copies each onto main with its outcome in `project/inbox/index.md`); the ledger statuses and the note checker on `research/416-source-check` (agent 5, under 416r). No model change.

## Stages and session budget
- S1: R01 and C01. Checkpoint: both notes pushed; check: agent 5's note checker and the C01 result. The guru reads both before S2.
- S2: R02 to R09. Checkpoint: one note per batch pushed; check: the note checker.
- S3: B01 to B07. Checkpoint: one note per batch pushed; check: the note checker.

## Acceptance criteria
Every row of the 16 batches has exactly one answer in a note, or is listed as not reached. No row is filled from memory. C01 passes. Agent 5's sample re-read agrees on at least nine in ten sampled `found` rows per batch. The 416r report shows the three groups of counts apart (`verified-quote` and `verified-number`; `verified-by-reader`; the rest).

## Checks to run
`python -I project/tools/check_agent_docs.py`; `python -I project/tools/build_lane_plan.py --check`; agent 5's note checker on each note.

## Out of scope
Deciding which side is right when a figure and the register differ (the author); editing the bibliography or the register; the 365 paper citations; the held-file and internal rows; OpenAI's own notes; any model change.

## Open questions
None. The OpenAI agent stops at a row boundary and says so when a batch is too large for one session.

## Implementation notes
Progress and change reports: `project/progress/447r.md`.
