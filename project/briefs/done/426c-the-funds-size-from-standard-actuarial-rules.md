# 426: The fund's size from standard actuarial and solvency rules

- **Status:** done; PRs 242 and 247 merged and retired 2026-12-16 (S1, S2, S3 and the amended S3; the architecture question is 431c)
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-15
- **Depends on:** 413c; 409c; 425c; OA-20261216-01
- **Read:** `project/inbox/from-openai/OA-20261214-11-actuarial-fund-sizing-frameworks.md` (the frameworks: technical provisions, 12-month liquidity, a joint-stress capital requirement, the replacement commitment valued apart); `model-specs/fund-cap.md` (`fund_cap`, `cap_release`); `model-specs/reserve-targets.md`; `model-specs/swf-redesign.md`; `model-specs/promise-regimes.md`; `results/fund-return-asset-base/report.md`; `results/limits-of-the-nine/report.md`; OA-20261215-01 (the asset base: the fund at 18 to 31 times GDP is five to eight times UK household wealth; the GPFG holds about 1.5% of listed companies)

## Goal
The fund reaches 18 to 31 times GDP in the tested configuration. The author finds that ludicrously large: there should be a more sensible way to constrain it while keeping reasonable solvency by standard industry rules. We do not need it perfect, only reasonable. Build a fund-size rule from the four actuarial questions (accrued refund provisions, 12-month liquidity, joint-stress capital at stated confidence and horizon, and the long-run replacement commitment) and show what fund size, solvency and speed of replacement it gives.

## Decisions (author, 2026-12-15)
Constrain the fund by standard actuarial and solvency practice, reasonably, not exactly. The result goes into run 10 as an arm with the old, unconstrained fund beside it.

## Design
1. **S1: where the 18 to 31 times comes from.** On the run 9 / 409c council cells, find whether a `fund_cap` was on; if not, say the L target (n times the retired taxes plus the next step) is not what sizes the fund: the fund grows because its return exceeds what it pays out (398c, 408c). Decompose the year-100 fund against: (a) accrued refund liability (claims crystallised, with settlement timing); (b) 12-month liquidity cover (next year's refunds, costs, planned draw, with a timing buffer); (c) a one-year and a five-year joint-stress capital requirement from the per-path distribution of refund claims plus fund asset losses at 1-in-6, 1-in-20, 1-in-100 and 1-in-200; (d) the present value of the committed replacement stream net of future receipts (L ≈ (D - take)/(r - g)). Report each as % of GDP at years 20, 50, 100.
2. **S2: a size rule as a lever.** `fund_size_rule` (off by default, neutral test): target T(t) = accrued provisions + 12-month liquidity + the joint-stress capital at a chosen confidence and horizon + a chosen share `commit_share` of the replacement commitment (0 to 1); the surplus above T is released as `fund_cap` releases it (`replace` by default, `rebate` shown), so the fund stays near T. The simplest reading of each of (a) to (d) that the model's own records give; state each simplification. No new inputs.
3. **S3: the sweep.** The 14 council cells (400c's), confidence {1-in-6, 1-in-20, 1-in-200}, horizon {1, 5} years, `commit_share` {0, 0.5, 1}; three seeds, 500 paths. Report fund % of GDP at year 100 (median, P90), breach, severity, years to six and nine, never-nine, against the unconstrained council. Say which constraint binds by decade. Predictions written before the run (the 392c pattern).
   **Added 2026-12-16 (OpenAI OA-20261216-01, `project/inbox/from-openai/`; guru, author agreed).** The first S3 reading (breach 99.8 to 100%) is the political replacement-shortfall axis, not unpaid refunds, and the rule's d term is zero at launch (d = max(D - take, 0) / max(r - g, 0.01), D only the tax already retired), so it releases the early surplus, drives L to its floor and cannot rebuild. Before reading S3 as a verdict: (i) **diagnostic table** from the S3 path outputs, per cell and per rule arm: political shortfall (ever-breached share, annual share, cumulative); unpaid refunds and costs after S and L (share of paths, peak, cumulative, as % of GDP); years L backstops S; fund assets against accrued provisions and against the joint-stress capital, by decade. Say plainly which of the two (political shortfall, unpaid refund) the rule fails. (ii) **two labelled commitment bases** for term (d): `full` (the whole planned schedule's commitment from launch) and `incremental` (as built) with a release rule that cannot spend capital the new obligations need (the surplus above T is released only up to what the next steps' commitment leaves free). Both are arms, labelled; no default. (iii) Keep the unconstrained council beside them. Predictions for (ii) are written before the run. This is a diagnosis of this rule, not a verdict on actuarial sizing. The architecture question (who bears each risk) goes to 431c; do not widen S3 for it.

## Touches
`results/fund-size-rule/` (new), the rule in `core/` (a hook in the 420c form: a hook in its own module and one line in `year_hooks` and `ORDER`), `levers.json`, `lever-register.md`, a lever smoke file, a test file, the provenance row, budgets in `architecture.md`, a caller workflow `426c fund size rule`. The 407c Touches checklist applies.

## Stages and session budget
- S1: the decomposition against (a) to (d). Checkpoint: report pushed; check: the parts sum to the fund where they should.
- S2: the lever and its neutral test. Checkpoint: pushed; check: its smoke entry and test, the tripwire.
- S3: the sweep. Starts only after 425c is merged (guru ruling: S1 and S2 need not wait; the sweep must run on the lien-fixed model, switch on). Checkpoint: report pushed; the run on Actions (`[dry]` then `[run]`).
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
The 409c S1 tables and the run 9 cells. Early check: the year-100 fund reproduces (a 18 to 31 times GDP in the council cells at x 20 to x 70; the fund of 409c S1) with the new rule off.

## Acceptance criteria
S1 gives each of (a) to (d) as % of GDP by decade and says which one the unconstrained fund exceeds, and by how much. S3 gives the diagnostic table and both commitment bases, says which promise (replacement or refund) the rule fails, and says the range of fund sizes the rule gives, whether breach stays at or under 5%, what it costs the nine, and which of the four terms binds.

## Checks to run
The lever's smoke entry and tests, `test_budget.py`, the tripwire on the pull request; the S3 run on Actions.

## Out of scope
Calibrating the confidence level (a council decision: both are shown); a full actuarial valuation; changing any default; political and practical implementation.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/426c.md`.
