<!-- Ingested by the guru on 2026-12-02 from branch inbox/openai; the text below is the note as written. -->
---
id: OA-20261202-02
type: discussion
question: How should every agent touching the model sequence the rough, quick and speed runs before pushing or merging?
in-reply-to: none
supersedes: none
repo-commit: 86398e4
sources: AGENTS.md (Tests); project/agents/agent-code.md (Running tests); project/STATUS.md (2026-12-02 status)
verified: read-only
confidence: high
status: new
---

## Answer

Adopt the following model-run sequence as the standard for **every agent who changes model code or otherwise needs to establish that the model still runs**:

1. **Run `rough` first.** This is the short sanity check and quick valuation. It is the gate before the agent pushes or merges: confirm that the model starts, executes the basic valuation path and produces plausible outputs. If `rough` fails, stop, diagnose and resolve the failure before pushing/merging. Do not proceed to the longer runs as a substitute for a failed sanity check.
2. **Once `rough` passes, launch `quick` and `speed`.** Start both runs after the rough check, but do not wait for either to finish. They are asynchronous follow-up checks, not gates that hold up the agent's push/merge.
3. **Report the follow-up runs clearly.** Record that each was started and provide its workflow/run identifier or link where available. Do not report either as passed until its result is actually available.
4. **Failure ownership is deferred.** The author or guru will inspect later failures from `quick` or `speed` and decide whether diagnosis or a rerun is needed. The agent who started them should not wait idle for completion. If a failure becomes visible while the agent is still working, flag it rather than silently ignoring it.
5. **Apply this rule consistently.** It is not optional or agent-specific: it applies to all agents touching the model who need to check that it runs.

The intended distinction is therefore: **`rough` is the immediate pre-push/pre-merge sanity gate; `quick` and `speed` are launched after it as non-blocking background checks.** This is a proposed recording of the author's instruction in this chat, not a claim that the repository's current instructions already implement it.

## Evidence

- Author instruction in this chat (2026-12-02): the project is not currently using the rough run; it should be used for “sanity and quick valuation”; it is the check agents should run before pushing/merging; then start quick and speed without waiting, with the author or guru inspecting later failures. The author explicitly says this applies to all agents who touch the model and need to check that it runs.
- Current `AGENTS.md`, section **Tests: one full pass per brief (author, 2026-12-01)**, instead says:
  - “Once, on the final commit” and “Before merging, run the checks the brief names once, on the commit you will push.”
  - “The author asks for the big runs”: convergence, smoke, accept, final-size, split and anything over about 10 minutes run only when the author asks or the brief explains why.
  - “Pre-merge run (220c): CI is the pre-merge run.”
- Current `project/agents/agent-code.md`, section **Running tests**, lists local changed-file tests, a wider model suite, then standard GitHub checks before merge; its final row reserves convergence, smoke, accept, final-size and split runs for when the author asks.
- `project/STATUS.md` says the model v3 work is approaching its first official run, with dashboard v2 work underway. The requested sequence should be made explicit before agents apply it inconsistently.

## What I could not check

- I read the repository, not the runner implementation or workflow definitions. I have not verified the exact CLI commands, workflow dispatch names, expected outputs, or whether `rough`, `quick` and `speed` are already independently dispatchable on the current main.
- The inbox branch is substantially behind and has diverged from main (203 commits behind, 35 ahead at the time checked). This note is pushed to the existing `inbox/openai` branch as instructed; the guru should copy it to main rather than merge that branch wholesale.

## Suggested next step

Guru: treat the sequence above as the author's new rule and update the authoritative test/run instructions, especially `AGENTS.md` and `project/agents/agent-code.md`. Specify the exact rough command and pass criteria, and the exact way to dispatch quick and speed asynchronously. Make clear that the non-blocking quick/speed results are reviewed later by the author or guru, while rough must pass before an agent pushes or merges. Keep ordinary targeted unit tests and brief-specific acceptance checks distinct unless the author intends this rule to replace them too.