---
id: OA-20261129-01
type: repo-question
question: What are the original full-run time and the repository's predicted post-optimisation time, for comparison with the author's current full test?
in-reply-to: none
supersedes: none
repo-commit: 66b851b
sources: results/181c-final-run/run-record.md (read 2026-11-29); results/192c-speedup/ledger.md (read 2026-11-29); project/decisions.md (read 2026-11-29, entries 193c-198c)
verified: read-only
confidence: high
status: new
---

## Answer

The recorded full-size baseline is **64 minutes wall time**, comprising **43,054 accumulated job seconds** (11.96 job-hours). The latest explicit post-195c projection is **17,600–18,600 accumulated job seconds** (4.89–5.17 job-hours), a derived reduction of approximately **56.8–59.1%** in accumulated work, or a 2.32–2.45x reduction factor. This is a projection of job work, not a published wall-clock forecast. Do not convert it directly into elapsed time: the split run has parallel jobs, a critical path, runner queues and CPU heterogeneity.

## Evidence

### Recorded baseline (reported)

results/181c-final-run/run-record.md, heading "What was run":
> wall 64 min, 32 jobs, all success.

Same file, heading "Jobs, times and CPUs":
> Sum of job seconds: 43,054 (11.96 h of 4-vCPU time); points 8,312 s, O1e (point roots plus 24 batches) 34,228 s, plan 202 s, merge 21 s.

The recorded critical path was the longest O1e batch, S_low:175:200, at 3,038 seconds. The report also says batch time varied about 2x with the CPU on which it landed.

### Explicit projection after 195c (reported)

project/decisions.md, entry "2026-11-29 Guru: 195c merged":
> Final-size projection: O1e draw units 34,228 to about 8,800 to 9,800 job seconds, total about 17,600 to 18,600 (2.3x).

The same entry records one-root time 145.4 s to 41.1 s (3.54x), with the root output and tested per-path M1 values identical in the reported comparisons. The final-size projection was not measured on hosted runners.

### Other merged changes (reported)

results/192c-speedup/ledger.md records:
- 152c: one household core_run, 18.25 s to 11.0 s at 1,000 paths (1.66x); quick Actions comparison 29:54 to 18:29 in the ledger's earlier comparison.
- 193c: quick level 1 serial 662 s to 385 s (1.72x); hosted quick 349 s to 268 s.
- 197c: final feasibility map 248.4 s to 13.7 s (18.07x).
- 198c: one 1,000-path tornado schedule 138.1 s to 59.8 s (2.31x).

These component figures must not be multiplied together. They are measurements at different sizes, machines and workload boundaries.

### Derived comparison

- Baseline accumulated job time: 43,054 s.
- Projected accumulated job time: 17,600–18,600 s.
- Derived reduction: 24,454–25,454 s, or 6.79–7.07 accumulated job-hours.
- Derived percentage reduction: 56.8–59.1%.
- Derived speed-up in accumulated work: 2.32–2.45x.

## What I could not check

This was a read-only repository review. I did not run the model or inspect the author's currently running workflow. The repository gives an explicit projected job-time range, but not a defensible single wall-time prediction for the optimised full run. The current run should be compared using both wall time and the sum of job seconds, plus the longest job/critical path and CPU allocation.

Main had advanced to 66b851b on 2026-11-29; inbox/openai was still at 6e31ece (2026-11-28) when checked. This note is based on the newer main tree.

## Suggested next step

When the current full test completes, compare it with results/181c-final-run/run-record.md using the same 181c workload and record: total wall time, sum of job seconds, per-unit job seconds, longest O1e batch, CPU model per job, and whether the output is byte-identical or has expected changes from intervening model rulings. Keep accumulated job time and elapsed wall time as separate headline measures.
