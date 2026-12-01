# 221: The household headline run carries market risk

- **Status:** underway; part B (216c and 223c retired)
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-01
- **Depends on:** 214c (finding), 121c (the `paths` option)
- **Read:** `results/household-refunds/report.md`; `model-specs/household-arm-paths.md`; `model/model_v3/runner/arm.py` (the `paths` option, `mu`); `model/model_v3/run.py`; `project/decisions.md` entry "214c finding and ruling"; `project/brief-suggestions.md` entry on identity I1

## Goal
Author, 2026-12-01: the steady growth assumption is useful for modelling but not realistic, and S must be stress tested. The headline household run (`run.py --arm household`) therefore carries market risk, so the fund pays refunds and S is drawn. Today it runs fixed class gains: no refund at any grid point, S never drawn (214c).

## Design
**Scope (author, 2026-12-01): market returns only, for now.** GDP growth paths (`gdp_paths`) stay off; they may come later as a labelled comparator, in a new brief.

**Part A: the blocker (may start now; no model change).** Found by 209c: with `paths` on, one grid walk stops on identity I1 (tau_0 0.04, tau_m 0.9, k_ln 2, ratio 0.25, 200 paths, tornado stream, median saving, mid regime; switches off; 50 paths pass). Reproduce it, find the cause, say whether it is the same fault as the `gdp_paths` entry from 148c in `project/brief-suggestions.md`, and how large the gap is against the tolerance. Write `results/household-headline/part-a.md`, set Status to `review` and stop. A fix is not part of A. Never loosen the identity.

**Part B: the default (after 216c and 223c are retired).** Turn the arm's `paths` option on in the headline run (per-path market returns, loading 1, property and physical fixed; `household-arm-paths.md`). The fixed-gains run stays available as a labelled comparator ("no refunds"). The headline outputs change, so this is not byte-identical: name every output, table and figure that moves, re-pin the tripwire and fixtures, and report the old and new headline numbers side by side.
- Cost: per-path evaluation runs more work than fixed gains. Report run time against the quick and rough budgets and the ledger; do not raise a budget without the guru.
- Run size: the rough size's 20 paths is enough for the headline numbers only if the report shows the spread; say so.

## Touches
Part A: `results/household-headline/`, `project/brief-suggestions.md` (append only). Part B: `model/model_v3/run.py`, `model/model_v3/runner/arm.py` (check its line budget first), the run manifest, `tests/model/model_v3/`, the tripwire baseline and fixtures, `results/household-headline/`, `results/speedup/ledger.md`. A fix to the identity fault adds its files by guru edit. Both: `project/lane-plan.html` and the agent table in `project/STATUS.md` (generated; only if this header changes).

## Acceptance criteria
- A: the failure is reproduced by a command in the report; the cause is shown with numbers, or the report says what was ruled out and that it is unknown.
- B: the headline household run reports refunds and S draws, and no grid point raises.
- B: the fixed-gains comparator reproduces the pre-change numbers byte for byte (`cmp`, `--run-date 2026-01-01`) and is labelled "no refunds".
- B: every moved output is named, old and new headline numbers are side by side, and the spread across paths is shown at the run size used.
- B: run time is reported against the quick and rough budgets.

## Checks to run
A: none beyond the reproduction and `tests/project`. B: the tests of the files changed, the comparator `cmp`, and the pre-merge CI run on the pull request (`AGENTS.md` Tests).

## Out of scope
The waterfall wiring (216c); any change to the fund rule.

## Open questions
None.

## Review of part A (guru, 2026-12-01)
Part A is accepted (branch `brief/221-household-headline`; merge it into `main` with its report). Findings: the I1 stop is a settlement remainder treated as a value (5 of 135 walks at 200 paths, none at 20); a second fault, the refund step charging the family, also moves today's fixed-gains headline (42 of 1,431 cells). Both are fixed in 223c (Agent 4), which reads the report. Part B starts after 216c and 223c retire, and then adds: the survey of all 135 walks at the run size passes with `paths` on; the headline numbers are compared with the 223c-fixed fixed-gains run, not with today's file.

Author, 2026-12-01 (night): one convergence run on GitHub (`run_converge` only, `run_accept` off) after part B merges, to cover the 223c fixes and the new default together. The guru dispatches it; the agent does not.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** ready (part B)
<!-- progress:end -->
