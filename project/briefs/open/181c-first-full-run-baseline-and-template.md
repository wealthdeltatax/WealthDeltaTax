# 181: First full run, as the baseline and the template

- **Status:** author; ready to start (the first final-size split run is also the timing calibration; run.py refuses --final)
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Asks:** start the first full run, an author act because run.py refuses --final
- **Author/date:** K. Ogata with the guru, 2026-11-26
- **Depends on:** 183c (split run on Actions), 171c (zero tolerance), 151c and 154c (byte-identical levers; merged first so the baseline costs hours, not days)
- **Read:** `results/split-run/design.md`; `results/speedup/ledger.md`; `model-specs/acceptance.md`; `results/run-cost/run-cost.md` (the projection tables)

## Goal
Run the final-size run once, split over Actions jobs, and keep it as (1) the reference every later change is compared with, and (2) the template for how a full run is started, recorded and read. The author reserves the full run for when it is needed; this is the first one.

## Decisions (author, 2026-11-26)
"The full first run will run so we can get a comparison and a template." A fuller run is waited for, especially on Actions.

## Guru proposal for the order (challenge it)
Run it after 151c, 154c, 171c and 183c. 151c and 154c are byte-identical, so the numbers are the numbers the slow code would have given; running the old code first would cost days and add nothing but a measured "before" time. That time is replaced by the 150c projection (about 64 h serial, central), labelled an estimate, plus the per-unit costs measured on the way. Non-byte-identical levers (153c, the compiled kernel) are compared with this run under their tolerance rules.

## Design
1. Start the split jobs from the Actions tab (`run_final_size`), no `--final`. The agent records the run id, every shard's CPU line, cores and wall time.
2. Merge, validate (the merge job and `check_gate.py` in report mode), and commit the merged `outputs.json` hash and the validation result under `results/final-run/` (the file itself only if under the repository's size rule; otherwise its hash and the Actions artifact name with its retention date).
3. Write `results/final-run/run-record.md`, which is also the template: command and inputs, SHA, numerics setting, jobs and times per unit, hashes, validation, wall time total, what failed and was rerun, cost per unit against the 150c projection. A short `how-to-run.md` beside it: the exact steps for the next full run.
4. Add the final-size rows to `results/speedup/ledger.md` as the baseline for all later levers.

## Touches
`results/final-run/` (new), `results/speedup/ledger.md`. The workflow only if a job fails for a reason the 183c build missed (then a fix brief).

## Acceptance criteria
- The merged file validates; headline outputs read and listed in the record (F1, M1 to M4 per point, O1e at the first point); anything that fails the manifest rules is reported with numbers, nothing loosened.
- Per-unit times recorded against the projection; the largest gap named.
- The record is enough for someone else to start the next full run without asking.

## Out of scope
`--final` (the author's act under the every-test rule); any model change; the SWF redesign.

## Open questions
For the author: the order proposed above, and whether this run counts as the first official run or as the baseline only.

## Implementation notes
<!-- progress:start -->
- **Done:** final-size split run 46155421750 (branch `brief/181-final-run`, SHA 2646dab): 32 jobs, all success, 64 min wall; merged file validates (PASS, 0 errors, 12 warnings), sha256 564392c1...9d64, committed under `results/final-run/` with `validation.md`, `run-record.md`, `how-to-run.md`; three baseline rows in `results/speedup/ledger.md`.
- **Next:** the author decides the open items in the change report (workers 2 on main; baseline or first official run; `check_gate` G1/G2). Nothing merged to main.
- **Resume:** `results/final-run/run-record.md`.
- **State:** built, not merged (NEEDS THE AUTHOR)
<!-- progress:end -->

## Change report (181c)
**Result.** The full run at `final` size, split, took 64 min wall (43,054 job seconds on 4-vCPU hosted runners). The merged file validates. `--final` was never passed.

**Found.** The first attempt (run 46150884109, main) lost all five point units to runner memory: 4 workers at 10,000 paths exceed 16 GB (about 2.4 GB per worker plus samples). 183c missed this. Fix on the branch: `--workers 2` for split-points (workflow only). Main still has 4, so a run from main fails the same way. That needs a fix brief or your approval to put the one-line change on main; I did not merge.

**Does not meet the manifest.** 3 of 5 points miss their target (max_mid income_tax_gains 0.1060 vs 0.1707; median_low income_tax_gains 0.0211 vs 0.0405; median_high consumption_tax 0.1505 vs 0.1646). The same three are in the 057c quick evidence, so the size did not cause them. Nothing loosened. OF1 and CK1 stay pending in the manifest, so F1 has no value to list; M1 to M4 are in the file as ranges across points, not per point (OS1 S_central: M1 -1.4035 to 0.2161, M2 -0.01096 to -0.000856). O1e at median_mid: S_low and S_central 13.31 (range 0.73 to 14.04), S_high no sign change in 0 to 15.

**Cost.** Points 8,312 s against 23,650 s projected (0.35); O1e 34,228 s against 230,000 s central (0.15); largest gap is O1e (S_high roots hit the 2-evaluation floor). The projection ran on the 150c machine, so part of the gap is the runner.

**Not done.** `check_gate.py` was not run: G1 runs `accept.sh`, G2 needs a run marked final. Per-point M1 to M4 live in the point partials, not kept.

**Author, please decide.** (1) The order proposed in the brief held (plan, points, O1e). (2) Whether this run is the first official run or the baseline only; I recorded it as the baseline, status provisional. (3) Workers 2 on main.
