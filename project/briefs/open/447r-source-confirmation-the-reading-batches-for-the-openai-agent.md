# 447: Source confirmation, the reading batches: 166 register rows and 177 bibliography entries read by the OpenAI agent

- **Status:** ready; agent openai; the batches are written (`project/inbox/to-openai/source-read-batches/`); agent 5 builds the check batch C01 (see Design 5) and checks every note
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

**5. Honesty controls.**
- **Sample re-read.** Agent 5 re-reads a random 10% of the `found` rows of every batch through its own fetch (WebFetch, WebSearch or a held copy). If the quote is not at the stated place for more than one sampled row in ten, that batch's rows are demoted to `not-checked` and the batch is listed in the report.
- **Check batch C01.** Agent 5 builds one extra batch of 12 rows, 4 of them with a locator that does not exist in the source, and keeps the key on its own branch, not on `main`. The guru publishes C01 as the second task, after R01. A reader that gives a figure for a locator that does not exist fails: all its notes are demoted to `not-checked` and the batches move to agent 5.
- A reader that says `not-found` where agent 5's sample finds the figure is a finding for the report, not a failure of the reader.

**6. Order.** R01 to R09, then B01 to B07; the batches were packed greedily with the largest sources first (a proxy for dependence: the ledger's `dep_rank` is empty for 983 of 984 rows). Agent 5 replaces the order with the 394c ranking when it has joined it to the rows, and tells the guru which batch to release next.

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
