# 442c S1: the change list for run 11 (read only)

Agent 6, 2026-12-20, branch `code/442c-run11`, main at efbd0ec2. Manual mode. Nothing here is run; no model change; no register or ledger row. Sources read: the brief, `results/415c-run10/{design,report}.md`, `results/416r-source-check/report.md`, `results/427c-pre-run-10/report.md` (427c), `project/decisions.md` (retirement lines of 434c to 456c), `project/coverage-gaps.md`, the friction log, the drivers named in the context column, and `git log 6e4012cb..main` for every path under `model/`, `data/` and the ledger.

## 0. What the read found (for the guru before anything else)

1. **On main, run 11's inputs are run 10's inputs.** Run 10's coarse run was at commit 6e4012cb (2026-12-18). Since then the only changes under `model/` are: three levers that are off by default and equal main byte for byte when off (443c `retired_share`, 446c `assessment_window`, 450c and 456c rule switches), 435c's `line_anchor: raise` (labelled, off), and 449c's scaled I1 tolerance ("no number moves": 436c base 0 of 162 fields differ). `data/input-register`, `data/country-packs` and the ledger moved only by added rows (N35 to N44). So the paired comparison on the base grid is expected to be zero everywhere, and the first S2 check ("new inputs off reproduces run 10 to the digit") is the whole result for the base.
2. **Item 1 of the brief (refreshed receipts pack) is already done.** `receipts.csv` has all 16 lines at 2025-26 `outturn` (404c S1, PR 200, merged 2026-12-14, before run 10). The brief's "March 2023 forecast" text is stale. **Item 2** (212/2, 184/0) is done: 427c item 1 measured them with the lien off (neutral cell) and re-based on 433c's lien-on cells; run 10 ran on that base. **Item 3** (range check on `n_one`, dead levers) is done in 427c. **Item 5** has three live rows, none of which can move a run 11 number: see section 2.
3. **What run 11 actually adds** is therefore: the labelled arms (15-phase calendar R4, the windows, the block, the incidence cases, the chambers), the reporting requirements R1 to R3, the tidy export R2, the evidence register, and the ledger counts. The inputs refresh is "none found that moves a number"; the report should say that plainly, with 416r's counts.
4. **Three studies ran in another context than the reference context** (section 3): 434c, 444c and 445c (and 448c, which inherits 444c) use the household arm's headline point cell (unreactive council), a receipts-level scale solved per council shape and no fund, not arm C (proactive council lag 1, tranche N1, lien, fund return 4.74). The brief says such a study is rerun there or labelled. I propose labelling (question Q4).

## 1. Decisions needed (stop here)

| # | Question | My recommendation |
|---|---|---|
| Q1 | Rerun the whole base grid (arms G, U, C, W, L, T, R, K, Z, P1, P2: 2,004 cell-seeds, about 30 runner-hours, four parts of about 105 min, 7.5 h wall) with the new extractions, or reuse run 10's stored base and rerun only a digit-identity subset plus the new arms? | **Rerun it.** R2 needs one typed row per cell-seed with the paired run 10 value; R3 needs the fund at years 30, 50 and the peak, which run 10 did not store (it stored years 100, 200, 300); the cost equals run 10's. If you prefer the cheaper path: arm C only (60 cell-seeds, 53 min) plus the digit-identity subset, and run 10's other arms carried as "not rerun, identical by test". |
| Q2 | Arm B (x 125, 150) stays dropped (guru 2026-12-18); P1/P2 two-phase arms: rerun as run 10 did (P2 cells from `p2_cells.json`, no new selection)? | Yes: same cells, no new selection rule. |
| Q3 | The windows arm (item 10): the arm set and size. | 12 arms (A0; n2, n3, n5, n7 sync; even, short, long stagger; the premium d 2, phi1 0.5 on n3 sync, n5 sync, even stagger, long stagger, labelled and never recommended) at 15 phases, pace x 34, situations a and b, fund returns 3.5, 4.74, 5.5, three seeds, 1,000 paths: 216 cell-seeds, about 4 runner-hours. Add paces 10 and 70 at 4.74 only (144 more, 2.6 h) if you want the pace read. The crash shapes are **not** repeated (446c's stress stage stands, one seed, labelled). |
| Q4 | Context of 434c, 444c, 445c, 448c (and 443c's lever). | **Label, do not rerun.** They are the block and chamber reports of record in their own context (council shape, level 8%, x 34, rho 0.4 and 1); a rerun in arm C's context would mean a new capture and a new scale solve (434c's solved scales are not in the repo), which is a study, not a confirmation. Run 11 carries their headlines as a table with the context printed. |
| Q5 | R4: the 15-phase arm. | Arm C, 10 paces, situations a and b, fund returns 3.5, 4.74 and 5.5, three seeds: 180 cell-seeds at 15 phases (about 1.5 times the cost of a 10-phase cell: 47 s against 31 s in 446c's timing, 2.4 GB against 1.8 GB) = 4 runner-hours; plus 120 cell-seeds of arm C at 10 phases for returns 3.5 and 5.5 (run 10 has 4.74 at every pace, and 3.5 and 5.5 only at x 20 and 50) = 1.8 runner-hours. Total about 6 runner-hours; the unreactive arm U is not included (its breach is not return-sensitive in the same way): say if you want it (+60 cell-seeds). |
| Q6 | The late cap (456c G2). | Not in run 11 (the author has not said yes). |
| Q7 | R1: what can be reported. | See section 4: the model has 14 wealth lines, not payers; percentiles are across lines weighted by adults and across paths; the within-line spread is not in the model. A limit to print, not a model change. |
| Q8 | `burden.m12` realisation convention and the welfare scripts' `ext.uplift`. | Neither enters a run 11 number (section 2). Leave both flagged; no fix in run 11. |

## 2. The brief's list, item by item

| # | Item | State on main | Run 11 action | Effect on a headline |
|---|---|---|---|---|
| 1 | Refreshed receipts pack | done: 16 of 16 lines 2025-26 outturn (404c, PR 200) | none; the report prints the vintage and the factor N1 | none (run 10 used it) |
| 2 | 268c counts | done (427c: 212/2, 184/0 with the lien off; lien-on base cells are the reference) | none; S2's digit check reproduces both | none |
| 3 | Cited external inputs (416r) | 416r report read: 308 hashed-verified, 194 by reader, 264 mismatch (138 register rows; 124 derived-value, 32 real), 10 unreachable, 11 not found, 203 not checked. **No external value was shown wrong for a model input**; 32 real register mismatches go to the author's judgement and 454r (rulings recorded); 454r changes `I-T1d` only | none applied (start rule: run 11 uses inputs as they stand; conformed sources are run 12). The report prints the ledger counts at run time and the table of inputs not hashed-verified, marking `I-T1d` as ruled and not applied | none known; the table says which headline each can move |
| 4 | Source audit's corrections | 417c and 418c follow run 11; no correction is queued that changes a lever key or default | none | none |
| 5a | `ext.uplift` (welfare scripts) | real fault, kept out of the model (427c item 6: closing basis 68.0 against 69.5 at phi 0.25); old papers are not updated | none | none: no run 11 cell reads it |
| 5b | `burden.m12` realisation convention | a modelling choice, flagged (427c); if the rule should be pro rata the M12 deferral uplift reads high | none | none: M12 is not in run 10's vector |
| 5c | Household closure tolerance (397c) | done: relative 1e-8 (392c, `core/household.py` line 87); 449c's I1 fix | none | none |
| 5d | `replacement.check()` range check | done (427c, `n_one`) | none | none |
| 5e | scipy pin on the runner | the default `pins` of `study-reusable.yml` has no scipy; the caller template was fixed in 2026-12-17 (friction log); drivers that import scipy pass `pins` | the run 11 workflow uses the template's pins; check in `[dry]` | none |
| 6 | Route split as a range (440c); death-phase sensitivity (441c) | both retired; 440c stands as a sensitivity | carried as report rows (section 3); 441c: base stays 10 phases; M1a quoted as means | none |
| 7 | Fund target | 450c, 456c retired: plain gate, uncapped fund the reference | the uncapped fund and plain gate are the base; no cap arm | none |
| 8 | The block as a headline | 443c, 444c retired; 449c tolerance | table from 444c's report of record, context printed (Q4) | n/a (labelled) |
| 9 | The chambers | 445c retired; idealised | table, labelled idealised, "definition differs from 444c's" | n/a (labelled) |
| 10 | Assessment windows | 446c retired; lever on main, off equals main | the arm of Q3 | none on the base |
| 11 | Nine taxes, incidence | 448c (PR 261) | table: year 30 -0.7 to +0.2, year 100 0.0 to +1.1 (a, rho 1); sensitivity row, not a base change; 448c's report is the source | none |
| 12 | Source status | 454r rulings change `I-T1d` only | print counts and the table | none |
| 13 | Coverage check | `project/coverage-gaps.md` has no row for 443c, 446c, 448c, 449c, 450c, 456c, 451c, 457r, 460r, 461c, 462r | I do not edit the guru's file; proposed rows are listed in section 6 | none |

## 3. The evidence-integration register (guru's columns; context printed)

Evidence status is the study's own (verified = reproduced from stored data on main; reader-supplied = an outside reader or source; unresolved = open in the study). "Approves" is the guru unless stated. Context = arm / levy / lien / fund return / situation / pace (read from the driver's docstring, S1 only).

| study | finding | evidence | changes | headline | baseline action | context | approves |
|---|---|---|---|---|---|---|---|
| 416r | counts 308 / 194 / 264 mismatch; checker caught 13 of 20 canaries; 32 real register mismatches | verified (hashed) and reader-supplied, apart | nothing applied | all (provenance) | report only | n/a | author (rulings 454r) |
| 434c | the household arm's block machinery; provisional until the receipts and fund mix is calibrated | verified (code) | interpretation | block | report only | headline point cell, unreactive council, lien on, no fund, receipts level by scale | guru |
| 435c | with a fund, the fund carries the nine and its return decides (4.74 and above holds); breach rising with growth is a late-horizon event; growth trusted to W 3 | verified | interpretation | fund size, the nine | report only; ledger N35 labels the range | run 10 arms C and W (proactive council, N1, lien) | guru |
| 436c | fund rules map: uncapped fund at the identity at x 34, 70; caps spend the fund and breach; the gate keeps promises by waiting | verified | none | fund size | include as the reference ("uncapped", plain gate) | proactive council lag 1, N1, lien, 4.74/3.5/5.5, a and b, x 10, 34, 70 | guru |
| 437w | the forgiving region is forgiving about failure, bounded by time; breach by year 100 at most 2.6% in any cell | verified (54-claim ledger) | reporting | all four | refreshed from run 11, provisional | n/a (statement) | guru |
| 440c | route split: year 1 to 30 tax 4.1 to 5.1% of GDP (a), 5.9 to 7.1 (b); the nine's year moves 22 years in a at x 34; breach at most 0.1% | verified | none | fund, block, Rich List | report only (sensitivity) | proactive council lag 1, lien on, N1, 4.74; zone: unreactive council (428c) | guru |
| 441c | 10 death phases is the base; levels stand at 10, 15, 30; M1a mean 0.14 to 0.21 points lower at 30; b x 30 unexplained | verified | reporting (M1a as means) | M1a, breach | include as rule; R4 arm | run 10 arm C, x 10 and 30 | guru |
| 443c | `retired_share` lever; the yearly individual block; refunds counted (G12) | verified | none (lever off) | block | report only | 434c's household arm | guru |
| 444c | the block follows pace, shape, situation more than rho; funding does not discriminate; b about 20 points below a at year 100 (unexplained); I1 failures were a wrong tolerance | verified | none | block | labelled table | council shape, level 8%, x 34, rho 0.4 and 1, 434c's walks, no fund | guru |
| 445c | the DR pool's beneficiary share follows the receipts level and the wealth-income joint; TP 0.001 to 6% of adults; idealised | verified, idealised | none | chambers | labelled; "definition differs from 444c's" | inherited from 434c's walks (not named in the report) | guru |
| 446c | PV cost = fund return x mean delay; windows cut the p95 peak refund in a crash and cause no reserve breach at 15 phases in four crash shapes (one seed); n3 sync breach at 10 phases is a calendar artefact | verified (one seed on the stresses) | none (lever off; new arm) | refund peak, PV | labelled arm (Q3) | proactive council lag 1, N1, lien, 4.74 (3.5 beside), a and b, x 10, 34, 70 | guru; author for the arm |
| 448c | corporation-tax incidence moves the block by -0.7 to +0.2 (year 30) and 0.0 to +1.1 (year 100); the study does not establish who bears the tax | verified (case A = 444c to 9e-16) | interpretation | block | sensitivity row, no case chosen | inherited from 444c (stated in 448c's report: "inherited from 444c") | guru |
| 449c | I1 failures were a wrong tolerance (huge units after a near-zero rescale); no number moves | verified | bug fix | none | include (already on main) | n/a | guru |
| 450c | a cap that follows the retired gap fails the promise on 99.8 to 100% of paths | verified | none | fund | not in the base (negative control) | proactive council lag 1, lien, 3.5/4.74/5.5, a and b, x 10, 34, 70 | guru |
| 456c | plain gate stays; gate on the break-even fund is safe but no faster (dropped); late cap passes year 100 in a only | verified | none | fund | late cap only if the author says so | as 450c | author |

Read of the context column: arm C's context is held by 435c, 436c, 440c, 441c, 446c, 450c, 456c. **Not** in it: 434c, 443c, 444c, 445c, 448c (the block studies). 445c's and 448c's reports do not state their context; their drivers inherit 434c's (`results/434c-ldw-household/run.py`: "headline point cell of results/292c-headline/run.py (all adults, unreactive council)"). The block studies solve a receipts scale per council shape instead of running the fund, so "fund return 4.74" does not apply to them.

## 4. R1 to R4: what each needs

**R1, the burden headline.** The model holds 14 wealth lines (D1 to D10a, D10b, three Rich List lines) times 10 income deciles with joint weights; a line's annual WDT cash, its wealth and its income are in the household arm's capture (the arrays 444c and 448c walk). So "net cash WDT as a percentage of start-of-year wealth" can be built per line and year from the arm C household cells, with the gross assessed amount apart, the multi-year mean beside the annual figure, refunds counted as 443c G12 (floored beside). The percentiles P10 to P99 are across adults (weights) and paths, **not across individual payers**: within a line the model has one household. This is a stated limit. The percentage of gross income needs the line-by-decile joint (independent arm primary, ONS arm not run: the same limit as 448c A14). The success filter (nine complete; combined funding met; no refund shortfall) and the kept share of paths come from the per-path flags. **Smallest extra extraction:** the household arm's per-line yearly cash and wealth for arm C at the paces where it already runs (x 10, 30, 100: its payer-share job, 89 s a cell-seed, 36 s over a plain cell); no model change; the per-year per-line series is held in memory in the job and not written to the `.npz`, so the driver writes it (about 14 lines x 300 years x paths: summarised to percentiles in the job, not stored raw). Needs your word if you want paces beyond those three (cost 36 s a cell-seed each).

**R2, the export.** CSV plus JSON manifest under `results/442c-run11/`: one row per cell-seed, axes as typed columns, exact flags (breach any year, breach by year 100, never-six, never-nine, refund shortfall, combined funding met; never one `success`), outcomes, the paired run 10 value and change (read from `results/415c-run10/rows_coarse.csv.gz` and `rows_p2.csv`, which are on main), a manifest of axes with unit and kind, fixed values, horizons, failed cells with reasons, seeds per arm and the line "regions outside the grid are unknown, not failed". The `.npz` keys are documented in the manifest.

**R3, the fund-size record.** Run 10's `.npz` has the fund as a multiple of GDP and of the asset base at years 100, 200, 300 per path, not years 30, 50 and the peak, and not the multiple of F*. The job already has the series in memory; the driver adds years 30 and 50, the peak, and F* multiples (the break-even fund of 436c's identity) to what it writes: a driver change, no model change. The table of shares above 1, 1.5, 2, 3 times F* and above 100, 200, 300, 500% of GDP at years 100 and 300 is post-processing; no threshold is chosen by the driver.

**R4, the 15-phase arm.** `switches.N_PHASE` 15 as a driver patch (run 10's and 441c's mechanism); Q5 sizes it. The report gives breach, never-nine and the R3 table at 10 and 15 side by side and says whether 4.74 moves.

## 5. The grid, the order and the cost

| block | cell-seeds | runner-hours | note |
|---|---|---|---|
| base grid (run 10's, no arm B) | 2,004 (1,884 coarse + 120 P2) | about 30 (7.5 h wall, four parts) | Q1 |
| R4 arm C at 15 phases | 180 | about 4 | Q5 |
| R4 arm C at 10 phases, returns 3.5 and 5.5 beside | 120 | about 1.8 | Q5 |
| windows arm | 216 (360 with x 10 and 70 at 4.74) | about 4 (6.6) | Q3 |
| R1 household extraction | inside the arm C cells at x 10, 30, 100 | included | run 10 already runs these jobs |
| **total** | **about 2,520 (2,660)** | **about 40 (43)** | run 10's was 2,028 and 30 runner-hours; 427c's approval 2,730 and 10 h wall |

Order: `[dry]` (every arm kind once, the digit check, the printed lists below), then the base in four parts and the new arms as their own jobs (the 15-phase and windows cells at 6 GB with two workers), merge, tables. The `print:` list is written before the run: `tables.md`, `meta.json`, the export CSV and manifest (each up to 400 KB; the export is split by arm if larger). Predictions first (S3), as 415c, for: the base equal to run 10 to the digit; the R4 breach at 3.5 falling in b from run 10's 2.33% region (446c's A0 cell) and not moving at 4.74 and above; the windows' PV costs at 15 phases; the fund-size shares.

**Checks.** `check_agent_docs.py`, `build_lane_plan.py --check`; the model tests locally only as `AGENTS.md` Tests rule 1 lists; the smoke size and the tripwire on Actions. No model change is planned, so no new lever, ledger row or neutrality test.

## 6. Proposed `project/coverage-gaps.md` rows (the guru keeps the file; not edited here)

443c (the yearly individual block: refunds counted, floored beside), 446c (windows: premium uncalibrated; heir clock; one-seed stresses), 448c (incidence: independent arm, cases not data), 449c (I1 tolerance), 450c and 456c (fund cap and gate: late cap undecided), 451c (folder rename), 457r, 460r, 461c, 462r (source remainder, run 12).

## 7. Not in run 11

New levers; a new schedule; the chamber measures of 434c S5b; a behavioural response; the late cap; arm B (pace above 100: not defined); a three-seed rerun of 446c's stresses (author, 2026-12-20); any change from 454r (run 12).
