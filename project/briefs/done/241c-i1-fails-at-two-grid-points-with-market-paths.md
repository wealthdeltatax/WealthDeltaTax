# 241: The I1 identity fails at max_mid and median_high in a final-size market-path run: find why and fix

- **Status:** done; retired 2026-12-03 (I1 fix (dead threshold 1e-7) merged in PR 31; run 5 shows all five points)
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 221c, 234c (merged); full run 4 (`results/final-run/2026-12-02-run4/`)
- **Read:** `results/final-run/2026-12-02-run4/run-record.md`; `model/model_v3/runner/arm.py` (`_check`, `carry`, `reconcile`, line 217); `results/household-headline/part-b.md` (the 1,000-path survey: largest account residual about 7e-10); `model-specs/` the I1 definition and the settlement remainder floor (1e-12); `AGENTS.md` (tests rule); `model/tools/` the split run

## Goal
In the first final-size run with market paths (run 46885921300), the points `max_mid` and `median_high` stopped with "I1 fails: the book's family value is not the class total, or its pension is not the pension balance", so the merged file covers only three of the five grid points and no final run could be accepted. 221c part B's 1,000-path survey did not fail (largest residual 7e-10 against the 1e-9 relative tolerance), so this is near the tolerance edge or a real fault at 10,000 paths. Find which, and make a final-size run complete at all five points.

## Design
1. Reproduce: run `--unit point:max_mid` and `--unit point:median_high` at final size (or the smallest paths count that reproduces; say how many), market paths. Record the first failing year, line and path, the size of the residual against the tolerance, and which side of `_check` trips (family value or pension).
2. Decide: **(a)** a rounding residual that grows with path count and wealth (accumulated float error across 100 years, a lien on pension netting, or a sum order) and is correctly handled by a relative tolerance that scales with the book total; **(b)** a genuine accounting fault (the lien `carry`, a market-path return not applied to one class, a refund floor at zero, the cap) that breaks I1 on some path. Show the evidence: the residual by year for the failing path against a path that passes, and the same path with fixed gains (no failure expected).
3. If (a): change the tolerance in a minimal, argued way (state the new bound, why it is not a loophole, a test that a real I1 break of size 1e-6 still fails). If (b): fix it, with a test reproducing the failing path at a small size.
4. Re-run the two points; then one full split run (`run_final_size`, never `--final`) on the pull request or main by dispatch, and read the merged file: all five points present, targets table, validator PASS. State time and job seconds against run 4.
5. List every output that changes against run 4 for the three surviving points (expected none for points that passed, unless the fix touches them).

## Touches
`model/model_v3/runner/arm.py` (and the file of a fault, if (b)); `tests/model/model_v3/` (one or two tests); `results/final-run/2026-12-0x-run5/` (run record, validation, outputs.json). Not the input register.

## Acceptance criteria
- Reproduction at a stated size, with the first failing year, line and residual.
- A clear answer (a) or (b), with the evidence above.
- The fixed code or tolerance passes its test and a real break still fails.
- A full split run with all five points present and the validator PASS; the merged file committed with its hash and read-back.
- Against run 4, the three points that passed are byte-equal in `outputs` (a count of differing cells, expected 0) or each difference is explained.

## Checks to run
The relevant model tests once on the final commit; `tests/project`; CI by pull request; the full split run once, by dispatch.

## Out of scope
Any other model change; choosing different schedules (243c); the dashboard.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** (b) found and fixed. `reconcile`'s dead-line floor `1e-12` -> `1e-7` (`arm.py`, as `_check`'s own tolerance). Test `test_a_line_a_cap_leaves_with_dust_restarts_from_its_saving_and_i1_holds` (2 cases: dust 3.4e-11, dust -4.1e-12): red on main, green here; a 1e-6 break still raises. Branch `brief/241-i1-max-mid-median-high`, PR 31.
- **Next:** read split run 47048793126 (all five points, targets table, validator PASS, hash, read-back); write `results/final-run/2026-12-0x-run5/` (record, validation, outputs.json); count differing cells vs run 4 for the three surviving points; then merge (rebase on `origin/main` first; main has moved by 33 files).
- **Decisions:** floor 1e-7 not a relative tolerance: the fault is a state (a line the cap emptied), not a rounding growth; 1e-7 equals the absolute floor `_check` already uses, so the check and the restart now agree on what dead is.
- **Gotchas:** reproduces only at 10,000 paths (none at 1,000, as 221c part B). max_mid trips: schedule k_ln 2, ratio 0.25, tau_0 0.04, tau_m 0.9; level-1 chunks 3 (path idx 11092, year 91) and 5 (idx 13898, year 61), both in `post`. Before the trip the cap left routes A,B,C,Cv at about -1e-13 units and D at 0, so the line total was -4.1e-12 (family value) while the lien PL was 4.1e-12; the saving then entered a line with units of noise, reinflating it ~1e8 fold (book 3.5e-7 off the class total, tolerance 1e-7) or failing to enter at all. With fixed gains the same chunks do not trip (control run); with the fix both chunks replay with 0 raises, largest residual 5.5e-14.
- **Resume:** `git fetch`, branch above, `gh run view 47048793126`; merged file via `gh workflow run model-checks.yml -f read_run_id=47048793126`.
- **Not run:** median_high local reproduction on unfixed code (a 10,000-path single-worker replay, about 35 min, was still running at handover; not needed for the fix, the split run covers it); full local suite (CI `fast` 47048711124, started, not read); `speed` 47048757466 (started, not read); split run 47048793126 (started, not read).
- **State:** in progress
<!-- progress:end -->
