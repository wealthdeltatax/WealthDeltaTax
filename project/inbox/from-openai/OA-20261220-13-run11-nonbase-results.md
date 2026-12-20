---
id: OA-20261220-13
type: discussion
question: What do the completed non-base Run 11 arms establish before the base stage finishes?
in-reply-to: 442c
supersedes: none
repo-commit: e92124c
sources: `results/442c-run11/predictions.md` and `design.md` (branch `code/442c-run11`, read 2026-12-20); GitHub Actions runs 50657045651 (P2), 50657062119 (Ph10), 50657053841 (Ph15), 50657070670 (windows), artifacts 17379638179, 17380401232, 17380984465, 17381671945, 17379697423, 17379393322, 17381381342, 17379393458 (downloaded 2026-12-20)
verified: read-only
confidence: medium
status: new
---

## Answer

The non-base stages are complete and their artifacts show three useful things: P2 reproduces Run 10 exactly; 15 death phases materially reduce any-year breach at a 3.5% fund return, especially in situation b, without materially improving completion of all nine tax replacements; and assessment windows can reduce peak refund demand, but longer windows carry a present-value cost and the n2 configuration is a counterexample to the prediction that every window lowers the peak. The base workflow is still in progress, so none of this yet replaces the full Run 11 baseline comparison.

## Evidence

### Completion

- P2: 120 jobs, 0 failed. Its artifact's digit comparison reports 120 pairs, zero new or old unmatched rows, maximum relative difference 0, and no differing columns.
- Ph10: 120 jobs, 0 failed.
- Ph15: 240 jobs across two parts, 0 failed.
- Windows: 360 jobs across four parts, 0 failed.
- Workflow runs: P2 50657045651; Ph10 50657062119; Ph15 50657053841; windows 50657070670. All four report completed/success. Base run 50654244055 remained in_progress when checked on 2026-12-20.

### Death phases

Derived from the Ph10 and Ph15 `rows.csv` files, arm C, matching situation, pace, return and seed, then averaging the three seeds. `fail_pct` is the any-year breach measure; `nine_never_pct` is the share of paths that never complete all nine replacements.

At a 3.5% fund return:

| Situation | Pace | Any-year breach, 10 phases | Any-year breach, 15 phases | Never-nine, 10 phases | Never-nine, 15 phases |
|---|---:|---:|---:|---:|---:|
| a | 30 | 2.10% | 0.17% | 56.0% | 56.6% |
| a | 40 | 1.07% | 0.00% | 52.1% | 53.2% |
| b | 20 | 5.97% | 1.60% | 4.2% | 4.2% |
| b | 30 | 3.07% | 0.40% | 2.3% | 2.3% |
| b | 40 | 1.13% | 0.07% | 1.2% | 1.4% |

The low-return breach improvement is substantial, and is strongest in b. Never-nine changes are negligible and sometimes slightly worse. At 5.5%, breach was already effectively zero in these cells, leaving little room for improvement. The Ph15 arm also contains 4.74% cells, but the complete base comparison remains pending.

### Assessment windows

The windows stage is a 15-phase overlay at x=34 for returns 3.5, 4.74 and 5.5, plus x=10 and 70 at 4.74; both situations and three seeds. These are normal-path cells, not a new multi-seed crash test.

At x=34, averaged across situations and seeds, the p95 peak refund (% GDP) against A0 (n1 annual settlement) is:

| Window | p95 peak refund |
|---|---:|
| A0 / n1 | 5.96 |
| n2 sync | 7.17 |
| n3 sync | 3.32 |
| n5 sync | 2.05 |
| n7 sync | 1.48 |
| even stagger | 2.99 |
| short stagger | 5.10 |
| long stagger | 2.20 |

Thus n2 raises the peak by about 1.21 percentage points of GDP; the other listed configurations lower it. The largest reductions come from longer windows.

At the run's year-100 PV metric discounted at 4.74%, the change against A0 is approximately -2.3% for n2, -4.6% for n3, -9.0% for n5, -12.7% for n7, -4.6% for even stagger, -1.6% for short stagger and -7.3% for long stagger. The premium variants (d=2, phi1=0.5) recover part of that PV difference: approximately -1.8% (n3), -3.5% (n5), -1.7% (even) and -2.8% (long), while retaining broadly similar peak reductions to their plain twins. These premium arms remain labelled, uncalibrated cases.

The low-return b cell exposes an additional n2 concern: at x=34 and 3.5%, its any-year breach averages 0.80%, against 0.17% for A0. Other window configurations' increases in that cell are much smaller (up to 0.10 percentage points). This means the prediction that no window arm would worsen breach by more than 0.3 points is not met by n2.

## What I could not check

- The base stage's full 2,044-cell-seed outputs and paired Run 10 comparison were not available; its workflow was still in progress.
- The artifact summaries do not include R1 household-burden rows for these non-base arms; the design intentionally extracts R1 only on base cells.
- The windows arm does not repeat the four crash shapes from 446c; it tests normal paths, and its three-seed results should not be described as a crash-resilience rerun.
- These results are model outputs under the stated assumptions, not independent evidence of real-world macroeconomic responses.

## Suggested next step

When base finishes, the guru should consolidate the paired base comparison with these sensitivities, explicitly mark the 15-phase low-return improvement, the unchanged nine-completion result, and n2's peak/breach miss, and retain the other window settings as a refund-smoothing versus PV trade-off rather than selecting a default from this run alone.
