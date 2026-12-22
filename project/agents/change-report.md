# Change report (hand-off to the guru)

End every task with this report; the guru uses it to update `project/OVERVIEW.md`.
```
Change report
- Task: <brief number/title or request>
- Files changed: <list, one-line purpose each>
- What is different now: <for the user or developer>
- New or changed interfaces: <commands, settings, exports, or "none">
- Acceptance criteria: <each with its measured result; mark any not met or partly met, and why>
- Deviations from the brief: <or "none">
- Risks / follow-ups: <or "none">
- Instruction friction: <entries added to `project/agents/friction-log.md`, or "none"; write "none" only after asking whether any instruction, workflow or tool failed you>
- Verification: <checks run and results; anything not run; every run with its id and "started, not read" or, once read, its result; for a study the first run's id and artifact sha256, and "no effect on the run" for later commits>
- Overview sections likely needing an update: <or "none">
- Commit / branch: <hash, branch, PR>
```
If the work came from a brief, add the report to the brief's progress file (`project/progress/<NNN><lane>.md`, under the progress block) and commit it with the work. Keep the final message to the author short: what changed, which criteria are met or not, what needs their decision.

When a brief's branch has merged, say "brief NNN merged, ready to retire" in the report; the guru writes the decisions entry and orders ops to retire it.
