# 288: The headline baseline run and the headline table (the numbers the first paper opens with)

- **Status:** hold; the author's rulings in Asks come first, then the run
- **Agent:** 6
- **Needs:** 294c, 295c, 300c, 301c
- **Length:** 2
- **Asks:** the success criteria that replace the 75% line (the guru drafts them with the author); then redraft Goal and Design below to the rulings, and release
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 268c, 277c, 279c (done), 280c, 284c, 285c, 286c, 287c (done), 293c, 294c, 295c, 296c (done: 293c, 296c); and the phased threshold plan (`model-specs/phased-threshold-plan.md`) decides whether it is released before or after that study
- **Read:** `results/council-scenario/report.md` and `run.py`; `results/final-run/README.md` and `how-to-run.md`; the reports of 285c, 286c and 287c (`results/replaced-revenue/report.md`); `project/decisions.md` (the author's headline list of 2026-12-05); `project/agents/agent-code.md`

## Decisions (author, 2026-12-06): these supersede the Goal and Design below until redrafted
- Six taxes first: they must go to avoid double counting. The headline is how long the six take to replace, then how much of the other three over what period, to judge the size of the public beneficiary bloc. Transition burden is reported as an output (peak and cumulative extra burden, net of retired taxes); compensation (rebates, loans for political stability) is an investigation, not a model concern.
- The 75% line has outlived its usefulness: new success criteria are being defined (guru and author); until then 288c reports distributions, not pass or fail.
- No single phase-two pace and no single net effective rate: present the information so later people can work within a defined space (293c, 294c).
- Horizon: extend past 100 years to put a number on completion (295c); report the median, the never-share and the share done by each of 100 to 300 years.
- The levy is being recalibrated (293c); `credited` is not the default until the author reads it.
- Pounds base: low priority, for scale; use the current GDP and state the year.

## Goal
One baseline from which the first paper's headline is written, and nothing else is quoted. The author's headline, in order: (1) the nine taxes replaced, income tax, National Insurance and VAT being the Governing Council chamber's main goal; (2) the mean and median effective rate on taxpayers; (3) a defensible time for all nine to be replaced; then derived: what the WDT raises in pounds a year by a stated year, and what the average person's taxes become. The author's rule: no papers until the numbers are trusted.

## Design
Analysis only: nothing under `model/`; the lever values are the author's rulings above. Driver `results/headline/run.py` on the 268c council with the ruled pace, schedule and levy.
1. **The run.** Both situations (a, b), 10,000 paths in chunks of 1,000, seed 20261118, scenario none and A1 to A4. Trusted means: one commit; the same run in a different chunking (two chunks of 5,000 against ten of 1,000) is byte-identical in every output (279c proved 200 = 2 x 100 byte for byte; a chunk of one path still differs in the last bits, so no chunk has one path; proved here, not assumed) - 292c proves this at 10,000 paths on the 268c defaults and builds `results/headline/tables.py`; cite its run ids, and repeat the proof here only if the kernel changed after it; the lines reconcile (287c's table).
2. **The table (one page), per situation.** (1) Replaced: the share of paths with the six and with the nine complete by years 25, 50, 75, 100; the never-share. (2) Net effective rate: mean and median payer, in percent of wealth and of income, by wealth band; wealth-tax and income-tax equivalents. (3) Completion time of the nine: P10, median, mean, P90 and the never-share. (4) Derived: the pound series of 287c (all three definitions) at years 30, 50, 100; the non-payer saving and the average person, from 287c's rules. 287c's limits stand until briefed otherwise: the non-payer saving covers the six only (the model has no incidence of income tax, NICs or VAT), it is per household, payers still pay the WDT, and no path has all nine retired by year 30; R and M1d are not "what the WDT raises". (5) The four adverse scenarios beside, and the fund failure.
3. **Status of each number.** Each row is labelled settled (reproduced across chunking and seeds), provisional, or open (named dependency), with the run id. Nothing labelled settled rests on a lever that is not the default.
4. **Plain statements the first paper may open with**, drafted in a short list, each with its row and an interval; a statement that fails (for example "the nine are replaced in N years") is written as it is, with the never-share, and not softened.
5. **The official record:** `results/final-run/<date>-run<N>/` with a run-record.md saying this is the first baseline for the headline (not the model's calibration full run, which is separate and stays provisional).

## Touches
`results/headline/` (new), `results/final-run/` (new run folder and its README row), `.github/workflows/` (the study and read callers for this driver, from the 268c caller), `project/agents/friction-log.md`. Not `model/`.

## Stages and session budget
- S1 (after the author's rulings): driver, tables and caller; dispatch the 10,000-path run in both chunkings; push. Checkpoint: the run ids.
- S2: read both; the byte-identity check; the table, status labels, statements, run record; change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Acceptance criteria
- The byte-identity check across chunking passes.
- The table and the status labels exist for both situations; every number has its run id, brief and commit.
- The statements list exists and each is supported by a row.
- The report says which of the author's three headlines are settled, provisional or open.

## Out of scope
Paper text; the dashboard (282c reads the result later); changing a lever to improve a number; a model change.

## Report back
Change report as in `AGENTS.md`. A target that is missed is reported with the numbers.
