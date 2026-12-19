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

## 8. 453r update (2026-12-19, steps 1 to 6; step 7 waits for 452r)

Branch `research/453-ledger-work`. Tool: `project/tools/source_check_453.py` (`recipes`, `apply`, `close`). Nothing in the register, the bibliography or any paper was edited. Two statuses are new: `derived-verified` (a recipe over cells of held files reproduces the register value; the recipe is in the new `recipe` column; reported apart, never added to the hashed line) and `judgement` (the register marks the value J or a derivation; not an error, never counted verified).

| Status | After 416r + the 448c/450r reads | After 453r |
|---|---|---|
| hashed-verified | 308 | 323 |
| verified-by-reader | 194 | 194 |
| derived-verified | 0 | 98 |
| judgement | 0 | 75 |
| mismatch | 264 | 195 |
| source-unreachable / not-found / paywalled | 10 / 11 / 0 | 10 / 11 / 0 |
| not-checked | 203 | 84 |

(The 308 and 264 are the figures printed in section 1; 323 and 195 are from the ledger at this commit. Part of the fall in mismatch is the 74 derived rows below.)

**Counts that differ from the brief.** The ledger has 60 held-file rows not checked (49 register rows, 11 pack rows), not 63. The 63 matches the number of rows the note checker marked "judgement (J)" (59 web, 4 local: W1c, W3c, W8a, W8b on SW3), so I read the 63 as those. The register has 72 inputs with a mismatch row now (86 rows), not 138, because the recipes closed 74 rows.

**Step 1, 60 held-file rows.** 15 verified-number (D4d-S5 PDF p. 29, D4e-S5 p. 4, M5b-S24 p. 2, W5c-SW5 p. 3, H2b-SH11 Table 16 row 51, and the 10 pack files: row count and sha256 equal the manifest, checked here; scope is the pack's own consistency, not its content against ONS). 2 derived-verified (D10c-S17: 100 x (1 - 900/1500) = 40; D5a-S13: (7 + 17)/2). 12 judgement. 5 mismatch, each a finding, not a wrong figure by default: D4d-S6 (S6 supports the low 14.4, not the central 18), M8b-S30 (2.3 is on PDF pp. 126, 142, 157; cited pp. 5, 19, 20, 25, 29), M8e-S30 (56.7 = 45.2 + 11.5 from Neidle; S30 gives only the 24.5), W5d-SW5 (S6 prints 52.4 on p. 16; 52.5 is nowhere in the text layer; read the Table 3 image before changing the register), and `source/jst_r6.json`, which is in the pack folder and not in `manifest.json`.

**Step 2, rows "not found in held files".** ST1, ST2, ST4, ST6, SW2 (and H4b-ST1, D4g-S12, M8b-S33) are not held: no copy in `literature/`, `literature/readable/` or `data/`. The reader's not-found stands and there is nothing to search mechanically. T1d reproduces from the reader's own quote: 28% x (40,911 - 12,570) / 40,911 = 19.4 (ASHE median 40,911 in OA-20261219-08; rates and threshold not held), recorded on ST1, ST2, ST4.

**Step 3, judgement.** 75 rows, table for the author in `judgement-rows.md` and `.csv` (outside-range rows first: one). 49 are a reader not-found on a derived value, 10 a reader figure inside the register range, 1 outside.

**Step 4, derived values.** `derived-recipes.csv` has 128 rows. 96 recipes reproduce the register value to its own decimals with every operand a cell of a held file: ETB decile shares and tax per household (45 rows incl. NI with employers' NI allocated by wages and salaries), council tax and business-rates shares, WAS Round 8 Table 2.2 shares, D4a, D4h, T4a to d, JST statistics (mean 4.74, SD 8.22, geometric 4.42, lag-1 0.30, loss years 28.2, 30-year windows 2.18/3.73/7.47, H6a to i), SW7 household shares, T3 pack shares. 31 reproduce but one operand is in no held file (HMRC or OBR figure, or a register judgement parameter such as the Pareto alpha 2.11, the 5% add-on, or the 267,412 threshold): they stay open. 1 does not reproduce: H4a 103.0 / 5,523 = 1.865 against the register 1.87 (the HMRC figure is probably unrounded). Two rules are the agent's inference and are marked so: H2a9 and H2a10 (threshold below the 25th percentile) reproduce with a lognormal through the 25th and 50th, which the note does not state. Not recomputed (no cell-level recipe in the note, or a model fit): D4b, D4c, D9a, D9i, D6b/c/d/e/f/i/j/k/l/n/g, M6b, M6c; they stay open for 454r.

**Step 5, ranking.** `model-specs/parameter-provenance-ranking.csv` could not take the register rows: `build_parameter_provenance.py` fails when the csv has a row that is not a "not evidenced" lever row. The ranking is `mismatch-ranking-453r.csv` (72 inputs; dependence = results folders + lever smoke files + test files that mention the input id or its `lever_row`; a text count, an upper bound). Top: I-D9a, I-D9e, I-D9i (359, mostly a generic lever match), I-D4b (220), I-D4a (135), I-D4c and I-D4d (129). Merging it into the model-specs csv needs a builder change (code); proposed in `project/brief-suggestions.md`.

**Step 6, R06.** The note checker rejects REG-I-M5q-S29: OA-20261219-31 has `in-reply-to` a to-openai correction file, not 447. The reader found "for five years would raise £260 billion" (LSE Business Review, 9 Dec 2020), equal to the register 260, but the row stays not-checked. I did not loosen the rule (friction-log). `note_blob` is blank on the row; the note's git blob is `c442e0a72b`.

**Not done.** Step 7 (the OpenAI reader on R10 and B08, 452r). Remaining not-checked: 84, all web-only reader or note-check results, 45 paper citations, 5 oa-claims; none is a held-file row.

**Rebuild order.** `source_check.py extract` rebuilds the ledger from nothing and would drop this work; after an extract run `source_check_453.py apply`, then `close`, then the 416r note checks.

## 9. 453r step 7: R10, B08 and the corrections

**Rule added.** The note checker accepts a correction or batch note whose `in-reply-to` is 447, 452 or an existing `to-openai` message file, and whose `supersedes` names the earlier note (ruling 2). Type, `verified: unverified`, confidence and the quote, locator, URL and date tests are unchanged. One test per shape in `tests/project/test_source_check_note_header.py`.

**Unified CSVs.** `project/inbox/reader-results/R10.csv` (24 rows) and `B08.csv` (20 rows) are built by `project/tools/source_check_unify.py` from OA-32 and OA-33, with the OA-35 quote corrections (4 R10 rows) and the OA-34 URL corrections (4 B08 rows) applied as superseding notes. Corrections replace only the fields they name.

**R10 (24 rows).** verified-by-reader 3 (M5q-S29, T7d-ST3, H5b-SH9); judgement 1 (M6k-S34); not-checked 14; source-not-found 2; source-unreachable 4. Not-checked reasons: ambiguous reader result (M6e-S21, M6g-S21, M8e-S39, W4e-SW1, T5c-ST7, T5d-ST7); the figure's digits do not occur in the quote (W9b-SW8, T1a-ST1, T1e-ST1, T1a-ST2, T1e-ST2, T5a-ST6); null register central (T1b-ST1, H3f-SH2).
**R06.** `REG-I-M5q-S29` (OA-31): verified-by-reader, the reader's "£260 billion over five years" equals register 260.
**B08 (20 rows).** verified-by-reader 7; mismatch 9 (record differs); source-not-found 2; source-unreachable 2.
**oa-claims (OA-36, prose note, nothing promoted).** CalPERS size: mismatch (reader finds $650.5bn at 30 Jun 2026 and $637.1bn preliminary; the ledger's 600.2 is a 31 Dec 2025 figure not found). CalPERS 10-year: mismatch (8.6% fund return; 8.3% is the policy benchmark). C46: stays verified-by-reader, independently agreed (Norway 122.2%, UAE 209.3%, Singapore 146.4%, Kuwait 161.5%). C48: judgement (no source prints the 3 to 6% and 4 to 8% real ranges). C49: stays not-checked (only a secondary page, Ofgem XLSX unreachable).

**Traps.** None were seeded in R10 or B08 (they exist only in R03), so there is nothing to score.
**Re-read sample** (seeded, 2+ per batch, `notes/R10-reread.csv`, `notes/B08-reread.csv`): R10 T1a-ST1 and T1a-ST2 agree; B08 Dahl1985 and IVSC2022 agree; NorwayRevBudget2020 could not be fetched (robots_disallowed) and was replaced by the next draw. 4 of 4 readable rows agree; re-reads are WebFetch summaries, not stored.

**Final count (990 rows).**
| line | rows |
|---|---|
| hashed (verified-quote + verified-number) | 323 |
| reader (verified-by-reader, apart) | 204 |
| derived-verified (apart) | 98 |
| judgement (apart) | 77 |
| mismatch | 197 |
| source-unreachable / not-found | 6 / 12 |
| open (not-checked) | 73 |

Open: 45 paper citations (step 8, papers listed only); 21 register-source web rows (14 from R10 above, plus D11d-S41, D11d-S42, T5b-ST6, T6k-ST8, T7e-ST3, T7f-ST7, H3g-SH4, each awaiting a reader or the author); 7 web-only oa-claims (ONS household and total net worth, MSCI real estate, Chen 2004, crowding, C44, C49). None is a held-file row. Mismatches go to 454r. Mismatch ranking: `mismatch-ranking-453r.csv`. Items for 454r: 31 operand-not-held recipes, unrecomputed D4b, D4c, D9a, D9i, D6 allocations, M6b, M6c, H4a, and W5d (needs the Table 3 image).

## 10. 455r part 2: R11, B09, the corrections table and the group E table (2026-12-20)

Branch `research/455-second-round`. Notes: OA-20261220-01 (R11), -02 (B09), -03 (corrects the R11 opening count only; no row changes), -04 (O'Sullivan 1998 to unreachable). `project/tools/source_check_unify.py` now builds `reader-results/R11.csv` (35 rows) and `B09.csv` (4 rows); `tests/project/test_source_check_unify_455.py`. Nothing in the register, `references.bib` or a paper was edited.

**The note checker rejects all four notes, so the ledger is unchanged.** `header_problem` accepts an `in-reply-to` of 447, 452 or an existing `to-openai` file. -01 and -02 say `455r`; -03 and -04 name the earlier note. I did not loosen the rule (as for R06 in section 8): all 39 rows stay as they were, and `reader-results/` holds the unified tables. The message file the notes should have named is `project/inbox/to-openai/20261219-08-r11-b09.md`. The fix is either the reader's four headers or a one-line change to `header_problem` (the guru's ruling). Friction-log entry made.

**Provisional result, the header bypassed in a scratch run, nothing written to the ledger** (`r11-b09-check-455r.csv`, one row per R11 and B09 row): R11 1 verified-by-reader (W4e-SW1, on the non-entrepreneur figure 7.4 only), 1 judgement (W9b-SW8: the reader's 0.6 and 2.0 are the register's low and high), 11 source-not-found, 4 source-unreachable, 17 open (5 not opened, 2 ambiguous, 3 where the figures' digits are not in the quote: T1a-ST2, T5a-ST6, T1b-ST1; 7 group E rows where the register has no single value) and 1 flagged below. B09: 2 unreachable, 2 not found. D4g-S12 would read as a mismatch (reader £10.8tn, register 3.6): a unit artefact, because the register value is a ratio to GDP and the bulletin prints none; I hold it as open.

**Counts the reader gave (-03):** R11 13 found, 11 not-found, 9 not-opened or unreachable (5 + 4), 2 ambiguous; 35. Agrees with the table. B09 after -04: 2 unreachable (HM Treasury 2023, O'Sullivan 1998), 2 no record (OECD 2025, Avi-Yonah and Mazzoni 2019); none resolves.

**Re-reads (seeded, 2 or more a group, summaries not stored): `notes/R11-reread.csv`, `notes/B09-reread.csv`.** R11: A W4e, M6g; B T5a, W9b; C D4g, T1d-ST2; D H7b, H7d; E T5b, D11d-S42; plus H3f, H3g and T1b read to complete the group E table. All 13 agree with the reader. For D the ONS dataset page opens and links the XLSX, but the XLSX fetch failed for me too, so no cell was read. B09: Avi-Yonah and Mazzoni agrees (no record); OECD 2025 agrees for the held title, and a record for a different title exists (below).

**Three things the reader did that the checker cannot see.** (1) T1b-ST1, T7e-ST3 and T7f-ST7: the reader read a different page from the one the register cites (see `group-e-455r.md`). (2) W4e-SW1: the 7.4 is one of two subgroups; the other is 20.8. (3) The reader's group F reads (ONS, MSCI, C44) are prose claims, not register rows, and nothing is promoted.

**Group F, for 454r (quantities only).** ONS household net worth £10.8tn preliminary and £10.9tn revised; total economy £13.3tn and £13.5tn: which vintage the register uses is the author's. MSCI US$13.5tn (2025) equals the claim. C44: GPFG NOK 21,268bn; Norway GDP NOK 5,511.3bn (total, OECD survey); 21,268 / 5,511.3 = 3.86, against 3.81 with 5,584.9. Chen 2004: direction only. Crowding (6 and 29 bp): the cited Review of Finance paper does not report them in the abstract; the attribution may be wrong. C49: not found.

**Deliverables.** `bib-corrections-455r.md` (nine entries: held, proposed, evidence, fit; one doubtful fit, Hasen; one that does not fit, Shaviro; Gangl2015b is the held Gangl2015a), `group-e-455r.md` (nine rows), `r11-b09-check-455r.csv`.

**Final count (990 rows).**
| line | as the checker stands (ledger unchanged) | if the header is accepted |
|---|---|---|
| hashed (verified-quote + verified-number) | 323 | 323 |
| reader (verified-by-reader, apart) | 204 | 205 |
| derived-verified (apart) | 98 | 98 |
| judgement (apart) | 77 | 78 |
| mismatch | 197 | 197 |
| source-unreachable | 6 | 6 |
| source-not-found | 12 | 14 |
| open (not-checked) | 73 | 69 |

**Still open for 454r.** Everything in 454r's lists, plus: (1) the provenance header (the reader or the guru); (2) the nine corrections and their fit, in particular Hasen2017 (is a wealth-tax proposal in the cited work?), Shaviro2021 (replace or drop), Gangl2015b (merge into 2015a), the OECD 2025 candidate (author list and date differ between two reads); (3) group E: T1b, T7e, T7f need the cited pages (Deloitte, GOV.UK CGT rates, CAGE 40); H3f mixes two bases; D11d-S41 has no source; T6k's low (34,575) unread; (4) not opened by the reader and still open: Onward (M8e), CAGE 40 (T5c, T5d), Deloitte PDF (T1a-ST1, T1e-ST1, T1d-ST1, H4b), the ONS workbook (H7a to H7d, an attached file would settle it), the Ofgem workbook; (5) the HMRC IHT bands (M6e, M6g) are separate bands that the register's single range does not match.
