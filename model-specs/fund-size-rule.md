# The fund-size rule (brief 426c)

The fund reaches 18 to 31 times GDP in the tested council cells. It is not sized by a cap: the cells carry no `fund_cap`, and the L target (n times the retired taxes plus the next step) is a floor, not a size. The fund grows because its return exceeds what it pays out (398c, 408c). The rule sizes it from four actuarial questions instead.

## The target
For year t on a path, in pounds (core/fund_size.py):

| term | question | reading from the model's records |
|---|---|---|
| a | accrued refund provisions | `SETTLE` (0.5) x the year's refund claims + the refunds still unpaid. The model settles refunds in the year; the half year is an assumed settlement lag |
| b | 12-month liquidity | (1 + `BUFFER` 0.25) x (the year's refund claims + operating costs + the planned draw). This year's flows stand for next year's |
| c | joint-stress capital | the refund-claims shock (the 1-in-n claims of the next h years above their median, in units of GDP) + lam x T, lam the 1-in-n loss share of a fund held h years. Both are quantiles over the paths' own draws of return and refund claims, so the claims and the asset loss are joint by construction; lam is cut at 0.9 |
| d | replacement commitment | max(D - take, 0) / max(r - g, 0.01): the replaced revenue the year's receipts (net of refund claims) do not carry, as a perpetuity at the median return less the median GDP growth |

T = (a + b + shock + `commit_share` x d) / (1 - lam), so a + b + c + `commit_share` x d = T. The levers: `fund_size_rule` (off by default), `fund_size_confidence` n (1-in-n, above 1; 20), `fund_size_horizon` h (whole years; 1), `commit_share` (0 to 1; 0.5). The constants are not levers (426c: no new inputs).

## The commitment base (S3, amended 2026-12-16)
The first S3 (`results/426c-fund-size-rule/report_s3.md`) read d from the revenue replaced so far: zero at launch, so T was the stress capital alone and the rule released the early surplus. `commit_basis` (required with the rule on, no default; each is a labelled arm):
- `full`: d of the whole planned schedule from launch: every tax at its original size (the council's `full_demand`), net of the year's net receipts. Without a council there is no schedule and D stands.
- `incremental`: d of the revenue replaced so far, as built, with a release that cannot spend what the next steps need: the ceiling is T + `commit_share` x (the next planned step's revenue) / (r - g), less S, never below L*.
- `as_built`: the first reading, no guard, kept to explain the first S3.

## The release
The hook (`fund_size`, in `year_hooks` before `fund_cap`) sets the year's ceiling for L at T less S, never below L* (the fund's own target, as `fund_cap` takes a multiple from 1). `fund_cap`'s release then takes L above it with the same gates (S at target, the cover floor, deferred refunds) and the same use (`cap_release`: replace by default, rebate). S, the short reserve, keeps its own target, so the fund is T only where T exceeds S + L*; below that the fund is S + L*. The rule is a form of the cap: not with `fund_cap` or `fund_cap_gdp`. With a council it acts as the GDP form does (391c): the release is an extra source of replacement, and in a council reversal year it is skipped (`cap_skipped`).

## Simplifications (each stated)
- The model settles refunds in the year; term a uses an assumed half-year lag.
- The hook cannot see next year, so b and c use this year's flows and the cross-path distribution of the draws, not the path's own future.
- The commitment is a perpetuity at the median return less growth; the stream is the year's D net of net receipts, not a forecast.
- Neutral: with the lever off, no hook is registered and every number is as before (the lever smoke list and the tripwire).
- Records with the rule on: `size_a`, `size_b`, `size_c`, `size_d` (commit_share x d) and `size_T`, (T, P), pounds.
