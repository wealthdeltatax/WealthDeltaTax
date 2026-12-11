# 359: The pace map and the fund check under the tranche levy (x by N)

- **Status:** done (PR 138 merged 2026-12-11)
- **Agent:** 3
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
- **Done:** S1 (drivers, workflows, dry run) and S2: the full map (run 48660088697, attempt 2) and the fund check (run 48660088684), read; `results/council-scenario/pace-map-tranche.md`, `pace_map_tranche.csv`, `fund_check_tranche.csv`.
- **Next:** the guru reads the report and merges.
- **Decisions:** `pace_carry` is on in part 1 (350c's setting; 356c's map had it off and did not say so); the neutral check (constant levy, carry off, x 10, seed 20261118) reproduces the stored 356c row in both situations.
- **Gotchas:** one map job failed on a transient apt error and was rerun (`--failed`); `pace_map_tranche.csv` is rebuilt from the printed tables (means of the two seeds), the per-seed rows are the `pace-map-tranche-tables` artifact of the run.
- **Resume:** none.
- **Not run:** nothing in the brief; N 3 of the fund check is 350c's.
- **State:** done, merged
<!-- progress:end -->

## Change report

- **What changed:** new `results/council-scenario/pace_map_tranche.py`, `pace_map_tranche_tables.py`; a `TRANCHE` hook in `results/council-scenario/run.py` (None by default, behaviour unchanged); `--net` and `--cells` in `results/fund-middle-path/run.py` and an `_N` suffix on the table file name in its `tables.py` (defaults unchanged); workflows `.github/workflows/pace-map-tranche.yml`, `fund-check-tranche.yml`; the report `pace-map-tranche.md` and two csv files. Nothing under `model/`; no default, register row or point changed.
- **Result:** the replacement starts in 100% of paths at every N and x tested. The six's median year does not depend on N; political failure falls with N (a x 20: 69.2, 57.2, 46.7% at N 1, 2, 3; b x 20: 49.0, 38.4, 30.2%). Fund failure is nonzero (a 25%, b 13% at x 5, peak borrowing year 2), where 356c's constant-levy map had none. The proposal's ranking (A2 s 6 alone over the base, cap flag off) holds at N 1, 2 and 3; the cap flag on stalls the replacement at every N (political failure 100%).
- **Checks:** neutral check identical in both situations; `standard-checks` green on the earlier head (48660102851); the study runs are green (48660088697, 48660088684). The docs-only commit after them: `standard-checks` started, not read.
- **Outside Touches:** the two workflows are new files and the `run.py`/`fund-middle-path` driver edits (the brief names `run.py` or a new driver and "a workflow"; the 350c driver and tables are an extra edit).
- **Verdict:** NEEDS THE AUTHOR (files outside Touches as listed).
