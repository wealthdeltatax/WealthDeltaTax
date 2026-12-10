# 351: Fund checks before the headline run

- **Status:** done
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-10
- **Depends on:** 343c (done), 345c (done)
- **Read:** `results/code-review/fund-and-promise.md` (C3, C4, C5, B1 to B4); `project/suggestions-triage.md` (18d); `model/model_v3/core/waterfall.py`; `core/fund_design.py`; `results/promise-regimes/report.md`

## Goal
The 343c review and the 345c triage raised four questions that could change what every fund figure in the headline means. Settle them before the one long run, so it is not rerun.

## Design
1. **Safe return (345c 18d):** is the `safe` fund return gross or net of costs before the `o` charge is taken in `waterfall_fund`? A double count would move every fund result. Read it, and write a test that fixes the answer. If it is a double count, report it and do not fix it (the author rules).
2. **Outflow identity (343c C5):** with the cap off and an extra cut, fund outflow (refunds, costs, R, the planned draw, the extra draw, the rebate) equals receipts plus return minus the change in the stock. Write the test; if it fails, report the missing term.
3. **What the 339c and 349c columns mean (C3, C4):** `share_paid` is the share of the claim the cap admits, not what the fund paid; `s_empty` is S zero after the refunds, not S short. Recompute the 339c `share_paid` per cell as the claim paid net of the fund failure on it (`refc - U1`) from the stored runs or a small rerun of the representative cells, say whether any 339c reading changes, and rename the two flags in the code and the views (a rename; no result changes).
4. **The four bugs (B1 to B4):** fix with a test each (defaults unchanged, a default run byte for byte as before; B1 touches only `s_b`).

## Stages
- S1: items 1 and 2: the read, the tests, a short report in `results/code-review/fund-checks.md`
- S2: items 3 and 4, the renames, the change report; re-pin the tripwire once

## Touches
`model/model_v3/core/waterfall.py`, `core/fund_design.py`, `core/levy.py`, `tests/model/model_v3/`, `results/code-review/fund-checks.md`, the tripwire baseline.

## Acceptance criteria
- Items 1 and 2 have a test and a one-paragraph answer each.
- The 339c `share_paid` is restated, or stated to hold.
- A default run is byte for byte as before; the tripwire holds.

## Checks to run
The model tests, `tests/project`, the tripwire, the lever smoke, `python3 project/tools/check_agent_docs.py`.

## Out of scope
Any change to a default or a result; the 288c run.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** items 1 to 4: tests, the report `results/code-review/fund-checks.md`, the two renames, B1 to B4, the 339c restatement (no reading changes).
- **Next:** the guru merges; the tripwire re-pin if the next `standard-checks` asks for one.
- **Decisions:** the P10 output line id `s_empty` is kept (output contract); the renames are in the waterfall, its drivers and tests only.
- **Gotchas:** screening, boundary, headline-cases and l-diagnostics drivers read the flag keys; they are renamed too.
- **Resume:** read `standard-checks` on PR 125.
- **Not run:** nothing run locally (AGENTS rule 1).
- **State:** done (merged, retired 2026-12-10)
<!-- progress:end -->

## Change report
**Done.** Items 1 and 2 have a test and an answer (safe return gross, `o` once; outflow identity holds with the planned and extra draws, which `R` omits). 339c `share_paid` restated net of the fund failure: no reading changes. `s_empty` and `claim_paid` renamed `s_zero_after_refunds` and `claim_admitted`. B1 to B4 fixed with a test each.
**Outside Touches.** `model-specs/architecture.md` (budget rows), the `fund-checks` workflow and driver, the study drivers and `out_revenue.py` that read the renamed keys, `results/promise-regimes/run.py` (net share).
**Not decided.** The rename of the output line id `s_empty`; whether `R` should carry the planned and extra draws.
**Verdict: NEEDS THE AUTHOR** (files outside Touches).
