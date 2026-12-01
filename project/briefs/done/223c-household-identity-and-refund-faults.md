# 223: Fix the two household-arm faults found by 221c part A

- **Status:** done; retired 2026-12-01 (guru review: criteria met; diff and CI result read, no rerun)
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-01
- **Depends on:** 221c part A (report on branch `brief/221-household-headline`: merge that branch first)
- **Read:** `results/household-headline/part-a.md` (all of it), `part_a.py`; `model/model_v3/runner/arm.py` (`settle`, `_restart`, `pre`, `account`); `model/model_v3/core/kernel.py` (`_refund_cash`); `model-specs/kernel-wiring-design.md` "Refunds"; `model-specs/public-ledger.md`

## Goal
Two faults, found on the household arm with market paths, are fixed so that 221c part B can make that run the headline. Neither fix may loosen an identity or a tolerance.

## Design (guru rulings, 2026-12-01; the model's own floor, not a new rule)
1. **Remainders are zero.** When `settle` leaves a line's class total within the dead-line floor (1e-12, the floor the model already uses), set its prices to 0 as an exact zero would (the probe in `part_a.py`, section 3 of the report, passed the failing walk and all five failing walks). Check `_restart`'s dead-price test the same way. Also check the `pre` case of the 148c entry (a ratio of two remainders just outside the floor): fix only if it is the same floor, otherwise report it and stop on that part.
2. **A refund is never a charge.** `_refund_cash` takes `max(stake, 0)`: a refund is at least zero. Settled here because a negative refund charging the family is not a design choice and every identity passes it; it changes numbers, so see criteria. Do not forbid a negative ledger account or route share; report how often they remain.
3. **Account residual and `wo`:** add `wo` to the `account()` residual only if the 148c half is shown on today's code to be a pure accounting omission with the same value (report section 6); the note says it is. If any identity then fails, stop and report.

## Touches
`model/model_v3/runner/arm.py`, `model/model_v3/core/kernel.py` (and `kernel_jit.py` only if it duplicates `_refund_cash`; check), `tests/model/model_v3/`, `results/household-faults/` (report), `results/speedup/ledger.md`, `project/brief-suggestions.md` (status lines only), `model-specs/architecture.md` (budget rows only).

## Acceptance criteria
- The 200-path walk that stopped (tau_0 0.04, tau_m 0.9, k_ln 2, ratio 0.25, median_mid) passes, and so do the other four failing walks; the 135-walk survey at 200 paths has no stop.
- A test for each fix: a settlement that leaves 1e-30 gives zero prices and no restart with huge units; a negative stake gives refund 0, not a charge.
- Walks whose tax changes: the survey of part A (`charges`, `headline`) rerun after the fix, old and new numbers side by side, every moved output named. Fixed-gains headline moves (42 of 1,431 cells in part A); say which tripwire pins and fixtures move and re-pin them, with the author's note in the report that today's headline changes.
- Everything not touched is byte-identical: a run with the legacy arm and every household switch off equals main (`cmp`, `--run-date 2026-01-01`, rough and quick), except what the household arm refund fix moves.
- Run time against the ledger.

## Checks to run
The tests of the files changed and `tests/project`; the walks above; one pre-merge CI run on the pull request (`AGENTS.md` Tests). Not the full suites locally.

## Out of scope
Turning `paths` on in the headline (221c part B); any rule change in the fund; GDP growth paths.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** both fixes; tests; surveys; report; ledger row; suggestion statuses.
- **Next:** pull request, CI, merge; the convergence run on Actions if the guru asks for it.
- **Decisions:** the refund floor sits in the ledger branch only (legacy digest is pinned); `wo` and `pre` not changed (report sections 4, 5).
- **Gotchas:** the legacy arm has the same negative-stake fault; repairing it moves the pinned legacy digest.
- **Resume:** `python -m pytest -q tests/model/model_v3/test_household_faults.py`
- **Not run:** see the change report.
- **State:** review; branch `brief/223-household-faults`
<!-- progress:end -->

### Change report
- Task: 223c, two household-arm faults of 221c part A. Merge by pull request.
- Files changed: `runner/arm.py` (`settle`), `core/kernel.py` (`_refund_cash`), `tests/model/model_v3/test_household_faults.py`, `results/household-faults/`, `results/speedup/ledger.md`, `project/brief-suggestions.md` (status lines), this brief.
- What is different now: a lien settlement that leaves a remainder inside 1e-12 leaves prices of 0; under the public ledger a refund is never a charge. Fixed-gains household headline: 42 cells (rough, two points) and 28 cells (quick) move.
- Acceptance criteria:
  - The stopped walk and the other four pass; 0 of 135 walks stop at 200 paths and at 20: met.
  - A test for each fix: met (3 tests; two fail on the old code).
  - Walks whose tax changes: met; old and new side by side in the report; every moved output named (14 at `rough`, 9 at `quick`). **Author's note: today's headline changes.** No tripwire pin or fixture moves.
  - Everything else byte-identical: household `rough` default equal to main; legacy `rough` is refused on both trees; legacy digest equal (tripwire). The legacy digest (tripwire) stands in for a legacy `quick` `cmp`, which was not run.
  - Run time against the ledger: `quick` 788 s to 805 s (1.02); ledger row added.
- Deviations: the refund floor applies to the household arm only; the brief wrote `max(stake, 0)` for `_refund_cash`, which also moved the pinned legacy digest. `wo` not added (not a pure omission: 6 of 7 line-years already have residual 0). The `pre` case is a different floor: reported, not fixed (the brief's stop on that part).
- Risks / follow-ups: the legacy arm has the same fault (author decision: it moves the pinned digest); the `pre` ratio of two remainders just outside the floor can recur (17 of 135 walks have a line in that band at 200 paths); account residual and `wo` stay open.
- Instruction friction: none.
- Verification: model_v3 `-m "not converge and not split"` (smoke ignored) 571 passed; data and project 196; tripwire passes; the new tests 3.
- Not run: the slow tests and `test_real_repository_is_closed_today` locally; the convergence tests; a legacy `quick` comparison; 1,000 paths; `paths` with GDP paths or switches on.
- Overview sections likely needing an update: the household headline (221c part B).
