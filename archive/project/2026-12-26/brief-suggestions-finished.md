# Brief suggestions: finished entries (moved 2026-12-26)

Done, dropped, folded or briefed to a brief that has since finished. Unchanged text.

### `wdt_analytics` does not import
- Found by: guru review of 006c, 2026-11-15
- Where: `model_v1/wdt_analytics.py` (was `model/`)
- Problem: `import rates_core` fails with ModuleNotFoundError; the module is now `rates_core1.py`. Present before 006c (baseline 16b06df has only `rates_core1.py`). Legacy; may be moot after the audit 001c.
- Suggested lane: c
- Status: taken (brief 058c)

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

### The waterfall cannot run on the household arm, and three messages blame the wrong thing
- Found by: code / 214c, 2026-12-01
- Where: `model/model_v3/core/waterfall.py` (the `led is not None` refusal), `model/model_v3/core/fund_design.py` (the A3 and `s_b` messages), brief 216c Touches
- Problem: the waterfall refuses every household run because of the public ledger; all three messages say refunds are booked inside the tax line, which they are not (`results/214c-household-refunds/report.md`). Under fixed class gains the arm has no refunds at all.
- Suggested lane: c
- Status: briefed 216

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

### 2026-12-10 · from 358c
- Which ledger rows deserve a field in the run's `meta` so a reader of a run sees them: N10, N12, N13 first (they change numbers on a sampled run); N11, N20, N29 stay code-only. Sizes to measure: N10, N12, N15, N17, N19, N22, N31. Brief 362c written 2026-12-11 (meta fields N10, N12, N13; sizes of seven rows). Status: briefed (362c)
- 2026-12-10 (353c): item 3 (O1e, M1 constant in the generator mean) dropped: M1 moves with the mean, non-monotone (two sign changes in 0 to 15); item 5 (0.16 pp gap) dropped, a bookkeeping difference.

### 370c follow-up: the 1e-9 label and "not by year N" in the other printers and in the metric definitions
- Found by: code / 370c, 2026-12-12
- Where: `data/input-register/metrics.json` rows P10 and P11 (the source of `model-specs/metrics.md`, which `model/tools/build_metrics.py` generates and `tests/model/data` compares, so a hand edit of the .md fails); the other table printers that print "never": `results/306c-pace-of-replacement/tables.py` (25 lines), `results/311c-effects-stage-one/tables.py` (15), `results/300c-transition-burden/tables.py` (9), `results/319c-threshold-map/tables.py`, `results/335c-threshold-growth/tables.py`, `results/349c-fund-calibration/tables.py`, `results/313c-promise-floor/tables.py`, `results/339c-promise-regimes/tables.py`, `results/341c-line-anchor/tables.py`, `results/207c-fund-cap/tables.py`, `results/321c-effects-spending/tables.py`, `results/362c-ledger-sizes/tables.py`, `results/293c-corporate-levy-tranche/tables.py`, `results/268c-council-scenario/pace_map_tables.py`
- Problem: 370c relabelled only the headline printer (`results/292c-headline/dry_tables.py`: the 1e-9 flags "numerical, not material", "never %" now "not by year N, %"). The metric definitions (P10, P11) and about 14 older printers still print the 1e-9 flags unlabelled and "never" where the cutoff is the horizon (100 years in the older studies, 300 in the newer); `never_share` is also a data key read by other scripts, so only the printed text should change
- Suggested lane: c
- Status: partly answered by 388c (2026-12-12): the headline printer, the headline page generator (`results/292c-headline/tables.py`) and the dashboard now label the flags numerical diagnostics and say "not by the horizon"; the 14 older study printers and the P10 and P11 rows were outside 388c's Touches; 403c (2026-12-13) labels the failure columns "(diagnostic)" and prints a "no axes" line in each of 16 printers, and rewrites P10 and P11 in `model-specs/metrics.md` (the source of `metrics.json`) as diagnostics with P15 to P17 as the axes. The word "never" stays in the cell text of those printers; the note says it means not by the horizon. The drivers' own log lines are not changed

### Fuel duty, total receipts, PAYE and self assessment are still at the March 2023 forecast in the pack
- Found by: code / 389c S1, 2026-12-13
- Where: `data/country-packs/GBR/receipts.csv` (rows fuel_duty, total_hmrc, total_current, paye, self_assessment, basis forecast); register rows I-T3b, I-T3c, I-T3g, I-T3o, I-T3p
- Problem: the real series (`results/308c-current-system-comparator/inputs-real.csv`) has no fuel duty or total, and its PAYE 280.5 plus self assessment 54.1 exceeds income tax 329.4 by the -5.2 bn other adjustments, so the pack's parts-of-parent rule fails on it. The pack therefore mixes outturn and forecast lines in 2025-26.
- Suggested lane: r
- Status: scheduled for run 11, after the audits 416r to 418c (author, 2026-12-18: run 10 is accurate enough to move on; run 11 is a tweak and source-check run)
- Status: done for the headline run, printer, page generator and dashboard (370c S2, 388c; 2026-12-12); the older study printers are the first entry above

### `replacement.check()` does not range-check `n_one`
- Found by: OpenAI note OA-20261214-12, checked by the guru 2026-12-14
- Where: `model/model_v3/core/replacement.py` line 63 (`s['n_one'] = int(s['n_one'])`); `tests/model/model_v3/test_replacement.py`
- Problem: `n_one` 1.5 becomes 1; 0 raises an `IndexError` later; more than the number of taxes leaves phase two empty. The default is 6, so no run is affected.
- Suggested lane: c
- Status: done in 427c S2 (a whole number from 1 to the number of taxes)

### The register's route split is not anchored on UK composition
- Found by: code / 428c, 2026-12-16
- Where: register I-D13a to d (50/25/8/17, judgements), `core/base.py`
- Problem: the split puts 58% of wealth on fungible routes (A and C). UK composition of non-pension wealth gives 22% (ONS WAS 2020-22) to 33% (Wealth Tax Commission paper 1, with business wealth). The rough sweep (`results/428c-declaration-thorough/sweep.md`) shows the mix moves tax in years 1-30 more than misdeclaration does. Needs a ruling: keep the split, re-base it, or show it as a range.
- Suggested lane: g
- Status: briefed as 440c, a range (author, 2026-12-18)


### The beneficiary envelope: how much of the last three taxes the WDT retires while the block holds (author, 2026-12-18)
- Found by: run 10, 435c and 434c reports and discussion with the author
- Note, not a brief yet: after run 10's P2 and the 435c S5 trace. Model focus only.
- **Idea.** The funding side is a feasibility envelope almost everywhere (the WDT, the fund and a spending reduction R). Keep a share u of the last three taxes (those beyond the six, which stay fully retired) at a lower effective rate and retire rho = 1 - u. The council sets rho; it is not fixed. The nine's completion is no longer a failure: a world where the WDT retires only part of the three but keeps a beneficiary block above 50% is politically viable.
- **Failure axes.** Breach (the shortfall against the promised rho) and the refund promise. The block is a labelled outcome with four time measures, not a hard failure: time to first reach 50%, time after which it stays at or above 50%, the share of years below, and the longest spell below after first reaching it (governments are decided by 30% of voters in current democracies).
- **Sweep.** rho and the WDT rate (level and shape) both free, so the viable space is revealed; the block overlaid on it; fund return and growth as axes; R a separate labelled costless arm (reasons: lower demand for NHS and benefits, public pay falling with the cost of living). The block is not monotone in rho (more relief needs a higher rate and more payers), so map it open-loop first, then design the proactive council's legitimacy rule from the map.
- **Mechanism.** A scalar on each tax's incidence first; then a threshold raise (for example the income tax allowance) for the lines where distribution data are held: it gives a flat gain, removes the lowest earners and is more progressive. This needs a **model update**: a retired-fraction input on the household arm, a within-band income distribution (the model has band means; the joint income-wealth data is quintile only), threshold mechanics, a materiality cut and benefit size (a tiny rho gives a huge block of trivial benefit).
- Suggested lane: c, two briefs (the model update, then the sweep and report), after run 10 and the 435c trace; agent 4 owns 434c S5 and could take the sweep.
- Status: briefed as 443c (definition and model update) and 444c (sweep and report), 2026-12-18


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

