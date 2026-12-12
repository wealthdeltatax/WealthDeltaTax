# 370: Pass-or-fail hygiene: report, do not fail, where a check asserts a result

- **Status:** ready (S1 merged, PR 169; S2: apply the three failure axes, needs a run-output change in the headline driver; agent 2 resumes when it has tokens)
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 (365c, rulings on G36, G44, G46)
- **Depends on:** 365c (done), 288c; 382c (the failure definitions it applies)
- **Read:** `project/gates-inventory.md` (the summary, G36, G44, G46, the section on where a result is asserted); `tests/model/model_v3/accept.sh`; `tests/model/model_v3/acceptance.md`; `project/tools/`

## Goal
The author is mapping the space and does not want a check that fails a run for a model result. The gates inventory found checks that assert a result: `accept.sh` step 5 (unfilled paths at most 5%, the author's number) and the studies' "neutral check" reproductions of stored numbers (which stop a run when the model has changed on purpose). Turn each into a reported value with a stated reference and a warning, and keep every invariant failing.

## Design
(1) `accept.sh` step 5: `unfilled_paths` becomes a reported share with a warning line above 5% (the number kept as the reference), no non-zero exit; `paths >= 1000` and the seed stay (they are about the run, not the result); say in `acceptance.md`. (2) The neutral checks: list every study that stops on a stored-number mismatch; give each a flag (`--expect-reproduction` default on) that prints the difference and continues when off, and say in the report header which was in force; no stored number changes. (3) Label the 1e-9 event flags "numerical, not material" wherever they print (the metrics and the table notes) until every table carries the materiality tiers. (4) Replace "never finishes" by "not by year N" in printed tables where the 300-year horizon is the cutoff. (5) Do not touch G36 and G44 (ruled: kept). List any further classifier a reader of the headline meets without a paired magnitude and write each as a brief suggestion.

## Stages
- S1: items 1 to 4, tests, `check_agent_docs.py`, the model tripwire if `model/` is touched (it should not be)

## Touches
`tests/model/model_v3/accept.sh`, `acceptance.md`, study scripts under `results/` (the flag only), `project/tools/` if the table printer lives there, `project/brief-suggestions.md`.

## Acceptance criteria
- The default run of `accept.sh` passes as before and prints the warning rule; no invariant check is weakened; every flag change is listed.

## Checks to run
`python3 project/tools/check_agent_docs.py`; `tests/model/model_v3/test_budget.py`; the tripwire.

## Out of scope
Any model change; any threshold value.

## Open questions
None.

## Author ruling on failure reporting (2026-12-12)
370c applies this ruling to the pass-or-fail tests and gates: reports and pages use the three axes of 382c (`results/failure-archetypes/report.md`), not the old flags: **severity** (maximum gap: under 5, 5 to 10, 10 to 20, 20% of GDP or more), **persistence** (years in breach: 1 to 9, 10 to 49, 50 to 99, 100 or more) and **lowest runway from year 50** (30 or more, 20 to 30, 10 to 20, 5 to 10, under 5 years), each as a share of paths, with a breach at 0.01% of GDP. The old flags (political failure, the 1e-9 fund flag, never finish) are retired from reports and headline pages and stay in the csv as labelled numerical diagnostics; earlier records (run 8, the predictions) are not rewritten. A figure that needs one number uses the share of paths in a stated tier, with the tier named. Censoring at 300 years is stated.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 items 1 to 5 (PR 169, merged): `accept.sh` step 5 warns on `unfilled_paths`; `--expect-reproduction` in 11 studies; headline printer labels. S2 (the author's ruling of 2026-12-12, three axes): the headline run writes `paths.csv` at the reference point (x 10, levy N1, both situations, every path): first breach year, years in breach, longest spell, maximum gap, lowest runway from year 50 (999 = none), with a breach at 0.01% of GDP and censoring at the horizon (300 years), and the old flags beside them as labelled diagnostic columns; `cube.csv` and `ribbons.csv` carry a `diagnostic_label` column; a new acceptance check `paths_csv_matches_headline_axes` re-reads `paths.csv` and compares it with the axes in `headline.json`; `dry_tables.py` prints severity, persistence and runway bands for every case ("0a") and per situation ("2"), and the retired flags as numerical diagnostics ("2b").
- **Touches changed (the author asked for it, 2026-12-12):** `results/headline/run.py` (a run-output change), `results/headline/dry_tables.py`, and a new `tests/model/model_v3/test_headline_path_axes.py`. The original Touches named none of these. Nothing under `model/`, no threshold and no default changed.
- **Step in step:** `accept.sh` reads a model run's `outputs.json` and does not read headline files; the tripwire hashes the pack and `levers.json` only. Neither needed a change, and both are unaffected (no `model/` or pack edit).
- **Next:** the author reads the change report; the next headline run (288c-style) writes `paths.csv`; the legacy printers still print the old flags (brief suggestions).
- **Decisions:** `paths.csv` is written at the reference point only, to bound its size (20,000 rows at full size); the three-axis shares for every other grid case come from the `axes` already in `headline.json` (342c). The 0.01% breach is the one the ruling names; the severity tiers are 5, 10, 20% of GDP.
- **Gotchas:** an existing `tests/model/model_v3/test_headline_paths.py` (221c) is a different test, so the new one is `test_headline_path_axes.py`. `model-specs/metrics.md` is generated, not hand-edited.
- **Resume:** none.
- **Not run:** no headline run and no printer run (the data files are on a results branch; the dry-run folder has no `headline.json`); `py_compile` of the touched files; the new test's logic was checked on synthetic arrays only; the test itself and `standard-checks` ran on Actions: PR 172, run 49003719498, success (read). The headline run and printer are still unrun; the next headline run is their first test.
- **State:** S1 done; S2 built, for the author
<!-- progress:end -->

## Change report
- Task: 370c S1, pass-or-fail hygiene (items 1 to 5)
- Files changed: `tests/model/model_v3/accept.sh`, `tests/model/model_v3/test_smoke.py` (one new test), `model-specs/acceptance.md` (step 5 row and Q3), `results/{effective-rate-frontier,effects-spending,effects-stage-one,ledger-sizes,pace-carry,pace-of-replacement,phase-two-pace,relaxed-cap,horizon,corporate-levy-credited,corporate-levy-tranche}/run.py` (the flag), `results/headline/dry_tables.py` (labels), `project/brief-suggestions.md` (3 entries); this brief
- What is different now: (1) `accept.sh` step 5 prints `WARNING (not a failure): unfilled_paths N of M paths (X%) is above the 5% reference ...` and exits 0 for it; `paths >= 1000`, `level2_paths >= 50`, the seed, `status`, no fixture and no partial or rough run still fail the step. (2) Each of the 11 studies takes `--expect-reproduction` / `--no-expect-reproduction` (default on, so every default run behaves as before); off, a mismatch with a stored number is printed as `REPRODUCTION DIFFERENCE (--no-expect-reproduction: the run goes on)` and the run continues; the mode in force is printed at the start of the log. In-run identities still stop whatever the flag says. (3) and (4) the headline table printer says "numerical, not material" beside the 1e-9 unpaid refund, political failure and fund failure flags and prints "not by year N, %" for the "never %" columns (N from the run's horizon), with a header line that says so
- The flag list, by study (what the flag covers / what still always stops): `effective-rate-frontier` 286c, neutral_a, neutral_b and credited_a against 268c and 284c / mu_ones_a; `effects-spending` 321c, `same_as_268c` / a lever at 0, e = 1, e = 0.5 dead, `e1_F_is_none`; `effects-stage-one` 311c, `same_as_268c` / a lever at 0; `ledger-sizes` 366c, the default against 359c x 10 N 1; `pace-carry` 312c, `same_as_268c` / `off_differences`; `pace-of-replacement` 306c, the base cell against 268c; `phase-two-pace` 277c, asc-fast against 268c; `relaxed-cap` 294c, the checks against 286c / `mu_route_equivalence`; `horizon` 285c, the neutral counts against 268c / a unit that did not run; `corporate-levy-credited` 285c and `corporate-levy-tranche` 293c, the neutral counts against 268c / the wiring, special-case and scaling identities
- Not given a flag, kept as invariants or not stored-number stops: `results/welfare-risk-swap/swap.py` (weights sum to 8.11, a data identity), `results/screening/sweep_series4.py` and `results/index-sensitivity/index_sens.py` (in-run identities), `results/headline/run.py --repro` and `results/council-scenario/pace_map_tranche.py --net 0` (they print, they do not stop), G36 and G44 (ruled kept), every model-side check
- New or changed interfaces: one optional command-line flag in 11 study drivers; no model file, default, register row or threshold changed; no stored number changed; the workflows are unchanged (the default is on)
- Acceptance criteria: the default run of `accept.sh` passes as before and prints the warning rule: met by reading (not run; the new test is the check); no invariant check is weakened: met (every identity in the 11 studies was separated from the stored-number condition and still stops); every flag change is listed: met (above)
- Deviations from the brief: (a) item 3 covers the headline printer only: the metric rows P10 and P11 are generated from `data/input-register/metrics.json` and compared by `tests/model/data`, so a hand edit of `model-specs/metrics.md` would fail; (b) item 4 covers the headline printer only (about 14 older printers print "never" and `never_share` is also a data key); both are a brief suggestion; (c) `model-specs/acceptance.md` is touched, the brief names `tests/model/model_v3/acceptance.md`, which does not exist; (d) started although the brief is on hold for the 382c ruling, on the author's word; items 1 to 4 do not use the failure definitions
- The author's ruling of 2026-12-12 (the three axes: severity, persistence, lowest runway; the old flags retired from reports and headline pages): not applied. The headline run writes the maximum gap tiers (above 1e-9, 0.01%, 0.1% of GDP) but not each path's years in breach or lowest runway; those per-path features exist only in `results/failure-archetypes/` (run 48949806128). Printing the three axes on the headline pages needs the headline run to write them (a run-output change, outside this brief's Touches), so it is a brief suggestion. What S1 does is consistent with the ruling: the old flags that still print are labelled "numerical, not material" and "not by year N" replaces "never"
- Risks / follow-ups: the printer change was not run (the run's data files are on a results branch, not in the repo), so it is checked by compile and by reading the diff; the 11 drivers compile, none was run; the flag header prints only when the file is run directly, not when another study loads it; the three brief suggestions list the remaining printers and the metric source, the bloc and `maj50` shares with no duration, and the 75% success line
- Instruction friction: the brief's Touches names `acceptance.md` under `tests/model/model_v3/` (it is in `model-specs/`) and does not list the generated-file source of the metric rows
- Verification: `check_agent_docs.py` rc 0 and `build_lane_plan.py --check` rc 0 locally; `bash -n accept.sh` ok; `py_compile` of the 11 drivers, `dry_tables.py` and `test_smoke.py`; `test_smoke.py` (the new test) and `standard-checks` run on Actions: started, not read; the tripwire not needed (nothing under `model/` touched)
- Overview sections likely needing an update: none
- Commit / branch: code/370-pass-or-fail-hygiene, PR below

### Change report, S2: the three axes in the headline run and printer (2026-12-12)
- **What changed:** `results/headline/run.py` writes `paths.csv` (reference point, per path: `first_breach_year`, `years_in_breach`, `longest_spell_years`, `max_gap_pct_gdp`, `lowest_runway_from_year_50`, three diagnostic columns for the retired flags, and a label stating the 0.01% breach, the censoring at the horizon and that the diagnostics are numerical, not material); the merge, the selected-point mode, the file digest and the read-back count `paths.csv`; `cube.csv` and `ribbons.csv` gain a `diagnostic_label` column (the old columns stay, so the contract by name is unchanged); `dry_tables.py` prints the three axes as shares of paths in a tier, in every case and per situation.
- **Check added:** `paths_csv_matches_headline_axes` (the file's rows equal the run's paths and re-derive the same shares as `headline.json` to 1e-12), part of the run's own acceptance; and `tests/model/model_v3/test_headline_path_axes.py` (a gap of exactly 0.01 is not a breach, no breach is 0 and not "never", the last year is censored, the diagnostics are set at 1e-9, the file reads back to the axes).
- **Unchanged:** `accept.sh`, the tripwire, `model/`, every default and every threshold. Earlier records (run 8, the predictions) are not rewritten.
- **Not done:** the older printers and the paper figures still print the old flags (brief suggestions); `paths.csv` exists only at the reference point.
- **Risks:** the printer and the run were not run; the first headline run after this branch is the first test of both. Authors reading a case outside the reference point get shares only, not per-path rows.
- **Verdict:** NEEDS THE AUTHOR (the diff is outside the original Touches, by the author's own request; the first run is the first check).
