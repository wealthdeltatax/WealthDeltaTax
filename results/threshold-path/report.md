# 298c: a threshold that descends over time (audit and design)

Status: stage S1 (audit, lever, neutral check). Study results (S2, S3) are not in this file yet.

## Audit

**Where the index factor enters.** `idx` (cumulative GDP-per-head growth, or ones) is used in two places: the threshold, as `rate_fn(W_new / idx)` in `kernel.assess` and as the payer test `W >= w_min * idx` in the two walks of `core/revenue.py` (`_walk_batched`, and the phase loop of `run_lines`); and the income allowance, `book.inc_left = book.inc_allow * idx` in `kernel.step_year` and `kernel.step_death`. Only the first is the threshold. The change is a separate factor `thr = idx x phase(t)` for the first and `idx` kept for the second.

**What a line below the threshold does today.** Every wealth line of the base is walked every year. The schedule returns 0 below `W_min`, so a line below it pays nothing and is refunded nothing; the payer flags (`payers`, `entries`, `exits`, `wbase`, `wtau`) read `W >= w_min * idx`.

**Entry and the basis.** The kernel taxes the change in declared wealth, `L = rate(W_new / thr) x (W_new - W_prev)`, and rebases `W_prev` to `W_new` every year (`rebase`). A line that is below the threshold therefore carries no tax history: when the threshold falls past it, the line is taxed on that year's own change at the schedule's rate and on nothing earlier. There is no retroactive tax.

**Base.** The base is built at the end threshold (`threshold_ratio` x median house price per adult), so every line at or above the end threshold has income and liquid data (`base.py` raises otherwise). A descending path starts above the end threshold, so no new line is needed and the base is unchanged.

**Modules changed.** `core/threshold.py` (new: `phase`, `setting`); `core/kernel.py` (`thr` argument of `step_year` and `step_death`, passed to `assess`); `core/revenue.py` (`threshold_path` argument, `th = idx x phase` in both walks, the new per-year output `tax_entrants` only when the path is not fixed); `core/burden.py` (`line_flows` refuses a path: the legacy arm does not walk one); `runner/runner.py` (Ctx field `thr`, read from the lever; `env_of` passes `threshold_path` only when it is set); `levers.json` (`threshold_path`, default `fixed`); `model-specs/architecture.md` (budget row `core/threshold.py` 80 / 120; totals 7,820 / 5,613). `runner.py` stays at its 400-line budget (the new field shares a line).

**Neutral by construction.** With `fixed` the phase is `ones`, `idx * 1.0` is bit identical to `idx`, no key is added to the output and the lever is not passed on, so a fixed run and its record are as before. The check is `standard-checks` on the pull request and the 268c numbers on the 1,000-path run; a degenerate descending path (`w_start` = 1, `years` = 1) must equal fixed (test).

## Design

`W_min(t) = w_end x idx(t) x phase(t)`; `phase` falls from `w_start` in year 1 to 1 after `years` years by `shape` (`log_linear`, `slow_early`, `slow_late`). The schedule's anchor is `W_min(t)`: a new payer starts at `tau_0` whatever the start threshold.

## Entry reading (stated, with its alternative)

**Taken:** a line enters in the first year its wealth is at or above the threshold. Its basis is its wealth at that year's start, no tax is charged on gains made while it was below, and that year's own change is taxed at the schedule's rate at the new wealth. This is the kernel's rule as it stands.

**Alternative:** no tax in the entry year at all (the line is assessed from the year after). It would lower receipts from entrants by one year's tax on each entering line and needs a flag in `assess`. Not built; the `tax_entrants` output gives the size of the difference (the entry-year tax).

## Limits to state

- The payer set is a step function of the 14 wealth lines: the count of payers moves in 14 steps, not smoothly.
- Outputs that take `base.wealth >= base.w_min` as the payer set (burden by decile, `out_support`, the bloc of 296c) ignore the path.
- The legacy-arm walk (`burden.line_flows`) does not support `descending`; the household arm with a tap does.
