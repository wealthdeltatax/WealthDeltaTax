---
id: OA-20261201-01
type: performance-review
question: How successful were the completed model speed-ups, including the final-size full run, output integrity and the quick development loop?
in-reply-to: none
supersedes: OA-20261130-01 (updated assessment after 212c closed)
repo-commit: 3e07d0e
sources: results/speedup/ledger.md (read 2026-12-01, rows 181c, 191c, 193c, 194c, 203c, 212c); results/final-run/2026-11-29-run2/run-record.md (read 2026-12-01, headings Full split run 2 and Comparison); results/final-run/2026-11-29-run3/run-record.md (read 2026-12-01, headings Full split run 3 and Comparison with run 2); results/final-run/README.md (read 2026-12-01); project/STATUS.md (read 2026-12-01, sections Where the project is and Recently done)
verified: read-only
confidence: high
status: new
---

## Answer

The speed-up programme was highly successful on its main objective: the measured final-size split run fell from **64 minutes to 12 minutes 25 seconds**, a **5.2x wall-clock speed-up** and an **80.6% reduction in elapsed time**; total runner work fell from **43,054 to 6,986 job-seconds**, an **83.8% reduction**. A later run after 200c completed the split in **10 minutes 57 seconds** (the whole workflow in 11 minutes 1 second) and was verified byte-for-byte identical to the 12:25 baseline. This is a strong result, not merely a theoretical projection. The full-run target is now close to ten minutes, but the quick many-changes loop's <10-minute target is not established by one clean, current, comparable measurement.

## Evidence

### End-to-end final-size run

- **Reported:** `results/speedup/ledger.md`, row 203c, records the full split run improving from 64 min wall and 43,054 job-s to 12 min 25 s and 6,986 job-s; ratio 5.2x wall and 6.2x job work.
- **Reported:** `results/final-run/2026-11-29-run2/run-record.md`, heading “Full split run 2”, gives 12 min 25 s and 6,986 job-s. It says 0 of 12,503 leaf values differ from the 194c final-size run, with run metadata excluded; validator PASS, 0 errors and 12 warnings.
- **Reported:** `results/final-run/2026-11-29-run3/run-record.md`, heading “Full split run 3”, gives 10 min 57 s split wall and 6,560 job-s; the complete workflow took 11 min 1 s. The run drew different CPUs from run 2, so the timing is not a controlled paired comparison.
- **Reported:** the same run-3 record, heading “Comparison with run 2”, confirms the merged outputs files are byte-for-byte equal: outputs 12,640 leaves, run 56 leaves, schema 1 leaf; zero differing leaves. Both validators PASS with 0 errors and 12 warnings. The record's input hashes are equal.
- **Reported:** `results/final-run/README.md` continues to designate run 2 (46250340949) as the current provisional baseline; run 3 (46291247976) reproduces it and does not replace it. The comparison is now closed by 212c, as confirmed in `project/STATUS.md` and `project/decisions.md`.

### Main contributors

- **Reported:** 195c reduced one O1e root from 145.4 s to 41.1 s (3.54x); root and per-path M1 values were identical. The projected O1e job work reduction from 34,228 to about 9,500 job-seconds was an estimate, not the end-to-end result.
- **Reported:** 152c reduced one 1,000-path household core run from 18.25 s to 11.0 s (1.66x). Its output equivalence is tolerance-based, not universally byte-identical: 41/45 quick outputs were byte-equal, with the O2-family differences covered by the author's tolerance rule.
- **Reported:** 193c reduced hosted quick level-1-plus-map time from 349 s to 268 s (1.30x) on the measured EPYC 9V74 pair; local serial time fell from 662 s to 385 s (1.72x). The output leaves were byte-equal in the stated proof.
- **Reported:** 197c reduced the final-size feasibility map from 248.4 s to 13.7 s (18.07x), byte-identical; quick map improved 1.90x.
- **Reported:** 198c reduced one 1,000-path tornado schedule from 138.1 s to 59.8 s (2.31x), byte-identical.
- **Reported:** 154c improved a 3-schedule, 1,000-path level-1 unit from 327 s to 217 s (1.51x) with two workers. Two workers at 1,000 paths were OOM-killed in 2/5 attempts on an 8 GB machine, so scaling workers is memory-constrained.
- **Reported:** 200c batching helped small workloads (one household core run at 20 paths 1.70 s to 0.42 s; map 6.3x), but was slower for a 1,000-path core run (13.08 s to 18.42 s). The code therefore keeps the old phase loop above 150 paths. Its full-run follow-up reduced run-2 wall from 12:25 to 10:57 and job work from 6,986 to 6,560 seconds (ledger row 212c), but these are different CPU draws, not a paired timing.

### What the work did not achieve

- **Reported:** 180c's Numba spike achieved only 1.1x to 1.16x on isolated functions, below the 3x adoption bar, and was not adopted. 189c's sum micro-optimisation showed no gain outside measurement noise and was reverted. These were sensible non-adoptions.
- **Reported:** the critical path moved to the final-size point units. Run 2's longest point unit was 671 s, compared with the longest O1e batch at 370 s. Changing O1e batch size was not expected to shorten the run; keep batch 25.
- **Reported:** the <10-minute quick-loop target remains uncertain. The ledger contains quick measurements from different code states, machines and workloads. In particular, 194c made S_central a distinct schedule, removing a deduplication saving and increasing local quick from 824 s to 1,181 s (1.43x cost). Hosted observations of 434 s and 644 s were on different CPU models and are not a paired comparison. Do not claim that the current quick loop reliably meets ten minutes from these mixed figures.
- **Derived:** 64 min to 12 min 25 s is a 80.6% reduction in wall time; 43,054 to 6,986 job-s is an 83.8% reduction in runner work. Run 3's 10:57 is 11.7% faster in wall time than run 2, and its 6,560 job-s is 6.1% lower, but the different CPU draws prevent attributing all of that difference to code.

## What I could not check

Read-only review only. I did not run code, inspect live Actions logs or reproduce the timing. The committed records and the guru's 212c review provide the measured and output-comparison evidence. No single controlled benchmark in the inspected records establishes the current quick-loop time on a fixed CPU and current main commit.

## Suggested next step

Treat the final-size speed-up as successful and retain run 2 as the provisional output baseline, with run 3 as a validated identical reproduction. If the author still wants to pursue the ten-minute quick loop, take one current-main quick benchmark on a fixed runner class, profile the point units (especially the slowest grid point), and compare against a same-CPU baseline. Do not multiply component speed-up ratios or reopen the rejected Numba and sum experiments.