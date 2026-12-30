# 546: The batched walk drops changes to the share tranches

- **Status:** hold; done on `code/546-batched-tranches` (the fix was already in from 540c; one test added); merges with the stack after 508c
- **Agent:** 3
- **Needs:** ~514c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-29
- **Depends on:** 514c (same file, stacked on it)
- **Read:** `project/brief-suggestions.md` (the 537c entry on `_walk_batched`); `model/model_v3/core/revenue.py`; `core/units.py`

## Goal
A run gives the same numbers whether it walks batched or phase by phase.

## Design
`_putv` returns a 2-D array unchanged, so under `refund_cap_shares lower` the batched walk loses every change to the share tranches. Write the per-line 2-D arrays back. Add a batched-equals-unbatched test on that lever, and list any other per-line array the batched walk drops.

## Touches
`model/model_v3/core/revenue.py`, `tests/model/model_v3/`.

## Stages and session budget
One stage. Branch from `code/514-unit-levers`; it merges after 514c, and so after 508c. No pull request until then.

## Acceptance criteria
Batched and unbatched outputs identical with the lever on; with it off, byte for byte as before.

## Checks to run
`check_agent_docs.py`; `standard-checks`.

## Out of scope
Speed; 508c's driver (its study cell walks unbatched).

## Open questions
None.
