# 431c S1: what the model already carries (read only)

Code agent, 2026-12-16, main `38fcf6d`. No model file changed. Stage S2 waits for approval.

## Early check: passed
426c S1's unreactive council, x 10, levy N1, seed 20261118, 1,000 paths, 105 years, run locally with `results/426c-fund-size-rule/run.py`'s `cell`, no fund cap, every new lever off.

| year 100, % of GDP | P50 | mean | P90 | 426c S1 P50 |
|---|---|---|---|---|
| a | 1,819.5 | 3,438 | 7,757 | 1,820 |
| b | 3,156.4 | 5,176 | 11,140 | 3,156 |

## What exists
| Piece | Where | What it does today |
|---|---|---|
| Refund order | `core/waterfall.py`, step 1 | Refunds are paid gross and first: S, then L. Unpaid is carried, a fund failure. |
| Treasury backstop | lever `promise_regime: backstop`, `promise_ceiling` (339c) | Government pays what S and L cannot. **On, unlimited, in the headline cell** (`results/292c-headline/run.py` `BACKSTOP`), so in run 9 and 426c too. |
| Its repayment | same, after step 6 | 100% of surplus above S* + L*, without interest. |
| Government's claim | fund records `gov_draw`, `gov_debt`, `gov_repaid` | Refunds only. Peak = max of `gov_debt`; unrepaid = `gov_debt` at the horizon. |
| A second government flow | `fund_cost: government`: `gov_grant`, `gov_claim` | Running cost; a transfer, never repaid. |
| Replaced revenue unpaid | `unmet` | Political failure. No one owes it. |
| Capped promise | `promise_regime: capped` | Refunds deferred or lost. Not one of A, B, C. |
| Stress capital | `core/fund_size.py` term c (426c) | Sizes a release ceiling on L. Stress comes from the cross-path draws over the whole run (foresight). |
| Gates on a step | `core/replacement.py` `after`; `core/council.py` | Fill (S and L at target once); pause (L < 0.75 L*); cover (313c: S + L at least c x the reference fall's refunds); the council's runway level, which can also reinstate. |
| Reinstatement | `replacement._reinstate` | Pro rata, same year, at a negative level. A gate can reuse it. |
| Flow ceiling on L | `flow_cap` (396c) | Limits L's yearly replacement draw. Not a ring-fence. |
| Lien on unit-free lines | `pension_gain_lien` (425c) | Exists; reaches the cell through the context's `pglien`. |

## The arms
| Arm | Exists | Needed |
|---|---|---|
| **A** fund only, ring-fenced buffer, gate | S and the S, L order | **New:** a floor K = term c on L that replacement and planned draws cannot take, refunds can. `promise_regime: rule`. The gate. |
| **B** A plus repayable Treasury backstop | Backstop, unlimited; draw, debt, repaid records | **Small change:** repayment share of surplus, interest on the claim, a no-repayment setting. The ring-fence and gate. |
| **C** pooled, strict priority | The order is already refunds first, then replacement | **Gate only**, with `promise_regime: rule`. |
| Reference 1: current council, no gate | Yes | Nothing. It is in effect an ungated backstop arm (no interest, full-surplus repayment). |
| Reference 2: 426c's rule as built | Yes (`fund_size_rule`) | Pick its setting. |

The gate is new in every arm. No existing test compares a commitment with receipts plus a fund distribution. It goes in a new module (`core/architecture.py`): `waterfall.py` is 331 lines of a 355 budget.

## Outcome groups: what is recorded
- **Refund payment:** recorded (`due`, `paidS`, `paidL`, `unpaid`, `gov_*`). Interest is new.
- **Refund solvency:** S and L recorded; provisions and stress capital are computed by `fz.terms` in the driver, as 426c S1 did.
- **Replacement stability:** `unmet`, `PAUSED`, `REINST`, receipts. Gate blocks need their own record.
- **Fund scale:** stock, return, costs, `repl_paid` recorded. "Why it grew" uses the 383c flow identity. Fund against asset base: a driver ratio to 413c's bases (web reads, not register rows).

## Before S2: the gate may decide the result
Arithmetic, not a model result. A fund that stays flat against GDP pays out at most (r - g) x assets. With r 4.74% (register mean), g 1.57%, and year 1 to 10 take of 4.2% of GDP in (a) (`results/398c-funding-decomposition/report.md`):

- the six (7.7% of GDP) need a fund of about 1.1 x GDP;
- the nine (30.96%) need about 8.4 x GDP, and about 11 x at r 4%.

A backstop covers refunds only, so A, B and C share this. And if the envelope pays out all of (r - g) x assets, the fund stops growing against GDP and the gate can stall for good. The retention margin therefore matters as much as the architecture.

## Choices to approve (my proposals)
1. **Commitment.** The brief says "the full prospective commitment of the planned schedule after the step". Read as the whole schedule at completion (31% of GDP), no first step opens at launch. **Proposal:** replaced revenue after the step, D + Delta, per year, as the gate; the at-completion reading as one labelled variant.
2. **Envelope.** Mean of the last 5 years of WDT net of refunds and costs (receipts pulse every 3 years) + net levy + (1 - m)(r - g) x assets; r = 4.74% less running cost, fixed; m = 0.25, with 0 and 0.5 shown.
3. **Tolerances.** A step opens if commitment / envelope is at most 1.00; stricter 0.90 and 0.75.
4. **Persistent shortfall.** Pause at once; after 5 years in a row over the envelope, reinstate by one council step a year.
5. **Gate and council.** The gate sits on top of the proactive council (lag 1); either can stop or reverse.
6. **Buffer K.** 1-in-20, 1 year; 1-in-200, 5 years beside (426c: stress capital 5 to 10% against 17 to 70% of GDP).
7. **B.** Refunds use the whole fund, K included, before the Treasury. Repayment 50% of surplus above S* + L*, interest 1.75% real (410c's `debt_real_rate_pct`); and no repayment.
8. **426c reference.** The rule on main, 1-in-20, 1 year, `commit_share` 0.5. 426c's amended S3 (`commit_basis`) is on its branch, unmerged, run not read; it edits `replacement.py`, so S2 should merge after it or expect a conflict.
9. **Cells.** "14 council cells" with x 10, 34, 70: read as 400c's 14 (a, b x no shock, A1 to A4, bracket up and adverse) at each pace, 42 cells, seeds 20261118, 20261125, 20261201, 500 paths.

With all of the above: 4 arm settings (A, B repaid, B not repaid, C) x 3 tolerances + 2 references = 14 settings, 1,764 runs before the m and K variants, which I would run on the no-shock cells only.
