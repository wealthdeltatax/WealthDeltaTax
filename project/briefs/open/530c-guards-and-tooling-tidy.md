# 530: Guards and tooling tidy

- **Status:** hold; after 508c is merged
- **Agent:** none
- **Needs:** 508c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** 526g
- **Read:** `archive/project/2026-12-27/brief-suggestions-finished.md` (the entries marked with this number); the files they name

## Goal
Silent settings are refused or recorded, and small tooling faults are gone.

## Design
1. Refuse a `threshold_path` that the council walk would drop (`rate_control` on, path not `controlled`).
2. Refuse or label `pace_carry` and `retirement_pace` under `retirement_order: parallel`.
3. Add the written-off lien to the account residual in `runner/arm.py`.
4. One file for the Python version and pins, read by both workflows.
5. Add the missing rows to `results/INDEX.md`, or generate it.
6. Drop the fixed assumption count in the dashboard build test (it already compares ids).

## Touches
`model/model_v3/`, `tests/`, `.github/workflows/`, `results/INDEX.md`.

## Stages and session budget
One stage; pull request.

## Acceptance criteria
Default runs byte for byte as before; each refusal has a test.

## Checks to run
`check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
Anything not listed.

## Open questions
None.
