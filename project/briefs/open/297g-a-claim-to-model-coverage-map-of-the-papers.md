# 297: A claim-to-model coverage map of the papers

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-06
- **Depends on:** none (OA-20261206-12 is the source of the idea)
- **Read:** `project/inbox/from-openai/OA-20261206-12-papers-vs-model-spirit.md`; `website/registry/papers.yml` (the paper list and file names); the Abstract and section headings of each paper in `papers/legacy/` (not the appendices line by line); `model-specs/architecture.md` (sections 0 to 3); `model-specs/metrics.md`; `model-specs/swf-redesign.md`; `model-specs/corporate-levy.md`

## Goal
One table that says, for every substantive claim in the paper series, how far the model supports it, so nobody presents a fiscal-model result as evidence for a wider claim.

## Decisions (author, 2026-12-06)
- The model is the WDT fiscal-mechanics and transition model; the papers describe a larger system. The model may evolve the design beyond the legacy papers (the SWF redesign, the corporate tranches); that is a design change, not an error. Results of the fiscal layer are not evidence for institutional, behavioural or economy-wide claims.

## Design
1. **Claims.** From each of papers 1, 2, 5 to 8, 10 to 22 take the substantive claims (about 3 to 8 a paper; a claim is a statement the paper would be wrong if false; not a definition, not a citation). One row each: id (`paper.section.n`), the claim in one line in the paper's own words as a short quotation or close paraphrase, the section.
2. **Status**, one of: `implemented` (the kernel, fund or household arm computes it: name the module and the register row or test); `proxy` (an explicit simplification: say what it replaces); `studied` (a separate study speaks to it: name the results folder); `hypothesis` (the paper itself assigns it to Phase One or a successor model: name where); `not modelled`. Each status names its evidence in the repo; a row without evidence is `not modelled`.
3. **Reconciliation list.** A short second table of places where the model has deliberately gone beyond the paper (the S/L reserve split, the corporate tranches, the phased threshold, the horizon past 100 years): the paper's statement, the model's, and the decision record, so the author can choose to update the paper, the model or nothing. Do not edit any paper (the write lane does that).
4. **Three groups at the top.** A summary counting rows by status within the three kinds of claim: mechanism, fiscal-transition, institutional and economy-wide.
5. Not splittable beyond the stages: one table.

## Touches
`model-specs/claim-coverage-map.md` (new), `project/inbox/index.md` (nothing), `project/agents/friction-log.md`. Nothing under `papers/`, `model/` or `website/`.

## Stages and session budget
- S1: papers 1, 2, 5 to 8 and 10: claims and statuses; push. Checkpoint: pushed; check: `python -I project/tools/check_agent_docs.py`.
- S2: papers 11 to 22, the reconciliation list and the summary; change report; pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Inputs and early check
Early check after S1: take five rows at random and open the named evidence; if one does not show what the row says, fix the method before S2 and say so in the change report.

## Acceptance criteria
- Every row has a status and, except `not modelled`, a named piece of evidence that exists in the repo; every named path resolves.
- The reconciliation table lists at least the S/L split, the corporate tranches and the phased threshold, each with its decision record.
- The summary counts by status within the three kinds of claim, and the report says in one paragraph which wider claims the current results do not support.

## Checks to run
`python -I project/tools/check_agent_docs.py`; the pull request's `standard-checks`. Nothing else.

## Out of scope
Editing papers, the register or the model; judging whether a claim is true; the website's Project Map.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** / **Next:** / **Decisions:** / **Gotchas:** / **Not run:** / **State:** (pushed commit)
- **Resume:** branch `guru/297-claim-coverage-map`, first action `git fetch origin main`
<!-- progress:end -->
