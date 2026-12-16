# 430: LDW: the majority block, who pay less tax than before

- **Status:** ready; assigned to agent 2 (author, 2026-12-16); waits only on its Needs line
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-16
- **Depends on:** 354c; 259c
- **Read:** `papers/legacy/21_Labour_Dividend_Welfare.md` (LDW) and `papers/legacy/19_Taxpayer_Welfare.md` (non-payer saving); `project/decisions.md` (354c, 2026-12-10; the 2026-12-04 and 2026-12-16 entries); `model-specs/metrics.md` (M4a, M8, M16); `model/model_v3/core/support.py` (`bloc`, M16); `results/non-payers/`; `results/nine-taxes/` (the nine's bases); `results/council-scenario/report.md`

## Goal
The LDW headline is now the **majority block**: the people who, net of the WDT's taxes, pay less tax than they did before. The author's frame: a full, steady-state system in which the threshold is all adults (every adult is a WDT taxpayer in principle, so the block is those whose WDT bill is smaller than the taxes the WDT replaced). Define the block, size it, and show what it gains.

## Decisions (author, 2026-12-16)
A new brief to define this. Steady state, threshold equal to all adults.

## Design
1. **S1: the definition (no run).** In plain words and in the model's terms: who is in the block (net tax after the WDT, including the WDT, income tax, NICs, VAT and the rest of the nine, below net tax before, per adult per year); the steady state (all nine taxes retired and replaced, the fund in balance, the WDT at its steady rate); the threshold set to zero (every adult). State what the model has (wealth by rank from the pack, the household bill per decile, 354c's nine-tax incidence `incidence_scope: nine` with its rescale factor 0.927, the independence of wealth and income the author ruled) and what is missing (a joint income-by-wealth table; the WDT bill by decile at threshold zero; the steady-state rate that the fund's yield and the nine's replacement need). Propose the smallest way to compute the block (post-processing of stored outputs if enough, else one small lever, off by default). The guru approves before S2.
2. **S2: the block.** Share of adults (and of households) in the block, by decile and by age if the pack allows, in situations a and b and at the fund-return cases of run 10 (3.5%, 4.74%, 5.5%); the size of their net saving (pounds a year, % of income, % of their previous tax); the block's complement (who pays more): how large, how much more, who they are. Median, p10 and p90 over paths, three seeds.
3. **S3: the report.** The block as the paper's headline: the share, the saving, the steady-state rate and the fund it presumes; how the result depends on independence of wealth and income, on the fund return and on the replacement completing; and the paper's figures (99% against 52.4%) set beside it, once.

## Touches
`results/ldw-majority/` (new: driver, report, csv, workflow `430c ldw majority`); a switch only if S1 says it is needed (the 407c checklist). No default changes; no paper edited.

## Stages and session budget
- S1: the definition and the design. Checkpoint: pushed; the guru approves before S2.
- S2: the block. Checkpoint: pushed.
- S3: the report. Checkpoint: pushed.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
354c's stored outputs (non-payer saving by decile, median D5 99.1% etb and 111.5% proportional; the one factor 0.927). Early check: reproduce 354c's median worker D5 saving with the code as it stands; stop and report if not.

## Acceptance criteria
A written definition the author can read in a page; the block's share and saving with the sources of every input named (measured, derived, assumed); the complement stated; the dependence on independence, the fund return and the replacement stated; the report names run ids, brief and commit.

## Checks to run
The driver's smallest case (about 2 minutes) and its test file; any switch's smoke entry and neutral test.

## Out of scope
Occupational choice, demand expansion and the paper's other layers (a later brief if the author wants them); the legacy paper text.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/430c.md`.
