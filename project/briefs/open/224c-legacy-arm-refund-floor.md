# 224: Floor the refund in the legacy arm too

- **Status:** underway
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-01
- **Depends on:** 223c
- **Read:** `results/household-faults/report.md` section 3 (the legacy arm and the digest); `model/model_v3/core/kernel.py` `_refund_cash`; `project/restructure/move_tripwire.py` and the pinned legacy digest fixture; `AGENTS.md` Tests

## Goal
223c floored the refund at zero in the household arm only, because the legacy arm's pinned digest moved. Author, 2026-12-01: fix the legacy arm too and re-pin. A refund is never a charge in either arm.

## Design
Apply the same floor (`max(stake, 0)`) to the legacy arm's ledger branch (one line in `_refund_cash`, where 223c left the legacy stake). Then re-pin the legacy digest fixture by the repository's own re-pin steps, once, and name in the report every legacy output that moves, old and new side by side, with the size of each move. If a legacy headline output moves by more than 1% of its value, say so at the top of the report; do not change anything else to compensate. The legacy arm is a comparator, so no other rule changes.

## Touches
`model/model_v3/core/kernel.py` (the one line), the legacy digest fixture and the tripwire baseline entry that holds it, `tests/model/model_v3/` (one test: a negative stake gives refund 0 on the legacy arm), `results/legacy-refund-floor/` (report), `results/speedup/ledger.md`, `project/agents/friction-log.md` (append only), generated lane-plan files if the header changes.

## Acceptance criteria
- The household arm is byte-identical to main (`cmp`, `--run-date 2026-01-01`, rough).
- The legacy digest is re-pinned once; the tripwire passes on the new pin; the old and new digests are named.
- Every moved legacy output is named, old and new.
- A test fails on the old code and passes on the new.

## Checks to run
The test of the file changed, the tripwire, `tests/project`; one pre-merge CI run on the pull request (`AGENTS.md` Tests). The legacy arm at rough size is refused (190c): use the smallest legacy run the digest test already uses.

## Out of scope
The `pre` rounding case; the account residual; any household change.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** ready
<!-- progress:end -->
