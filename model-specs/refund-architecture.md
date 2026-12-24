# Refund and replacement architecture (brief 431c)

Three switches in `model/model_v3/core/architecture.py`, all off by default, with no default choice between the arms. The choices were approved by the author on 2026-12-16 (`results/431c-architecture/inventory.md`).

## Arms
| Arm | Switches |
|---|---|
| A, fund only | `ringfence=on`, `promise_regime=rule`, `sustain_gate=on` |
| B, repayable Treasury backstop | `ringfence=on`, `promise_regime=backstop`, `repay_share=0.5`, `repay_rate_pct=1.75` (and `repay_share=0`, no repayment), `sustain_gate=on` |
| C, pooled, strict priority | `promise_regime=rule`, `sustain_gate=on` (the waterfall already pays refunds first) |
| Reference 1 | the current council, no gate (its backstop is unlimited, repaid from all surplus, no interest) |
| Reference 2 | 426c's `fund_size_rule` |

The proactive council (lag 1) is on in every arm.

## Ring-fence
K = the joint-stress capital of 426c (term c of `core/fund_size.py`) with no replacement share. Replacement draws and planned cut draws may not take L below K; refunds and the running cost may. The planned draw in K's liquidity term is last year's. Refused draws are recorded (`ringfence_held`); a refused replacement is unpaid replaced revenue (`unmet`).

## Recovery rule
`repay_share` of the surplus above S* + L* repays the claim; the cuts may use the rest. `repay_rate_pct` accrues on the claim each year, real (`gov_interest`).

## Gate
A step opens only if commitment <= `gate_tolerance` x envelope.

- Commitment, a year: `step`, D + Delta (replaced revenue after the step); `completion`, every planned tax at its full size.
- Envelope: mean of the last 5 years of (receipts, levy included, less refund claims and operating cost) + (1 - `gate_retention`) x (r - g) x (S + L), not below 0. r is `gate_return_pct` less the running cost; g is the run's median GDP growth.
- A shut year opens no planned or extra cut. After `gate_years` years in a row with D above the envelope (tolerance not applied), one council step a year is reinstated until D is back inside.
- The council still applies: either can stop or reverse a step.

## Limits
- K's stress is read from the run's own paths (foresight), as in 426c.
- r and g are fixed for the run; the envelope is a test rule, not an actuarial valuation.
- A backstop covers refunds only. Replaced revenue the fund cannot pay stays unmet in every arm.
