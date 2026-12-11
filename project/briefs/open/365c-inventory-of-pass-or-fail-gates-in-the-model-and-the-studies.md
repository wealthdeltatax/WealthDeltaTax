# 365: Inventory of pass or fail gates in the model, the outputs, the studies and the checks

- **Status:** ready (secondary, read-only)
- **Agent:** none
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11
- **Depends on:** 345c (done), 358c (done), OA-20261211-01
- **Read:** `model-specs/assumptions-ledger.md`; `model-specs/metrics.md`; `model/model_v3/` (output ids and flags); `project/suggestions-triage.md`; `results/*/report.md` (the ones that rank or classify); `.github/workflows/standard-checks*`; `project/tools/`; `project/inbox/from-openai/OA-20261211-01-reporting-severity-and-assumption-direction.md`

## Goal
The author is mapping the space, not tuning the model to pass, and worries that legacy pass or fail tests hide useful data. List every binary gate and say whether it is an invariant (an accounting identity, a byte-equality, a budget, a tripwire: keep) or a classifier (a threshold that turns a continuous outcome into a yes or no and is then reported as a share or used to rank or choose: pair with a magnitude or retire). Read only; change nothing.

## Design
One table, one row a gate: **where** (file and line, or output id, or workflow), **what it tests**, **kind** (invariant or classifier), **threshold and its source** (a number, a tolerance, a ruling, none), **what it hides** (for a classifier: the magnitude, the duration, the horizon cutoff), **what already sits beside it** (an existing continuous output), **proposed handling** (keep, pair with a named continuous output, retire, or "ask the author"). Search the model outputs (the flags and shares in `metrics.md`: political failure, fund failure, unpaid refund, never finishes, `maj50`, feasibility), `core/` tolerances (ledger N29, N30), the studies' ranking and pass lines (grep `pass`, `feasib`, `success`, `75`, `fail`, `ok`, `TOL`, in `results/*/run.py` and reports), the standard checks and the acceptance script (what each asserts, and whether any asserts a result and not an invariant). Include a short list of the gates 288c's output contract already pairs with severity (its "Severity outputs" section) and the gates it still leaves unpaired.

## Stages
- S1: the table, `project/gates-inventory.md`, a one-page summary at its top, the change report

## Touches
`project/gates-inventory.md` (new); the search is read-only.

## Acceptance criteria
- Every gate found has a row with every column; a gate that is an invariant says why it must hold.
- The summary lists the classifiers with no paired magnitude, ranked by how often the project quotes them.
- No file outside Touches changes; no number, test or default changes.

## Checks to run
`python3 project/tools/check_agent_docs.py`

## Out of scope
Changing any gate, test or output; rerunning any study.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1: `project/gates-inventory.md`: a one-page summary at the top and 47 rows (27 invariants, 14 classifiers, 6 rules or checks between), each with where, what, kind, threshold and source, what it hides or why it must hold, what sits beside it, proposed handling. Read-only; no number, test or default changed.
- **Next:** the guru reads the summary and the ranked classifier list; the author rules on G36 (feasibility rule as a chooser), G44 (stall detector in use?) and G46 (the 5% unfilled bound).
- **Decisions:** the 288c severity outputs are specified in its brief (main 5a25732e) but not built, so "paired by 288c" means specified; what exists in code is P10, P11, P9, P13. "Quoted" is a raw line count of the phrase in the `.md` files, a rough guide.
- **Gotchas:** about 150 study folders were searched by pattern (`pass`, `feasib`, `success`, `fail`, `ok`, `TOL`, `75`, thresholds), not read file by file; a one-off gate in a rarely quoted study may be missed, and sibling studies are listed once.
- **Resume:** done on `code/365-gates-inventory`.
- **Not run:** nothing needed beyond `check_agent_docs.py` (passed); no study, no model suite (no model code touched).
- **State:** done, waiting for standard-checks
<!-- progress:end -->
