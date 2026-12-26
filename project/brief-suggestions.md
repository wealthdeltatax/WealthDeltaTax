# Brief suggestions

Any agent appends here when it finds a problem that needs its own brief and is outside its current brief. Do not fix it. The guru reads this file, writes briefs for the worth-doing entries, and marks each `briefed NNN` or `dropped (reason)`. Only the guru changes an entry's status.

Entry format, newest at the bottom:
```
### <short title>
- Found by: <role / brief>, <date>
- Where: <files or area>
- Problem: <what is wrong, with a number or an error message>
- Suggested lane: g | w | c | r | s
- Status: open
```

### `wdt_analytics` does not import
- Found by: guru review of 006c, 2026-11-15
- Where: `model_v1/wdt_analytics.py` (was `model/`)
- Problem: `import rates_core` fails with ModuleNotFoundError; the module is now `rates_core1.py`. Present before 006c (baseline 16b06df has only `rates_core1.py`). Legacy; may be moot after the audit 001c.
- Suggested lane: c
- Status: taken (brief 058c)

### Revenue calculator fetches a file that no longer exists
- Found by: brief 010s, 2026-11-15
- Where: `website/site/tools/revenue_calc.html`, `website/site/_quarto.yml` (resources)
- Problem: both name `model/rates_model.py` (now `rates_core1.py`, and not published), so the calculator probably fails. Needs the author's decision (fix, replace or remove); architecture doc Issue 16.
- Suggested lane: s
- Status: parked (author, 2026-11-16): a new revenue calculator comes after model v3.

### Hardcoded Zenodo sandbox token
- Found by: brief 004s, 2026-11-15
- Where: `website/build/zenodo_upload.py`; git history
- Problem: a sandbox token is in the source (Issue 7). The author revokes it; then read it from an environment variable.
- Suggested lane: s
- Status: wontfix for now (author, 2026-11-16): Zenodo sandbox is a non-critical test environment.

### Site build leaves tracked files modified
- Found by: brief 003s, 2026-11-15
- Where: `website/registry/contents.yml`, `site/pages/glossary.md`, `literature/references.json`
- Problem: the build rewrites them (561 + 244 changed lines in the first two) so it is not `git status` clean. Needs the author's decision on whether they stay tracked.
- Suggested lane: s
- Status: done 2026-11-16: `references.json` and `glossary.md` untracked and ignored; `contents.yml` stays tracked (hand-written titles; the build only syncs it).

### Rename the wdt-web skill to wdt-site
- Found by: author, 2026-11-16 ("i might even rename wdt-web to wdt-site for consistency")
- Where: `.claude/skills/wdt-web/`, `project/skills/wdt-web.skill`, the role name `web` in `AGENTS.md`, `project/agents/`, `project/OVERVIEW.md`, and the claude.ai account skill
- Problem: the lane letter is `s` (site) but the role and skill are called web. Not decided; the author may do it.
- Suggested lane: g
- Status: dropped (author, 2026-12-10: leave as wdt-web)

### RATES 0.35% burden uses terminal wealth, M2 in metrics.md uses start-of-year wealth
- Found by: research / brief 012r stage B4, 2026-11-17
- Where: `papers/legacy/8_Rates_and_Revenue.md` (burden table, "Revenue-weighted average 0.35%"), `papers/legacy/8a_Rates_and_Revenue_Appendix.md` B.3.3, `model-specs/metrics.md` M2
- Problem: the paper's 0.35% is tax over post-settlement terminal wealth (N = 30), weighted by terminal wealth. M2 is the tax-weighted mean of T_i/W_i with W_i start-of-year wealth. From the printed tables the same tax gives 0.39% on terminal wealth, about 1.2% on a crude path average and 4.1% on starting wealth (`research/notes/012r-b4-derivations.md`). The claim "structurally below the 1 to 2% of stock levies" holds only on the terminal denominator. The author has to choose M2's denominator, then writing may need to state it in RATES.
- Suggested lane: g
- Status: closed 2026-11-16 (author: start-of-year, `metrics.md` M2 denominator, `stage-c-decisions.md`), reconfirmed 2026-11-20; writing states the denominator in RATES when the papers are rewritten.

### Validator and fixture ignore `line_horizons`, so a final model file cannot pass V7 (OW3)
- Found by: code / brief 056c, 2026-11-18
- Where: `model/tools/validate_outputs.py` (`load_entries`, V7 coverage), `tests/model/data/make_fixture.py`, `website/notes/site/hooks.md` 3.4; also the `run` fields `pack_sha256`, `pack_country`, `levers_sha256` (A6), which V8 reports as unknown (V12 warning)
- Problem: `outputs.yml` gives OW3 line M15b the horizon `transition` only (A3), and the output layer writes only those cells. The validator expects the full product, so a `--final` check of a complete file fails with `V7 error OW3: 30 cell(s) missing`; the fixture still holds 90 OW3 cells. Provisional files pass (V7 is a warning). Needs the validator to read `line_horizons`, the fixture to follow, and A6 fields accepted.
- Suggested lane: c
- Status: taken (brief 058c)

### Register I-D4a (wealth to GDP 5.94) disagrees with the pack GDP
- Found by: guru review of 067c, 2026-11-19
- Where: `model-specs/inputs.md` I-D4a; `data/country-packs/GBR/wealth_distribution.csv` (`wealth_total` all 13,568, `gdp` 2,211.48)
- Problem: the pack gives 13,568 / 2,211.48 = 6.14; the register central is 5.94 on calendar-2021 GDP of 2,284 (OECD via FRED, not held). The base reads the pack, so the register row and the pack disagree on the same ratio. Decide whether the register row is recomputed from the pack (a `(J)` row, author decides) or the pack GDP is replaced
- Suggested lane: r
- Status: briefed 355c (author: recompute from the pack, 2026-12-10)

### Pack rebuild needs a full git history
- Found by: guru review of 067c, 2026-11-19
- Where: `model/model_v3/pack/build_gbr.py` `added()`
- Problem: the manifest `retrieved` dates come from `git log --follow` of each source file (066c). In a shallow clone the builder writes 2026-11-17 for every file and the committed manifest (2026-09-30 and 2026-11-15) is not reproduced, so the byte-identical rebuild check fails there. It passes in a full clone
- Suggested lane: c
- Status: dropped (345c triage, 2026-12-10: every rebuilding workflow checks out with fetch-depth 0)

### I-D4b central assumes fewer adults per household than I-D4h
- Found by: guru review of 069r, 2026-11-19
- Where: `model-specs/inputs.md` I-D4b (central, method of `012r-b1-derivations.md`) and I-D4h
- Problem: I-D4b's central implies 1.77 adults per household; I-D4h's central, read from Tables 2.9 and 2.11, is 1.93 and counts people 16 and over. The two rows can drive different adult counts in `base.py`. Author to choose whether I-D4b's central is recomputed with 1.93 and whether an 18-and-over count is needed (the author could upload ONS mid-2021 population by age to separate the 16 and 17-year-olds)
- Suggested lane: r
- Status: dropped (fixed: I-D4b and I-D4c use I-D4h 1.93; 345c triage)

### Fixture fake numbers are positional, so inserting an output shifts pinned test values
- Found by: guru / 079g, 2026-11-20
- Where: `tests/model/data/make_fixture.py`; pins in `tests/website/hooks/test_hooks.py` and `tests/website/hooks/test_cli.py`
- Problem: adding O2d to the manifest changed every later fixture number (CK1 P1 4.6 to 2.8, O3 1.00 to 1.30), failing five pinned hooks tests. Every manifest addition will repeat this.
- Suggested lane: c (derive each fake number from a hash of the output id, cell key and field, so only new cells appear; re-pin once)
- Status: done 2026-11-20 (091g `e64fd95`: numbers keyed by cell)

### F1 and CK1 fail on a constant path because deaths settle in a five-year cycle (six phases)
- Found by: code / 140c, 2026-11-23
- Where: `model/model_v3/core/revenue.py` (`run_lines`: `n_phase` 6, `G` 30; the fund's payout); read in `results/124c-f1-household/f1-household.md`
- Problem: under the household arm on a constant 4.74% path, M1a is about 1.0 of GDP in four years of five and 11 to 12 in the fifth (years 10, 15, 20 ...), the fund pays each lump out over two years, and relief runs 7.3, 7.3, 3.8, 3.8 against M1d 4.74. Relief first falls below M1d in year 13 in all 15 (point, schedule) rows and P3 to the end of the short window is 0.29 to 6.90, so F1 at tol 0 cannot reach 75% even with no volatility. Over years 10 to 14 relief sums to 29.85 against 23.70 for M1d. Not tested here: whether more phases or a longer payout window remove it, and whether the legacy arm's year-13 shortfall in 083c has the same cause.
- Suggested lane: c (diagnose by varying `n_phase` and the payout window on the constant path, no rule change), then g
- Status: dropped 2026-12-10 (353c: not reproduced; note: M1a still spikes in single years, untraced)

### Run fields the acceptance step reads are unknown to the validator
- Found by: code / 057c, 2026-11-23
- Where: `docs/model-v3/outputs.yml` `run_fields_added`, `pipeline/validate_outputs.py` RUN_FIELDS; `acceptance.md` step 5
- Problem: `run.py` writes `seed`, `level2_draws`, `level2_paths` and `unfilled_paths` (step 5 asserts on them) and V12 warns `unknown field` for each; also OT1 cells carry the swing as lo to hi (signed effects are not in the file) and 12 OP6 cells have no series (V10 warnings).
- Suggested lane: g (add the four fields to `run_fields_added`), then c
- Status: dropped (the four fields are in RUN_FIELDS; 345c triage)

- 057c: O1e on the household arm: short-window M1 is constant in the generator mean (1.1236 at 0 to 15 percent, all three schedules), so no break-even exists. Check whether the household arm reads `RET['mean']` in M1 before the O1e output is specified for it.
### architecture.md budget total is 200 short of its rows (switches.py)
- Found by: code / 139c, 2026-11-23
- Where: `model-specs/architecture.md` line 226 (the `**Total**` row of the line-budget table); `tests/model/model_v3/test_budget.py::test_block_sums_equal_the_stated_totals`
- Problem: the test fails on a clean `origin/main` (7d60b86): the rows sum to 6,260 lines against a stated total of 6,060. The new `model/model_v3/runner/switches.py` row (budget 200, added in the 2026-11-23 housekeeping commit) was not added to the total. The model_v3 suite shows 1 failed, 349 passed.
- Suggested lane: g (the table is the guru's; a one-number edit)
- Status: dropped (fixed; test_budget passes; 345c triage)

### Account residual and I1 under `gdp_paths` with market paths
- Found by: code / 148c, 2026-11-24
- Where: `household-arm-paths.md` section "Per-path GDP growth"; `model/model_v3/runner/arm.py` (`pre`, `settle`, the lien carry), `flow_switches.py`; reproduce with `run_grid.py --paths 200 --points min_mid --no-legacy --market-paths --gdp-paths indep`
- Problem: the `ratio 0.25` rerun gives account residual 3.5e-4 at year 99 on one lien-carrying line (2.1e-11 with no GDP path, 2.4e-11 at 1% of the deviation); `median_high` with market paths and `indep` raises I1 (path 89, line 7, year 95, family value 0.00161 against class total 0.00167). Not root-caused. Brief 148c's criterion "I1, the account identity and the ledger ties hold at all five points" is not met for these two runs.
- Suggested lane: c (diagnosis first; a kernel change is stop-and-report, so the guru decides what follows)
- Status: dropped 2026-12-10 (353c: not reproduced)

### From 165c (code, 2026-11-25)
- Each stage brief: list the hash-pinned files (pack tree, `outputs.yml`, `inputs.md` line 145 as the source of `inputs.json` line 568) as "keep the old text"; the apply tool skips only four lines.
- 162c: the model has two import roots (repository root and `model/`); every `sys.path` insertion changes. Tests that build a throwaway tree and assert on its paths must keep those paths.
- 164c: the prose sweep is by hand (about 94 tokens, 37 `check_agent_docs` findings: old folders whose files went to several places).
- The map decision on the pack folder name (`data/country-packs/GBR`) comes before 160c.

### From 163c (code, 2026-11-25)
- The stage method that worked: `path_refs.py --apply <scratch clone> --only <old prefix>` (one stage of the map), a constructed-path pass for `ROOT / 'docs' / 'model-v3' / ...` chains, then the suites and `path_rewrite_proof.py --only <prefix>`; bring the result back with `git merge --squash`. 164c can use the same (`--only` for its prefixes).
- Files added after the map was written (166c's `reserve-diagnostic` folder and report) have no map row; the guru adds rows for them, or each stage reports them as `not_in_csv`.
- The apply rewrites the `PINNED_ALLOWED` tokens inside `path_refs.py` and the candidate lists of `move_tripwire.py` as if they were references: restore them after each stage (164c: the same two files).
- 180c: a spike that must beat a speed bar should name, in the brief, the profile share of the part it will compile; the brief's Touches left out `arm.py`, where 37% of the household year loop sits. 152c (shared year loop) removes one of the two loop runs per `core_run` and needs no new dependency; it may come before any compiled-kernel brief.

### 179c: level 1 is array-bound; `builtins.sum` and the per-year `asarray` calls are the first targets
- Found by: code / 179c, 2026-11-28
- Where: `results/192c-speedup/profile-after-154c.md` (profile table); `builtins.sum` is 536,000 calls per evaluation and 12% of own time at 1,000 paths (13.8 s of 117 s); `asarray` 1.03 million calls (median size 14), `where` 1.44 million; callers in `kernel.py`, `household.py` (`apply_payment`, `household_step`) and `burden.py` (`m2`, `_cash`)
- Problem: level 1 (75% of `quick`) runs at 1,000-path chunks, 9% fixed time, 1.4x the floor of its numpy calls, so a compiled year loop (180c) will not help it. Python's built-in `sum` over numpy arrays or small lists is the one visible function over 10% of own time; replacing it with `np.sum` or a stacked array changes summation order, so each change needs a tolerance or byte-identity proof (171c).
- Suggested lane: c (a brief for `builtins.sum` callers first, then 152c for the 24% that runs at 20 to 50 paths)
- Status: open

### 189c: the single-operation rewrites of the level 1 year loop gain under noise; the lever is the number of passes
- Found by: code / 189c, 2026-11-28
- Where: `results/192c-speedup/array-passes-189c.md`; `core/kernel.py` `_div`, `core/household.py` `apply_payment`, `core/burden.py` `m2`
- Problem: `builtins.sum`'s own time is the numpy adds inside it (a left-to-right replacement gains at most about 3%); fusing `_div` is 22% faster at 20 paths and 11% slower at 1,000; `m2` with fewer masks is 6% faster but not byte-identical. None is worth a commit on its own.
- Suggested lane: c (152c, the shared year loop, first; then a brief that skips work for lines that cannot pay, which needs the author's view on byte-identity)
- Status: dropped (superseded by the shared loop 152c and the batched walk 197c; 345c triage)

### Year walk: batch the 10 phases into one book
- Found by: code / 197c, 2026-11-29
- Where: `core/revenue.py` `run_lines`, `core/kernel.py` `step_year` and `step_death`, `runner/arm.py` hook
- Problem: every core run walks 10 phases x 100 years = 1,000 `step_year` calls, serially (about 1.3 ms each, call-bound: 10x the lines costs +16% per step at 2 to 20 paths), 94% of the feasibility map (26 s of the map at quick) and the floor of any small run. Batching the phases (one book of 10 x P x L lines, a death step on one phase's slice at a time; no two phases die in the same year) is estimated at 4 to 5x, with a byte-identity proof of its own (197c section 3, idea e).
- Suggested lane: c
- Status: dropped (done: run_lines walks the phases as one book; 345c triage)

### Fund wiring brief, with two defects to fix first
- Found by: guru review of 207c, 2026-11-30
- Where: `core/fund_design.py` `capped_fund`, `tests/model/model_v3/test_fund_design.py`, the runner
- Problem: (1) with `s_b` set and no refund series (None, or all zero as on the household arm) the short target is silently 0 and the cap is `l A` (A = 2: S target 0, cap 6); refuse it as A3 is refused. The committed household `A2 s_b=1.5` row (cap 20.3 against 40.6% of GDP at year 10, 0 breaches) is that case and says nothing about `s_b`. (2) `test_short_reserve_is_refilled_before_the_long_reserve` has an `or` that lets a wrong order pass in year 4. Then the wiring itself (207c report 7.3, 208c report 6.4): runner, household ledger, refund series. Wait for the reserve rulings (208c Asks).
- Suggested lane: c
- Status: briefed 352c (hold; defect 2 only; defect 1 fixed)

### Full-run guards left by 212c
- Found by: 212c, 2026-11-30 (filed by the guru)
- Where: `.github/workflows/model-checks.yml`, `results/181c-final-run/`, `project/tools/check_agent_docs.py`
- Problem: `run_accept` defaults to true (about 5 h on any dispatch that omits it); the merged file carries no run id or SHA; `2026-11-29-run2/validation.md` is committed empty (0 bytes); no local check runs `build_lane_plan.py --check`.
- Suggested lane: c
- Status: briefed 292c (the empty run 2 `validation.md` and a guard test; `run_accept` now defaults to false and the local lane-plan check is in `AGENTS.md` Tests: fixed)

### One grid walk fails identity I1 on household market paths
- Found by: code / 209c, 2026-11-30
- Where: `model/model_v3` household arm with `paths: True`, median saving, mid regime
- Problem: at tau_0 0.04, tau_m 0.9, k_ln 2, ratio 0.25 with 200 paths (tornado stream) the walk raises "I1 fails: the book's family value is not the class total, or its pension is not the pension balance". Switch off; also on 44c6593. 50 paths pass.
- Suggested lane: c
- Status: fixed by 223c (settlement remainders are zero); 0 of 135 walks stop at 200 paths

### Judgement rows I-D1h to I-D1p have no line in judgement-decisions.md
- Found by: code / 209c, 2026-11-30
- Where: `model-specs/inputs.md`, `model-specs/judgement-decisions.md`
- Problem: 9 rows (I-D1h to I-D1p) have no decision line, although the register row checklist asks for one (pending) per judgement row.
- Suggested lane: g
- Status: open


### The waterfall cannot run on the household arm, and three messages blame the wrong thing
- Found by: code / 214c, 2026-12-01
- Where: `model/model_v3/core/waterfall.py` (the `led is not None` refusal), `model/model_v3/core/fund_design.py` (the A3 and `s_b` messages), brief 216c Touches
- Problem: the waterfall refuses every household run because of the public ledger; all three messages say refunds are booked inside the tax line, which they are not (`results/214c-household-refunds/report.md`). Under fixed class gains the arm has no refunds at all.
- Suggested lane: c
- Status: briefed 216

### The refund step can charge the family
- Found by: code / 221c part A, 2026-12-01
- Where: `model/model_v3/core/kernel.py` `_refund_cash` (the `stake` term under the public ledger)
- Problem: `min(rest, E_cash, stake)` has no floor at 0, so a negative stake moves value from the family to the state, booked as tax; every identity passes. Fixed gains (today's run): 9 of 135 walks at 20 paths, total tax up to 13.1% higher than with the refund held at 0; 42 of 1,431 cells of a two-point rough run differ. `paths` on: all 135 walks, largest charge £79.4m per adult. `results/234c-household-headline/part-a.md` section 5
- Suggested lane: c
- Status: fixed for the household arm by 223c (ledger stake held at 0 or above); the legacy arm keeps its stake, its digest is pinned: open for the guru (see results/223c-household-faults/report.md section 3)

### Account residual omits the written-off lien
- Found by: code / 221c part A, 2026-12-01
- Where: `model/model_v3/runner/arm.py` `account()`
- Problem: the residual has no `wo` term, so a dead line that restarts shows residual = `wo` (3.5e-4 in the 148c run at `99170cf4`; up to 1.5e-9 in today's grid at 200 paths). This is the account half of the 148c entry "Account residual and I1 under `gdp_paths`". `results/234c-household-headline/part-a.md` section 6
- Suggested lane: c
- Status: 223c: not changed. 6 of 7 line-years with a write-off already have residual 0, so `wo` is not a pure omission; open (report section 5)

### `pre` applies a year's flow as a ratio of two rounding remainders
- Found by: code / 221c part A, 2026-12-01
- Where: `model/model_v3/runner/arm.py` `pre` (dead-line floor), `reconcile` (threshold)
- Problem: a line with opening total -2.02e-12 and family value -1.95e-12 is treated as alive, and its family value ends 6.2e-5 from the class total (I1, tolerance 1e-7). Reproduced at `99170cf4` with AVX-512 on (the I1 half of the 148c entry); that command no longer stops today, but the code is unchanged. Same family as the 209c stop. `results/234c-household-headline/part-a.md` section 6
- Suggested lane: c
- Status: 223c: not changed, a different floor (remainders just outside 1e-12; 17 walks at 200 paths have a line alive in that band); open (report section 4)

### Screening dashboard (author, 2026-12-02)
- Found by: guru with the author
- Where: new `results/230c-dashboard/` (a file in the repo, linked from the lane plan), built from the 217c sweep records
- Problem: 217c results need a visual form. Agreed: just the author for now, some views may become published outputs; a repo file; the boundary chart (x against political success with the 75% line, both arms, E1 to E3 as a selector) opens the page; filters over saved points only, no model rerun; each view labelled exploratory, arm and commit shown. Views: replacement time by x with the never-reached band; fund health by x; fill-year histogram; settings effect (n, p, o); single-point drill-down with fans; old rule against new. Key outputs with p10 and p90: revenue, S and L balances, refunds, GDP growth, tax to GDP. Needs yearly p10, median, p90 per series for every point saved by the sweep (stage 2, or a follow-up brief), and the full per-path series for a few chosen points. Population: the page says "per adult, stationary population" until 227c reports.
- Possible later additions (author: keep simple for now): paused-cut share by year and other extra series.
- Suggested lane: c (after 217c stage 2; wait for it to finish)
- Status: first provisional page briefed 228 (author, 2026-12-02: on the stage 1 data now; yearly series come with stage 2 or a follow-up)

### A screen of the pause level p needs a measure that can see it
- Found by: code / 229c, 2026-12-02
- Where: `results/229c-p-trace/report.md` section 6; `model-specs/swf-redesign.md` section 9 (political failure share)
- Problem: the political failure share is a binary over 100 years; p 0.5 against 1.0 changes it in 0 to 0.5% of paths while changing the paused years in 22 to 77%. Candidates that do see p: paused years, unmet size (6 to 9% lower at p 1.0, E0), planned cut drawn (E1). A later screen of p or n should name one of them in advance. The pause also began after the six taxes were complete at x = 2% and 5%, so p needs a schedule where phase one is still running when L falls (a smaller or later phase-one step) to be a live lever.
- Suggested lane: g
- Status: folded (320c is done: no pause ever binds; 345c triage)
### Rich List total and count do not scale with the economy
- Found by: code / 227c, 2026-12-02
- Where: `model/model_v3/core/base.py` `build_base` (register I-D4f, I-D4j read as fixed GBP bn and count)
- Problem: scaling households, wealth and GDP by f (uniform population growth) changes the 217c measures by up to 3.6% (political failure +0.5 to +1.0 pp at x 2%, f = 2) because the named list stays at GBP 784 bn and 350 members; scaling the two register rows too restores invariance to 1e-6. Any future population or GDP-level setting must scale them or say they are held. `results/227c-population/report.md`
- Suggested lane: c (with any population setting, if the author builds one)
- Status: open

### Household arm is not exactly neutral to added zero-wealth adults in decile 1
- Found by: code / 227c, 2026-12-02
- Where: `model/model_v3/runner/arm.py` (household hook: per-adult saving and pension accrual by line), `results/227c-population/driver.py`
- Problem: adding adults to decile 1 with no wealth and no GDP leaves the legacy arm unchanged to 1e-13 but moves the household arm's mean L backstop draw by up to 14% (9.13 to 10.45 GBP bn at +41% adults) and some path-level event years; T, fill year and failure shares do not move. The route (saving and accrual on the added adults) is likely but not traced.
- Suggested lane: c
- Status: kept, conditional on population work (353c: reproduces, +1.3% to +13.5% backstop draw; route untraced)

### A path with no payer in the window makes a transition cell empty; a final run would refuse
- Found by: code / 221c part B, 2026-12-02
- Where: `model/model_v3/core/burden.py` `m2` (nan where no one paid); `model/model_v3/out/assemble.py` `_stats` (a non-finite draw: null cell, or `AssembleError` in a final run)
- Problem: with market paths on, one path in 1,000 can have no paying line in the transition window (a crash in year 1: path 712, median_mid, tau_m 0.7, k_ln 1, ratio 1). `quick` has 12 empty cells (O2 overall and O5 diff, transition, S_low and S_central). Fixed gains never had a nan path. Rule needed: leave such a path out and count it (as out_sweeps does), or report it as zero. `results/234c-household-headline/part-b.md`
- Suggested lane: c
- Status: dropped (fixed by 234c: a path with no payer is left out and counted; the 12 empty quick cells are filled)

### The run record's `fund['S']` is the whole stock, not the short reserve
- Found by: code / 233c, 2026-12-02
- Where: `model/model_v3/core/waterfall.py` line 163 (`waterfall_view` renames `stock` to `S` and the short reserve to `S_short`); `results/217c-screening/sweep.py` `series` (217c `S_pct_gdp`) and `sweep_series2.py` (231c `cover_S`, `cover_SL`)
- Problem: the same key `S` means the short reserve inside `waterfall_fund` and the whole stock S + L in the run record, which caused three mislabelled screening series (217c `S_pct_gdp` = S + L; 231c `cover_S` = (S + L)/due; `cover_SL` = (S + 2L)/due). Corrected series are in `*_series3.npz` (`S_short_pct_gdp`, `cover_S_fix`, `cover_SL_fix`). The page brief 230c must read the corrected names. A rename of the view key, or a docstring and test naming the difference, would stop a repeat.
- Suggested lane: g
- Status: briefed 352c (hold)

### Range runs save no median, and M2b has no plain share of income
- Found by: code / 232c, 2026-12-02
- Where: `model/model_v3/out/` (the cell summary behind `outputs.json`); `model-specs/outputs.yml` O2b, O2, O1, OW3
- Problem: in the headline run (`results/234c-household-headline/quick/outputs.json`) 683 of the 1245 p10/mean/p90 cells have `mean: no_central` (and 174 are `no_payer_at_launch`), and no cell holds a median, so the 232c tab shows p10 and p90 only, though the author asked for p10, median and p90. M2b (O2b) holds only the share of payers above a cutoff of 5, 10 or 20 per cent of income, not the burden as a share of income; M15b (OW3) is one value per wealth band for the transition horizon, not a series by year. The tab states each gap and computes nothing.
- Suggested lane: g
- Status: dropped (superseded by the final-run files, 334c; 345c triage)

- 2026-12-02 (235c): the I-D14c register row says `c` is read by `grow_and_consume`, M1a and M2; the household arm never reads it (only the legacy arm does). Correct the row text. Lane: writing or guru; not a code change.
- 2026-12-02 (235c): "Not traced": the 0.16 pp gap between the decomposed all-line wealth growth (1.41%) and realised (1.573%) in decade 1; why Route D flows appear in the years after the death years. Lane: c, small; wait for 237c.

- 2026-12-02 (OA-20261201-02): check whether the household `safe` fund return is gross or net of management costs before the o basis points are charged (double count risk; OpenAI issue 7). Lane: guru or c, small; include in 244c item 5 (costs).
- 2026-12-02 (OA-20261201-02): the held notes OA-20261130-06 to 08 (cash or unit refunds, the annual cycle) are still unreconciled with spec section 3. Author decision; the guru will propose spec wording on request.


### Register wording for political failure by the size of the shortfall (P14a to P14d)
- Found by: code / 240c, 2026-12-02
- Where: `model-specs/metrics.md` (P3, P11; the author's file, not edited); numbers in `results/217c-screening/report_series4.md`
- Problem: P11 is binary (any unmet replacement in 100 years) and saturates: 331 of 400 distinct screening settings have 90% or more of paths failing, with the mean unmet share of committed replacement from 35% to 60%. P3 in `metrics.md` still carries the pre-waterfall wording; in the code `P3` is the cumulative unmet replacement in percent of GDP-years. Proposed: keep P11 as the headline and add P14 beside it, each reported as p10, median, p90 over failing paths and over all paths, plus the never-share (1 - P11). P14a unmet years: sum_t 1[U_t > 0], years 0 to 100. P14b unmet share of committed: sum U_t / sum D_t, share 0 to 1. P14c cumulative shortfall: sum_t 100 U_t / GDP_t (the code's P3), percent of GDP-years. P14d timing: first unmet year min{t : U_t > 0}, and the share of years 71 to 100 with U_t > 0. U_t = `fund['unmet']`, D_t = replacement due `fund['D']`. No new line is proposed; whether a size line is wanted is the author's decision.
- Suggested lane: g
- Status: done (guru, 2026-12-03: P14a to P14d added to `model-specs/metrics.md` after P13, P3 reworded to the cumulative unmet replacement in % of GDP-years; `data/input-register/metrics.json` regenerated with `model/tools/build_metrics.py` (56 metrics); the count in `tests/model/data/test_build_metrics.py` changed from 52 to 56; the manifest `outputs.yml` is not changed, so P14 is cited by no output yet)


### O7 manifest unit says percentage points but the cells are declaration ratios
- Found by: code / 242c, 2026-12-03
- Where: `model-specs/outputs.yml` (O7 unit); `results/181c-final-run/2026-12-02-run4/outputs.json` (O7 cells, 0.78 to 1.254)
- Problem: the dashboard shows O7 in the manifest's unit (percentage points), but the cell values are ratios of declared to true value (the headline tab already shows O7 as a declaration ratio). Not edited here (`outputs.yml` is out of scope). Also: OP8 to OP13, OW1, OF1 and CK1 hold no cells in run 4, so the All outputs tab lists them with the reason only.
- Suggested lane: g
- Status: open

### Saved household series are stale after 241c
- Found by: code / brief 248c, 2026-12-03
- Where: `results/217c-screening/household_series{,2,3,4}.npz` and the equality checks that read them
- Problem: the unpatched model on main differs from the saved series in 20 of 48 fields at x 5% and at x 1% (at most 7 of 20,000 path-years each: S, L, relief, refunds). Cause: commit aa8458a (241c), merged after the series were saved. At aa8458a~1 the same driver matches 96 of 96 fields exactly. Any brief that expects 0 differences against the saved series will fail on main.
- Suggested lane: c (regenerate the four series on current main and re-state the equality checks)
- Status: folded into the next entry (345c triage)


### The stored 217c household points are one path out of date after 241c
- Found by: code / 249c, 2026-12-03
- Where: `results/217c-screening/household_paths.npz`, `household_2_X_paths.npz` and the matching `*_points.json`; `model/model_v3` since 241c (`aa8458a`)
- Problem: a run of the unchanged screen path at the 217c point differs from the stored per-path records in four fields (`dL_S`, `dL_repl`, `cost_paid`, `D_over_3A_max`) on one path of 200, at every x tested; every aggregate measure is identical except `D_over_3A_max_median` at x = 5. The commit before 241c reproduces the stored file with 0 differences. Any later study that states "equals 217c, 0 differences" cannot, until the points are regenerated or the check is written against the aggregate measures. Also: a brief that scales the wealth tax rate by a multiplier should cap it at 1/tau_m (1.111 here), not 1.5: above that the top marginal rate exceeds 100% of the gain and I1 fails (249c).
- Suggested lane: g
- Status: briefed 352c (hold; with the saved series)

### Run the corrected reinvestment cases (s about 71 and 100) at 1,000 paths, three seeds
- Found by: code / 251c, 2026-12-03
- Where: `results/254c-double-count/corrected.py` (254c), `results/251c-headline-cases/run.py` (251c driver)
- Problem: 251c ran the 247c route (which 254c shows double counts) at 1,000 paths; the corrected s of about 71 (1.1%) and about 100 (2.1%) exist only as 254c's 200-path, one-seed reruns (boundary 3.11 to 3.21 and 4.69 to 5.06). The headline cases can only be quoted from those, without an interval. The 251c driver can wrap the corrected hook (about 15 minutes on Actions for two cases, three seeds).
- Suggested lane: c
- Status: dropped (moot after 341c; 345c triage)

### 2026-12-04 · from 259c
- Price the state's risk in the welfare comparison: equal expected revenue gives risk-sharing to the taxpayer for free, and at market-price valuation the ranking reverses (results/259c-welfare-check/report.md section 2). Candidate brief: state risk premium or revenue stabilisation cost for the six systems.
- LDW says roughly 99% never cross the threshold; I-D4b says 52.4% of adults do (non-payers 47.6%). Check against the W_min of £2m the old paper used; author decision on the paper side.
- Model non-payer wealth and saving paths by age (WAS shares) in the household arm, to test how many cross W_min over 30 years.
- Paper-side corrections the author may want briefed: 1.74 and 13.31 bp not 17.4 and 133.1; the input series label (nominal capital total return, not equity capital gains); stock-tax concentration equal to no tax.

### 2026-12-04 · from 263c
- A smoother funding-ratio rule: the binary hold gives 2 to 3 reversals a path, holds the pace at year 100 in 12 to 37% of paths and leaves 6 to 7% of paths never finishing the six in the none scenario (results/263c-funding-ratio/report.md). Candidates: a ramp (step times a factor that rises with FR), a release test that resumes when FR passes margin plus a band, and the margin as a function of the stall detector (S1 of 256c). Compare against FR3 and FR4 at x 3.
- Fund-failure resolution: 200 paths cannot see failure below about 1% (P0 at x 3 in A1 reads 0.00 at 200 and 0.60 at 1,000); a stall study that ranks rules at 200 paths should rank at 1,000 on the failure measure.

### 2026-12-05 · from 266c
- One tax at a time with phase two at `par`'s own pound pace, to rank the rules like for like with phase two on (S-family phase two runs 5x faster at x 15). Status: briefed 277c
- Break-even growth on the six-only variants and at 1,000 paths with a finer x grid. Status: open (wait for 277c)
- Wire base-fall-after-cut into the replacement rule (`core/revenue.py` switch) so order can matter through the bases, not only through D timing. Status: open (a model change; wait for 277c)

### 2026-12-05 · from 268c
- Household-arm paths depend on which other paths are in the batch: the same path run in a batch of 100 or of 200 gives different receipts from about year 50 to 80 on (one path: year 100 receipts 687 against 709% of GDP; refunds differ by 40% in one year). Success, fund failure, replacement and years to complete were identical in a 200-path check; decade p10/median/mean/p90 moved by at most 0.02 (L/L*, M2b) and 1.9% of GDP (L). Likely the batch-wide `if np.any(...)` branches in `core/household.py`, `core/kernel.py` or `runner/arm.py` followed by chaotic amplification (not confirmed). Evidence: `results/268c-council-scenario/run.py checks`. Status: briefed 278c (diagnosis done); fixes briefed 279c, 280c
- Pace solves: success is a step function of x (a tax retires in ceil(100 / x) whole years), so linear interpolation between grid points understates the largest x at the 75% line and its bootstrap interval misses it (268c: 23.7 solved against just under 25; 49.5 against just under 50). Solve over the number of years per tax instead. Status: briefed 277c
- One-at-a-time retirement with phase two at "m 0.1 of x": x is then the step of one tax, so phase two moves about six times faster than under the parallel rule. Run the order with phase two at the parallel pound pace before reading the one-at-a-time against parallel comparison (268c, 266c). Status: briefed 277c


### Non-payer saving has no incidence for income tax, NICs and VAT
- Found by: code / 287c, 2026-12-05
- Where: `model/model_v3/runner/runner.py` `core_run` (`r['P5']` cut to the six), `core/burden.py` `incidence`, the pack's `household_incidence.csv`
- Problem: M4a to M4c cover the six retired taxes only; with all nine retired the median worker's saving still reads 29.3% of the tax bill. The three are 23.35 of the nine's 31.46% of GDP, so no "average person" headline for the nine can be derived.
- Suggested lane: r (incidence data by decile), then c
- Status: briefed 354c (author, 2026-12-10: before 288c)

### A path run alone differs from its batch in the last bits (sum order)
- Found by: code / 279c, 2026-12-05
- Where: `model/model_v3/core/replacement.py` lines 111 (`(self.phi * base).sum(axis=0)`) and 150 (`m1d`); `results/253c-council-two/council_two.py` line 94
- Problem: numpy sums a (9, 1) array pairwise and a (9, P) array row by row, so L, D and M1d of a one-path run differ from the same path in a batch (largest 4.5e-13); M2 and other full-precision arrays not traced. Shared with the legacy arm, so pins may move.
- Suggested lane: c (an explicit row-by-row sum, then trace the rest), after 280c
- Status: briefed 352c (hold)

### Dashboard: the true commit and run id for four studies
- Found by: guru, 282c review, 2026-12-06
- Where: `results/230c-dashboard/studies.py` META for 271c, 272c, 273c and 278c; the `report.md` of 272c
- Problem: the commit shown for four studies is 8817031, the first commit in a shallow clone, not the commit that made them; 272c's report has no run id.
- Suggested lane: c
- Status: briefed 352c (hold)


### Income and liquid assets for the D1 to D3 lines, so a threshold can reach all adults
- Found by: code, 319c, 2026-12-08
- Where: `model/model_v3/core/base.py` (`BANDS`, `IDS['income']`, `_share`; `build_base` raises when a line at or above W_min has nan income or liquid assets); register rows I-D9a to d (D4 and above only); `data/country-packs/GBR/wealth_distribution.csv` (`net_financial_share` has no D1 to D3 band)
- Problem: any end threshold at or below the D3 line (about GBP 45,000 an adult) raises `BaseError`, so 319c's "all adults" end cannot run. The brief expected a one-line change in `threshold.py`; the refusal is in `base.py` and needs data. `band_composition.csv` gives net financial 0% for D1-3 (liquid = 0); the income of D1-3 has no source. Author ruled (2026-12-08): add D1-3 rows; the research role derives the income by the 012r method from Table 2.6 (`data/rates/totalwealthtables.xlsx`), as a judgement row (low, central, high).
- Suggested lane: r (the row), then c (`base.py`: band D1-3 in `BANDS` and `IDS`, default unchanged, test, the register checklist in `session-rules.md`, `ALL_END_GBP` in `results/319c-threshold-map/run.py`)
- Status: 337r merged (rows proposed); 319c stage S0 enters the rows and does the `base.py` change

### `effect_note` in levers.json still states the old ranges of T1, S1 and S1d
- Found by: code / 333c, 2026-12-08
- Where: `model/model_v3/levers.json` (`effect_note`)
- Problem: it says 0 to 1, 0 to 0.5 and 0 to 1; since 333c they are -1 to 1, -0.5 to 0.5 and -1 to 1. Editing it changes `levers_sha256`, so the tripwire baseline must be re-pinned (outside 333c's Touches).
- Suggested lane: c
- Status: briefed 352c (hold)

### `levers.csv` is the register's tables, not the lever file: 20 lever keys never reach the presentation
- Found by: code / 344c, 2026-12-10
- Where: `model/model_v3/out/final_run.py:110` (`register_rows`); `model-specs/lever-register.md` (sections 1 to 3); `tests/model/model_v3/test_final_run.py:80`
- Problem: `levers.csv` holds only the rows of the register tables. No row exists for `fund_cap` and `cap_release` (336c), `reserve_unit_gdp` (320c), `l_bound` (349c), `promise_regime` with `promise_ceiling`, `promise_q`, `promise_cap_form`, `promise_defer` (339c), `promise_k`, `promise_fall`, `retirement_pace`, `levy_phase` and `levy_phase_years`, or the effect constants. A ribbon for any of them cannot be labelled from the file; the test only checks "at least 30 rows". Two register rows (`Opening reserve`, `Pace x`) name no lever key (they are driver settings). Detail: `results/343c-code-review/replacement-runner-levers.md` sections 2 and 3.
- Suggested lane: guru (rows for the merged levers, and say which rows are driver settings), then c (a test that every key of `levers.json` is named in a register row or listed as a constant; 288c's data contract says `levers.csv` is the register as data)
- Status: open

### The register's retirement order default, statuses and ranges are stale
- Found by: code / 344c, 2026-12-10
- Where: `model-specs/lever-register.md` lines 30, 31, 35, 39, 43, 53 to 55
- Problem: line 31 gives the default order as "one at a time, six first then three" but `levers.json` has `parallel` (the council's runs set `ascending` in the driver); line 39 says `promise_cover` is in flight (313c merged); line 30 says the threshold map is in flight (319c merged); line 35 says n and p are unranked and parked (320c, 349c built) and gives n 1 to 5, s 1 to 6 months where the input rows say n 0 to 5 (central 0) and s 0.5 to 6 (a multiple, not months); line 43 and rows 53 to 55 still say T1, S1 and S1d need 333c and show only the positive range. `levers.csv` copies these words (see the entry above).
- Suggested lane: guru
- Status: open

### `schedule_family` and `threshold_basis` in levers.json have no reader; `pace_carry` and `retirement_pace` under `parallel` are accepted and ignored
- Found by: code / 344c, 2026-12-10
- Where: `model/model_v3/levers.json`; `model/model_v3/runner/runner.py:264` (hard-codes `'logistic_ln'`); `model/model_v3/runner/fund_switches.py:37 to 38`
- Problem: changing either of the first two keys does nothing, and a run with `pace_carry: on` under `retirement_order: parallel` is accepted with no message and no effect. The notes say "read only under ascending", so these are traps, not defects. `gov_cost_floor` has no test with a floor above 0.
- Suggested lane: c (a refusal or a label in the run record for the ignored keys; a test for the floor; either delete the two dead keys or read them)
- Status: open

### runner.py is at its budget: move the three lever readers and the three prerequisite checks out
- Found by: code / 344c, 2026-12-10
- Where: `model/model_v3/runner/runner.py:115 to 137` (`incidence_method`, `horizon`, `promise`), `:274 to 281` (prerequisite checks), `:52` (`HORIZONS`, also `runner/out_burden.py:33`), `:112` (`context()`'s 488-character return, edited by every lever brief)
- Problem: every lever brief adds a `Ctx` field and a keyword in line 112 (a merge conflict in 338c) and counts against the 467-line budget. The other lever readers live in their modules. Moving the three readers and one `wf.needs(ctx, kw)` frees about 25 lines; one `HORIZONS`; a dict of the optional switches would end the conflicts in line 112.
- Suggested lane: c (a refactor brief with the tripwire as the check; needs the architecture budget rows updated)
- Status: open

### 2026-12-09 · 343c code review: four bugs in the fund and levy code (code)
- B1: `live = A > 0` decides the S and L target checks (`waterfall.py:233`, `fund_design.py:92`), but with `s_b` the target does not depend on A: events and fill years are missed in a year of non-positive net receipts. B2: `NoHook` has no `cap_cut`, so `fund_cap` with `replace` and no hook is an AttributeError (`waterfall.py:231`). B3: `levy.setting` reads `axes` before it checks the levy name, so a typo is a KeyError (`levy.py:40`). B4: an int `l_bound` in a direct `cfg` is silently ignored (`waterfall.py:130`).
- Also: 336c's "the target grows with the refund bills" is not what the code does (C1), and `claim_paid` in 339c's study is the admitted claim, not the paid one (C3). All in `results/343c-code-review/fund-and-promise.md`, with lines and one-line fixes. Not fixed (read-only brief).
- **341c, re-solve x under `line_anchor: external` (code, from 341c S3).** The study used the pace solved for the arm as it is; under `external` the base is smaller and political failure rises (a 52% to 57 to 60%, b 30% to 83 to 87%) partly because x is too high. Re-solve x for each situation under `external` with `cohort` (the headline point) before 288c; 350c S2 runs once under the external anchor, so the re-solve belongs just before it. Evidence: `results/341c-line-anchor/report.md`.
- **341c, a bounded wealth to GDP ratio (guru).** At the exact evidence rate situation b still reaches 148 to 297 times GDP at year 300 (a: 21 to 36). A mean reversion of wealth to GDP is out of 341c's scope; the author may want it designed before the headline is quoted at 300 years.


### 2026-12-10 · from 357r
- The GBR pack's `receipts.csv` states no source URL, vintage or GDP denominator (the nine 31.46%, total current 41.2% are labelled forecast; the OBR October 2026 outturn gives 30.96% and 40.1%). Record the source and vintage in the pack's manifest and decide whether to refresh the lines to the outturn. Lane: r then c. Status: open

### 2026-12-10 · from 358c
- Which ledger rows deserve a field in the run's `meta` so a reader of a run sees them: N10, N12, N13 first (they change numbers on a sampled run); N11, N20, N29 stay code-only. Sizes to measure: N10, N12, N15, N17, N19, N22, N31. Brief 362c written 2026-12-11 (meta fields N10, N12, N13; sizes of seven rows). Status: briefed (362c)
- 2026-12-10 (353c): item 3 (O1e, M1 constant in the generator mean) dropped: M1 moves with the mean, non-monotone (two sign changes in 0 to 15); item 5 (0.16 pp gap) dropped, a bookkeeping difference.

### `fund_cap` replace cells end with L 0 whatever the multiple
- Found by: code / 350c, 2026-12-10
- Where: `core/fund_design.py`, `model-specs/fund-cap.md`
- Problem: all twelve `replace` cells (c 1, 2, 3, 5) behave like the cap flag on: L 0, political failure 100%; the spec says L never falls below L* by a release, so this may be a defect, not a result. `l_bound` also changes nothing in 26 of 32 groups (a) and 10 of 32 (b), unexplained.
- Suggested lane: c (read the code against the spec; one small trace)
- Status: open


### `fund_cap` `replace`: price the release with the L* it creates
- Found by: code / 360c, 2026-12-11
- Where: `core/waterfall.py:233-236`, `core/replacement.py:158,170,182-186`, `model-specs/fund-cap.md` ("L never falls below L* by a release")
- Problem: the release X buys a cut whose annual cost is X; the next year L* = n (D + Delta) rises by n X (n 3) while L has fallen by X, so L falls below p L* and is run to 0 by D (a, x 20, c 3, 50 paths: L 74 to 0 in 5 years, political failure 82%). The spec's claim holds only against the pre-cut L*. Not a coding slip; a rule defect. `results/360c-fund-cap-trace/report.md` has the trace and the fix (`X <= (L - c n (D + Delta)) / (1 + c n)`).
- Suggested lane: g (the rule), then c
- Status: open

### One pin file for the Python environment
- Found by: code / 368c, 2026-12-11
- Where: `.github/workflows/study-reusable.yml` (`pins`), `model-checks.yml` (`PIP_PINS`), `PYTHON_VERSION` in both; nothing in the repository root
- Problem: the Python version and package pins exist only inside workflow files, so a reader with the repository cannot install the environment without reading YAML; the two workflows carry the same list twice
- Suggested lane: c
- Status: open

### Commit the per-seed rows of the 359c pace map
- Found by: code / 368c, 2026-12-11
- Where: `results/268c-council-scenario/pace_map_tranche.csv`, `pace-map-tranche.md`
- Problem: the stored row is the mean of two seeds "rebuilt from the printed tables"; the per-seed rows are the `pace-map-tranche-tables` artifact of run 48660088697, which expires, so the single-seed check of `project/tools/reproduce_point.py` has only the mean (and a spread taken from the P10 to P90 columns) to compare with
- Suggested lane: c
- Status: open

### The 356c pace map names no run
- Found by: code / 368c, 2026-12-11
- Where: `results/268c-council-scenario/pace-map.md`, `pace_map.csv`
- Problem: neither file states the Actions run, brief commit or artifact that wrote the numbers (the header gives seeds and paths only), so the headline claim that reads the map cannot be traced to a run id (`project/reproduce.md`, claims table)
- Suggested lane: c
- Status: open

### Run 8's grid cases are 10,000 paths, not 3,000
- Found by: code / 385c, 2026-12-12
- Where: `results/181c-final-run/2026-12-11-run8/run-record.md` (Setting line and statement 4: "grid cells 1,000 paths, 3 seeds", "Grid cells have 3,000 paths: about 1.5 points of sampling error"); `model-specs/limitations.md` section 8.2 (copies the 3,000)
- Problem: run 8's log says "grid cases 10000, cells 1000 paths x 3 seeds" and the plan has 320 point chunks for 32 cases: the 32 grid cases (x by levy by situation) are 10,000 paths on seed 20261118; the 1,000-path three-seed figure is the ribbon and cube cells. The sampling error of a grid case is about 0.7 to 1 point, not 1.5. 385c's fixed cells (3,000 paths, three seeds) agree with run 8's cases inside that error (for example (a) x 20 N1: 63.6% against 64.1%).
- Suggested lane: c (record) and a (limitations 8.2)
- Status: open
### 370c follow-up: the 1e-9 label and "not by year N" in the other printers and in the metric definitions
- Found by: code / 370c, 2026-12-12
- Where: `data/input-register/metrics.json` rows P10 and P11 (the source of `model-specs/metrics.md`, which `model/tools/build_metrics.py` generates and `tests/model/data` compares, so a hand edit of the .md fails); the other table printers that print "never": `results/306c-pace-of-replacement/tables.py` (25 lines), `results/311c-effects-stage-one/tables.py` (15), `results/300c-transition-burden/tables.py` (9), `results/319c-threshold-map/tables.py`, `results/335c-threshold-growth/tables.py`, `results/349c-fund-calibration/tables.py`, `results/313c-promise-floor/tables.py`, `results/339c-promise-regimes/tables.py`, `results/341c-line-anchor/tables.py`, `results/207c-fund-cap/tables.py`, `results/321c-effects-spending/tables.py`, `results/362c-ledger-sizes/tables.py`, `results/293c-corporate-levy-tranche/tables.py`, `results/268c-council-scenario/pace_map_tables.py`
- Problem: 370c relabelled only the headline printer (`results/292c-headline/dry_tables.py`: the 1e-9 flags "numerical, not material", "never %" now "not by year N, %"). The metric definitions (P10, P11) and about 14 older printers still print the 1e-9 flags unlabelled and "never" where the cutoff is the horizon (100 years in the older studies, 300 in the newer); `never_share` is also a data key read by other scripts, so only the printed text should change
- Suggested lane: c
- Status: partly answered by 388c (2026-12-12): the headline printer, the headline page generator (`results/292c-headline/tables.py`) and the dashboard now label the flags numerical diagnostics and say "not by the horizon"; the 14 older study printers and the P10 and P11 rows were outside 388c's Touches; 403c (2026-12-13) labels the failure columns "(diagnostic)" and prints a "no axes" line in each of 16 printers, and rewrites P10 and P11 in `model-specs/metrics.md` (the source of `metrics.json`) as diagnostics with P15 to P17 as the axes. The word "never" stays in the cell text of those printers; the note says it means not by the horizon. The drivers' own log lines are not changed

### The bloc and `maj50` shares of the headline carry no duration
- Found by: code / 370c, 2026-12-12
- Where: `results/181c-final-run/2026-12-11-run8/tables.md` section 3 (payers, net WDT, bloc, half and maj50 by decade, mean over paths); `core/support.py` (`bloc`, `half`, `maj50`)
- Problem: the headline reader meets `bloc`, `half` and `maj50` as a mean over paths per decade (for example 0.058 at year 100 and 0.556 at year 150 in situation (a), the share of households with a net gain of at least half the old bill); the yes or no of the visible majority has no paired size or duration (how many years a path holds it, how far it falls back), which G38 of the gates inventory names and which `limitations.md` section 6 says the proxies need
- Suggested lane: c
- Status: open

### The 75% political success line is still a bare share in the studies a headline reader follows
- Found by: code / 370c, 2026-12-12
- Where: `results/268c-council-scenario/run.py:55`, `:252`; `corporate-levy*/run.py` (`LINE = 0.75`) (gates inventory G32)
- Problem: the older studies that the first paper's figures still lean on report the share of paths clearing a 75% success line, with a Wilson interval but no size of how badly the failing paths fall short; run 8's severity tables pair the share with the gap, these do not
- Suggested lane: c
- Status: partly done by 403c (2026-12-13): the corporate-levy tables and the other printers label the 75% success as a screening share, not a verdict, and print "no axes" (those studies kept the success count, not the size of the shortfall); the drivers (`268c-council-scenario/run.py`, `corporate-levy*/run.py`) still print `success` in their logs and solve x on the 75% line. Pairing the share with the median and P90 gap needs a rerun that keeps per-path gaps

### The headline run does not write the three failure axes the author ruled on
- Found by: code / 370c, 2026-12-12
- Where: `results/292c-headline/run.py` (the per-path features), `results/292c-headline/dry_tables.py`; the features exist in `results/382c-failure-archetypes/run.py` (run 48949806128)
- Problem: the ruling of 2026-12-12 retires the old flags from reports and headline pages in favour of severity (maximum gap), persistence (years in breach) and lowest runway from year 50, each as a share of paths in a tier. The headline run writes only the maximum gap tiers above 1e-9, 0.01% and 0.1% of GDP; it does not write each path's years in breach or lowest runway, so its pages cannot print two of the three axes and the gap tiers are not the ruled ones (5, 10, 20% of GDP)
- Suggested lane: c
- Status: partly done by 370c S2 (2026-12-12): the headline run writes `paths.csv` at the reference point and the printer prints the three axes; what remains is the other printers and the severity tiers beside the old 1e-9 and 0.1% tiers

### Fuel duty, total receipts, PAYE and self assessment are still at the March 2023 forecast in the pack
- Found by: code / 389c S1, 2026-12-13
- Where: `data/country-packs/GBR/receipts.csv` (rows fuel_duty, total_hmrc, total_current, paye, self_assessment, basis forecast); register rows I-T3b, I-T3c, I-T3g, I-T3o, I-T3p
- Problem: the real series (`results/308c-current-system-comparator/inputs-real.csv`) has no fuel duty or total, and its PAYE 280.5 plus self assessment 54.1 exceeds income tax 329.4 by the -5.2 bn other adjustments, so the pack's parts-of-parent rule fails on it. The pack therefore mixes outturn and forecast lines in 2025-26.
- Suggested lane: r
- Status: scheduled for run 11, after the audits 416r to 418c (author, 2026-12-18: run 10 is accurate enough to move on; run 11 is a tweak and source-check run)
- Status: done for the headline run, printer, page generator and dashboard (370c S2, 388c; 2026-12-12); the older study printers are the first entry above

## 2026-12-13 (code, 397c S2): the household account closure tolerance fails on a flat 0.1 rate
`model/model_v3/core/household.py` line 88 raises 'the account does not close' when the gap exceeds 1e-9 relative to the balance. In 397c's as-built flat 0.1 cell in situation b (run 49103537959, part 2) one path of the 3,000 had a gap of 1.3e-9 at a large balance, so the whole cell is missing. Suggested: a guru decision whether to loosen the relative tolerance (295c did it once) or to write the failing path out instead of stopping the cell. Not changed here (outside 397c's Touches). Suggested lane: code.

## 2026-12-13 (code, 406w S1): the results index has no row for 21 study folders
`results/INDEX.md` stops short of the newer studies (for example `fund-size`, `proactive-council`, `fund-cap-council`, `return-size`, `schedule-authority`, `threshold-grid`, `funding-decomposition`, `failure-archetypes`, `wealth-reconcile`); its rows are not generated. Suggested: add the rows, or generate the table. Suggested lane: code.

- 2026-12-13 (code, 400c): `runner._controlled` walks `{path: fixed}` whenever `rate_control` is on and the threshold path is not `controlled`, so a descending or triggered `threshold_path` is silently dropped; refuse the pair or keep the path (`model/model_v3/runner/runner.py`).

### Two more lists still conflict when two lever briefs append to them
- Found by: code / 407c S2, 2026-12-14
- Where: `model/model_v3/lever_smoke.json` (every non-default lever appends an entry); `model-specs/parameter-provenance-ranking.csv` (ordered by rank)
- Problem: S2 did not cover them, so two lever briefs can still conflict there.
- Suggested lane: c
- Status: open

### The 268c stored counts no longer reproduce on main
- Found by: code / 410c S3, 2026-12-15
- Where: the base cell of `results/311c-effects-stage-one/run.py` `checks` (political 236 / 193, fund 2 / 0 stored)
- Problem: main now gives political 212 and fund 2 in a, 184 and 0 in b (1,000 paths, horizon 100, own cost, constant levy), identical on `main` and on the 410c branch, so changes between 321c and 407c moved the base. A study that gates on `same_as_268c` stops unless run with `--no-expect-reproduction`.
- Suggested lane: c (re-pin on the author's word)
- Status: scheduled for run 11, as a re-pin (author, 2026-12-18)

### `replacement.check()` does not range-check `n_one`
- Found by: OpenAI note OA-20261214-12, checked by the guru 2026-12-14
- Where: `model/model_v3/core/replacement.py` line 63 (`s['n_one'] = int(s['n_one'])`); `tests/model/model_v3/test_replacement.py`
- Problem: `n_one` 1.5 becomes 1; 0 raises an `IndexError` later; more than the number of taxes leaves phase two empty. The default is 6, so no run is affected.
- Suggested lane: c
- Status: done in 427c S2 (a whole number from 1 to the number of taxes)

### The base moved between 321c and 407c; and a productivity gain lowers the fund
- Found by: 410c (the base) and 411c (the productivity effect), 2026-12-15
- Problem 1: main no longer reproduces 268c's stored counts (a political 212, fund 2 against 236 and 2; b 184 against 193; 413c's fixed-return cell also differs from 401c's, 15.1 against 15.8%). Something between 321c and 407c moved the base; 404c's five pack lines are one candidate, not tested. Needs a bisect over the merged PRs to name the change, and a ruling on whether each is intended.
- Problem 2: in 411c an assumed productivity gain (2, 5, 10%) raises the breach and lowers the fund at year 100; not traced. A trace of one path would say whether it is a real channel (GDP growth lifts the replaced taxes as well) or a defect.
- Suggested lane: c
- Status: open

### `core/waterfall.py` takes every lever's hook in one loop
- Found by: the four parallel lever merges of 2026-12-15 (410c, 411c, 412c, 413c)
- Problem: each lever adds a block at the same point in the year loop and raises the same budget row, so parallel lever PRs conflict in the file and fit only one at a time (376 lines against 375 on `main`). Rows and lines are now sorted and one to a line; the loop is not.
- Suggested: move lever hooks into their own modules, called from the loop by a sorted list, so a lever adds a module and one line. Behaviour identical; byte-equality tests as the proof.
- Suggested lane: c
- Status: open
- **The dashboard build test pins the ledger row count (413c friction, 2026-12-14).** `tests/project/tools/test_dashboard_build.py` fixes the count at 34 and the committed dashboard page embeds the ledger, so two parallel briefs that each add an assumptions-ledger row conflict on the pin and the page. The test already compares the ids with the ledger: drop the fixed count and generate the page after a merge as for the lane plan.


### O7 and OD1 still run on the abandoned 3.5% consumption
- Found by: code / 428c, 2026-12-16
- Where: `model/model_v3/runner/out_support.py` (`consumption=raw.c`, I-D14c), register I-D14c, `model-specs/metrics.md` M7
- Problem: 3.5% of net worth was abandoned as the central assumption (decisions, 2026-11-20) and the household arm does not read it, but 274c (ruled 2026-12-05) puts it on the single declaration line, so the published tolerant zone (O7) and declaration curve (OD1) rest on it. The line also has one 4.74% return, one route and 30 years; 428c's design (section 8) measures on the current base instead. Needs a ruling: keep, change or retire O7 and OD1.
- Suggested lane: g
- Status: open

### The register's route split is not anchored on UK composition
- Found by: code / 428c, 2026-12-16
- Where: register I-D13a to d (50/25/8/17, judgements), `core/base.py`
- Problem: the split puts 58% of wealth on fungible routes (A and C). UK composition of non-pension wealth gives 22% (ONS WAS 2020-22) to 33% (Wealth Tax Commission paper 1, with business wealth). The rough sweep (`results/428c-declaration-thorough/sweep.md`) shows the mix moves tax in years 1-30 more than misdeclaration does. Needs a ruling: keep the split, re-base it, or show it as a range.
- Suggested lane: g
- Status: briefed as 440c, a range (author, 2026-12-18)


### Valuation paper: the incentive result and the launch-scrutiny argument (author, 2026-12-16)
- Found by: the 428c S2 report (`results/428c-declaration-thorough/measure.md` on `code/428c-declaration-thorough`) and the author's reading of it
- Note for the valuation paper, not a brief: the model measures the incentive with no scrutiny at all. Understating costs the taxpayer more the larger it is (the richest keep 0.43 of honest final wealth at a declaration of 0.1 and 0.68 at 0.5); inside a narrow zone final wealth and revenue barely move; the state's present value stays within a few percent of honest. Overstating gains only through a grandfathered opening value (refunds when the true price later shows a loss); with an honest opening value it is about neutral and the state gets slightly more (tax paid to death 1.001 at a declaration of 1.25).
- The author's point: at launch, valuation declarations will be closely scrutinised in public, given the novelty of the system, so extreme declarations are not expected to get through. The model's figures are therefore the case with no scrutiny, a worst case for that part. Say it in that form: the incentive alone keeps extremes small; scrutiny at launch only tightens it.
- Keep separate in the paper: the incentive result (the model's) and the launch-scrutiny argument (political and practical implementation, outside the model). "No enforcement needed" is a conclusion from the incentive, not a simulated outcome, and holds for understating only.
- Suggested lane: w (the valuation paper, after 428c S3 and S4)
- Status: open


### Governing Council chambers: what the model should measure for DR and TP (author, 2026-12-18)
- Status: briefed as 445c (agent 6; split out of 444c S4; no dependency on 443c or 444c), 2026-12-18
- Modelling note (author, 2026-12-18): 445c idealises TP as a chamber only net payers join. The real world is messier: beneficiaries may take or fund seats to defend the WDT, third parties fund bonds, motives are not a cost test. FS is the Fiscal Sovereign Chamber (25% of the vote at baseline, tied to constitutional office, supersedes TP; GOV.B A.2), so it is not drawn from the household arm.
- Found by: the author's reading of 434c (`results/434c-ldw-household/report.md`) and discussion
- Note, not a brief; brainstorming only, nothing fixed. **After run 10**, because the fund returns and the schedule must be calibrated first (no redistributive schedules). Building fresh: the old papers are not updated.
- **What the block is for.** Not a political 50% target. It measures who materially benefits from the WDT: households whose bill is below their share of the retired taxes, who would feel abolition at once (tax bill up or services down). It keeps a diffuse constituency focused and matters for the DR chamber. The dividend is the tax replacement, not a separate payment, so the block already counts it. "Below the threshold" matters little.
- **DR arithmetic is not tied to the population.** DR's vote share is fixed (50%, or the council's choice) and the nay threshold equals it. The block cannot enter that arithmetic; it can only inform how motivated drawn members are.
- **Measures worth producing (on the household arm, from run 10's schedule):** time to majority and its duration, not a level (the block is 10 to 47% in years 1 to 30 and 68 to 97% by years 71 to 100 in 434c); benefit size beside the sign (£7,800 to £72,800 a household a year against £150,000 to £2bn for the top payers); a materiality cut, whose level should come from acceptance of drawn service (citizens' assembly and jury evidence: a possible OpenAI research brief), not an invented number; per individual (split a household's net position over its adults).
- **DR** is a random draw of adults who are neither TP nor FS; being in the draw is mandatory, serving once drawn is not. Real membership therefore selects on motivation; model acceptance as a function of the stake.
- **TP as a bond (idea).** Membership is a bond whose size (a council parameter) separates those who can afford it from those who cannot. Uninterested wealthy members withdraw; poorer motivated people can raise the bond. Each member holds an equal share of the chamber's vote. Candidate rules, undecided: the bond refundable, held if illegal or inappropriate action by a TP member is proven (a behaviour bond, not an income stream); a fixed sum or a percentage of stated net worth (a flat sum punishes poor members more; net worths are already public); a third party may fund a bond, and a TP member who submits a proposal has their last annual statement (or the last x years) released publicly, with all transactions and material benefit, including a bond paid by a third party. The aim is to make who holds a stake and what they stand to gain legible and recorded, not to stop malice.
- **Measures a bond rule would need:** TP size and its share of WDT revenue by bond size; TP's mean net bill; the share of TP who are net beneficiaries; the net-beneficiary share of the DR pool (non-TP, non-FS); join incentive (the present value of the loss they would defend against, against the bond's cost).
- **TP bond: rulings in discussion (author, 2026-12-18).** Shape: bond = max(floor, b x stated net worth); the floor and b are council parameters. Not a tax: refunded at par plus the safe return on exit, at any time, in a fixed window; held in an index-linked government-backed instrument (the state's borrowing, not an income stream); the member's real cost is the carry (what the wealth would earn less the safe rate). **Cash, not a pledge**: those with assets can borrow or raise liquidity in the ordinary way; the aim is to discourage poorer people from joining TP, not to ease entry. **Cooling-off**: voting and proposing rights start after at least a year of holding (a council parameter); exit stays free at any time. **Forfeiture** is not a mechanism of the WDT's own kind. It is a conventional enforcement lever: the existing watchdogs and enforcement agencies decide, not the chambers (TP and FS cannot forfeit a rival's bond). It is not there to make members declare correctly or vote a certain way; it is for harassment, intimidation, bribery, corruption and espionage, one more lever for a criminal investigation, capped at the bond. Flooding deterrents: the floor against the median adult's wealth; equal weights, so each entrant dilutes every member; the cooling-off; the proposing-time release of statements (including a third-party-paid bond); one seat a person, and TP excludes DR eligibility. Model outputs later (after run 10): a grid over floor and percentage; TP size, its share of WDT revenue, its share of net beneficiaries; carry against each wealth line's net position; net-beneficiary share of the DR pool; a flood test (for whom is the bond cheap against their stake?).
- Suggested lane: c (after run 10), with a research brief (acceptance rates) and a GOV rewrite in the fresh papers
- Status: open


### The beneficiary envelope: how much of the last three taxes the WDT retires while the block holds (author, 2026-12-18)
- Found by: run 10, 435c and 434c reports and discussion with the author
- Note, not a brief yet: after run 10's P2 and the 435c S5 trace. Model focus only.
- **Idea.** The funding side is a feasibility envelope almost everywhere (the WDT, the fund and a spending reduction R). Keep a share u of the last three taxes (those beyond the six, which stay fully retired) at a lower effective rate and retire rho = 1 - u. The council sets rho; it is not fixed. The nine's completion is no longer a failure: a world where the WDT retires only part of the three but keeps a beneficiary block above 50% is politically viable.
- **Failure axes.** Breach (the shortfall against the promised rho) and the refund promise. The block is a labelled outcome with four time measures, not a hard failure: time to first reach 50%, time after which it stays at or above 50%, the share of years below, and the longest spell below after first reaching it (governments are decided by 30% of voters in current democracies).
- **Sweep.** rho and the WDT rate (level and shape) both free, so the viable space is revealed; the block overlaid on it; fund return and growth as axes; R a separate labelled costless arm (reasons: lower demand for NHS and benefits, public pay falling with the cost of living). The block is not monotone in rho (more relief needs a higher rate and more payers), so map it open-loop first, then design the proactive council's legitimacy rule from the map.
- **Mechanism.** A scalar on each tax's incidence first; then a threshold raise (for example the income tax allowance) for the lines where distribution data are held: it gives a flat gain, removes the lowest earners and is more progressive. This needs a **model update**: a retired-fraction input on the household arm, a within-band income distribution (the model has band means; the joint income-wealth data is quintile only), threshold mechanics, a materiality cut and benefit size (a tiny rho gives a huge block of trivial benefit).
- Suggested lane: c, two briefs (the model update, then the sweep and report), after run 10 and the 435c trace; agent 4 owns 434c S5 and could take the sweep.
- Status: briefed as 443c (definition and model update) and 444c (sweep and report), 2026-12-18


### Assessment windows as a shock absorber for refund liquidity (OpenAI, 2026-12-18; OA-20261218-10)
- Found by: OpenAI note, read from the old papers (VAL section 3.1 to 3.2 and 4.4, the glossary)
- Note, not a brief. **Model status:** the model has no assessment-window mechanism; every run is annual. The question: do the elected windows (1, 2, 3, 5, 7 years) cut refund-liquidity stress and the reserve the fund needs? Netting inside a window removes offsetting gains and losses; a mix of windows staggers settlement. Against it: longer windows also delay receipts; adverse selection into windows; correlated falls are not removed, only delayed; Route D is excluded from ordinary windows.
- What a study would report (from the note): cash refunds due by year; total accrued but unpaid refund liability (a real solvency measure, not fewer refunds paid); delayed receipts; reserve minimum and peak need; breaches and their duration; premium income; the mix of elections. Needs the premium equations (VAL.A section E: the old papers are read for the equations only, not updated).
- Fit: the 443c block and the window mechanics share the "three-year smoothed bill" idea; a window study would come after the envelope map. Author decides whether it is wanted.
- Suggested lane: c (after 444c); Status: briefed as 446c (unassigned), 2026-12-19

### A systematic novelty review (OpenAI, 2026-12-18; OA-20261218-07)
- Note, not a brief. The preliminary scan says: do not claim the mechanisms are new; the integrated, long-horizon framework with an explicit beneficiary measure may be distinctive; priority is not established. A systematic review (dynamic tax-reform coalitions, political-support microsimulation, beneficiary incidence over time, self-financing tax cuts, transfer offsets, sovereign wealth fund political sustainability) would be a research brief for the OpenAI agent. Status: open; not commissioned.

### The residual-gap fund target, and reversible retirement (OA-20261219-24, -30; guru, 2026-12-19)
- **A live fund target for the proactive council.** 436c already reports the break-even fund F* = max(D - T, 0) / p. The new step is to make F* a forward target the council steers to (with a stated safety margin), with p calibrated on the joint downside of fund returns and WDT receipts, and to ask whether it replaces the failed 426c replacement-commitment term. The cap is a cap on accumulation with a disclosed failure rate, not a size that drives failure to zero (OA-20261219-25). Not briefed; wait for run 11.
- **Reversible, state-contingent retirement.** Compare irreversible retirement, pause only, pause plus partial reversal of the last tranche, and a retained share that grows in stress; measure how often reversal fires, the amount restored and the household cost. A hypothesis; the legal and political side is out of scope. After run 11, as a labelled arm. Windows (446c) and the retained share (443c, 444c) are already studied.

- research (453r, 2026-12-19): `model-specs/parameter-provenance-ranking.csv` cannot hold register rows, because `build_parameter_provenance.py::ranking_md` fails on any row that is not a "not evidenced" lever row. The 453r ranking of the 72 mismatched register inputs is in `results/416r-source-check/mismatch-ranking-453r.csv`. Code could let the builder take a `kind` column and print the register rows in their own table.

### I-T5d: low and high are two different measures
- Found by: guru, 2026-12-22
- Where: `data/input-register/inputs.json#I-T5d`
- Problem: `low` 52.2 is the top 5,000 gainers' share in 2020; `high` 55 is the share of people with taxable income over £125,140 in 2024-25. They are not a range of one quantity. Split the row or drop one bound. 477r's note is in (OA-20261222-02, both figures spot-checked): ingest it into ledger rows REG-I-T5d-ST6 and -ST7 in the same brief.
- Suggested lane: r
- Status: open

### 479c design table: mean window length of three points
- Found by: code / 483c, 2026-12-21
- Where: `results/479c-council-design/design.md` section 3.1
- Problem: the named mixes give a mean length of 2.3 (W1 `short`; table 2.2) and 5.3 (W3 `long` stagger, W4 `long` sync; table 5.2). Dealt over the 14 household lines they give 2.36 and 5.14, with shares met in whole lines (W1 stagger 0.357 for 0.4).
- Suggested lane: g
- Status: open
- (484c, agent 5) B7: step the council's rate and threshold levels year by year inside one walk, equal to today's fixed point. A walk-side cell costs 3 to 17 walks (`runner.py` `_controlled`); see `results/484c-pilot/report.md`.

### The council's release is not recorded
- Found by: guru / 490g, 2026-12-23
- Where: `model/model_v3/core/record.py:90`
- Problem: `release` counts `cap_cut` and `rebate` only; the council's release writes `release_cut` (`core/council_policy.py:169`), so `release_changes` reads 0 in every 486c cell. Fix before 488c dispatches, and add a test.
- Suggested lane: c
- Status: open
- 2026-12-23 (493c, agent 5): `waterfall_view`'s `R` (what leaves the fund for the budget, `model/model_v3/core/waterfall.py`) adds `cap_cut` and `repl_paid` but not `release_cut`, so the council's release may be missing from relief. Check before 488c reads any figure built on `R`.
- 2026-12-23 (494c, agent 5): coverage may still count refunds twice. A refund paid from the long reserve is deducted from `T_net` (all of `ref`, `model/model_v3/core/waterfall.py`) and has already left L. Example: receipts 10, refunds 3 paid by L, S target 10: `T_net` is -3 while all 10 of the cash goes into S. Guru to rule before 488c reads coverage.

### A pension lien of millions per adult line under bills paid in units
- Found by: code / 507c, 2026-12-26
- Where: `model/model_v3/runner/arm.py` (pension lien), `core/kernel.py`; cell `bills-half` of `results/507c-fund-units/run.py`
- Problem: the run failed I1's pension check on rounding with a lien of about 14,236,720 against a pension of 0.83. The tolerance now scales with the lien; why the lien grows that large was not traced.
- Suggested lane: c
- Status: done (511c): on a path where L empties, the price fell to the ledger's floor and refunds were issued in units at it; no unit is issued at no price now

### Fund units are missing from death wealth
- Found by: code / 506c, 2026-12-25
- Where: `model/model_v3/core/revenue.py` (`death_wealth`, `type_wealth`)
- Problem: under `refund_form units` these read `family_true() + pen` and leave out the units held (`U x price`). Any wealth comparison understates holders paid in units. 506c's driver adds them itself.
- Suggested lane: c (507c)
- Status: done (511c)

### 506c's driver would now count units in death wealth twice
- Found by: code / 511c, 2026-12-26
- Where: `results/506c-tolerant-zone-width/run.py` (`estate`)
- Problem: it adds the units held at the first death to `death_wealth`, which includes them since 511c. A rerun needs that addition removed.
- Suggested lane: c
- Status: open

### The walk's wealth base leaves out fund units
- Found by: code / 511c, 2026-12-26
- Where: `model/model_v3/core/revenue.py` (`W0` in both walks)
- Problem: the threshold test, `payers` and `wbase` read route wealth plus pension, while `kernel.assess` counts units as wealth. Not traced further.
- Suggested lane: c
- Status: open

### A window delays a Route D reset bill
- Found by: code / 516c, 2026-12-26
- Where: `core/window.py`, `core/revenue.py` (`pt`), `core/kernel.py` (`_route_tax`)
- Problem: under `route_d_timing reset` the reset bill is part of the year's payment and is deferred to the window's end; WDT 4.6 says due at once. The window docstring still says Route D is not windowed.
- Suggested lane: c
- Status: open

### Route B and forced D liens are reduced only by their own route
- Found by: code / 516c, 2026-12-26
- Where: `core/kernel.py` (`_route_tax`)
- Problem: a refund on A or C is paid in cash while `LB` or `LD` is outstanding (WDT 5.1: liens are reduced first).
- Suggested lane: c
- Status: open

### A corrective auction can lower a value and refund
- Found by: code / 516c, 2026-12-26
- Where: `core/kernel.py` (`declare`, `annual` Route D)
- Problem: the hazard moves an over-declared value down and the fall is refunded (WDT 4.7: a lowering refunds nothing). No effect while everyone declares true.
- Suggested lane: c
- Status: open

### Estate refund at death, and declared values in the new design, before 508c S2
- Found by: code / 516c, 2026-12-26
- Where: `core/kernel.py` (`step_death`, `declare`), `core/stepping.py` (`refusal`), brief 508c
- Problem: the author ruled that the estate is refunded within the cap (not built), and that the auction cell belongs with the declaration work, perhaps inside 508c. Declaration cannot run with `fund_units`, and `reset` timing declares true values. Detail: `results/516c-code-against-design/report.md`, "Author's rulings".
- Suggested lane: c (guru to brief)
- Status: open

