# Run 8: the runner losses, what was seen and what is inferred

Source: the 288c brief's progress log (agent 5) and the run ids below. Nothing here was re-run by the guru; the cause is an inference, not a proof.

| Attempt | Run | Setting | Result |
|---|---|---|---|
| 1 | 48784549131 | chunk 1000, 4 workers, long-lived worker processes | all 4 parts lost the runner at 22, 66, 70 and 107 minutes |
| 1 | 48784553222 | chunk 5000, 4 workers | all parts lost at about 3 minutes |
| 1b | 48785866392 | chunk 5000, 2 workers | all parts lost at about 3 minutes |
| 1c | 48786534020 | chunk 2000, 2 workers | all parts lost at 26 to 31 minutes |
| 2 | 48854526971 | chunk 1000, 3 workers, a fresh process per job (`maxtasksperchild=1`), one core spare | **all four parts completed**, 109 to 126 minutes each, merge and publish green |
| 2 | 48854531582 | chunk 2000, 2 workers, fresh process per job | parts 2 and 3 lost at 78 and 52 minutes ("the hosted runner lost communication"); cancelled |
| 3 | 48881889432 | chunk 2000, ONE worker, 12 parts, all at once, a read-only `identity` job | all 12 parts, merge and publish green (about 1.7 hours a part); the identity job red by design on `flows.csv` (6 of 153,600 rows differ in the last digit, at most 1e-9) |

## What the pattern says
- Every loss was a shutdown signal or a lost connection to the runner, never a model or code error (no traceback in any lost part).
- Loss time varied widely (3 to 107 minutes) at the same chunk size, which points at memory growth in long-lived worker processes, not at a fixed step.
- Chunk size mattered: 5,000-path chunks were lost within minutes at either worker count, so a chunk holds the memory of its paths. Chunk 1000 survived only after the fresh-process change.
- The success at chunk 2000 needed one worker; with two workers the same chunk size lost parts again. That is consistent with memory per job times the number of jobs at once, against the runner's limit, and with the runner agent being starved when all cores are busy.

## Not established
- The peak memory of a job was not measured (no memory line in any log), so the limit is not known; the fix that works is a margin found by trial.
- Whether a hosted-runner fault, not memory, explains the lost parts at 52 and 78 minutes (the message says communication, not memory).

## What to do next time
- Keep chunk 1000, three workers, a fresh process per job: it completed in about 2 hours a part.
- If a part is lost, rerun that part only; the brief's own rule is a checkpoint per part before another full dispatch.
- Add a peak-memory line to each job's log (a small change) so the limit is measured, not guessed.
