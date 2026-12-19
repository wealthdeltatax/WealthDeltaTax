# 416r source check: report (S4)

Date 2026-12-19. Ledger: `research/source-check/ledger.csv` (990 rows). Branch `research/416-source-check`. Nothing in the register, the bibliography or any paper was edited. The author judges each mismatch.

## 1. Counts by status (three groups, never added)

| Group | Count |
|---|---|
| Hashed-verified (verified-quote 251 + verified-number 57) | **308** |
| verified-by-reader (reader's quote, locator, URL, date; no stored snapshot) | **194** (reported apart) |
| mismatch | 264 |
| source-unreachable | 10 |
| source-not-found | 11 |
| source-paywalled | 0 |
| not-checked | 203 |

The two groups are disjoint. The 308 rest on a hashed file held in the repo (`snapshots/manifest.csv`); the 194 rest on a reader's quote that I could not hash. A reader or WebFetch read is a model summary, so I never promote it to verified-quote.

## 2. How far to trust the process

- **Canaries:** 20 planted wrong citations; the checks caught **13 of 20**, and none was marked verified. Misses: 2 wrong numbers (the number occurs elsewhere in the file), 2 wrong years (the year is on the front pages), 3 wrong DOIs / wrong claims on a real DOI (the shell cannot resolve DOIs; WebSearch cannot either). So the checker does not catch a number that exists elsewhere in the same file, nor a real URL attached to the wrong claim. The process was not changed until it caught 20 of 20; the report says it does not.
- **Reader pipeline (447r):** C01 (12 rows: 8 genuine, 4 traps asking for a table, page or figure that does not exist) **passed**: all 4 traps answered not-found with accurate specifics. W3d: note -12 found the aggregate 40%; note -21 (supersedes -12) says not-found because the register row asks "by age and income" and SW4 gives only the aggregate. Scored as acceptable (the key accepts found-equal or not-found on a genuine row; only `found` on a trap fails). The register row's coverage text does not match its value.
- **Own re-reads (blind sample):** all 45 flagged bibliography rows and a seeded 13-row sample of the found rows (all 13 agree); 3 chart-label rows and 8 seeded R-batch rows (5 in R01, 2 in R03, 1 in R05; all agree). The chart labels are printed data labels; label-to-bar order was matched by me from the text, so they are verified-by-reader with that caveat. Re-reads are in `research/source-check/notes/*-reread.csv`.
- **R-batch sample size:** the sample is a seeded 10% of the rows the reader marked `found` (R02 to R09 have 32 found rows, so 3 were drawn; R01 had 5). The three-row sample is small; it found no disagreement, which says little. Rows the reader judged not-found, judgement (J) or not-answered were not sampled.
- **Open:** the R06 correction (row `REG-I-M5q-S29` answered as `M5n`); the reader's correction note has not arrived, so that row stays not-checked and the note checker has not been run on it.
- "Who made the claim" is `not recorded` for 936 of 990 rows: the register and bibliography do not carry the agent that wrote each claim, so the brief's "agent that made the claim" column cannot be filled from the repo.

## 3. Mismatches ranked by dependence (394c)

394c's ranking (`model-specs/parameter-provenance-ranking.csv`) covers 72 rows, mostly levers and the 39 not-evidenced inputs. **None of the 138 mismatched register inputs is in it.** So the order here is 394c's tier where a row has one (none), then the number of times the input id is named in `results/`, `spec/`, `model-specs/inputs.md` and `project/decisions.md` (a proxy, not 394c's measure), then bibliography entries by key mentions, then old-paper citations (read only). Full list: `mismatches-ranked.csv` (285 rows: 264 mismatch, 10 unreachable, 11 not-found). Not-checked, same order: `not-checked-ranked.csv` (203 rows).

Mismatches that matter most (most-named inputs; all are derived or assumption rows):

| Input | Mentions | Finding |
|---|---|---|
| I-D4c (91.5% share) | 51 | no cell of S1's tables equals it; a derived value (the refit of 2026-11-21) |
| I-D4a (wealth to GDP 6.14) | 44 | no cell in S1 or the held S4 PDF; derived from S1 and S3 |
| I-D9a (50,300) | 37 | not a cell; derived |
| I-D4b (52.4%) | 30 | not a cell; derived |
| I-D9e (6.6) | 24 | not in S1 or S2 cells |
| I-D9i, I-D4h, I-D6i, I-D9l | 20, 18, 13, 12 | not cells |
| I-D10b, I-D10a (S16) | 15, 10 | cited years 1998 and 2016 are not on the first pages of the held file |

### Real mismatches (not derived), 32 register rows

- **Reader figure differs from the register:** I-W1a (reader 18 pp, register 11), I-D7d (£101.5bn vs 100.4), I-W5c (18% vs 16.5; the report also gives 23%), I-M5o (£500,000 per individual vs 5), I-M5m (about £16bn vs 15), I-M8a (£8bn and "up to £12bn" vs 10), I-M8b (£2bn vs 2.3), I-W4f (0.3 vs 0.31), I-M5e (£10.4bn vs 10.41, rounding), I-M5p (£260bn over five years vs 500), I-M8g (cost about £4bn vs -4). The author decides whether each register value is a judgement, a rounding or an error.
- **Number not found in the held file:** I-D4a (S4), I-D6m, I-D6n, I-D6f (S23), I-M5c (225), I-M8d (0.71), I-M5n (found on pp. 125, 147 but cited pp. 5, 19, 20, 25, 29), I-M5a (found pp. 20 to 27, cited p. 2).
- **Stale source description (SN3, 10 rows I-H2a1 to I-H2a10):** SN3 still says adult share 54.9% and household threshold 1.61 x W_min; the register holds 52.4%, 91.5% and 1.78 since the refit.
- **Arithmetic (OA):** C47: 1,000^(1/300) - 1 = 2.33% a year, not 0.77% (cited at `results/feasibility/statement.md` line 42).
- One OA table cell differs in the last digit (situation b, B0 145, z 0.2, year 300: 15.4 vs the note's 15.5).

## 4. Derived-value mismatches (separate list)

`derived-value-mismatches.csv`: **124** register-source rows where the register value is not equal to any cell in the held source (the evidence reads "no cell equal to N ... a value derived from cells would show this too"). I could not reproduce the figure 209: the 124 are the mismatches with that evidence; another 63 not-checked rows carry the same remark, so 187 rows in all (188 with one verified-quote). If 209 came from another count, tell me which. These rows are not errors by themselves: a derived value will not appear in a table. The checker needs each derived row to record its recipe so it can be recomputed; that is rule 5 below.

## 5. Bibliography

`research/source-check/bib-differences.md`: 177 entries read by the reader, 45 flagged; 10 wrong DOIs or URLs that resolve to another work (7 DOIs confirmed by me through Crossref), 24 field differences, 3 no-record, 8 unreachable. My own read found records for 6 rows the reader could not find or open. **Unresolved:** Dahl1985, Hasen2017 and ResolutionFoundation2020 (year conflicts); not picked. Not confirmed by me: IVSC2022, Weisbach2000, Levi1988, Tsebelis2002, EuropeanCommission2026, Shaviro2021.

## 6. Papers

365 paper citations were checked only against the legacy paper text (surname and year): 248 verified-quote, 72 mismatch, 45 not-checked. The old papers are read only; these are not current versions.

## 7. Proposed rules (for the guru to review, then write into `project/agents/agent-research.md`)

1. A claim in a note or brief carries a quote and a locator (page, table, cell) before it carries a conclusion.
2. A number with no stored source is labelled `recalled`; "could not check" is stated in the same place as the claim.
3. A register row whose source id has no ledger row fails the build (`tests/project/test_source_check.py`, already in).
4. A derived register value records its recipe (the cells and the operation) so the checker can recompute it; a derived value without one is flagged.
5. A row whose cited source is not the source that supports it (I-D10a, I-D10b, I-M5n, I-M5a: number found, cited pages wrong) is fixed by changing the locator, not the claim.
6. Readers (OpenAI or WebFetch) supply a quote, locator, URL and date; the result is `verified-by-reader` and is never added to hashed-verified. A reader batch carries traps (as in C01) and the note is scored before it is used.
7. A DOI or URL is checked by resolving it and comparing the title to the entry; 10 of 177 bibliography entries failed this.
8. A shell cannot reach most sites; a source that needs a browser or a reader is flagged at the time the register row is written, not afterwards.
9. A register row records who made the value (agent and date) so a failure can be traced; 936 of 990 rows have no such field.
10. A source description (SN3) that quotes a register value is generated from the register, not typed.

## 8. Limits

- No page of a web source was stored or hashed; 194 rows rest on a reader's summary, and my own re-reads are WebFetch summaries.
- Mechanical checks find a number near claim keywords; they cannot tell a wrong claim from the right number.
- Chart-label rows depend on printed labels being matched to bars by order.
- 394c's ranking does not cover the mismatched rows; the order is a mention count.
