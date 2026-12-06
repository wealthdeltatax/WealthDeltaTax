# 284: Rebuild the corporate levy as paper 6 describes it: a credited collection device on the listed companies' gain

- **Status:** underway
- **Agent:** 3
- **Needs:** ~280c
- **Length:** 2
- **Asks:** whether the default lever value stays `constant` after 285c reads (this brief leaves it `constant`)
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 270c (done), 283r (done)
- **Read:** `papers/legacy/6_Corporate_Architecture.md` (abstract, §1, glossary, tranches, credits, loss years); `results/corporate-levy/treatment.md` and `report.md`; `model/model_v3/core/revenue.py` (`revenue`, the `lev` and `m1b` lines near 432 to 452); `model/model_v3/core/returns.py`; `model/model_v3/runner/runner.py` (where `I-D7a` is passed); `model/model_v3/runner/switches.py`; `model/model_v3/levers.json`; `model-specs/inputs.md` I-D7a to I-D7d and `metrics.md` M1b; `project/agents/reference/code/session-rules.md` (checklists, numerics path); `research/notes/OA-20261205-07-corporate-levy-evidence.md` (283r)

## Goal
Today M1b is a constant 2.82% of GDP in every year of every path, from year 1, never credited to anyone, never zero in a loss year, and so contradicts both paper 6 and `metrics.md` (positive years only). Make an option in which the levy is what paper 6 says: tau times the positive market-capitalisation gain of listed companies, with the part held inside the UK household base credited against those households' own WDT (so it adds no revenue), nothing in a loss year, and only the part held outside the household base (foreign, corporate and public holders, unattributed) a net receipt. The default stays today's rule until the author reads 285c.

## What 283r found, and the guru's magnitude check (2026-12-05)
- **The rate is not free.** Paper 6 sets the corporate levy rate at tau_0, the individual WDT entry rate (CORP glossary, §9.5); the unattributed-holder rate tau_h is a Council range up to tau_m with no number. v3's tau_0 is **4%** (`levers.json`, one grid point); the legacy RATES Balanced reference is 15%. Use tau = the model's tau_0 (read from the schedule, not a new free number); 15% is a labelled sensitivity, not a central value. tau_h is out of scope (one tau, as Design 1 says).
- **MC_0 / GDP_0:** 84% (OECD, Dec 2024; ONS £2.54tn UK-domiciled LSE shares). Low 63.6% (2008), high 175.3% (1999): historical observations, not bounds. State that the base is UK-incorporated LSE-listed companies (ONS scope); foreign-domiciled London listings are excluded.
- **s_in (inside the household base):** ONS has 58.8% overseas and 11.6% held directly by UK individuals; pension and insurance look-through is not measured. Judgement rows: low 11.6%, central 30%, high 41.2% (1 minus the note's outside shares 88.4 / 70 / 58.8). Flag all three as judgement, confidence low.
- **Profit base and today's company tax:** gross operating surplus of all corporations 20.4% of GDP in 2025 (range 20.4 to 23.2% over 2015 to 2025; non-financial 17.0%). Corporation tax liabilities £87.9bn in 2024-25, 19.3% of trading profits (£454.9bn): a liabilities-to-trading-profits proxy, not an effective rate; label it so.
- **Magnitude check (guru arithmetic, JST UK 1950 to 2020, real equity price gain, `data/jst/jst_r6.json`):** mean 4.3% a year, up in 59% of years, mean positive gain 10.1%. Gross levy ≈ tau x MC/GDP x 10.1%: **0.34% of GDP** at tau 4% and MC/GDP 0.84 (net at s_in 0.30: 0.24%); 1.28% gross at tau 15%; 2.67% gross only at tau 15% with the 1999 high. **Expect the credited net levy at about a tenth of 2.82%.** MC/GDP drifts up where the price gain beats GDP growth (4.3% against 1.57%): say whether MC is re-anchored to GDP or compounds, and show both if it changes the decade means by more than a fifth. Stage 0 reports this check first; if the model's figure is not within a factor of two of it, stop and report.
- Buybacks, issuance and dual listings stay out (Design 1 already says so); name them as an unknown in the spec.

## Design
1. **Spec first.** A short `model-specs/corporate-levy.md` states: the gross levy G_t = tau x max(dMC_t, 0) over GDP_t, where the listed market capitalisation MC moves with the path's equity price return (confirm in `returns.py` which series is the listed-equity return; if none is separate from the net financial class return, say so and use the class return, labelled); MC_0 / GDP_0 from 283r; the credit C_t = s_in x G_t where s_in is the share of the gain held inside the household base; the net receipt M1b_t = G_t - C_t = (1 - s_in) G_t. The household WDT on the inside holders' gain is already in M1a, so the credit nets the levy's collection against it in aggregate; state that this is the aggregate form of paper 6's per-shareholder credit (timing within the year is ignored; tranche two and three rates are one tau; buybacks and issuance are not modelled). The company's cost is the gross G_t; report it.
2. **Lever and rows.** `corporate_levy: constant | credited` in `levers.json` (default `constant`, outputs identical); register rows for MC_0 / GDP_0 and s_in (low, central, high as in the 283r section above, judgement rows flagged); tau is the schedule's tau_0, not a new row (15% enters 285c as a labelled sensitivity), following the register-row and lever checklists in `session-rules.md`, then re-pin the `inputs` and `levers` hashes in the tripwire baseline.
3. **Code.** A new `core/levy.py` (at most about 80 lines; add its budget row to `architecture.md`; `revenue.py` and `arm.py` have no spare lines, `switches.py` has about 5). `revenue.revenue` takes the levy per path and year, not a scalar, when the lever is `credited`; the fund receives the net levy (the gross is a memo line). Outputs: O1b stays the net M1b; add memo series for the gross levy, the credit and the gross levy as a share of the corporate profit base (283r's gross operating surplus over GDP).
4. **Stage 0, calibration read (reading the v2 code and arithmetic; no model run).** From the v2 code at tag `legacy-models-2026-11` (`rates_core.py`, the CORP levy) and the JST UK equity series: say what rate, base and return v2 used to get 2.77 to 2.88% of GDP, and what tau reproduces 2.82% with 283r's market capitalisation and the JST positive-return mean. Stop and report if v2's levy cannot be reconstructed; do not tune tau to hit 2.82.
5. **Report the size.** At central inputs, the net and gross levy by decade, P10, median, mean, P90, in percent of GDP and as a share of the corporation tax it replaces (3.37% of GDP) and of the corporate profit base; say how far the credited net levy is below 2.82%.
6. Not splittable: one lever, one module, one spec.

## Touches
`model/model_v3/core/levy.py` (new), `core/revenue.py`, `runner/runner.py`, `model/model_v3/levers.json`, `model-specs/` (corporate-levy.md new; inputs.md, metrics.md, architecture.md, outputs.yml for the memo series), `data/input-register/` (generated), `tests/model/model_v3/` (new `test_levy.py`), `project/restructure/move-tripwire-baseline.json` (hashes), `results/corporate-levy/` (a reproduction note and the size driver), `.github/workflows/` (the size study caller), `project/agents/friction-log.md`.

## Stages and session budget
- S0 (small; agent 3 may start here): `model-specs/corporate-levy.md` (Design 1) and the calibration read (Design 4) with the guru's magnitude check beside it, in `results/corporate-levy/note-284c.md`. Checkpoint: spec and note pushed. Stop and report if v2's levy cannot be reconstructed.
- S1: the lever, register rows and re-pinned hashes (Design 2). Checkpoint: pushed; `check_agent_docs.py`.
- S2: `core/levy.py`, the `revenue` wiring, `test_levy.py` (Design 3); push; `rough-run` (waited), `timing-check` dispatched. Checkpoint: the code.
- S3: the size driver and caller (Design 5); dispatch; push. Checkpoint: the run id.
- S4: read the size run; stop if it is not within a factor of two of the magnitude check; the size report, change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Acceptance criteria
- Default `constant`: outputs identical to today on the stored `rough-run` reference and the tripwire in `standard-checks` (Actions); 0 differences.
- `credited`: a loss year gives exactly 0; s_in = 1 gives net levy 0; s_in = 0 gives G_t; a hand case equals tau x dMC / GDP; the fund receives the net levy; the memo lines reconcile (gross = credit + net).
- Stage 0 and the size report are in the change report with run ids; no tau is tuned.
- `standard-checks` and `rough-run` pass on Actions, then `timing-check`; hashes re-pinned; the legacy digest and `test_groups` unchanged (the lever is off by default) or the numbers reported.

## Out of scope
The sensitivity study (285c); switching the default; paper 6's tranche rates, buybacks and issuance, private companies; the corporation tax retirement schedule; any household-arm change.

## Report back
Change report as in `AGENTS.md`.

### Progress
- **S0 done** (branch `code/284-corporate-levy`): `model-specs/corporate-levy.md`; `results/corporate-levy/note-284c.md` with the v2 reconstruction (run 47632726190, read by 47634414731): v2's 2.77 to 2.88 reproduced from its code with tau0 solved to 56% to 69% to hit corporation tax 3.08%; guru's magnitude check confirmed (0.34% gross at tau 4%).
- **S1 pushed** (commit below): lever `corporate_levy` (default `constant`, `levers.json`); register rows I-D7e (market cap over GDP 63.6 / 84.1 / 175.3) and I-D7f (`s_in` 11.6 / 30 / 41.2, judgement) in `inputs.md`, `judgement-decisions.md`, `inputs-display.yml`; regenerated `inputs.json` (326 rows), fixture and three page cards by their scripts; count pin 324 to 326 in `tests/model/data/test_build_inputs.py`; tripwire baseline re-pinned (`inputs.json` 88b388c3, `levers_sha256` 9e44b442). Outside the brief's Touches but forced by the checklist: `tests/model/data/` (pin and fixture) and `website/notes/pages/` (three cards), so a merge deploys the site: the guru or author reads that. Checks run locally: the two allowed ones. Whether the tripwire accepts the pins (`pack_tree_sha256` could also move) is in `standard-checks` run 47634720219 (commit `bffbfb8`), started, not read.
- **S2 pushed** (commit `0fbc102`): `core/levy.py` (48 lines, layer 1, budget row 80 and 70), `revenue.revenue` takes `levy` as a number or levy.py's dict (net to M1b and the fund; memo keys `levy_gross`, `levy_credit` only when credited), `runner.py` (400 of 400: `Ctx.levy`, `lv.setting(levers)` in `context`, `lv.net(...)` in `core_run`, I-D7e and I-D7f in `RUN`), `tests/model/model_v3/test_levy.py` (L1 to L6, 67 lines) and the LAYER row in `conftest.py`; specs: `corporate-levy.md`, `inputs.md`, `metrics.md`, `architecture.md` totals. Nothing run locally but the two allowed checks and a compile.
- **Runs:** rough-run 47637294894 (commit `0fbc102`): job `rough-run` succeeded (read: 14 s; it does not compare with a reference, the tripwire in `standard-checks` does). `standard-checks` in the same run (read): FAILED only `test_rules` R11 (a country name, "UK", in the levy.py docstring, line 11); 607 tests passed including test_levy; the tripwire did not run after that failure. Fixed (word removed); rerun dispatched, see S3. `timing-check`: **not dispatched yet**, because a second dispatch cancels that `standard-checks`; dispatch it after reading it.
- **Deviation:** the profit-base share memo (gross levy over the 20.4% operating surplus) is not computed in the model, there is no register row for the base; the size report (S4) computes it from the note's figures.
- **Next, S3:** read `standard-checks` 47637294894 (fix test_levy or the tripwire if red), dispatch `timing-check`; then the size driver `results/corporate-levy/size_284c.py`, its caller, dispatch, push.
