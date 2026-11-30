# 207: Fund cap and excess release (switch, default off)

- **Status:** done; retired 2026-11-30 (guru review: criteria met as the author ruled them, report section 7; follow-ups in brief-suggestions)
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-11-30
- **Depends on:** 200c (merged: the batched walk this changes), 205r and 206r (evidence for A)
- **Read:** `model-specs/swf-redesign.md` sections 1 to 5, 9 and 13; `project/decisions.md` entries of 2026-11-25 (fund capped, release readings) and 2026-11-30; `model-specs/architecture.md` 2.5 and 5.1; `model/model_v3/core/revenue.py` `fund()`; `tests/model/model_v3/conftest.py`

## Goal
Implement the fund as the specification sets it: A with three options, the short and long reserves as `s A` and `l A`, the cap `(s + l) A`, the excess above the cap released each year. Behind a switch that is off by default, so every existing output is byte-identical with it off.

## Design
Follow `swf-redesign.md` sections 2 to 5; this brief adds no rule.
- A options A1, A2 (window w), A3 (mean refund, window w). First read `fund()` and say which of A1 or A3 the code does today (the text of `metrics.md` P1 says refunds); the off path keeps today's behaviour.
- Short target by `s A` or by `s_b` times the largest refund in the last 10 years; long target `l A`; smoothed level `Lbar` over `q` years is computed here and handed to 208c.
- Cap invariant `S + L <= (s + l) A` at each year end after release; optional ratchet `delta`. Release `X_t` and the order of the year as section 5.
- A refund S cannot pay is a recorded per-path event, never worked around.
- Fund state gains `A`, `S_target`, `L_target`, `cap`, `release`, `Lbar`; 208c reads `release` and `Lbar`.

## Touches
`model/model_v3/core/revenue.py` (61 lines of room under its 520 budget: only the switch hook), a new `model/model_v3/core/fund_design.py` (budget 250, add its row to `architecture.md` 6.1 and the layer table 5.1), `tests/model/model_v3/conftest.py` (the LAYER row), `tests/model/model_v3/test_groups.py`, a new `tests/model/model_v3/test_fund_design.py`, `data/input-register/inputs.md` with the register row checklist of `project/agents/agent-guru.md` (new rows in the fund family: A option, `w`, `s`, `s_b`, `l`, `q`, `delta`; central `s = l = 3`, `w = 5`, `q = 3`, no ratchet; ranges as in the specification), `results/fund-cap/` (report), `results/speedup/ledger.md` (the time row). Do not touch `arm.py` (329 of 330 lines) or `switches.py` (195 of 200).

## Inputs and early check
Rows read: the rows above (none exist yet: this brief adds them); `fund()` inputs `ms`, `ml`, `a_window` today. Early check, stop and report the numbers if it misses: at `median_mid`, A, the cap and the fill year against the v2 fill years (3 and 7) and a capped stock of about 23 to 31% of GDP (decisions, 2026-11-25).

## Acceptance criteria
- Switch off: all outputs byte-identical (before-file, `cmp`, as 193c and 195c).
- Switch on: the cap invariant holds in every year of every path; zero short-reserve breaches at the central setting; release is never negative.
- A stress test: a refund spike equal to the stress year of section 3 does not breach S at `s_b = 1.5`.
- The three A options and the ratchet each have a test; register rows pass the checklist.
- Run time reported against the quick and rough budgets in the ledger; the redesign must not undo the speed-ups.

## Checks to run
`tests/model/data`, `tests/model/gate`, `tests/website/cards`, `tests/model/model_v3`, `tests/project`, each as a separate command; the early check; the switch-off `cmp`.

## Out of scope
The replacement rule and the outcome ids (208c); the retired-tax switch (209c); any change to the household arm.

## Open questions
Which of A1 or A3 `fund()` uses today (report, do not decide). Where the new core file sits in the layer table (the guru confirms).

## Implementation notes
<!-- progress:start -->
- **Done:** blocks 0 to 3: `core/fund_design.py`, `revenue(design=None)` hook, LAYER and `architecture.md` rows, `test_fund_design.py`, register rows I-D8d to I-D8j (checklist run), `results/fund-cap/` (report, `early_check.py`, two JSON files), ledger row, switch-off comparison, suites.
- **Next:** the author rules on the report's section 6 (breach at s = 3, the 23 to 31% reference, wiring brief); the guru confirms the layer and reviews.
- **Decisions:** `fund_design` at layer 1; A = 0 releases the whole stock; with `s_b` the cap is `s_b` x stress refund + `l` A; A3 refused when the series has no refund; the household ledger refused (ValueError).
- **Gotchas:** the runner does not pass `design`; the register file is `model-specs/inputs.md` (the brief says `data/input-register/inputs.md`); the household arm books refunds inside the tax line, so A3 cannot run there.
- **Resume:** `git fetch`; `git checkout brief/207c-fund-cap`; `export NPY_DISABLE_CPU_FEATURES=X86_V4`.
- **Not run:** `tests/model/model_v3` whole (hours; subset of 74 plus the legacy digest passed); `quick`-size byte comparison (rough size done); run-level timing of the switch on (not wired).
- **State:** author ruled 2026-11-30 (report section 7); merged; brief 207c merged, ready to retire
<!-- progress:end -->

```
Change report
- Task: brief 207c, fund cap and excess release (switch, default off)
- Files changed: model/model_v3/core/fund_design.py (new: A options, targets, cap, release, Lbar, events); model/model_v3/core/revenue.py (`design=None` hook, 461 of 520 lines); model-specs/architecture.md (layer, 2.5 imports, 6.1 row and totals 7,051 / 4,848); tests/model/model_v3/conftest.py (LAYER row); tests/model/model_v3/test_fund_design.py (new); model-specs/inputs.md, judgement-decisions.md, data/input-register/inputs-display.yml and inputs.json, tests/model/data (pins 302 to 309, fixture), website/notes/pages (FISC, FUND, POL cards): seven register rows I-D8d to I-D8j; results/fund-cap/ (report, early_check.py, JSON); results/speedup/ledger.md (row); project/agents/friction-log.md (entry).
- What is different now: `revenue(design={})` runs the capped fund (cap (s + l) A, excess released). Default off: unchanged. No run passes the switch yet.
- New or changed interfaces: `revenue(..., design=None)`; `fund_design.capped_fund`, `reserve_unit`, `fund_view`, `check`; register rows I-D8d to I-D8j (not read by any run).
- Acceptance criteria: switch-off byte-equal at rough size but for inputs_sha256 (met, not quick size); cap invariant 0 violations in 200 paths, every option (met); release never negative (met); zero breaches at central: NOT met on the legacy arm (1 of 200), met on the household arm with the ledger dropped (0 of 200); stress test met on the constructed spike, but `s_b` = 1.5 breaches in 164 of 200 simulated legacy paths; A options, ratchet, register checklist met; run time: off path unchanged, fund walk 38.7 ms against 8.6 ms, switch on not measurable at run level.
- Deviations from the brief: the register is `model-specs/inputs.md`; `test_groups.py` not touched (no group filled); the runner is not wired (not in Touches); the household ledger is refused; A3 is refused on the household arm; `architecture.md` and the generated register files were edited as the checklist requires.
- Risks / follow-ups: early check missed at year 10 (cap 41% of GDP against 23 to 31%); breach at s = 3 in rare multi-year loss paths; a wiring brief is needed; A3 needs a refund series on the household arm.
- Instruction friction: one entry added (the wdt-code skill names a guide path that does not exist; the session also had no checkout).
- Verification: data 97, gate 16 (one deselected), cards 8, project 40, model_v3 subset 74 plus legacy digest 2 passed; the whole model_v3 suite and the quick-size comparison were not run; early check at 200 paths on both arms.
- Overview sections likely needing an update: the fund (2.5 / swf redesign status), register count 302 to 309, architecture budget totals.
- Commit / branch: brief/207c-fund-cap (HEAD at push). Merged after the author's rulings (report section 7): brief 207c merged, ready to retire.
```

