# 442: Run 11 (provisional): the confirmation run

- **Status:** ready; assigned to agent 6 (author, 2026-12-18); starts now, 450c merged (author, 2026-12-20: run 11 does not wait for the source work; conformed sources are run 12, brief 461c); provisional; run 10 merged (PR 251); the audits 417c and 418c follow it as a separate validation
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-18
- **Depends on:** 415c (run 10: the design and driver this repeats); 416r (the source audit); 450c (the fund target); 437w; 434c; 435c; 440c; 441c; 443c; 444c; 445c; 446c (the windows arm, if finished); 448c; 449c
- **Read:** `results/run10/design.md` and `predictions.md` (415c); run 10's report; the source audit's report (416r); `project/coverage-gaps.md`; `project/brief-suggestions.md`; `project/agents/friction-log.md`

## Goal
Run 10 maps conditional viability on the inputs as they stand. Run 11 is the **confirmation run**: the same design on the **most up-to-date, defensible inputs the audits can find**, with bug fixes, and **no significant model change**. It is a tweaking and source-checking exercise, not a new study. Its job is to tell the author how much the run 10 headlines move when the inputs are corrected, so the model of record (438c) rests on a run whose inputs have been checked. Provisional: the author expects the list below to change as run 10 and the audits report.

## Decisions (author, 2026-12-18)
- Run 10 is accurate enough to move on; run 11 repeats it after the source check (416r) and the fund-target study (450c); the code and brief audits (417c, 418c) now follow this run as a separate validation of it.
- No significant model change. A change that is more than a bug fix or an input refresh needs the guru's approval and runs as a labelled arm beside the base, never as the new base.
- A range wherever the evidence gives no single value (the author always wants a range).
- Old papers are not updated; model focus only.

## What goes in (the list grows; the guru keeps it)
1. **Refreshed GBR receipts pack** (`data/country-packs/GBR/receipts.csv`: fuel duty, total receipts, PAYE and self-assessment are at the March 2023 forecast; a coherent outturn vintage). The nine's pounds and the factor N1 are recomputed from it.
2. **The 268c stored counts re-pinned** (main gives political 212 and fund 2 in a, 184 and 0 in b).
3. **Cited external inputs checked** (416r): the sovereign-fund scale comparisons and infrastructure return envelopes (OA-20261217-05, -06), the Green Book discount (3.0% to year 30), the BoE 20-year real spot (2.40%), the HMRC tax gap (6.4%), the Rich List and ONS tables; each with its source and date, and a range where the sources differ.
4. **The source audit's corrections** (416r; 417c and 418c follow run 11): ledger and register rows, lever keys and defaults, run ids, judgement rows, the O7 unit, anything they find.
5. **Bug fixes**: the welfare scripts' `ext.uplift` fault, `burden.m12` (427c), the household closure tolerance (397c), `replacement.check()`-type range checks, the scipy pin on the runner (434c friction), and any defect a run 10 report lists.
6. **The route split as a range** (440c) and **the death-phase sensitivity** (441c), if their verdicts say the base should move; otherwise they stand as sensitivities.
7. **The fund target (450c, 456c)** (450c's verdict, 2026-12-20: the cap that follows the retired gap fails the promise on 99.8 to 100% of paths; not in the base, at most a labelled negative control; 456c tests the gate steered by the break-even fund and a late cap; it does not hold run 11 up: if 456c's S4 has reported and says it beats the plain gate before S2 closes, run 11 takes it as a labelled arm, otherwise it goes to run 12):, from OA-20261219-24: the cap that follows the residual replacement gap, run in the proactive-council reference arm (lag 1) and, if 450c builds it, with the council reading the fund's gap to F* as a signal (a labelled variant); in the base or as a labelled arm as 450c's S4 verdict says (a new lever is never silently in the base).
8. **The beneficiary block as a headline** (443c, 444c): the retained share rho (443c, off by default; a labelled council parameter, never a default chosen by the model), the rate-level finding (a higher rate level lowers the block at year 30 and raises it at year 100), the ONS pairing and the threshold raise, the I1 tolerance fix (449c, merged, no number moves). Reported per pace, shape and situation, never pooled; rho and the rate level as arms beside the base, not in it, unless the author rules otherwise. Funding does not discriminate (444c); the block does, and run 11 carries it beside the nine.
9. **The chambers** (445c: the Fiscal Sovereign Chamber at 25% of the vote, tied to office and superseding TP membership; TP idealised as net payers only, labelled): the bound checks f = 0 and 0.1% and the idealised TP as labelled measures beside the base.
10. **Assessment windows** (446c): the lever is on main, off equals main byte for byte; run 11 carries the windows only as a labelled arm after 446c's S3 and S4 verdicts (the premium is uncalibrated and never recommended); if 446c has not finished, run 11 goes without and the statement says so.
11. **The nine taxes one by one and the incidence range** (448c): the tax-by-tax decomposition and the corporation-tax incidence cases as labelled arms (A gross-income fallback; B to E), reported as a range with the cases named; no case chosen. It barely moves the block (year 30: -0.7 to +0.2 points), so it is a sensitivity row, not a base change.
12. **Source status carried into the report.** Run 11 runs **provisional**: the source remainder (452r reader re-reads, 453r agent 5 ledger work, 454r the author's rulings) and the audits 417c and 418c follow it (author, 2026-12-19). The report prints the ledger counts at run time (hashed, reader-verified, mismatch, open) and a table of every input still not hashed-verified, with the headline it can move. A ruling in 454r that changes an input, or a finding of 417c or 418c, goes to a validation run (briefed when it reports). The statement (437w) and the freeze (438c) are refreshed from run 11 and stay provisional until that validation.
13. **Coverage check.** Before S1 closes, the guru's evidence-integration register (below) has a row for every study retired since run 10 (416r to 450c) and every held brief (451c to 454r), so nothing is silently left out; `project/coverage-gaps.md` is updated to match.

## Reporting requirements and the evidence-integration register (guru, 2026-12-19, from OA-20261219-27, -28, -29)
- **The context line (guru, 2026-12-19, after a sweep of 416r to 454r).** Every arm and measure of run 11 runs in the reference context (run 10's arm C: proactive council lag 1, tranche levy N1, lien default, fund return 4.74 with 3.5 and 5.5 beside, situations a and b never pooled) unless it names another. Named already: 446c, 450c (now), 443c and 444c (the grid). Not named in the brief or report, inherited from the council's PHI path: 445c (the chamber measures) and 448c (the incidence and tax-by-tax cases: its report says "inherited from 444c"). S1 confirms for each by reading the driver and prints the context in the register as a column (council arm, levy, lien, fund return, situation, pace); a study found to have run in another context is rerun there or labelled.
- **S1 adds an evidence-integration register** to the change list: one row per post-run-10 study (416r, 434c, 435c, 436c, 437w, 440c, 441c, 443c, 444c, 445c, 446c, 448c, 449c): the finding, its evidence status (verified, reader-supplied, unresolved), whether it changes an input, a bug, the interpretation or the reporting, the headline affected, the baseline action (include, report only, labelled arm, defer) and who approves. Only verified corrections change the base; 446c's windows are a new lever and stay out of the base (a labelled arm only if the author says so); 448c's incidence cases are labelled arms unless a measured allocation replaces the gross-income fallback; 449c is a bug fix, not an input refresh. The paired run 10 / run 11 design is unchanged.
- **R1, the burden headline.** Report annual net cash WDT paid as a percentage of start-of-year total wealth (P10, P25, P50, P75, P90, P99 across payers, by wealth decile and by situation a/b), with the gross assessed amount shown apart from net cash, a multi-year average beside the annual figure, the denominator, household or individual unit and the refund and window treatment stated; and the same as a percentage of gross income where a compatible series exists (the income-tax equivalent). The success filter is named (nine complete; combined funding met; no refund shortfall), the share of paths kept is given, and the all-path result sits beside it. 286c's figures are history, not run 11 results. If the stored series do not carry it, S1 names the smallest extra extraction; if that needs a model change, it goes to the author.
- **R2, the output contract.** Alongside the report, a tidy export under `results/442c-run11/` (CSV and a JSON manifest): one row per cell-seed with every axis as a typed column, the arm, the exact success flags (never one `success` field), the outcomes, and the paired run 10 value and change; a manifest of axes (label, unit, kind), computed combinations, fixed values, success definitions and horizons, failed cells and why, seeds per arm, and the statement that regions outside the grid are unknown, not failed. The compressed `.npz` stays the full source and its keys are documented. The author may want an interactive map later; this makes it possible without reading the artifacts.

## Design
1. **S1: the change list (read only).** Every input and fix to apply, with its source, its size where known and the headline it can move; what is excluded and why; the grid (run 10's, or a subset the guru names); the cost. Stop for the guru.
2. **S2: the driver.** Run 10's driver unchanged except for the inputs above; a paired design: every run 10 cell is repeated on the new inputs, so the difference is attributable. Early check: with the new inputs switched off, run 11 reproduces run 10 to the digit.
3. **S3: the run** (Actions; `[dry]`, then `[run]`; predictions first, as 415c).
4. **S4: the report.** For each headline (fund size, the nine, the tolerant zone, the block, the failure axes) run 10 against run 11, which input moved it, and a verdict: stable, or moved by X (a range). A table of inputs refreshed and the size of each effect. Anything that moves a headline materially is flagged for the author before the model of record is frozen.

## Touches
`results/442c-run11/` (new: driver, report, tables, workflow `442c run 11 confirmation`); the receipts pack and the ledger and register rows the audits correct; bug fixes in `model/` with a test each; no other model change.

## Stages and session budget
S1 (stop for approval), S2, S3, S4; each ends with a push.

## Acceptance criteria
Every input change has a source and a stated effect; run 11 reproduces run 10 with the changes off; each headline has run 10 against run 11 with an attribution; no default changes except a bug fix or an input refresh the guru approved.

## Checks to run
`check_agent_docs.py`; `build_lane_plan.py --check`; the model tests; the smoke size and the tripwire.

## Out of scope
New levers; a new schedule; the chamber measures (434c S5b); political and practical implementation; spouse transfers and defined-benefit schemes.

## Start rule (author, 2026-12-20)
Run 11 uses the inputs as they stand with the source ledger's current counts, printed in the report (item 12). It does **not** wait for the 454r to 460r rulings or any further source checking. The run that uses conformed sources is **run 12** (461c, held). Anything a ruling later changes is carried to run 12, not into run 11.

## Fund size as a possible failure condition (author, 2026-12-20)
The author may drop an unrealistic fund size at year 100 or 300 as a failure condition, depending on 456c. Run 11 does not wait for that; it makes the decision possible afterwards:
- **R3, per-path fund size recorded.** The R2 export carries, for every cell-seed (path-level where the arrays allow it, else the 5th, 50th, 95th percentile and the share of paths above each threshold), the fund as a share of GDP and as a multiple of the break-even fund F* at years 30, 50, 100, 200 and 300, and the peak. A fund-size flag is **not** part of the success definition: the exact flags stay as they are, and the report adds a table of the share of paths above 1, 1.5, 2 and 3 times F* and above 100%, 200%, 300%, 500% of GDP at years 100 and 300 (a range, no threshold chosen by the model). Any failure threshold is then applied to the export without a rerun.
- **What 442c does not include because of 446c and 456c:** the windows (446c) stay out of the base; a labelled arm only if 446c has merged before S2 closes and the author says so. 456c's gate and late cap are arms only if 456c's S4 has reported before S2 closes; otherwise they go to run 12 (461c).
- **A rerun is needed only if** 456c's rule becomes the base rule (the gate or cap changes the dynamics of every cell); that is run 12, not a rerun of 11.

## R4: the death calendar as a labelled arm (guru, 2026-12-20, from 446c report 5b)
In real life people die at random, and the model's ten death phases put every death in a year divisible by 3. 441c found the headline's breach stable at 10, 15 and 30 phases, but 446c's cell (pace x34, proactive council, fund return 3.5) shows A0's own breach at 3.5 falling from 2.33% (situation b) and 1.73% (a) at 10 phases to 0.17% and 0.07% at 15 phases. The breach levels at the lower fund return, and so the claim that 4.74 and above holds, may be calendar-sensitive. So run 11 carries a **labelled arm at 15 phases** (`switches.N_PHASE` 15: 15 and 30 agree to seed noise and 15 costs half; 6 GB a run, two workers) on the headline arms across the fund returns 3.5, 4.74 and 5.5 and both situations, beside the base at 10 phases, which stays run 10's (comparability). The report gives breach, the never-nine share and the fund-size table (R3) at 10 and at 15 side by side, and says whether the 4.74 threshold moves. Whether the model of record moves to 15 or 30 phases is the author's call after this arm (and the model-of-record freeze, 438c, records it). Cost: about 1.5 times the grid for the arms it covers; S1 prices it and says if it must be cut to a subset.
