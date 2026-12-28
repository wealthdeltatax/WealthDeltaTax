# Finished brief suggestions, swept 2026-12-27 (526g)

### 179c: level 1 is array-bound; `builtins.sum` and the per-year `asarray` calls are the first targets
- Found by: code / 179c, 2026-11-28
- Where: `results/192c-speedup/profile-after-154c.md` (profile table); `builtins.sum` is 536,000 calls per evaluation and 12% of own time at 1,000 paths (13.8 s of 117 s); `asarray` 1.03 million calls (median size 14), `where` 1.44 million; callers in `kernel.py`, `household.py` (`apply_payment`, `household_step`) and `burden.py` (`m2`, `_cash`)
- Problem: level 1 (75% of `quick`) runs at 1,000-path chunks, 9% fixed time, 1.4x the floor of its numpy calls, so a compiled year loop (180c) will not help it. Python's built-in `sum` over numpy arrays or small lists is the one visible function over 10% of own time; replacing it with `np.sum` or a stacked array changes summation order, so each change needs a tolerance or byte-identity proof (171c).
- Suggested lane: c (a brief for `builtins.sum` callers first, then 152c for the 24% that runs at 20 to 50 paths)
- Status: dropped (not worth a session: the profile predates 491c and the later run-cost changes)

### Judgement rows I-D1h to I-D1p have no line in judgement-decisions.md
- Found by: code / 209c, 2026-11-30
- Where: `model-specs/inputs.md`, `model-specs/judgement-decisions.md`
- Problem: 9 rows (I-D1h to I-D1p) have no decision line, although the register row checklist asks for one (pending) per judgement row.
- Suggested lane: g
- Status: briefed 532g

### The refund step can charge the family
- Found by: code / 221c part A, 2026-12-01
- Where: `model/model_v3/core/kernel.py` `_refund_cash` (the `stake` term under the public ledger)
- Problem: `min(rest, E_cash, stake)` has no floor at 0, so a negative stake moves value from the family to the state, booked as tax; every identity passes. Fixed gains (today's run): 9 of 135 walks at 20 paths, total tax up to 13.1% higher than with the refund held at 0; 42 of 1,431 cells of a two-point rough run differ. `paths` on: all 135 walks, largest charge £79.4m per adult. `results/234c-household-headline/part-a.md` section 5
- Suggested lane: c
- Status: dropped (fixed: the stake is held at 0 or above in both arms, core/kernel.py lines 332-333, 223c and 224c)

### Account residual omits the written-off lien
- Found by: code / 221c part A, 2026-12-01
- Where: `model/model_v3/runner/arm.py` `account()`
- Problem: the residual has no `wo` term, so a dead line that restarts shows residual = `wo` (3.5e-4 in the 148c run at `99170cf4`; up to 1.5e-9 in today's grid at 200 paths). This is the account half of the 148c entry "Account residual and I1 under `gdp_paths`". `results/234c-household-headline/part-a.md` section 6
- Suggested lane: c
- Status: briefed 530c

### `pre` applies a year's flow as a ratio of two rounding remainders
- Found by: code / 221c part A, 2026-12-01
- Where: `model/model_v3/runner/arm.py` `pre` (dead-line floor), `reconcile` (threshold)
- Problem: a line with opening total -2.02e-12 and family value -1.95e-12 is treated as alive, and its family value ends 6.2e-5 from the class total (I1, tolerance 1e-7). Reproduced at `99170cf4` with AVX-512 on (the I1 half of the 148c entry); that command no longer stops today, but the code is unchanged. Same family as the 209c stop. `results/234c-household-headline/part-a.md` section 6
- Suggested lane: c
- Status: dropped (no command reproduces the stop today; 449c since scaled the tolerance to the units held)

### 2026-12-04 · from 263c
- A smoother funding-ratio rule: the binary hold gives 2 to 3 reversals a path, holds the pace at year 100 in 12 to 37% of paths and leaves 6 to 7% of paths never finishing the six in the none scenario (results/263c-funding-ratio/report.md). Candidates: a ramp (step times a factor that rises with FR), a release test that resumes when FR passes margin plus a band, and the margin as a function of the stall detector (S1 of 256c). Compare against FR3 and FR4 at x 3.
- Fund-failure resolution: 200 paths cannot see failure below about 1% (P0 at x 3 in A1 reads 0.00 at 200 and 0.60 at 1,000); a stall study that ranks rules at 200 paths should rank at 1,000 on the failure measure.
- Status: dropped (superseded: the council's runway rule replaced the binary hold, and stall studies now rank at 1,000 paths)

### 2026-12-05 · from 266c
- One tax at a time with phase two at `par`'s own pound pace, to rank the rules like for like with phase two on (S-family phase two runs 5x faster at x 15). Status: briefed 277c
- Break-even growth on the six-only variants and at 1,000 paths with a finer x grid. Status: open (wait for 277c)
- Wire base-fall-after-cut into the replacement rule (`core/revenue.py` switch) so order can matter through the bases, not only through D timing. Status: open (a model change; wait for 277c)
- Status: dropped (superseded: the council now sets the pace; 277c is done and the two follow-ons have no user)

### `levers.csv` is the register's tables, not the lever file: 20 lever keys never reach the presentation
- Found by: code / 344c, 2026-12-10
- Where: `model/model_v3/out/final_run.py:110` (`register_rows`); `model-specs/lever-register.md` (sections 1 to 3); `tests/model/model_v3/test_final_run.py:80`
- Problem: `levers.csv` holds only the rows of the register tables. No row exists for `fund_cap` and `cap_release` (336c), `reserve_unit_gdp` (320c), `l_bound` (349c), `promise_regime` with `promise_ceiling`, `promise_q`, `promise_cap_form`, `promise_defer` (339c), `promise_k`, `promise_fall`, `retirement_pace`, `levy_phase` and `levy_phase_years`, or the effect constants. A ribbon for any of them cannot be labelled from the file; the test only checks "at least 30 rows". Two register rows (`Opening reserve`, `Pace x`) name no lever key (they are driver settings). Detail: `results/343c-code-review/replacement-runner-levers.md` sections 2 and 3.
- Suggested lane: guru (rows for the merged levers, and say which rows are driver settings), then c (a test that every key of `levers.json` is named in a register row or listed as a constant; 288c's data contract says `levers.csv` is the register as data)
- Status: briefed 532g

### The register's retirement order default, statuses and ranges are stale
- Found by: code / 344c, 2026-12-10
- Where: `model-specs/lever-register.md` lines 30, 31, 35, 39, 43, 53 to 55
- Problem: line 31 gives the default order as "one at a time, six first then three" but `levers.json` has `parallel` (the council's runs set `ascending` in the driver); line 39 says `promise_cover` is in flight (313c merged); line 30 says the threshold map is in flight (319c merged); line 35 says n and p are unranked and parked (320c, 349c built) and gives n 1 to 5, s 1 to 6 months where the input rows say n 0 to 5 (central 0) and s 0.5 to 6 (a multiple, not months); line 43 and rows 53 to 55 still say T1, S1 and S1d need 333c and show only the positive range. `levers.csv` copies these words (see the entry above).
- Suggested lane: guru
- Status: dropped (fixed: model-specs/lever-register.md now states the order, promise_cover, n, s and the 333c signs correctly)

### `schedule_family` and `threshold_basis` in levers.json have no reader; `pace_carry` and `retirement_pace` under `parallel` are accepted and ignored
- Found by: code / 344c, 2026-12-10
- Where: `model/model_v3/levers.json`; `model/model_v3/runner/runner.py:264` (hard-codes `'logistic_ln'`); `model/model_v3/runner/fund_switches.py:37 to 38`
- Problem: changing either of the first two keys does nothing, and a run with `pace_carry: on` under `retirement_order: parallel` is accepted with no message and no effect. The notes say "read only under ascending", so these are traps, not defects. `gov_cost_floor` has no test with a floor above 0.
- Suggested lane: c (a refusal or a label in the run record for the ignored keys; a test for the floor; either delete the two dead keys or read them)
- Status: briefed 530c (the two dead keys are already gone from levers.json; the ignored pace keys remain)

### runner.py is at its budget: move the three lever readers and the three prerequisite checks out
- Found by: code / 344c, 2026-12-10
- Where: `model/model_v3/runner/runner.py:115 to 137` (`incidence_method`, `horizon`, `promise`), `:274 to 281` (prerequisite checks), `:52` (`HORIZONS`, also `runner/out_burden.py:33`), `:112` (`context()`'s 488-character return, edited by every lever brief)
- Problem: every lever brief adds a `Ctx` field and a keyword in line 112 (a merge conflict in 338c) and counts against the 467-line budget. The other lever readers live in their modules. Moving the three readers and one `wf.needs(ctx, kw)` frees about 25 lines; one `HORIZONS`; a dict of the optional switches would end the conflicts in line 112.
- Suggested lane: c (a refactor brief with the tripwire as the check; needs the architecture budget rows updated)
- Status: briefed 531c

### 2026-12-09 · 343c code review: four bugs in the fund and levy code (code)
- B1: `live = A > 0` decides the S and L target checks (`waterfall.py:233`, `fund_design.py:92`), but with `s_b` the target does not depend on A: events and fill years are missed in a year of non-positive net receipts. B2: `NoHook` has no `cap_cut`, so `fund_cap` with `replace` and no hook is an AttributeError (`waterfall.py:231`). B3: `levy.setting` reads `axes` before it checks the levy name, so a typo is a KeyError (`levy.py:40`). B4: an int `l_bound` in a direct `cfg` is silently ignored (`waterfall.py:130`).
- Also: 336c's "the target grows with the refund bills" is not what the code does (C1), and `claim_paid` in 339c's study is the admitted claim, not the paid one (C3). All in `results/343c-code-review/fund-and-promise.md`, with lines and one-line fixes. Not fixed (read-only brief).
- **341c, re-solve x under `line_anchor: external` (code, from 341c S3).** The study used the pace solved for the arm as it is; under `external` the base is smaller and political failure rises (a 52% to 57 to 60%, b 30% to 83 to 87%) partly because x is too high. Re-solve x for each situation under `external` with `cohort` (the headline point) before 288c; 350c S2 runs once under the external anchor, so the re-solve belongs just before it. Evidence: `results/341c-line-anchor/report.md`.
- **341c, a bounded wealth to GDP ratio (guru).** At the exact evidence rate situation b still reaches 148 to 297 times GDP at year 300 (a: 21 to 36). A mean reversion of wealth to GDP is out of 341c's scope; the author may want it designed before the headline is quoted at 300 years.
- Status: dropped (B1 to B4 fixed by 351c; the other two are notes on finished studies, and the two 341c follow-ons are superseded by council-set pace, except the 300-year wealth ratio: question 2 of 526g)

### 2026-12-10 · from 357r
- The GBR pack's `receipts.csv` states no source URL, vintage or GDP denominator (the nine 31.46%, total current 41.2% are labelled forecast; the OBR October 2026 outturn gives 30.96% and 40.1%). Record the source and vintage in the pack's manifest and decide whether to refresh the lines to the outturn. Lane: r then c. Status: open
- Status: dropped (fixed: data/country-packs/GBR/manifest.json records the source and vintage of receipts.csv; a refresh belongs to the papers rebuild)

### `fund_cap` replace cells end with L 0 whatever the multiple
- Found by: code / 350c, 2026-12-10
- Where: `core/fund_design.py`, `model-specs/fund-cap.md`
- Problem: all twelve `replace` cells (c 1, 2, 3, 5) behave like the cap flag on: L 0, political failure 100%; the spec says L never falls below L* by a release, so this may be a defect, not a result. `l_bound` also changes nothing in 26 of 32 groups (a) and 10 of 32 (b), unexplained.
- Suggested lane: c (read the code against the spec; one small trace)
- Status: dropped (explained by 360c, fixed by 361c replace_safe; the fund cap is off in every policy run)

### `fund_cap` `replace`: price the release with the L* it creates
- Found by: code / 360c, 2026-12-11
- Where: `core/waterfall.py:233-236`, `core/replacement.py:158,170,182-186`, `model-specs/fund-cap.md` ("L never falls below L* by a release")
- Problem: the release X buys a cut whose annual cost is X; the next year L* = n (D + Delta) rises by n X (n 3) while L has fallen by X, so L falls below p L* and is run to 0 by D (a, x 20, c 3, 50 paths: L 74 to 0 in 5 years, political failure 82%). The spec's claim holds only against the pre-cut L*. Not a coding slip; a rule defect. `results/360c-fund-cap-trace/report.md` has the trace and the fix (`X <= (L - c n (D + Delta)) / (1 + c n)`).
- Suggested lane: g (the rule), then c
- Status: dropped (fixed: replace_safe, core/replacement.py line 268, 361c)

### One pin file for the Python environment
- Found by: code / 368c, 2026-12-11
- Where: `.github/workflows/study-reusable.yml` (`pins`), `model-checks.yml` (`PIP_PINS`), `PYTHON_VERSION` in both; nothing in the repository root
- Problem: the Python version and package pins exist only inside workflow files, so a reader with the repository cannot install the environment without reading YAML; the two workflows carry the same list twice
- Suggested lane: c
- Status: briefed 530c

### Commit the per-seed rows of the 359c pace map
- Found by: code / 368c, 2026-12-11
- Where: `results/268c-council-scenario/pace_map_tranche.csv`, `pace-map-tranche.md`
- Problem: the stored row is the mean of two seeds "rebuilt from the printed tables"; the per-seed rows are the `pace-map-tranche-tables` artifact of run 48660088697, which expires, so the single-seed check of `project/tools/reproduce_point.py` has only the mean (and a spread taken from the P10 to P90 columns) to compare with
- Suggested lane: c
- Status: dropped (the 268c pace map is superseded by the council runs)

### The 356c pace map names no run
- Found by: code / 368c, 2026-12-11
- Where: `results/268c-council-scenario/pace-map.md`, `pace_map.csv`
- Problem: neither file states the Actions run, brief commit or artifact that wrote the numbers (the header gives seeds and paths only), so the headline claim that reads the map cannot be traced to a run id (`project/reproduce.md`, claims table)
- Suggested lane: c
- Status: dropped (the 268c pace map is superseded by the council runs)

### Run 8's grid cases are 10,000 paths, not 3,000
- Found by: code / 385c, 2026-12-12
- Where: `results/181c-final-run/2026-12-11-run8/run-record.md` (Setting line and statement 4: "grid cells 1,000 paths, 3 seeds", "Grid cells have 3,000 paths: about 1.5 points of sampling error"); `model-specs/limitations.md` section 8.2 (copies the 3,000)
- Problem: run 8's log says "grid cases 10000, cells 1000 paths x 3 seeds" and the plan has 320 point chunks for 32 cases: the 32 grid cases (x by levy by situation) are 10,000 paths on seed 20261118; the 1,000-path three-seed figure is the ribbon and cube cells. The sampling error of a grid case is about 0.7 to 1 point, not 1.5. 385c's fixed cells (3,000 paths, three seeds) agree with run 8's cases inside that error (for example (a) x 20 N1: 63.6% against 64.1%).
- Suggested lane: c (record) and a (limitations 8.2)
- Status: briefed 532g

### The 75% political success line is still a bare share in the studies a headline reader follows
- Found by: code / 370c, 2026-12-12
- Where: `results/268c-council-scenario/run.py:55`, `:252`; `corporate-levy*/run.py` (`LINE = 0.75`) (gates inventory G32)
- Problem: the older studies that the first paper's figures still lean on report the share of paths clearing a 75% success line, with a Wilson interval but no size of how badly the failing paths fall short; run 8's severity tables pair the share with the gap, these do not
- Suggested lane: c
- Status: dropped (403c labelled it a screening share; those studies are superseded)

### The headline run does not write the three failure axes the author ruled on
- Found by: code / 370c, 2026-12-12
- Where: `results/292c-headline/run.py` (the per-path features), `results/292c-headline/dry_tables.py`; the features exist in `results/382c-failure-archetypes/run.py` (run 48949806128)
- Problem: the ruling of 2026-12-12 retires the old flags from reports and headline pages in favour of severity (maximum gap), persistence (years in breach) and lowest runway from year 50, each as a share of paths in a tier. The headline run writes only the maximum gap tiers above 1e-9, 0.01% and 0.1% of GDP; it does not write each path's years in breach or lowest runway, so its pages cannot print two of the three axes and the gap tiers are not the ruled ones (5, 10, 20% of GDP)
- Suggested lane: c
- Status: dropped (370c writes them at the reference point; current studies report tiers 1 and 2)

## 2026-12-13 (code, 397c S2): the household account closure tolerance fails on a flat 0.1 rate
`model/model_v3/core/household.py` line 88 raises 'the account does not close' when the gap exceeds 1e-9 relative to the balance. In 397c's as-built flat 0.1 cell in situation b (run 49103537959, part 2) one path of the 3,000 had a gap of 1.3e-9 at a large balance, so the whole cell is missing. Suggested: a guru decision whether to loosen the relative tolerance (295c did it once) or to write the failing path out instead of stopping the cell. Not changed here (outside 397c's Touches). Suggested lane: code.
- Status: dropped (fixed: 392c set the relative tolerance to 1e-8, core/household.py)

## 2026-12-13 (code, 406w S1): the results index has no row for 21 study folders
`results/INDEX.md` stops short of the newer studies (for example `fund-size`, `proactive-council`, `fund-cap-council`, `return-size`, `schedule-authority`, `threshold-grid`, `funding-decomposition`, `failure-archetypes`, `wealth-reconcile`); its rows are not generated. Suggested: add the rows, or generate the table. Suggested lane: code.
- Status: briefed 530c (17 of 219 folders have no row)

- 2026-12-13 (code, 400c): `runner._controlled` walks `{path: fixed}` whenever `rate_control` is on and the threshold path is not `controlled`, so a descending or triggered `threshold_path` is silently dropped; refuse the pair or keep the path (`model/model_v3/runner/runner.py`).
- Status: briefed 530c

### Two more lists still conflict when two lever briefs append to them
- Found by: code / 407c S2, 2026-12-14
- Where: `model/model_v3/lever_smoke.json` (every non-default lever appends an entry); `model-specs/parameter-provenance-ranking.csv` (ordered by rank)
- Problem: S2 did not cover them, so two lever briefs can still conflict there.
- Suggested lane: c
- Status: dropped (fixed: lever smoke entries are one file each in lever_smoke/, 407c; the ranking csv is sorted by a test)

### The 268c stored counts no longer reproduce on main
- Found by: code / 410c S3, 2026-12-15
- Where: the base cell of `results/311c-effects-stage-one/run.py` `checks` (political 236 / 193, fund 2 / 0 stored)
- Problem: main now gives political 212 and fund 2 in a, 184 and 0 in b (1,000 paths, horizon 100, own cost, constant levy), identical on `main` and on the 410c branch, so changes between 321c and 407c moved the base. A study that gates on `same_as_268c` stops unless run with `--no-expect-reproduction`.
- Suggested lane: c (re-pin on the author's word)
- Status: dropped (superseded: 268c is no longer a baseline; 508c carries its own control arm)

### `core/waterfall.py` takes every lever's hook in one loop
- Found by: the four parallel lever merges of 2026-12-15 (410c, 411c, 412c, 413c)
- Problem: each lever adds a block at the same point in the year loop and raises the same budget row, so parallel lever PRs conflict in the file and fit only one at a time (376 lines against 375 on `main`). Rows and lines are now sorted and one to a line; the loop is not.
- Suggested: move lever hooks into their own modules, called from the loop by a sorted list, so a lever adds a module and one line. Behaviour identical; byte-equality tests as the proof.
- Suggested lane: c
- Status: briefed 531c

- **The dashboard build test pins the ledger row count (413c friction, 2026-12-14).** `tests/project/tools/test_dashboard_build.py` fixes the count at 34 and the committed dashboard page embeds the ledger, so two parallel briefs that each add an assumptions-ledger row conflict on the pin and the page. The test already compares the ids with the ledger: drop the fixed count and generate the page after a merge as for the lane plan.
- Status: briefed 530c

### Assessment windows as a shock absorber for refund liquidity (OpenAI, 2026-12-18; OA-20261218-10)
- Found by: OpenAI note, read from the old papers (VAL section 3.1 to 3.2 and 4.4, the glossary)
- Note, not a brief. **Model status:** the model has no assessment-window mechanism; every run is annual. The question: do the elected windows (1, 2, 3, 5, 7 years) cut refund-liquidity stress and the reserve the fund needs? Netting inside a window removes offsetting gains and losses; a mix of windows staggers settlement. Against it: longer windows also delay receipts; adverse selection into windows; correlated falls are not removed, only delayed; Route D is excluded from ordinary windows.
- What a study would report (from the note): cash refunds due by year; total accrued but unpaid refund liability (a real solvency measure, not fewer refunds paid); delayed receipts; reserve minimum and peak need; breaches and their duration; premium income; the mix of elections. Needs the premium equations (VAL.A section E: the old papers are read for the equations only, not updated).
- Fit: the 443c block and the window mechanics share the "three-year smoothed bill" idea; a window study would come after the envelope map. Author decides whether it is wanted.
- Suggested lane: c (after 444c); Status: briefed as 446c (unassigned), 2026-12-19
- Status: dropped (done: studied by 446c)

### The residual-gap fund target, and reversible retirement (OA-20261219-24, -30; guru, 2026-12-19)
- **A live fund target for the proactive council.** 436c already reports the break-even fund F* = max(D - T, 0) / p. The new step is to make F* a forward target the council steers to (with a stated safety margin), with p calibrated on the joint downside of fund returns and WDT receipts, and to ask whether it replaces the failed 426c replacement-commitment term. The cap is a cap on accumulation with a disclosed failure rate, not a size that drives failure to zero (OA-20261219-25). Not briefed; wait for run 11.
- **Reversible, state-contingent retirement.** Compare irreversible retirement, pause only, pause plus partial reversal of the last tranche, and a retained share that grows in stress; measure how often reversal fires, the amount restored and the household cost. A hypothesis; the legal and political side is out of scope. After run 11, as a labelled arm. Windows (446c) and the retained share (443c, 444c) are already studied.
- Status: dropped (superseded: 450c built the gap cap, 431c and 456c reinstate on a persistent shortfall, and the council now steers by runway)

- research (453r, 2026-12-19): `model-specs/parameter-provenance-ranking.csv` cannot hold register rows, because `build_parameter_provenance.py::ranking_md` fails on any row that is not a "not evidenced" lever row. The 453r ranking of the 72 mismatched register inputs is in `results/416r-source-check/mismatch-ranking-453r.csv`. Code could let the builder take a `kind` column and print the register rows in their own table.
- Status: dropped (not worth a session: the ranking sits in results/416r-source-check/ and nothing reads it elsewhere)

### I-T5d: low and high are two different measures
- Found by: guru, 2026-12-22
- Where: `data/input-register/inputs.json#I-T5d`
- Problem: `low` 52.2 is the top 5,000 gainers' share in 2020; `high` 55 is the share of people with taxable income over £125,140 in 2024-25. They are not a range of one quantity. Split the row or drop one bound. 477r's note is in (OA-20261222-02, both figures spot-checked): ingest it into ledger rows REG-I-T5d-ST6 and -ST7 in the same brief.
- Suggested lane: r
- Status: briefed 533r

### 479c design table: mean window length of three points
- Found by: code / 483c, 2026-12-21
- Where: `results/479c-council-design/design.md` section 3.1
- Problem: the named mixes give a mean length of 2.3 (W1 `short`; table 2.2) and 5.3 (W3 `long` stagger, W4 `long` sync; table 5.2). Dealt over the 14 household lines they give 2.36 and 5.14, with shares met in whole lines (W1 stagger 0.357 for 0.4).
- Suggested lane: g
- Status: dropped (cosmetic, in the design table of a finished study)

- (484c, agent 5) B7: step the council's rate and threshold levels year by year inside one walk, equal to today's fixed point. A walk-side cell costs 3 to 17 walks (`runner.py` `_controlled`); see `results/484c-pilot/report.md`.
- Status: dropped (fixed: 491c steps the council's levels in one walk)

### The council's release is not recorded
- Found by: guru / 490g, 2026-12-23
- Where: `model/model_v3/core/record.py:90`
- Problem: `release` counts `cap_cut` and `rebate` only; the council's release writes `release_cut` (`core/council_policy.py:169`), so `release_changes` reads 0 in every 486c cell. Fix before 488c dispatches, and add a test.
- Suggested lane: c
- Status: dropped (fixed: core/record.py line 131 counts release_cut)

- 2026-12-23 (493c, agent 5): `waterfall_view`'s `R` (what leaves the fund for the budget, `model/model_v3/core/waterfall.py`) adds `cap_cut` and `repl_paid` but not `release_cut`, so the council's release may be missing from relief. Check before 488c reads any figure built on `R`.
- Status: dropped (no effect: `relief` comes from the fund's change in stock, core/revenue.py line 647, so a council release is in it; nothing reads `R`)

- 2026-12-23 (494c, agent 5): coverage may still count refunds twice. A refund paid from the long reserve is deducted from `T_net` (all of `ref`, `model/model_v3/core/waterfall.py`) and has already left L. Example: receipts 10, refunds 3 paid by L, S target 10: `T_net` is -3 while all 10 of the cash goes into S. Guru to rule before 488c reads coverage.
- Status: dropped (fixed by 495c: core/waterfall.py line 393)

### 506c's driver would now count units in death wealth twice
- Found by: code / 511c, 2026-12-26
- Where: `results/506c-tolerant-zone-width/run.py` (`estate`)
- Problem: it adds the units held at the first death to `death_wealth`, which includes them since 511c. A rerun needs that addition removed.
- Suggested lane: c
- Status: dropped (506c is finished; a rerun would be a new brief and drops the addition then)

### The walk's wealth base leaves out fund units
- Found by: code / 511c, 2026-12-26
- Where: `model/model_v3/core/revenue.py` (`W0` in both walks)
- Problem: the threshold test, `payers` and `wbase` read route wealth plus pension, while `kernel.assess` counts units as wealth. Not traced further.
- Suggested lane: c
- Status: briefed 534c (payer and base records fixed by 519c; the threshold index and refund claim still leave units out)

### A window delays a Route D reset bill
- Found by: code / 516c, 2026-12-26
- Where: `core/window.py`, `core/revenue.py` (`pt`), `core/kernel.py` (`_route_tax`)
- Problem: under `route_d_timing reset` the reset bill is part of the year's payment and is deferred to the window's end; WDT 4.6 says due at once. The window docstring still says Route D is not windowed.
- Suggested lane: c
- Status: briefed 534c

### Route B and forced D liens are reduced only by their own route
- Found by: code / 516c, 2026-12-26
- Where: `core/kernel.py` (`_route_tax`)
- Problem: a refund on A or C is paid in cash while `LB` or `LD` is outstanding (WDT 5.1: liens are reduced first).
- Suggested lane: c
- Status: briefed 534c

### A corrective auction can lower a value and refund
- Found by: code / 516c, 2026-12-26
- Where: `core/kernel.py` (`declare`, `annual` Route D)
- Problem: the hazard moves an over-declared value down and the fall is refunded (WDT 4.7: a lowering refunds nothing). No effect while everyone declares true.
- Suggested lane: c
- Status: briefed 534c

### Estate refund at death, and declared values in the new design, before 508c S2
- Found by: code / 516c, 2026-12-26
- Where: `core/kernel.py` (`step_death`, `declare`), `core/stepping.py` (`refusal`), brief 508c
- Problem: the author ruled that the estate is refunded within the cap (not built), and that the auction cell belongs with the declaration work, perhaps inside 508c. Declaration cannot run with `fund_units`, and `reset` timing declares true values. Detail: `results/516c-code-against-design/report.md`, "Author's rulings".
- Suggested lane: c (guru to brief)
- Status: dropped (done: built by 518c and in 508c)

### O7 manifest unit says percentage points but the cells are declaration ratios
- Found by: code / 242c, 2026-12-03
- Where: `model-specs/outputs.yml` (O7 unit); `results/181c-final-run/2026-12-02-run4/outputs.json` (O7 cells, 0.78 to 1.254)
- Problem: the dashboard shows O7 in the manifest's unit (percentage points), but the cell values are ratios of declared to true value (the headline tab already shows O7 as a declaration ratio). Not edited here (`outputs.yml` is out of scope). Also: OP8 to OP13, OW1, OF1 and CK1 hold no cells in run 4, so the All outputs tab lists them with the reason only.
- Suggested lane: g
- Status: briefed 530c (author, 27 December: retire O7 and OD1)

### O7 and OD1 still run on the abandoned 3.5% consumption
- Found by: code / 428c, 2026-12-16
- Where: `model/model_v3/runner/out_support.py` (`consumption=raw.c`, I-D14c), register I-D14c, `model-specs/metrics.md` M7
- Problem: 3.5% of net worth was abandoned as the central assumption (decisions, 2026-11-20) and the household arm does not read it, but 274c (ruled 2026-12-05) puts it on the single declaration line, so the published tolerant zone (O7) and declaration curve (OD1) rest on it. The line also has one 4.74% return, one route and 30 years; 428c's design (section 8) measures on the current base instead. Needs a ruling: keep, change or retire O7 and OD1.
- Suggested lane: g
- Status: briefed 530c (author, 27 December: retire O7 and OD1)

### A systematic novelty review (OpenAI, 2026-12-18; OA-20261218-07)
- Note, not a brief. The preliminary scan says: do not claim the mechanisms are new; the integrated, long-horizon framework with an explicit beneficiary measure may be distinctive; priority is not established. A systematic review (dynamic tax-reform coalitions, political-support microsimulation, beneficiary incidence over time, self-financing tax cuts, transfer offsets, sovereign wealth fund political sustainability) would be a research brief for the OpenAI agent. Status: open; not commissioned.
- Status: briefed 535r (author, 27 December: low priority)
