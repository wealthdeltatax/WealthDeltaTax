# 199: Hosted runner CPU spread: can the workflow pick a faster machine?

- **Status:** done, merged 2026-11-29 (recommendation: no workflow change)
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** 177c (the timings by CPU); 181c (the final-run record of CPUs per job)
- **Read:** `results/speedup/ledger.md` (Actions timing section); `.github/workflows/model-checks.yml`; `results/final-run/run-record.md`; GitHub's documentation on hosted and larger runners (WebFetch or search; say which page and date)

## Goal
The same `quick` job took 975 s on one chip and 1,335 s on another (EPYC 7763 is 1.8 to 2.5x slower than the newer chips on some jobs); a final-size point unit ran 1,431 to 1,935 s. The pool assigns the CPU. Find out what the workflow can control: (a) larger runners (cost, availability on a free or paid account, per-minute price); (b) a runner label that pins a newer CPU; (c) a cheap check at job start that stops and retries on a slow CPU (is a retry within the Actions rules and the cost?); (d) `NPY_DISABLE_CPU_FEATURES=X86_V4` (a numerics pin): how much does it cost on each chip?

## Method
1. Tabulate every Actions timing already in the repo by CPU model (no new runs needed to start).
2. Read the GitHub runner documentation for (a) and (b); list what the account's plan allows. Label anything not verifiable as an assumption.
3. If a test run is needed, one per option, `quick` only, never `--final`.
4. Recommend, with the saving and the cost per run.

## Acceptance criteria
- A report `results/speedup/199c-runners.md` with the table by CPU, the options with cost and saving, and a recommendation. No change to the workflow in this brief unless the recommendation is a one-line label and the author agrees.

## Out of scope
Any change to numerics or the model; running a long job on any machine other than Actions.

<!-- progress:start -->
- **Done:** `results/speedup/199c-runners.md`: timings by CPU (pairs and final-run units), the four options with documented cost and saving, recommendation (no workflow change); one ledger row for the pin's cost.
- **Next:** none for this brief. Optional, the author's call: a brief on O1e batch sizing (the critical path of the last final run) and a CPU line per job in the job summary.
- **Resume:** nothing to resume.
- **State:** done
<!-- progress:end -->

### Change report
```
Change report
- Task: brief 199c, hosted runner CPU spread
- Files changed: results/speedup/199c-runners.md (new report); results/speedup/ledger.md (one row); this brief.
- What is different now: the options are costed from GitHub's documentation (read 2026-11-29, pages linked in the report) and the repo's own timings: the EPYC 7763 is 1.40 to 1.54x slower than the 9V74 and 6975P-C on the same code; no free label pins a CPU; larger runners cost $0.012 to $0.082 per minute and need Team or Enterprise Cloud (this account's plan not verifiable); a check-and-rerun gate would save 1.4 to 1.5x on about a third of units but not the critical path; the X86_V4 pin costs 0.95x to 1.02x on the one chip measured (nothing). Recommendation: no workflow change.
- New or changed interfaces: none.
- Acceptance criteria: report with the table by CPU, options with cost and saving, recommendation: met. No change to the workflow: met.
- Deviations from the brief: no Actions test run (the session cannot dispatch workflows); the one new measurement is (d) on a local Xeon; a same-commit pair for EPYC 9V45 and per-batch CPUs for the final run are not in the record, so the 2.2x figure against the 7763 is an estimate and the O1e spread cannot be split into chip and work.
- Risks / follow-ups: the share of slow draws (31% of 16 jobs) is a small sample; the larger-runner verdict assumes nothing about the plan beyond what the docs state.
- Instruction friction: none new.
- Verification: every figure in the report traced to its source row (ledger 177c, 193c, 194c; run record); ratios recomputed; documentation figures quoted from the fetched pages; bench runs from `v4off.json` and `v4on.json`.
- Overview sections likely needing an update: none.
- Commit / branch: brief/199c, merged to main
```
