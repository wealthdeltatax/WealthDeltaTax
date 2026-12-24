# 353c: reproduce-first diagnostics from the 345c triage

Each item was reproduced on main by the stated command, run on Actions (study run 48623851832, commit of the PR 134 head at the time; the first run, 48547774257, gave the same items 1 to 3). No model file was changed. The driver is `results/353c-triage-diagnostics/run.py`; its output is `tables.md` in the run's log. Proposed statuses are for the guru to take or not.

| # | Entry | Reproduced? | Proposed status |
|---|---|---|---|
| 1 | F1 and CK1 fail on a constant path (five-year cycle) | No: gone for the failure as written | **drop**, with a note on the M1a spikes |
| 2 | Account residual and I1 under `gdp_paths` with market paths | No | **drop** |
| 3 | O1e: M1 constant in the generator mean | No: M1 moves with the mean | **drop** |
| 4 | Household arm not neutral to added zero-wealth adults in decile 1 | Yes | **keep** (conditional on population work, group E) |
| 5 | 0.16 pp gap, decomposed against realised wealth growth in decade 1 | Yes, unchanged | **drop** (low value) or leave |

## 1. F1 and CK1 on a constant path (10 phases)
Commands: `python -I model/studies/f1-household/f1_household.py f1 --points median_mid --n 20` and `... ck1 --points median_mid`.
- **F1, constant path (4.74%).** With 10 phases the relief first falls below M1d at year 63, 63 and 61 on the three schedules shown (`tm50_k1_r050`, `tm70_k1_r050`, `tm90_k1_r050`), outside the short window; 140c, with 6 phases, had year 13 in every row. P3 to the end of the short window is **0.00** (140c: 0.29 to 6.90 over its rows, 2.0 at the median point), so F1 at tolerance 0 passes on the constant path.
- **CK1 (fixed sinusoidal path).** At amplitude 0 the short-window P3 is 0.00 on both schedules read; 140c had 2.03 (`tm50`) and 1.84 (`tm70`). The largest amplitude with P3 zero on every smaller one is now 5 on `tm50_k1_r050` (140c: 6) and 6 on `tm70_k1_r050` (140c: none, it failed at amplitude 0). So the constant-path failure is gone and the schedule that failed at zero amplitude now holds to 6.
- **What remains.** M1a still spikes in single years of the constant-path trace (7.32 at year 30 and 6.14 at year 100 on `tm90_k1_r050`, about 1.0 in years 10, 20 and 50): a cycle exists, but not the 5-year one and it no longer breaks F1. I did not trace it.
- **The reproduction check** (`f1_household.py check`) could not run: it reads `results/124c-household-arm-run/grid_results.csv`, which is not in the repo. The 12-digit reproduction of 124c therefore stays unchecked.
- **Status:** drop the entry as written; the spikes are a note, not a brief.

## 2. Account residual and I1 under `gdp_paths` with market paths
Command: `python -I model/studies/household-arm-run/run_grid.py --paths 200 --points min_mid,median_high --no-legacy --market-paths --gdp-paths indep`.
- `min_mid`: account residual 2.4e-11 (148c: 3.5e-4 at year 99 on one lien-carrying line), ledger tie 3.0e-12, I1 held.
- `median_high`: I1 held (148c: raised at path 89, line 7, year 95); account residual 1.1e-9, ledger tie 1.1e-9 (first chunk: year 89, path 68).
- Two things I did not explain and did not need to: `unpaid_B` is 0.385 at `min_mid` (2,410 path-phases) and the `median_high` ledger tie is 1.1e-9 rather than 1e-11. Neither was in the entry.
- The entry's 148c rerun used `ratio 0.25`, which this command does not set; the reproduction is of the stated command.
- **Status:** drop. The kernel and the walk have changed since 148c and the failure is gone.

## 3. O1e: M1 constant in the generator mean
Direct evaluation on the household arm (median_mid, market fund, `S_central` of the 194c named file, 50 tornado paths, `I-D1a` set to the value):

| mean % | 0 | 5 | 10 | 15 |
|---|---:|---:|---:|---:|
| short-window M1 | -0.5032 | 0.2501 | -0.3745 | -0.9708 |

The household arm reads `RET['mean']` (the generator mean feeds the GDP paths and the market returns); 201c already brackets O1e roots at 0 and 15. M1 is **not** constant. One thing to note: it is not monotone either (two sign changes in these four points), so a bisection from 0 to 15 returns one of two possible roots. **Status:** drop the entry; the non-monotone shape is a note for whoever reads the O1e range.

## 4. Neutrality to added zero-wealth adults in decile 1
Command: `python -I results/227c-population/driver.py --paths 200` (the 227c driver, unchanged), compared with the stored `results/227c-population/results.json`.
- **Legacy arm:** neutral to about 1e-15 in every case, as stored.
- **Household arm:** the mean L backstop draw rises with the adults added: +1.3%, +2.9%, +5.6% (25-year inflows low, principal, high), +2.6%, +5.7%, **+13.5%** (50-year), and +6.8% for the +25% adults-only control. The stored 227c figures were -2.0% to +14.4%. The 25-year cases differ from the stored ones (+1.3% against -2.0%, +2.9% against -0.5%, +5.6% against +2.3%): the arm has moved since 227c, so the worst case (+13.5%, stored +14.4%) holds and the small cases now rise with the inflow.
- **Not traced.** The route is still unknown (saving and pension accrual on the added adults, `arm.py`, is the 227c guess). Nothing in this run separates it.
- **Status:** keep, conditional on population work (group E). When a population setting is built, one small c brief traces the route; until then no brief.

## 5. The 0.16 pp gap in decade 1
Command: `python -I results/235c-rate-trace/trace.py --paths 200` (235c, unchanged).
- Decade 1 at each of x = 1, 5, 10: realised all-line wealth growth 1.573%, GDP growth 1.570%, the wealth tax's drag 0.693% of wealth: the rows I read match the stored `growth_by_decade.csv` to the digit. The file as a whole is not byte-identical to the stored one; I did not find which later rows differ.
- So the arithmetic is as in 235c: the decomposition gives 1.41% against 1.573% realised, a gap of 0.16 pp. Not separated: the 235c candidates (deferred tax not yet drawn, mean of path growth against growth of the mean).
- **Status:** drop. Realised growth is within 0.003 pp of GDP growth, which is the finding 235c used; the 0.16 pp is a bookkeeping difference between two ways of summing, with no model consequence.

## Not done
- `f1_household.py check` (stored file missing); the M1a spikes (item 1); the route of item 4; which rows of `growth_by_decade.csv` differ (item 5).
- Item 3 at more than the 50 tornado paths of the `quick` size.
