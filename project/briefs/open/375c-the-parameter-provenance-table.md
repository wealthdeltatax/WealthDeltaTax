# 375: The parameter provenance table (a source for every number)

- **Status:** hold; released by the author when refined
- **Agent:** none
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 (the discussion of a full equilibrium model, self-limiting taxes and real data; held to refine over time)
- **Depends on:** `model-specs/assumptions-ledger.md`, `model-specs/lever-register.md` (both done)
- **Read:** `model-specs/assumptions-ledger.md`; `model-specs/lever-register.md`; `WDT_Params.toml`; the model's parameter files under `model-specs/` and `results/headline/`; `project/inbox/from-openai/OA-20261211-01-*`

## Goal
Every numeric input the model uses has a value, a source, a date, a range and a status, so a critic's "here is the right number" is a one-line change anyone can propose (the author, 2026-12-11: use real data where possible).

## Design
One table, `model-specs/parameter-provenance.md`, with a generated csv beside it: parameter, value, unit, source (file, paper or dataset with URL), date read, evidence range (the spread across studies where they disagree: the spread is the swept range, no study is preferred), status (data / literature / assumption / not evidenced), the ledger item it belongs to, the lever-register row if swept. A test reads the model's parameter files and fails if a parameter has no row. "Not evidenced" is a valid status and marks a lever swept wide. No value changes.

## Stages
- S1: inventory every numeric input and its present source or none
- S2: fill the sources and ranges for the inputs that have them; mark the rest; the test
- S3: a short how-to-propose-a-correction section for outside readers

## Touches
`model-specs/parameter-provenance.md` (new), a csv, a test under `tests/model/`, `project/OVERVIEW.md` (one link line).

## Acceptance criteria
- Every parameter in the model's parameter files has a row; the test fails on a missing one.
- No value is changed; no source is stated that was not read.

## Checks to run
`pytest` the new test; `python3 project/tools/check_agent_docs.py`

## Out of scope
Changing any value; choosing between studies; running the model.

## Open questions
Where the table lives so the papers can cite it (decide with 367c and 368c).

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** none until released.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** hold
<!-- progress:end -->
