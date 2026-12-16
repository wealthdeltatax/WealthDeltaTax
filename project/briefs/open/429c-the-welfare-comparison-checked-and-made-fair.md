# 429: The taxpayer welfare comparison (WFR), checked and made fair across systems

- **Status:** ready; assigned to agent 4 (author, 2026-12-16); waits only on its Needs line
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-16
- **Depends on:** 259c; 271c; 281c
- **Read:** `results/welfare-check/report.md`, `wfr.py`; `results/welfare-risk/report.md`, `risk.py`; `results/welfare-extension/report.md`, `ext.py`; `results/welfare-risk-swap/report.md`; `results/council-scenario/welfare.json`; `project/inbox/from-openai/OA-20261205-03-wfr-and-uk-cgt-comparison.md`; `papers/legacy/19_Taxpayer_Welfare.md`; `project/decisions.md` (2026-12-04 WFR entries, and 2026-12-16)

## Goal
The WFR is the paper's headline for how the WDT compares with other tax systems at equal revenue. It was rebuilt from first principles (259c), the state's risk was priced (271c) and priced per system (281c). The author's point (2026-12-16): pricing the state's risk (theta above 0) is an unfair comparator, because every tax system carries uncertainty; the traditional ones are only assumed robust and eternal (a belief keeps them going). Make the comparison fair, and check that all of it is sensible, so that the WFR can stand as a separate headline.

## Decisions (author, 2026-12-16)
Yes to an equal-robustness presentation, and the brief explores a little too: it checks that everything is correct and sensible before packaging.

## Design
1. **S1: explore and check (no new runs unless a check needs one).** (a) Re-derive by hand or in a second small script one cell of each table (the flat WDT, income tax with carry-forward, CGT with full deferral and with the death uplift, stock tax, consumption tax at one case and one revenue level) and compare with the stored numbers. (b) Say what each system's rule is against its real-world counterpart (the CGT comparator is a forced realisation at the horizon, not UK law: 281c). (c) List the assumptions that decide the ranking: gamma, horizon 30, no portfolio choice, no interim consumption, a representative taxpayer with one asset, the return distribution (lognormal sd 8.22% and the historical block bootstrap), revenue equivalence at 0.476% of wealth a year, and say for each whether it favours the WDT or a rival. (d) Where the paper's figures (the 479 times stock tax, the 10 times gaps, the LDW 99% against 52.4%) sit against the study's, once, without editing a paper. (e) Whether the nine-tax revenue target (31.5% of GDP, not 40%) and the council scenario's revenue levels are the right equivalence points.
2. **S2: equal robustness.** Define the headline: theta 0 (every system's receipts valued alike: no risk charged to any) as the equal-robustness case; and a version where one price of risk or one regime-risk hazard is applied to every system alike (including a probability that the rules change, a hazard h a year, for the traditional systems as well as the WDT: the same h, then h differing). Show the ranking across theta and h on one chart so the reader sees the whole range; no price is chosen. Say which comparisons are unchanged by it and which flip (281c's flip tables).
3. **S3: the report and the standalone headline.** One page: the question, the systems, the measure, the central case, the range, the flips, the limits. Align the cases with run 10's: the council scenario's situations a and b (growth 1.1% and 2.1% net of the WDT), and the fund return cases (3.5%, 4.74%, 5.5%).
4. Write what the model cannot show (political risk is not measured; the representative taxpayer has no heterogeneity beyond 259c's variants).

## Touches
`results/welfare-fair/` (new: driver importing `wfr.py`, `risk.py`, `ext.py` unchanged, tables, report, workflow `429c welfare fair`). No change to `model/`, the earlier drivers or a paper.

## Stages and session budget
- S1: the checks and the exploration. Checkpoint: pushed; findings to the guru.
- S2: equal robustness. Checkpoint: pushed.
- S3: the headline report. Checkpoint: pushed.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
The stored tables of 259c, 271c and 281c (the neutral check of 281c: stage 0). Early check: the new driver's cell at theta 0 reproduces 259c's flat WDT figure (-900 bp at g11) and 281c's flip table; stop and report if not.

## Acceptance criteria
A table of checked cells (stored against recomputed, within 1e-6 or the difference explained); the assumptions list with a direction for each; the equal-robustness chart across theta and h; the one-page headline; every figure names its run id, brief and commit.

## Checks to run
The driver's smallest case (about 2 minutes) and its test file; the neutral check (the earlier tables unchanged).

## Out of scope
Choosing a price of risk; editing a paper; the model's other studies.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/429c.md`.
