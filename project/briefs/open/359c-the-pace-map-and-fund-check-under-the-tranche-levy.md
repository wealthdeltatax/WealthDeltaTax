# 359: The pace map and the fund check under the tranche levy (x by N)

- **Status:** ready (gates 288c)
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-10 (288c audit, finding 1)
- **Depends on:** 356c (done), 350c (done), 293c, 310c
- **Read:** `model-specs/288c-pre-release-audit.md` (finding 1, 2); `results/council-scenario/pace-map.md`; `results/fund-middle-path/report.md`; `results/promise-constraint/run.py` (`LEVIES`, tranche K = N / `PD.NET_PER_K`); `results/council-scenario/run.py` (`map` stage)

## Goal
The 288c headline levy is `tranche` (author, 2026-12-10), its net rate N 1, 2, 3 (% of GDP) and x are council parameters swept, not chosen; the constant 2.82% is a comparator. The pace map (356c) ran the constant levy only and the fund study (350c) ran N3 only, so the grid the headline shows (x by N) is not mapped, and the guru's fund proposal (A2 s 6, cap off) was not tested at N1 and N2. Map it. No x or N is chosen; nothing in `model/` changes.

## Design
Part 1, the pace map: the 356c map's columns (six and nine median, P10, P90, never; political failure; fund failure; unpaid; borrowing: share of paths, peak year, total, peak claim; payer share and bloc at year 30) for tranche N 1, 2 and 3 at x = 5, 10, 20, 30, both situations, the headline setting (`line_anchor external`, `line_growth cohort`, `promise_regime backstop` unlimited), horizon 300, the same two seeds of 1,000 paths. Say the `pace_carry` setting in the header (356c's did not state it: read it, and set it to the 350c study's, on, and label it). The constant 2.82% rows are 356c's: link, do not rerun.
Part 2, the fund check: the 350c cells "base (A2 s 3)", "A2 s 6 alone" and "A2 s 6 cap flag on" at N1 and N2 (N3 is 350c's), x = 5, 10, 20, 30, both situations, the 350c columns (S short, L and S over GDP at years 25, 100, 300, borrowing as 350c, political failure). Say whether the proposal's ranking over the base holds at N1, N2 and N3.
A tranche K below the level the council's first step needs may never start the replacement: say so where it happens, and read the cells over the years that exist.

## Stages
- S1: the arguments or the driver and the tiny dry run, the workflow (dispatch or push trigger, as 356c)
- S2: the full map and the fund check on Actions, read, `results/council-scenario/pace-map-tranche.md` with `.csv`, the change report

## Touches
`results/council-scenario/run.py` or a new study driver under `results/`; a workflow; the report files. Not `model/`.

## Acceptance criteria
- Committed solves and the 356c map reproduce with the arguments off; a row per situation, N and x with every column, and the seed spread of the median years.
- The fund check as above, with the ranking statement per N.
- No default, register row or point is changed; the author's ruling stays with him.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the model tripwire.

## Out of scope
The headline run; choosing N or x; a pass line; the unexplained `fund_cap` `replace` cells (brief suggestion, separate).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1: part 1 driver `results/council-scenario/pace_map_tranche.py` (356c's `map_row` with the levy set to the tranche, carry on; `--net 0` is the neutral check against the stored 356c row) and its tables script; a `TRANCHE` hook in `run.py` that is off by default; part 2 through 350c's driver with `--net` and `--cells rank` (defaults unchanged); workflows `pace-map-tranche.yml` and `fund-check-tranche.yml`.
- **Next:** read the dry run; S2: the full map and the fund check, `results/council-scenario/pace-map-tranche.md` and `.csv`, the change report.
- **Decisions:** `pace_carry` is on in part 1 (350c's setting; 356c's map had it off and did not say so); the neutral check is the constant-levy row at x 10, seed 20261118, both situations, against the stored `pace_map.csv`.
- **Gotchas:** none yet.
- **Resume:** dry run.
- **Not run:** the full map and the fund check.
- **State:** underway
<!-- progress:end -->
