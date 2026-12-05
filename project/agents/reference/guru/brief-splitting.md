# Splitting a brief, and the session budget (moved from brief-template.md, 275c)

## Splitting (do this first)
Before writing a brief, ask which parts can run at the same time, and split them into separate briefs. Several small briefs on different agents beat one large brief run in sequence.
- **A brief with stages** says for each stage whether it merges alone or waits for the guru's reading (Status `review` and stop = the stage stays on the branch).
- **Parallel parts** touch disjoint files and do not need each other's output. Each becomes its own brief: own number, one lane letter, one session, a checkpoint that merges alone, and a `Touches` list that overlaps no sibling.
- **Shared inputs** (data format, names, interfaces, the gate) are fixed before the children start, in an earlier brief or in a short parent brief. Children never edit a shared file. The guru alone edits `project/STATUS.md`, `project/lane-plan.html` and `project/decisions.md`.
- **Sequential parts** stay as `Stages` in one brief, or as a `Depends on` chain when they need different lanes.
- **Size:** a child fits one session: about 5 files, or one paper group, or one module. If it does not, split again.
- **Parent brief:** only when children share a design or gate. It holds the goal, decisions and gate, links the children, and retires when they all have.
- **Lane plan:** list the siblings on different agent lanes at the same time, with the same `Depends on`.
- A brief that cannot be split should say why in one line under `Design`.

Number: the next unused three digits across `project/briefs/open/` and `project/briefs/done/` (ignore the letter when checking what is unused). If the repo keeps a generated brief index, regenerate it after changing Status or Depends on.


## Session budget (research and data briefs)
A session has finite tokens; the brief's length is not the risk, the work is. Cap a brief at one source group or about 15 register rows, and one reviewable note. Block 0 pushes the note skeleton (every section marked pending) before any source is opened; each later block fills one section, updates the progress block and pushes in the same commit. After three blocks, write the note from what exists, push and stop, listing the rest under Next. Name any earlier outputs and branches the agent must reuse rather than re-derive.
