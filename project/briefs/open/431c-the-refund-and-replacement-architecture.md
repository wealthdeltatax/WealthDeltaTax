# 431: The refund and replacement architecture: who bears each risk

- **Status:** ready; assigned to agent 5 (author, 2026-12-16); waits only on its Needs line
- **Agent:** 5
- **Needs:** 425c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-16
- **Depends on:** 313c; 339c; 340c; 361c; 396c; 426c (S1, S2); OA-20261216-01; OA-20261216-02
- **Read:** `project/inbox/from-openai/OA-20261216-02-refund-and-replacement-architecture-hypothesis.md` (the hypothesis and the four outcome groups) and `OA-20261216-01-426c-failure-reading.md`; `model-specs/promise-regimes.md`, `swf-redesign.md` (sections 3, 9, 11), `reserve-targets.md`, `fund-cap.md`; `results/fund-size-rule/report.md` (426c S1); the reports of 313c, 339c, 340c, 361c, 396c; `model/model_v3/core/waterfall.py` (`fund_size_rule`, `year_hooks`)

## Goal
The fund reaches 18 to 31 times GDP when it alone must pay every refund and carry every retired tax forever; the author finds that implausible. OA-20261216-02 hypothesises that the fund is asked to do two jobs with different risks: refunds are contingent insurance liabilities, replacement is a recurring fiscal flow, and a permanent gap needs a stock of (D - recurring receipts) / (r - g), which is enormous when r - g is small. The question: **which architecture keeps both promises without a fund of that size, and what does each one cost the public balance sheet?** Model only: we measure the sovereign claim, we do not argue for it; whether a Treasury backstop is politically credible is a different problem.

## Decisions (author, 2026-12-16)
A design brief with a comparison, not another sizing sweep. All arms are labelled switches; no default is chosen until the author has seen the trade-offs.

## Design
1. **S1: inventory (read only).** What the model already carries: 339c's promise regimes (fund-only, unlimited government backstop, capped), S and L and the L-to-S support, `fund_size_rule`, the replacement gate (the council's step rule). Say which of A, B, C below exist as switches, which need a small change, and where the government's claim is recorded today. Stop for the guru's approval before S2.
2. **S2: the arms**, on the same path set (the 14 council cells; situations a and b; pace x 10, 34, 70; three seeds; `pension_gain_lien` on):
   - **A:** fund-only refund guarantee (S plus a stress buffer sized as 426c's term c), replacement paced by the gate below.
   - **B:** the A reserve plus a Treasury backstop for any valid refund the fund cannot pay; the fund owes the Treasury under a stated recovery rule (a share of later surplus, with interest), shown with repayment and shown with none (the loss recognised as a fiscal cost).
   - **C:** one pooled fund with a strict priority waterfall (refunds first, then replacement) and the same gate.
   - **The replacement gate** (all arms): a step is allowed only if the full prospective commitment of the planned schedule after the step (not only the tax already retired) fits the sustainable envelope: net recurring WDT receipts after refunds and costs, corporate levy receipts, and a bounded fund distribution that keeps the fund stable as a share of GDP ((r - g) times assets, with a retention margin). Otherwise the council pauses; a persistent shortfall slows or reverses the schedule. Show the gate with a fixed tolerance and at two stricter ones.
   - **Reference:** the current council with no gate, and 426c's rule as built.
3. **S3: the run** (Actions; `[dry]` then `[run]`): predictions written first (the 392c pattern).
4. **S4: the report.** For each arm and cell, the four outcome groups: (1) refund payment (valid claims paid on time; unpaid or deferred; Treasury draws; the government's peak and unrepaid claim, % of GDP and as a multiple of the fund); (2) refund solvency (fund assets against accrued provisions and the stress capital; recovery after stress); (3) replacement stability (annual gap, its duration, cumulative gap, pauses and reversals, receipts volatility); (4) fund scale (fund / GDP and fund / asset base, peak and terminal, return after costs, draw rate and why it grew). Also the pace reached (years to six and nine, never-nine). Say where the implausibility moved: if the fund shrinks but the government's claim becomes large, say so.
5. **Falsifiers** (from the note), reported: a fund-only arm that meets both promises across severe multi-year stresses at a plausible size; a backstop whose peak or cumulative claim is as implausible as the fund it replaces.

## Touches
`results/architecture/` (new: driver, report, csv, workflow `431c architecture`); a switch in `core/waterfall.py` or a new small module for the backstop and the gate, off by default and byte for byte neutral (smoke entry, test, tripwire, budgets; waterfall.py is at 328 lines, so a new module).

## Stages and session budget
- S1: inventory. Checkpoint: pushed; the guru approves before S2.
- S2: the switches and tests. Checkpoint: PR green.
- S3: the run. Checkpoint: pushed.
- S4: the report. Checkpoint: pushed.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
Reproduce 426c S1's unreactive x 10 year-100 fund (18 and 31 times GDP) with all switches off before any change; stop and ask if it differs.

## Acceptance criteria
Three labelled architectures plus the two references report all four outcome groups on the same paths; the government's peak and unrepaid claim is stated for every arm that has a backstop; the report says which promise each arm keeps and where the risk sits; no default is chosen; all defaults stay byte for byte unchanged.

## Checks to run
Smoke entry, tests, `test_budget.py`, tripwire on the pull request; the run on Actions.

## Out of scope
Whether a Treasury backstop is politically or legally credible; calibrating the stress confidence (a council decision); a full actuarial valuation; changing any default; political and practical implementation.

## Open questions
None. (The author reads the trade-offs before any default.)

## Implementation notes
Progress and change reports: `project/progress/431c.md`.
