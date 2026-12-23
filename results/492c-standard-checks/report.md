# 492c: making `standard-checks` faster (draft: the second trial is not read)

Branch `code/492-standard-checks`. Trial 1: run 51292361002 (commit 'wip stage 1, trial timing workflow'), read. Trial 2: run 51297256683 (same machine pairs and whole job shapes), **started, not read**. The recommendation below is provisional until trial 2 is read.

## Where the time goes

56 successful full runs since 2026-12-21, median seconds (range): model suite 514 (279 to 988), lever smoke 272 (0 to 507; a pull request runs only the touched entries), other suites 146 (50 to 194), install and checkout about 35, rough run 8, tripwire 16 when it runs. Whole job 941 (457 to 1,742).

**The runner's CPU moves these figures by up to 2x** (trial 1 landed on five processor models), so only runs on the same model are compared.

## Runs, 2026-12-10 to 12-23 (964 jobs, 8,044 runner-minutes)

| event | full pass | documents only | cancelled | failed or other |
|---|---|---|---|---|
| pull request | 267 (4,297 min) | 71 (101) | 72 (256) | 21 (255) |
| push to `main` | 106 (1,739) | 71 (67) | 325 (920) | 2 (11) |
| manual | 18 (343) | 6 (28) | 2 (3) | 3 (23) |

The cancellations on `main` were addressed by pull request 301 on 12-22. Queue wait was over 5 minutes for 8 of 562 jobs that ran to an end (longest 77 minutes).

## What `main` reruns

- Merges are not the cost: 4 of the 106 full runs on `main` were merge commits (85 min), and in all 4 `main` had moved past the tested head.
- 77 of the 106 were on commits that changed only documents or unread results (1,244 min). 36 of those found no earlier proof (12-10 to 12-14).
- **A pass with the tripwire skipped proves nothing.** `full_pass` in `project/tools/docs_only.py` needs all of `PASS_STEPS` to read `success`, and a rightly skipped tripwire reads `skipped`. 87 of the 183 full passing runs since 12-15 are of this kind.

## Trial 1: each step alone

All 1,014 model tests passed in all 12 runs with one set of test ids and outcomes (byte-equality tests included); the other suites gave 679 tests (678 passed, 1 skipped), the same set in all 6 runs; the 75 smoke entries all passed with identical output hashes in all 9 runs. The work tree stayed clean.

| setting | seconds, three runs (CPU) | peak memory used |
|---|---|---|
| model, one process | 977 (7763), 965 (7763), 674 (9V74) | 3.5 GB |
| model, `-n 2` | 264 (9V45), 321 (6975P), 260 (9V45) | 3.6 GB |
| model, `-n 4` | 245 (9V45), 517 (7763), 240 (9V45) | 4.1 GB |
| model, `-n 4 --dist loadfile` | 384 (8573C), 269 (6975P), 242 (9V45) | 4.3 GB |
| smoke, one at a time | 295 (6975P), 509 (7763), 335 (8573C) | 1.5 GB |
| smoke, 2 at a time | 256, 256, 254 (all 7763) | 1.5 GB |
| smoke, 4 at a time | 266, 264, 262 (all 7763) | 1.6 GB |
| other suites, one after another | 147, 149, 149 | 1.6 GB |
| other suites, 4 at a time | 147, 95, 81 | 1.8 GB |

On the same CPU (7763): the model suite fell from about 970 to 517 s with `-n 4` (one run), the smoke from 509 to about 260 s. Both about 2x; 4 at a time is no better than 2 for the smoke, which fits 4 vCPUs on 2 physical cores.

## Slowest tests (one process, 7763)

`test_heads_only` (2 tests, 97 and 77 s), `test_legacy_digest` (87 and 58 s), `test_shared_walk` 50 s, `test_overrides` 39 s, `test_pool` 36 s. These seven are about 45% of the suite. All but `test_overrides` carry the `equality` marker on at least one test, so many runs already deselect some. The two digest tests could share one computation (about 3% of the suite; not trialled).

## Options

| option | saves | adds runner minutes | what could go wrong | lines |
|---|---|---|---|---|
| A. model suite under `pytest-xdist -n 4` | about half the model step (some 250 s at the median; estimate) | none | a test that shares a file or times itself fails now and then (none in 9 parallel runs); interleaved log | about 2 (pin, flag) |
| B. smoke 2 at a time | about half the smoke step (some 130 s; estimate) | none | two entries writing outside their `--out` (outputs identical in the trial) | about 10 |
| C. other suites 4 at a time | 0 to 70 s | none | interleaved log; small gain | about 5 |
| D. count a tripwire-skipped pass as proof | in a replay since 12-15: 26 runs, 305 min (13 on `main`, 13 on pull requests) | none | it rests on induction: the skip means no tripwire path changed since a proven run. A proof with byte-equality tests deselected already counts | about 3, plus a test |
| E. three parallel jobs and a gate | trial 2 | trial 2 | each job queues for a runner, so a running study matrix delays it more; `docs_only.py` reads one job's step names and must change | trial 2 |

D changes what gets skipped, so it needs the author's word. It drops no check on changed code. The replay is approximate: it also marks 10 runs that today's rule should already have skipped.

## Provisional recommendation

A, B and D, in one job. Leave C unless trial 2 shows it is worth 5 lines. Choose E only if trial 2 shows a much larger gain than one job, because of the queue risk. By arithmetic on the medians, A and B would take the job from about 940 s to about 550 s; trial 2's `onejob` against `today` measures it.

A and B keep the single check named `standard-checks`, the documents-only skip and uncancelled runs on `main`.
