# 199: Hosted runner CPU spread: can the workflow pick a faster machine?

- **Status:** ready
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
