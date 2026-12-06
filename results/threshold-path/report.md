# 298c: a threshold that descends over time (audit and design)

Status: S3 done (study read). Study run 47701326038 (brief 298c, commit a166bda, 200 paths, 268c council, situation a, seed 20261118); every figure below is from `tables.md` of that run. Later commits (`e597f18` the shadowed-name fix in the batched walk, the `tax_entrants` key only for a descending path, the rule table and tripwire pins, the merge of main) do not touch the sequential walk the driver uses: no effect on the run, not rerun.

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

## Results (run 47701326038)

**Early checks.** Unset, `fixed` and the degenerate descending path (`w_start` 1, `years` 1) each differ from the unset run in 0 cells. 268c's stored D5 row at x 3 is reproduced with largest absolute difference 0 (success 0.95, fund failure 0, six median 43 years).

**Payers (percent of adults, median over paths).** `fixed` starts at 50% in year 1 and reaches 100% by year 100 (the base's own wealth growth). A descending start of 67 times the end threshold has 0% payers until about year 5 and passes 1% in year 14 (N 20) or 36 (N 60); 20 times passes 1% in year 12 (N 20) or 28 (N 60). The count meets the fixed run's level at about year N + 5 (67x, N 20: 60% in year 25, as fixed; N 60: 70% in year 60, as fixed) and equals it from then on. The 10% and 25% years are the 1% year or within a few years of it (67x, N 20: 14 and 18; N 60: 36 and 44): the payer set is a step function of 14 lines, so the count jumps (1, 10, 20, 30 %) and the "first year past 1%" and "past 10%" coincide.

**Receipts (net WDT, GBP bn a year, median over paths).** In year 1 `fixed` raises 57.8, against 11.3 (67x) and 14.4 (20x). The path with a long descent (N 60) stays well below `fixed` until about year 50 and above it from year 60 (846.6 against 549.3; 4,201 against 2,527 in year 100) (the run does not say why; not investigated). N 20 meets `fixed` near year 20 and is above it after. The spikes in years 3, 15, 30, 60 and 100 are the death and heir flows of the six cohorts (G = 30), as in `fixed`.

**Entrants' share of in-life tax.** Nil in most years; 10.6% in year 15 and 2.2% in year 20 (67x, N 20), 1.5% in year 20 (20x, N 20). Entry-year tax is small because a line enters on one year's change only (no retroactive tax). The alternative reading (no tax in the entry year) would remove at most these shares.

**Acceptance.** `fixed` unchanged and degenerate equals `fixed`: met (0 cells, run 47701326038). Entry-year, no-retroactive-tax and identity tests: in `test_threshold.py`, green in `standard-checks` run 47705732293 on the pull request. Payers rise from a small number to the base's half and on: met (table above); first years past 1% and 10% stated. Entry reading stated with its alternative: met.
