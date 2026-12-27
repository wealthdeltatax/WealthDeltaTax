# 523c S1: the kept suggestions checked against the code

Checked 2026-12-27 on `main` at `26bbfdc9` by reading code and files. No model run was made, so a verdict marked (not rerun) says only that the code named has not changed in a way that would settle it. Line numbers are on that commit. The guru marks statuses; `project/brief-suggestions.md` is unchanged.

Verdicts: **fixed** (done, or the work was built), **still true**, **moot** (overtaken, so nothing to do). "Part" rows are counted as still true.

| # | Entry (short) | Verdict | Evidence |
|---|---|---|---|
| 1 | Revenue calculator fetches `rates_model.py` | still true | `website/site/tools/revenue_calc.html:248`; `website/site/_quarto.yml:9`. Parked by the author |
| 2 | 179c: `builtins.sum` targets | still true (not rerun) | `core/kernel.py:331`, `:526`, `:530`, `:744`; `core/household.py:36`, `:82` |
| 3 | No decision line for I-D1h to I-D1p | still true | `model-specs/judgement-decisions.md`: no match for those ids |
| 4 | The refund step can charge the family | part: fixed for the household arm, legacy arm keeps its stake | `core/kernel.py:345` (legacy branch of `_refund_cash`) |
| 5 | Account residual omits the written-off lien | still true | `runner/arm.py:332`: residual has no `wo` term |
| 6 | `pre` treats a rounding remainder as a live line | fixed (241c, `aa8458a2`) | `runner/arm.py:161`: dead is `abs(N0) <= 1e-7` |
| 7 | Rich List total and count do not scale | still true | `core/base.py:17`, `:43` |
| 8 | Added zero-wealth adults move the household arm | still true (not rerun) | kept by the guru for population work; `runner/arm.py` |
| 9 | O7 unit is pp, cells are ratios | still true | `model-specs/outputs.yml:41`: `unit: pp` |
| 10 | 259c: price the state's risk | still true | only `results/259c-welfare-check/report.md` and `271c-welfare-risk` name a risk premium |
| 11 | 259c: non-payer share against the old £2m threshold | moot | `project/WDT.md:27` sets the threshold at about £150,000; the old paper is superseded |
| 12 | 259c: non-payer wealth paths by age | still true | no such setting in the household arm |
| 13 | 259c: paper corrections (17.4 bp) | moot | `papers/legacy/19_Taxpayer_Welfare.md:165`; legacy papers are not updated |
| 14 | 263c: ramp or release test for the funding ratio | still true | no `funding_ratio` or ramp in `core/replacement.py` |
| 15 | 263c: rank stall rules at 1,000 paths | still true | a method rule, not written into a study guide |
| 16 | 266c: one tax at a time with phase two | fixed (277c) | `project/briefs/done/277c-*.md` |
| 17 | 266c: break-even growth at 1,000 paths, finer x | still true | no such run found in `results/` |
| 18 | 266c: base fall after a cut in the replacement rule | still true | no such switch in `core/revenue.py` or `levers.json` |
| 19 | `levers.csv` misses lever keys | part: the named keys now have register rows; no test | `model-specs/lever-register.md:37` to `:71`; `out/final_run.py:125`. Without a key in the register: `axes`, the `effect_*` keys, `fund_cost`, `horizon_years`, `pack_mappings` |
| 20 | Register order default, statuses, ranges stale | fixed | `model-specs/lever-register.md:70`, `:85`; no "in flight" left |
| 21 | Keys with no reader; `pace_carry` ignored; floor untested | part: the two dead keys are gone; the rest stands | `runner/fund_switches.py:41`; no test names `gov_cost_floor` |
| 22 | `runner.py` over budget | still true | 671 lines; readers at `runner/runner.py:208` to `:233` |
| 23 | 343c B1 to B4 | fixed | `core/waterfall.py:378`, `:49`, `:188`; `core/fund_design.py:95`; `core/levy.py:44`. C1 and C3 (wording claims) not checked |
| 24 | Re-solve x under the external line anchor before 288c | moot | 288c has run; `levers.json:133` default is `arm` |
| 25 | Bounded wealth to GDP ratio | still true | no mean reversion in `core/` or `levers.json` |
| 26 | `receipts.csv` source and vintage | fixed | `data/country-packs/GBR/manifest.json:45` to `:51` |
| 27 | `fund_cap` replace cells end with L 0 | part: L 0 explained (360c) and `replace_safe` added; `l_bound` doing nothing unexplained | `model-specs/fund-cap.md:11`, `:13`; `results/350c-fund-middle-path/report.md:52` |
| 28 | Price the release with the L* it creates | fixed (361c, as `replace_safe`, default off) | `model-specs/fund-cap.md:13`; `core/waterfall.py:32` |
| 29 | One pin file for the Python environment | still true | `.github/workflows/model-checks.yml:97`; `study-reusable.yml:14` |
| 30 | Per-seed rows of the 359c pace map | still true | `results/268c-council-scenario/pace_map_tranche.csv:1`: no seed column |
| 31 | 356c pace map names no run | still true | `results/268c-council-scenario/pace-map.md:3`, `:4` |
| 32 | Run 8 grid cases are 10,000 paths, not 3,000 | still true | `run-record.md:5` of run 8; `model-specs/limitations.md:146` |
| 33 | Bloc and `maj50` carry no duration | still true | `core/support.py:291`: means over paths |
| 34 | 75% success line in older studies | part (403c) | `results/268c-council-scenario/run.py:55`, `:247` |
| 35 | Headline run does not write the three axes | fixed | `results/292c-headline/run.py:346`, `:351`, `:802`. The old tiers stay at `:308` |
| 36 | 397c: account closure tolerance | fixed | `core/household.py:87`: relative `1e-8` |
| 37 | `results/INDEX.md` missing folders | still true | 15 of 204 folders not named |
| 38 | `rate_control` drops a descending or triggered path | still true | `runner/runner.py:344` sends it to `_controlled`, which builds the path from the controlled settings only (`:377`) |
| 39 | Two lists still conflict between lever briefs | part: `lever_smoke` is now a folder; the ranking csv is still one ordered file | `model/model_v3/lever_smoke/`; `model-specs/parameter-provenance-ranking.csv` |
| 40 | 268c stored counts do not reproduce | still true (not rerun) | `results/311c-effects-stage-one/run.py:58`, `:154` |
| 41 | The base moved; productivity lowers the fund | still true (not rerun) | no bisect or trace found |
| 42 | `waterfall.py` takes every lever's hook in one loop | fixed (420c, `a531ad91`) | `core/waterfall.py:149` to `:151` |
| 43 | Dashboard test pins the ledger row count | still true | `tests/project/tools/test_dashboard_build.py:68` (now 45) |
| 44 | O7 and OD1 on 3.5% consumption | still true | `runner/out_support.py:107`; `data/input-register/inputs.json:2099` |
| 45 | Valuation paper: incentive and launch scrutiny | still true (a note for a paper not yet written) | none to check |
| 46 | DR and TP chambers, what to measure | fixed (445c) | `results/445c-chambers/` |
| 47 | Assessment windows study | fixed (446c) | `project/briefs/done/446c-*.md` |
| 48 | Systematic novelty review | still true, not commissioned | `project/inbox/index.md:162` |
| 49 | Residual-gap fund target; reversible retirement | still true, not briefed | no forward fund target or tranche reversal in `core/replacement.py` |
| 50 | 453r: ranking csv cannot hold register rows | still true | `project/tools/build_parameter_provenance.py:207` to `:214` |
| 51 | I-T5d low and high are two measures | part: `high` is now empty; whether 477r's note was ingested in full was not checked | `data/input-register/inputs.json#I-T5d`; `research/source-check/ledger.csv:242`, `:243` |
| 52 | 479c design mean window lengths | still true | `results/479c-council-design/design.md:76`, `:77` (2.2, 5.2) against 2.36 and 5.14 as dealt |
| 53 | B7: step council levels inside one walk | fixed (491c) | `core/stepping.py`; `levers.json:24` |
| 54 | The council's release is not recorded | fixed | `core/record.py:131` counts `release_cut` |
| 55 | `R` omits `release_cut` | still true | `core/waterfall.py:417` |
| 56 | Coverage may count refunds twice | still true as coded; awaits a guru ruling | `core/waterfall.py:393` |
| 57 | 506c driver counts units twice | still true | `results/506c-tolerant-zone-width/run.py:146` to `:162`; `core/revenue.py:236` |
| 58 | The walk's wealth base leaves out units | part: payer and base records fixed (519c); the asset threshold index still leaves them out | `core/revenue.py:199` to `:204`, `:277`; `_threshold` at `:140` |
| 59 | A window delays a Route D reset bill | still true | `core/revenue.py:259`; `core/window.py:83` to `:92` |
| 60 | Route B and D liens reduced only by their own route | still true | `core/kernel.py:390` to `:416` |
| 61 | A corrective auction can lower a value | part: never lowers with `route_d_auctions` on (518c); the default is off | `core/kernel.py:613` |
| 62 | Estate refund and declared values before 508c | fixed (518c, PR 339) | `levers.json:56`, `:190`; `project/decisions.md:13` |
