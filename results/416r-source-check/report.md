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
- **Arithmetic (OA):** C47: 1,000^(1/300) - 1 = 2.33% a year, not 0.77% (cited at `results/437w-feasibility/statement.md` line 42).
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

**Final count (990 rows), now the ledger's.** The right-hand column of the earlier table is replaced by what the ledger holds after the 455r run (the scratch run had source-not-found 14 and open 69; ruling 2(b) moves D4g-S12 back to open, and the ledger has source-not-found 13).
| line | before 455r (section 9) | ledger now |
|---|---|---|
| hashed (verified-quote + verified-number) | 323 | 323 |
| reader (verified-by-reader, apart) | 204 | 205 |
| derived-verified (apart) | 98 | 98 |
| judgement (apart) | 77 | 78 |
| mismatch | 197 | 197 |
| source-unreachable | 6 | 6 |
| source-not-found | 12 | 13 |
| open (not-checked) | 73 | 70 |

**Still open for 454r.** Everything in 454r's lists, plus: (1) the reader's -03 header says `verified: read-only` (no row depends on it); (2) the nine corrections and their fit, in particular Hasen2017 (is a wealth-tax proposal in the cited work?), Shaviro2021 (replace or drop), Gangl2015b (merge into 2015a), the OECD 2025 candidate (author list and date differ between two reads); (3) group E: T1b, T7e, T7f need the cited pages (Deloitte, GOV.UK CGT rates, CAGE 40); H3f mixes two bases; D11d-S41 has no source; T6k's low (34,575) unread; (4) not opened by the reader and still open: Onward (M8e), CAGE 40 (T5c, T5d), Deloitte PDF (T1a-ST1, T1e-ST1, T1d-ST1, H4b), the ONS workbook (H7a to H7d, an attached file would settle it), the Ofgem workbook; (5) the HMRC IHT bands (M6e, M6g) are separate bands that the register's single range does not match.

## 10. 458r: classification of every open row

Source: `results/416r-source-check/classification-458r.csv` (364 rows: 197 mismatch, 78 judgement, 70 not-checked, 13 source-not-found, 6 source-unreachable), built by `project/tools/source_check_458.py` from the ledger and the held files only. No web page was opened (459r). Nothing in the register, `references.bib` or a paper was edited (460r).

**Retrieval labels** (evidence vocabulary; the status is unchanged; the label is the first word of the ledger evidence): derived 2, extraction-failed 52, found-not-supportive 3, item-absent 5, judgement 5, retrieval-failed 19, source-absent 3. Rows with no label are mismatch or judgement rows.

**Class counts.**

| class | rows |
|---|---|
| locator-error | 49 |
| rounding | 4 |
| definition-or-vintage | 19 |
| derived-value | 85 |
| judgement | 53 |
| substantive | 5 |
| checker-limit | 82 |
| paper-version | 45 |
| retrieval | 22 |

Six classes come from the brief. Three are added because the rows do not fit it: `checker-limit` (the checker missed what the source prints, or has no mapping), `paper-version` (the current paper text is not in the repo, only `papers/legacy`), and `retrieval` (the row is not yet read). Confidence is high, medium or low, and is on every row.

**Routes.**

| route | rows |
|---|---|
| 454r | 23 |
| 457r | 46 |
| 459r | 67 |
| 460r | 51 |
| agent-held | 71 |
| none | 106 |

Route `agent-held` is work for this agent on held files (recipes, mapping fix, re-test). Route `none` is an accepted judgement or an annotation that needs no decision.

### 454r: the author's list (definition, vintage and substantive choices only)

23 rows. Classes: definition-or-vintage 18, substantive 5.

| row | class | choice |
|---|---|---|
| M5m-S28 | definition-or-vintage | author chooses 15 or 16 and the edition of the paper |
| M8a-S31 | definition-or-vintage | author chooses the figure and its scenario |
| M8a-S32 | definition-or-vintage | author chooses static maximum or the 10 |
| M8b-S31 | definition-or-vintage | two sources, two estimates; author chooses |
| M8g-S31 | definition-or-vintage | author chooses horizon; sign convention fits the five-year figure |
| D7d-S43 | definition-or-vintage | author chooses the vintage |
| W1a-SW1 | definition-or-vintage | author states which measure the central 11 is |
| W1b-SW1 | substantive | author states the derivation |
| W5c-SW4 | definition-or-vintage | author chooses the definition of top wealth |
| T1d-ST4 | definition-or-vintage | author chooses the earnings vintage |
| H3f-SH2 | definition-or-vintage | author states the basis |
| BIB-Gangl2015b | substantive | see bib-identity-fit-458r.csv |
| BIB-GarbintiEtAl2026 | definition-or-vintage | see bib-identity-fit-458r.csv |
| BIB-Hasen2017 | substantive | see bib-identity-fit-458r.csv |
| BIB-ICMIF2020 | definition-or-vintage | see bib-identity-fit-458r.csv |
| BIB-ResolutionFoundation2020 | definition-or-vintage | see bib-identity-fit-458r.csv |
| BIB-Shaviro2021 | substantive | see bib-identity-fit-458r.csv |
| BIB-TaxWatch2025 | definition-or-vintage | see bib-identity-fit-458r.csv |
| BIB-UBS2025 | definition-or-vintage | see bib-identity-fit-458r.csv |
| OA-WEB-calpers-size | definition-or-vintage | author chooses the date |
| OA-WEB-calpers-10y | definition-or-vintage | author chooses the horizon and measure |
| OA-C44 | definition-or-vintage | author chooses the GDP vintage |
| OA-C47 | substantive | correct the number; the author owns the statement |

### 457r: files only the author can give

46 rows: 45 paper rows (the current paper text, `paper-version`) and the rows below.

- D11d-S41: author supplies the source or retires the row

### 459r: retrieval another route can settle

67 rows; each needs a page, PDF, workbook or operand that was not read. Classes: derived-value 14, rounding 3, locator-error 20, retrieval 21, checker-limit 8, definition-or-vintage 1.

Row ids: D4b-S1, D4c-S1, D4g-S12, M5e-S26, M5o-S29, M6e-S21, M6g-S21, M6m-S1, M8b-S33, M8e-S39, M8e-S30, W3b-SW2, W4f-SW10, W5d-SW5, T1a-ST1, T1a-ST2, T1b-ST1, T1d-ST1, T1d-ST2, T1e-ST1, T1e-ST2, T2c-ST10, T2e-ST10, T3g-ST12, T3o-ST12, T3p-ST12, T5a-ST6, T5c-ST7, T5d-ST7, T5d-ST6, T5f-ST10, T6m-ST10, T6k-ST8, T6l-ST6, T7e-ST3, T7f-ST7, H4a-ST10, H4b-ST1, H5e-SH9, H7a-SH8, H7b-SH8, H7c-SH8, H7d-SH8, BIB-AviYonahMazzoni2019, BIB-DiasEtAl2025, BIB-EuropeanCommission2026, BIB-Harberger1965, BIB-HMRC2025a, BIB-HMTreasury2023, BIB-JakobsenEtAl2020, BIB-JordaEtAl2019, BIB-KlevenEtAl2024, BIB-LondonoVelezAvilaMahecha2025, BIB-OECD2025, BIB-OSullivan1998, BIB-Shakow1986, BIB-Vickrey1939, BIB-Zelenak2021, BIB-Ross2004, BIB-SaezZucman2022, BIB-LusardiEtAl2011, OA-WEB-ons-hh-net-worth, OA-WEB-ons-total-net-worth, OA-WEB-msci-re, OA-WEB-chen-2004, OA-WEB-crowding, OA-C49.

### 460r: apply without the author

`apply-without-author-458r.csv` (22 rows). Only locator and rounding rows at high confidence, and reader-and-agent-confirmed bibliographic field corrections (a name, a title, an editor, a URL). No definition, vintage or substantive row is in it.

| row | class | ruling |
|---|---|---|
| D4d-S6 | locator-error | attribute the central to S5 p.29 and keep S6 for the low |
| M5p-S29 | locator-error | re-attach the reader's quote to M5p; it supports 500 |
| M8b-S30 | locator-error | correct the locator to PDF p.142 |
| H2a1-SN3 | locator-error | update the SN3 source description to the figures in inputs.md line 395 |
| H2a2-SN3 | locator-error | update the SN3 source description to the figures in inputs.md line 395 |
| H2a3-SN3 | locator-error | update the SN3 source description to the figures in inputs.md line 395 |
| H2a4-SN3 | locator-error | update the SN3 source description to the figures in inputs.md line 395 |
| H2a5-SN3 | locator-error | update the SN3 source description to the figures in inputs.md line 395 |
| H2a6-SN3 | locator-error | update the SN3 source description to the figures in inputs.md line 395 |
| H2a7-SN3 | locator-error | update the SN3 source description to the figures in inputs.md line 395 |
| H2a8-SN3 | locator-error | update the SN3 source description to the figures in inputs.md line 395 |
| H2a9-SN3 | locator-error | update the SN3 source description to the figures in inputs.md line 395 |
| H2a10-SN3 | locator-error | update the SN3 source description to the figures in inputs.md line 395 |
| BIB-BollEtAl2026 | locator-error | apply the correction |
| BIB-FungWright2003 | locator-error | apply the correction |
| BIB-IacononoSmedsvik2024 | locator-error | apply the correction |
| BIB-ResolutionFoundation2026 | locator-error | apply the correction |
| BIB-Simons1938 | locator-error | apply the correction |
| BIB-WeylZhang2022 | locator-error | apply the correction |
| BIB-Wilson1980 | locator-error | apply the correction |
| BIB-McKinseyGWW2026 | locator-error | apply the correction |
| BIB-VDem2026 | locator-error | apply the correction |

### Bibliographic identity apart from claim fit

`bib-identity-fit-458r.csv` has 45 keys (the nine corrected entries are among them) with two verdicts: which publication the record identifies, then whether that publication supports the citing sentence. Claim fit is `unchecked` where the work or the sentence was not read; this table never calls an unread work a fit.

- **Hasen2017**: identity is wrong (the entry is Richard Hasen's *Plutocrats United*); the held PDF is David Hasen's *Accretion-Based Progressive Wealth Taxation*, Florida Tax Review 20 (2017), and the papers' sentences describe it, so claim fit is yes for that article. This replaces the 455r verdict 'doubtful'.
- **Shaviro2021**: no such Shaviro article; the title is Zelenak (1993). Identity fails and the sentence does not fit.
- **Weisbach2000**: same work as 'A Partial Mark-to-Market Tax System', 53 Tax L. Rev. 95 (1999); the title fits.
- **Zelenak2021**: the same article, volume 172, pp.1965-1972; fit in kind, the recommendation unchecked (paywall).

### Group E (T1b, T7e, T7f, H3f, D11d-S41, T6k, H3g)

| row | class | route | what settles it |
|---|---|---|---|
| T1b-ST1 | retrieval | 459r | read the cited page |
| T7e-ST3 | retrieval | 459r | read the cited page |
| T7f-ST7 | retrieval | 459r | read the cited page |
| H3f-SH2 | definition-or-vintage | 454r | author states the basis |
| D11d-S41 | retrieval | 457r | author supplies the source or retires the row |
| T6k-ST8 | checker-limit | 459r | read the low |
| H3g-SH4 | checker-limit | none | annotation only |

The tables hold the classes as proposals. A guru ruling on a row is the ruling; nothing here is applied.

## 11. 462r: R12 ingested; routes refreshed

R12 is the third reader round (notes OA-20261220-08 to -11; -11 corrects -08 for T1b-ST1 and T7f-ST7). It is unified in `project/inbox/reader-results/R12.csv` (43 register rows) and `B12.csv` (18 bibliography entries), run through the note checker (header rule widened in S1, tests in `tests/project/test_source_check_note_header.py`), and written to the ledger; the six R12-C claim rows are written by `source_check_462.py claims` (a prose note, nothing promoted). No web page was opened. Nothing in the register, `references.bib` or the papers was edited (460r).

**Ledger after R12 (990 rows, recomputed by `source_check.py report` and by `source_check_462.py build`).**

| line | rows |
|---|---|
| hashed (verified-quote + verified-number) | 323 |
| reader (verified-by-reader, apart) | 208 |
| derived-verified (apart) | 98 |
| judgement (apart) | 85 |
| mismatch | 180 |
| source-unreachable / source-not-found | 2 / 20 |
| not-checked | 74 |

Before R12 (section 9, 453r): hashed 323, reader 204, derived-verified 98, judgement 77, mismatch 197, unreachable 6, not-found 12, not-checked 73.

**What R12 did to its rows.** Register rows (R12-A, 43): judgement 7, mismatch 2, not-checked 20, source-not-found 13, source-unreachable 1. Bibliography entries (R12-B, 18): mismatch 11, not-checked 3, source-not-found 2, source-unreachable 1, verified-by-reader 1. R12-C (6 claim rows): verified-by-reader 2 (ONS household net worth 10.8tn in 2025; MSCI market size 13.5tn, which the row claims, though the batch asked for a return series), source-not-found 3 (ONS all-sector total, Chen coefficient, crowding pair), not-checked 1 (Ofgem, not opened).

**The 67 rows of route 459r.** None is left on 459r. Outcome of each:

| outcome | rows |
|---|---|
| confirmed (identifier correction, 460r applies) | 8 |
| confirmed (no further action; evidence recorded) | 21 |
| settled (status left the open set) | 3 |
| still open, a public page (no author file) | 7 |
| still open, route 457r (a file only the author has) | 28 |

**Open rows after R12 (361).** Classes: checker-limit 76, definition-or-vintage 18, derived-value 85, judgement 62, locator-error 44, paper-version 45, retrieval 23, rounding 3, substantive 5. Routes: 457r 74, 460r 60, agent-held 71, none 156.
The 23 rows the author ruled in `rulings-454r.md` are marked `ruled-454r` and their route is `none`; R12 touched none of them (T1d-ST1 and T1d-ST2 share the input of the ruled T1d-ST4 and agree with its recompute: the pages print rates, not a combined burden). So no new evidence on a ruled row, and no new question for the author.

### 454r

Nothing. All 23 author choices are ruled; R12 raises none.

### 457r: files only the author can give

28 rows from R12 (register, bibliography and claim rows), plus the 45 paper rows (the current paper text) and D11d-S41 (the register records no source).

| row | exact file (the cited source) | why |
|---|---|---|
| D4g-S12 | ONS, National balance sheet and capital stock, preliminary estimates, 2026 (household net worth £10.8tn, 2025) <https:// | the reader confirmed the numerator (10.8tn, R12-C verified); the ratio needs the ONS GDP denominator and its vintage, which no held file has |
| M5o-S29 | Advani, Chamberlain, Summers, LSE Business Review post reporting the Wealth Tax Commission Final Report (Dec 2020); prop | the LSE summary prints the totals (£260bn over five years, £80bn at £2m) but not the 5% rate; the design table behind S29 is not in what the reader could open |
| M6e-S21 | HMRC, Inheritance Tax liabilities statistics commentary, 2023-24 (estates by size band) <https://www.gov.uk/government/s | the source prints separate estate bands (19% for £1.5m to £2m; 23% and 18% above £7.5m); the register's single figure needs the estate counts by band, a statistics table no reader has opened |
| M6g-S21 | HMRC, Inheritance Tax liabilities statistics commentary, 2023-24 (estates by size band) <https://www.gov.uk/government/s | the source prints separate estate bands (19% for £1.5m to £2m; 23% and 18% above £7.5m); the register's single figure needs the estate counts by band, a statistics table no reader has opened |
| M6m-S1 | ONS, Household total wealth in Great Britain, Round 8 tables (Tables 2.1, 2.2, 2.5, 2.6, 2.9), published 24 Jan 2025 <ht | the ONS landing page prints no receipts-to-wealth ratio; the ratio is derived from tables not opened (operand not in a held file) |
| M8e-S39 | Onward, Leunig (2024), proposal for a proportional property tax with Fairer Share (17 Aug 2024, modified 11 June 2025);  | neither the Onward report nor the IFS Green Budget prints the combined receipts total 56.7; it is derived from receipts tables not held |
| M8e-S30 | Institute for Fiscal Studies, Options for tax increases, Green Budget 2025 (Oct 2025), pp. 5, 19-20, 25, 29 (first 100,0 | neither the Onward report nor the IFS Green Budget prints the combined receipts total 56.7; it is derived from receipts tables not held |
| W3b-SW2 | Fagereng, Holm, Moll, Natvik (2019), Saving behavior across the wealth distribution: the importance of capital gains, NB | the NBER WP 26588 PDF returned an internal error to the R12 reader; R11 read the abstract only |
| W5d-SW5 | Advani, Summers, Tarrant (2025), Measuring top wealth shares in the UK, https://arunadvani.com/papers/AdvaniSummersTarra | S6 p.16 prints 52.4 (income-yielding wealth); 52.5 for total wealth is in the Table 3 image no reader can read |
| T3g-ST12 | OBR, Economic and fiscal outlook October 2026, Tables A.3 (GDP) and A.5 (receipts), read through `results/current-system | OBR October 2026 supplementary Tables A.3 and A.5 (workbook) not opened by the reader; the recipe's operand is not in a held file |
| T3o-ST12 | OBR, Economic and fiscal outlook October 2026, Tables A.3 (GDP) and A.5 (receipts), read through `results/current-system | OBR October 2026 supplementary Tables A.3 and A.5 (workbook) not opened by the reader; the recipe's operand is not in a held file |
| T3p-ST12 | OBR, Economic and fiscal outlook October 2026, Tables A.3 (GDP) and A.5 (receipts), read through `results/current-system | OBR October 2026 supplementary Tables A.3 and A.5 (workbook) not opened by the reader; the recipe's operand is not in a held file |
| T5c-ST7 | Advani, Lonsdale, Summers (2024), CAGE Policy Briefing 40, Warwick, https://warwick.ac.uk/fac/soc/economics/research/cen | CAGE Policy Briefing 40 pp.5 and 10 to 13 opened; the no-gain-in-ten-years measure is not on them; the briefing's table or PDF is needed |
| T5d-ST7 | Advani, Lonsdale, Summers (2024), CAGE Policy Briefing 40, Warwick, https://warwick.ac.uk/fac/soc/economics/research/cen | CAGE Policy Briefing 40 pp.5 and 10 to 13 opened; the no-gain-in-ten-years measure is not on them; the briefing's table or PDF is needed |
| T6k-ST8 | HMRC, Annual savings statistics commentary, September 2026 | HMRC Annual Savings Statistics, September 2026: the tables were not opened; the low 34,575 is unread |
| H7a-SH8 | ONS (22 Oct 2020), Household income, spending and wealth, Great Britain: April 2016 to March 2018 | the ONS cross-tabulation is in an XLSX workbook; R11 and R12 readers opened only the landing and article pages |
| H7b-SH8 | ONS (22 Oct 2020), Household income, spending and wealth, Great Britain: April 2016 to March 2018 | the ONS cross-tabulation is in an XLSX workbook; R11 and R12 readers opened only the landing and article pages |
| H7c-SH8 | ONS (22 Oct 2020), Household income, spending and wealth, Great Britain: April 2016 to March 2018 | the ONS cross-tabulation is in an XLSX workbook; R11 and R12 readers opened only the landing and article pages |
| H7d-SH8 | ONS (22 Oct 2020), Household income, spending and wealth, Great Britain: April 2016 to March 2018 | the ONS cross-tabulation is in an XLSX workbook; R11 and R12 readers opened only the landing and article pages |
| BIB-AviYonahMazzoni2019 | no doi or url | no record in R11 or R12; the held entry's author supplies the article or its record |
| BIB-Harberger1965 | no doi or url | no catalogue record in R11 or R12 for the chapter; the container and the pages 110 to 144 need the author's copy of the book |
| BIB-HMTreasury2023 | https://www.gov.uk/government/statistics/public-sector-finances-supplementary-tables-2022-to-2023 | the GOV.UK statistics page did not open in R11 or R12; the supplementary tables file is needed |
| BIB-OSullivan1998 | doi:10.1080/13571519884476 | R12 did not open the DOI or the record; the record found elsewhere carries another title; the author's copy settles it |
| BIB-Zelenak2021 | https://www.taxnotes.com/featured-analysis/deductibility-capital-losses-mark-market-regime/2021/09/17/78332 | Tax Notes, paywalled; the recommendation against refunds needs the author's copy |
| OA-WEB-ons-total-net-worth | ONS national balance sheet 2025 <https://www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/bulletins/nationalbala | the ONS first-estimate and latest-revised all-sector tables were not retrieved (workbooks) |
| OA-WEB-chen-2004 | Chen et al. (2004) Does Fund Size Erode Mutual Fund Performance? AER <https://pubs.aeaweb.org/doi/abs/10.1257/0002828043 | the full AER article (regression table) was not retrieved; the author's copy is needed |
| OA-WEB-crowding | International mutual fund crowding study, Review of Finance 24(3) 677 <https://academic.oup.com/rof/article/24/3/677/554 | the Review of Finance article (or a 2024 JBF paper) with the 6 and 29 bp was not located; the author names the paper or supplies it |
| OA-C49 | results/437w-feasibility/claims-ledger.csv (from OA-20261217-05, -06) | the Ofgem RIIO-2 regulatory performance workbook (XLSX) was not opened by R11, R12 or this agent |

### A public page, no author file

7 rows name a public page the readers did not open or opened beside the right one. They need a reader, or nothing; that is for the guru and the author to decide from this list (a fourth round is not started here).

| row | page | why |
|---|---|---|
| T1e-ST2 | gov.uk, Income Tax rates and Personal Allowances, https://www.gov.uk/income-tax-rates | the reader opened a neighbouring GOV.UK page; the rate or rule is on another GOV.UK page, which is public |
| T5a-ST6 | HMRC, Capital Gains Tax statistics commentary, 2024 to 2025 (holding periods 2023-24) | the reader did not open the HMRC CGT statistics commentary (a public HTML page) |
| T5d-ST6 | HMRC, Capital Gains Tax statistics commentary, 2024 to 2025 (holding periods 2023-24) | the reader did not open the HMRC CGT statistics commentary (a public HTML page) |
| T6l-ST6 | HMRC, Capital Gains Tax statistics commentary, 2024 to 2025 (holding periods 2023-24) | the reader did not open the HMRC CGT statistics commentary (a public HTML page) |
| T7e-ST3 | gov.uk, Capital Gains Tax rates and allowances, https://www.gov.uk/capital-gains-tax/rates | the reader opened a neighbouring GOV.UK page; the rate or rule is on another GOV.UK page, which is public |
| H5e-SH9 | Groom and Maddison, Non-identical quadruplets: four new estimates of the elasticity of marginal utility for the UK, Gran | the reader did not open the Groom and Maddison working paper (public PDF) |
| BIB-OECD2025 | https://www.oecd.org/en/publications/taxing-capital-gains_5f4b6a8d-en.html | the reader did not open the OECD record; OECD Taxation Working Paper No. 72 (doi 10.1787/9e33bd2b-en) exists under another title |

### 460r: apply without the author

`apply-without-author-458r.csv` is now a two-part table (column `part`): 22 rows from 458r and 8 from 462r, the identifier corrections in `bib-corrections-462r.md` (Jakobsen, Jorda, Kleven, Shakow, Vickrey, Ross, Saez and Zucman, Lusardi). Dias, European Commission 2026 (two volumes) and the other confirmed bibliography rows go to 460r without the apply flag.


## 12. 460r: the rulings applied (2026-12-21)

Branch `research/460-remainder`. Tool `project/tools/source_check_460.py` (idempotent, tags every ledger row it touches with `[460r]`); test `tests/project/test_source_check_460.py`. The 30-row apply table was applied on the go-ahead "do brief 460r".

### What was applied

| Step | Result |
|---|---|
| 1. Apply table (30 rows) | D4d-S6 attributes only the low 14.4 (S5 p. 29 carries the 18.0); M5p-S29 re-attached to the reader's quote; M8b-S30 locator PDF p. 142 (hashed); H2a1 to H2a10-SN3: the SN3 description (`inputs-added/hh2.md`, rows I-D4b, I-D4c and the cross-check line) now reads 52.4%, 1.78 x W_min, 91.5%, 46.4% mean; the 10 rows check against the register (`check_internal` now compares the text, so a stale SN3 is flagged again); 9 bib field corrections; 8 identifier corrections |
| 2. Rulings, 13 of 14 register rows | M5m 15/15/16; M8a 8/10/12 labelled, 10 a midpoint marker; M8b 2.0/2.3/2.3, S33 no longer cited; M8g both horizons labelled; D7d 96.6/101.5/101.5 (S43 rewritten to the HMRC bulletin, BDO 100.4 named as the earlier vintage); W1a 11/11/18 labelled; W1b 4.5 labelled derived, low confidence; W5c 16.5/16.5/18.0, 23 as stress case; T1d central 19.66 (recipe in the row: 811.20 x 52 = 42,182.40; tax 5,922.48; NICs 2,368.99; total 8,291.47). **H3f held**, not applied (ruling's figures are original income). Statement and claims ledger: C44 range 3.81 to 3.86 naming 5,584.944bn and 5,511.3bn; C47 2.33; CalPERS 650.5 and both ten-year figures labelled |
| 3. Bibliography | Gangl2015b merged into Gangl2015a (internal.json repointed, flag 10 closed); Weisbach2000, GarbintiEtAl2026 (2023), Hasen2017 and Shaviro2021 (replaced by the real works, old keys kept), ICMIF2020, ResolutionFoundation2020 (2021), TaxWatch2025 (2024 edition), UBS2025 (2026 report); DiasEtAl2025 arXiv 2511.01823 (authors still to compare); EuropeanCommission2026 names Volume 2; Londono 2025 stands; HMRC2025a found. Key-to-record map and paper uses: `bib-460r-map.md` |
| 4. Agent-held rows | Checker mapping fix: FAL and GOVA were missing from the paper map; 45 citation rows re-checked (38 found, 7 not: 2 where the bib year now follows the ruling and the old paper carries the old year, 5 organisation or name-form citations, kept as checker limit). Re-tests on held files: M5a-S24 hashed (p. 2); M5c-S24 derived-verified (200 to 250, midpoint 225); D6f/D6m/D6n-S23 labelled derived allocation (J) from S1, S23 is bulletin context only; D9e-S2 labelled (S2 prints the 1,915bn and 2,061bn aggregates, not the share); D10a-S16 (nearest cell -30.45) and D10b-S16 and M8d-S38 re-tested on the full text, figure absent; rounding row OA-REPO-share-b-B145-z0.2: the stored cell is 15.4, the note's 15.5 is the error. Rows whose recipe reproduces but whose operand is a register-note figure stay as 453r left them. No web page opened |
| 5. Consistency | Each ruled row is in the register, the provenance csv and the ledger (tested); `inputs.json` and the display file are regenerated; the output fixture was regenerated because `inputs.json` changed |

### Final count (ledger, 989 rows)

Hashed 374 (verified-quote 299, verified-number 75); verified-by-reader 244; derived-verified 99; judgement 91; mismatch 132; source-not-found 19; source-unreachable 2; not-checked 28. Three rows differ from 990: BIB-Gangl2015b merged (removed), and CIT-Gangl2015b__POL renamed. Open rows (mismatch, judgement, not-checked, not-found, unreachable) are 272, from 361 before; the 457r parked rows and the route-none rows are untouched.

### Model briefs to re-run

None to re-run, but one legacy digest to recapture. Intersecting the changed ids with the ids named in code: only **I-T1d** is read (`burden.m11` into OH1b2, a constant per schedule, now 19.66 not 19.4); the tests compare m11 with the register central and pass. The legacy digest (113c) moves in the `burden` group only, because OH1b2 reads I-T1d; recaptured on the author's word, 2026-12-21. I-D4d, I-D7d, I-W5c and I-M5p appear in code only as provenance strings or with unchanged values. I-M5m, I-M8a, I-M8b, I-M8g, I-W1a, I-W1b, I-D4b, I-D4c, I-H2a* and I-H3f are reference rows only.

### Notes for the guru

- `model-specs/inputs-added/tax.md` and `wealth.md` still hold the old staged rows (first occurrence of a code wins in the provenance build; `inputs.md` is first). Not edited.
- The keys KlevenEtAl2024 (now 2020), Weisbach2000 (1999), GarbintiEtAl2026 (2023), Shaviro2021 and Hasen2017 no longer match their record; rename when the papers are rebuilt.
- The paper-citation rows of changed keys were not re-run except the 45 FAL/GOVA rows; a full run will show the old papers against the new years.
- Open point 3 (H3f) still needs the author.

### Step 6: text for `project/agents/agent-research.md` (the guru writes the file)

Ten rules from section 7 stand as proposed, and four are added from OA-20261220-05:

11. Three limits are reported apart: access (the agent could not retrieve the source), evidence (the agent could not establish that the source supports the claim), authority (the agent cannot decide what WDT should assert). "Could not access" is a statement about one retrieval attempt, not about the source or the claim.
12. Bibliographic identity is established (the record is the work the entry names) before claim fit is judged.
13. A failed retrieval carries one label: `source-absent`, `retrieval-failed`, `extraction-failed`, `item-absent`, `found-not-supportive`, `judgement` or `derived`.
14. SN3 and any source description that quotes a register value are regenerated from the register (rule 10, now with a check: `check_internal` compares the text with the register).

## 13. 474r: R13 ingested; H3f

Tool `project/tools/source_check_474.py` (idempotent, tag `[474r]`, CRLF kept); reader note OA-20261220-16; no web page opened for the ledger rows. Seven rows updated:

| row | result |
|---|---|
| T5a-ST6 | verified-by-reader: the four bands match the register's; 2.5 and 12.5 to 17.5 are the register's own midpoints |
| T7e-ST3 | verified-by-reader; locator error: the rule is on gov.uk/tax-sell-home, not the CGT rates page |
| T5d-ST6, T6l-ST6 | source-not-found on the HMRC commentary, labelled item-absent; routed to `source-hunt-474r.md` (T6l may be a real gap, as the register says) |
| H5e-SH9 | mismatch, labelled found-not-supportive: only the pooled 1.5 on the page, no Frisch coefficient; 1.553 neither confirmed nor contradicted |
| T1e-ST2 | judgement, labelled definition-or-vintage: the row means both schedules (dividends 10.75, 35.75, 39.35; savings and other 40, 45); every number is on the page; one row carries two schedules and omits savings at 20% |
| BIB-OECD2025 | verified-by-reader; `references.bib` corrected: Hourani and Perret, Taxing capital gains: Country experiences and challenges, OECD Taxation Working Papers No. 72, 2025, DOI 10.1787/9e33bd2b-en (key kept; the guru approves; the two paper rows CIT-OECD2025__LRB and __WFR cite the old title) |

Count (989 rows): hashed 374; verified-by-reader 247; derived-verified 99; judgement 92; mismatch 133; source-not-found 19; source-unreachable 2; not-checked 23. Open rows 269 (from 272).

### H3f: what is wrong and the best fix

I re-read the ONS Main points page (WebFetch summary, not hashed). All six figures are published, each for one measure: mean equivalised original income £9,600 (poorest fifth) and £116,600 (richest); disposable £15,200 and £85,600; final £25,700 and £85,100. The register row already holds the disposable pair and the original 116,600, so the author does not need to supply new figures, and 460r was right not to write 9,600 and 116,600 as the disposable pair. The fault is the row: its three cells mix measures (low poorest disposable, central richest disposable, high richest original), so nothing compares to a reader's quote.

Recommended fix (needs the author's yes, because it adds an id): replace I-H3f by two rows, I-H3f1 poorest fifth (low 9,600 original, central 15,200 disposable, high 25,700 final) and I-H3f2 richest fifth (low 85,100 final, central 85,600 disposable, high 116,600 original), each cell labelled by measure, central always disposable. It uses only published numbers, no model brief reads the row, and each cell then matches one quote. The cheaper alternative is to keep one row with the disposable pair only (low 15,200, high 85,600, central empty) and drop the original and final figures; it loses information. Not applied.

## 14. 476r: the H3f split and the T6l gap

Tool `project/tools/source_check_476.py` (idempotent, tag `[476r]`, CRLF kept); no web page opened by the tool.

- **I-H3f split (author: agreed).** I-H3f1, poorest fifth: low 9,600 original, central 15,200 disposable, high 25,700 final. I-H3f2, richest fifth: low 85,100 final, central 85,600 disposable, high 116,600 original. Each row says in its notes that the three cells are three measures and that central is always disposable. The figures were re-read on the ONS Main points page (WebFetch summary on 2026-12-21; the page cannot be fetched from the shell), so the ledger rows REG-I-H3f1-SH2 and REG-I-H3f2-SH2 are `verified-by-reader`, not hashed. The hold of 460r and 474r is lifted.
- **No model brief reads it.** The grep of `model/` and `tests/` finds I-H3f only in the pack builder's dynamic ids, which are I-H3k to I-H3t, never I-H3f; `project/coverage-crosswalk.md` already said "not read by the model code" and now names both rows. The legacy digest test passes unchanged.
- **Files that moved.** `model-specs/inputs.md`, `data/input-register/inputs.json` (375 to 376 inputs), `inputs-display.yml`, `parameter-provenance-curated.csv`, `project/coverage-crosswalk.md`, the ledger, the output fixture `tests/model/data/fixtures/outputs.fixture.json` (recaptured), and `project/restructure/move-tripwire-baseline.json` (re-baselined: the inputs hash only; the legacy digest hash and the evaluation hashes are unchanged). The generated provenance csv and md are not committed (AGENTS.md, 407c); the workflow regenerates them after the merge. 460r committed them by mistake; the content was the generator's output, so nothing is wrong, only the rule was missed.
- **Tests adjusted.** `test_build_inputs.py` counts 376; the 458 and 460 tests accept the 476r tag and the split; `source_check_unify.py` maps the reader rows that name I-H3f to I-H3f1 for the judgement flag.
- **T6l is a gap (author).** The label `source-not-found` stays on REG-I-T6l-ST6; the register notes now say: "Gap (author, 476r): business relief is an inheritance-tax relief, so no CGT publication carries this figure; not to be chased again". `source-hunt-474r.md` row I-T6l is closed by this; no reader batch.
- **Count (ledger 990 rows, one row became two):** hashed 374; verified-by-reader 249; derived-verified 99; judgement 92; mismatch 133; source-not-found 19; source-unreachable 2; not-checked 22. Open rows 268 (from 269).
