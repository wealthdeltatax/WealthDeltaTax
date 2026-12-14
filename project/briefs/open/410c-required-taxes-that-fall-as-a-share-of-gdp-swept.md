# 410: Required taxes that fall as a share of GDP: a swept reduction by channel

- **Status:** unassigned; Staged (author, 2026-12-14): the author wants every open brief finished and 407c done before any of this starts. Staged after 407c. Nothing here is released until the guru says so.
- **Agent:** none
- **Needs:** 408c, 407c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-14
- **Depends on:** 321c; 311c; 342c; 401c
- **Read:** `model-specs/effects.md`; `results/effects-spending/report.md` (the 321c findings); the effects levers in `model/model_v3/levers.json` (`effect_spend_share`, `effect_spend_elast`, `effect_debt_pct`, `effect_ramp_years`); research notes OA-20261208-01 to 11 in `project/inbox/from-openai/`; `reference/guru/brief-splitting.md`

## Goal
Replacement happens if revenue grows faster than the taxes replaced, or the taxes required grow slower than revenue. Runs so far raise revenue. The author predicts government tax requirements fall as a share of GDP: less borrowing and interest through the fund's liquidity; lower health and social care costs from income security and lower living costs; lower pensions from lower compulsory NI and less need. There is no data on how, so sweep it and show what it adds.

## Decisions (author, 2026-12-14)
Sweep a 1 to 10% reduction in these tax costs over x years. Every size is an assumed effect, zero by default (as 311c). Consider other angles of the same kind.

## Design
**Sweep.** Reduction R of 0, 1, 2, 5 and 10% of the required-tax path (relative to D, not GDP points; the guru's reading, the author may rule otherwise), ramped linearly over N of 10, 20 and 30 years, then held. Per channel, then all three together: (a) interest, (b) health and social care, (c) pensions and NI. Both situations a and b; the unreactive council and the proactive council (lag 1).
**Endogenous interest (the one new mechanism).** Interest saved grows with the fund: the fund's liquidity pays debt down by a stated share of its size, and interest falls at the debt's rate. No free scalar beyond the paydown share (swept 0 to 50%). Off by default.
**Other angles (arms, each separate):** lower collection and administration cost as the replaced taxes go (small, bounded); the replaced taxes' own growth (`line_growth`) as the same hypothesis seen from the revenue side; capital-share drift (`effect_capital_share`); the size-dependent fund return in the same grid (401c), since L/GDP ≈ (D − take)/(r − g) makes a lower D and a higher r − g two sides of one equation.
**Double counting (321c).** Do not stack S1 (a level share) and e (growth) on one channel. The pension and NI cut overlaps the replaced base, because compulsory NI is one of the replaced taxes: count it once as revenue replaced and once as a smaller pension bill only through the stated net rule, and write the rule before any code.
**Expectation, to be written before the run.** 321c found the six are set by the pace floor, so no R shortens the six; the nine's tail in a and the breach tails respond. Say where this is wrong.

## Touches
`results/required-tax-sweep/` (new); `model/model_v3` for the endogenous-interest arm only (new lever, off by default; the 407c Touches checklist); `model-specs/effects.md` (the channel rules); a workflow caller `.github/workflows/410c-required-tax-sweep.yml`.

## Stages and session budget
- S1: the written rules and the predictions, no code. Checkpoint: spec and predictions pushed; check: the guru reads them.
- S2: the endogenous-interest lever, off equals today byte for byte. Checkpoint: pushed; check: the lever test and the tripwire.
- S3: the sweep (`[dry]` then `[run]`). Checkpoint: report pushed with the predictions scored.

## Acceptance criteria
The report gives, per channel and combined, the change in breach share, years to six, never-nine share and payers at year 100 against R × N, and the point where each channel stops mattering. Every size is labelled assumed.

## Checks to run
`standard-checks`; the neutral test; the S3 run on Actions.

## Out of scope
Forecasting any of these effects; the political side.

## Open questions
Relative-to-D reading of "1 to 10%" (guru default); the paydown share range.

## Implementation notes
<!-- progress:start -->
- **Done:** none. **Next:** wait for the Needs line to clear, then the guru sets Status to ready and names the agent. **State:** not started.
<!-- progress:end -->
