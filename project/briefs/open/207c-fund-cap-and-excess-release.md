# 207: Fund cap and excess release (switch, default off)

- **Status:** underway; specification ruled 2026-11-30; Agent 3 on `brief/207c-fund-cap`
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
- **Done:** Block 0 (branch, report skeleton). Block 1: `core/fund_design.py` (108 lines; A1/A2/A3, s A or s_b stress target, cap with ratchet, release, `Lbar`, breach events, `fund_view`), `revenue(design=None)` hook (461 of 520), LAYER row (layer 1) and `architecture.md` 5.1/6.1/2.5 rows (totals 7,051 / 4,848), `test_fund_design.py` (36 tests pass with `test_budget`, `test_rules`). Open question answered: `fund()` is A2 of A1 (trailing mean of `max(net, 0)`, w = 5), not A3.
- **Next:** Block 2: register rows (`inputs.md`, checklist in `agent-guru.md`, regenerate `inputs.json`, row-count pin); Block 3: switch-off `cmp` (before-file from main), early check at `median_mid` (driver in `results/fund-cap/`), ledger time row, required suites.
- **Decisions:** `fund_design` sits at layer 1 (numpy only; guru confirms). A = 0 gives cap 0 and releases the whole stock (A1 procyclicality, as section 2 says). With `s_b` the cap is `s_b x stress refund + l A` (the spec gives `(s + l) A` only for the `s A` target). The design refuses the household ledger (`led`) with ValueError: wiring to the ledger and to the runner (`runner.py`, not in Touches) is not done.
- **Gotchas:** the runner calls `rv.revenue` with no `design`; the early check patches `rv.revenue` in a driver. `rolling` float noise: A1 equals `max(net, 0)` only to 1e-12.
- **Resume:** `git fetch`; `git checkout brief/207c-fund-cap`; `export NPY_DISABLE_CPU_FEATURES=X86_V4`.
- **Not run:** the suites named in the brief, the switch-off `cmp`, the early check, run time.
- **State:** in progress, block 0 pushed
<!-- progress:end -->
