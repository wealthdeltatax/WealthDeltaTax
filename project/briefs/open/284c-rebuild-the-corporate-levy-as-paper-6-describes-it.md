# 284: Rebuild the corporate levy as paper 6 describes it: a credited collection device on the listed companies' gain

- **Status:** ready
- **Agent:** 3
- **Needs:** 283r, ~280c
- **Length:** 2
- **Asks:** whether the default lever value stays `constant` after 285c reads (this brief leaves it `constant`)
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 270c (done), 283r
- **Read:** `papers/legacy/6_Corporate_Architecture.md` (abstract, §1, glossary, tranches, credits, loss years); `results/corporate-levy/treatment.md` and `report.md`; `model/model_v3/core/revenue.py` (`revenue`, the `lev` and `m1b` lines near 432 to 452); `model/model_v3/core/returns.py`; `model/model_v3/runner/runner.py` (where `I-D7a` is passed); `model/model_v3/runner/switches.py`; `model/model_v3/levers.json`; `model-specs/inputs.md` I-D7a to I-D7d and `metrics.md` M1b; `project/agents/reference/code/session-rules.md` (checklists, numerics path); 283r's note in `research/notes/`

## Goal
Today M1b is a constant 2.82% of GDP in every year of every path, from year 1, never credited to anyone, never zero in a loss year, and so contradicts both paper 6 and `metrics.md` (positive years only). Make an option in which the levy is what paper 6 says: tau times the positive market-capitalisation gain of listed companies, with the part held inside the UK household base credited against those households' own WDT (so it adds no revenue), nothing in a loss year, and only the part held outside the household base (foreign, corporate and public holders, unattributed) a net receipt. The default stays today's rule until the author reads 285c.

## Design
1. **Spec first.** A short `model-specs/corporate-levy.md` states: the gross levy G_t = tau x max(dMC_t, 0) over GDP_t, where the listed market capitalisation MC moves with the path's equity price return (confirm in `returns.py` which series is the listed-equity return; if none is separate from the net financial class return, say so and use the class return, labelled); MC_0 / GDP_0 from 283r; the credit C_t = s_in x G_t where s_in is the share of the gain held inside the household base; the net receipt M1b_t = G_t - C_t = (1 - s_in) G_t. The household WDT on the inside holders' gain is already in M1a, so the credit nets the levy's collection against it in aggregate; state that this is the aggregate form of paper 6's per-shareholder credit (timing within the year is ignored; tranche two and three rates are one tau; buybacks and issuance are not modelled). The company's cost is the gross G_t; report it.
2. **Lever and rows.** `corporate_levy: constant | credited` in `levers.json` (default `constant`, outputs identical); register rows for MC_0 / GDP_0, s_in and tau (low, central, high from 283r, judgement rows flagged), following the register-row and lever checklists in `session-rules.md`, then re-pin the `inputs` and `levers` hashes in the tripwire baseline.
3. **Code.** A new `core/levy.py` (at most about 80 lines; add its budget row to `architecture.md`; `revenue.py` and `arm.py` have no spare lines, `switches.py` has about 5). `revenue.revenue` takes the levy per path and year, not a scalar, when the lever is `credited`; the fund receives the net levy (the gross is a memo line). Outputs: O1b stays the net M1b; add memo series for the gross levy, the credit and the gross levy as a share of the corporate profit base (283r's gross operating surplus over GDP).
4. **Stage 0, calibration read (by hand, before building).** From the v2 code at tag `legacy-models-2026-11` (`rates_core.py`, the CORP levy) and the JST UK equity series: say what rate, base and return v2 used to get 2.77 to 2.88% of GDP, and what tau reproduces 2.82% with 283r's market capitalisation and the JST positive-return mean. Stop and report if v2's levy cannot be reconstructed; do not tune tau to hit 2.82.
5. **Report the size.** At central inputs, the net and gross levy by decade, P10, median, mean, P90, in percent of GDP and as a share of the corporation tax it replaces (3.37% of GDP) and of the corporate profit base; say how far the credited net levy is below 2.82%.
6. Not splittable: one lever, one module, one spec.

## Touches
`model/model_v3/core/levy.py` (new), `core/revenue.py`, `runner/runner.py`, `model/model_v3/levers.json`, `model-specs/` (corporate-levy.md new; inputs.md, metrics.md, architecture.md, outputs.yml for the memo series), `data/input-register/` (generated), `tests/model/model_v3/` (new `test_levy.py`), `project/restructure/move-tripwire-baseline.json` (hashes), `results/corporate-levy/` (a reproduction note only), `project/agents/friction-log.md`.

## Acceptance criteria
- Default `constant`: outputs identical to today on 50 paths and the stored `rough-run` reference; 0 differences.
- `credited`: a loss year gives exactly 0; s_in = 1 gives net levy 0; s_in = 0 gives G_t; a hand case equals tau x dMC / GDP; the fund receives the net levy; the memo lines reconcile (gross = credit + net).
- Stage 0 and the size report are in the change report with run ids; no tau is tuned.
- `standard-checks` and `rough-run` pass on Actions, then `timing-check`; hashes re-pinned; the legacy digest and `test_groups` unchanged (the lever is off by default) or the numbers reported.

## Out of scope
The sensitivity study (285c); switching the default; paper 6's tranche rates, buybacks and issuance, private companies; the corporation tax retirement schedule; any household-arm change.

## Report back
Change report as in `AGENTS.md`.
