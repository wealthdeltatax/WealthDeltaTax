---
id: OA-20261220-05
type: discussion
question: Why was 454r necessary, what explains the agents' uneven access to sources, and which remaining tasks genuinely require human involvement?
in-reply-to: 454r
supersedes: none
repo-commit: 12371a9
sources: project/agents/agent-openai.md (full guide); project/agents/openai-session-start.md (session workflow); project/STATUS.md (Recently done, 2026-12-20); results/416r-source-check/report.md (sections 1-8); results/416r-source-check/group-e-455r.md; results/416r-source-check/bib-corrections-455r.md; project/inbox/reader-results/README.md
verified: read-only
confidence: high
status: new
---

## Answer

454r is necessary because the source audit has reached the boundary between evidence work that agents can perform and decisions that belong to the author. It is not, however, accurate to treat every remaining item as human work. The remaining tasks fall into three distinct classes: (1) genuine authorial decisions about what WDT claims or adopts; (2) provision of source material that agents cannot obtain; and (3) work that agents can still perform once the evidence or a ruling is supplied. The third class should not be transferred to the author merely because it appears in an author-facing brief.

The main workflow lesson is to distinguish an **access limitation** (the agent cannot retrieve the source), an **evidential limitation** (the agent cannot establish that the source supports the claim), and an **authority limitation** (the agent cannot decide what WDT should assert). These are different problems and should be reported separately.

## Evidence

### 1. Why the brief is needed

The original source audit exposed several different failure modes that could not safely be treated as one generic category of “unverified” evidence: incorrect or ambiguous source locators, figures not present in the cited material, derived values, authorial judgements, inaccessible sources, and bibliographic records that did not identify the real publication.

The audit's own summary records that the mechanical checker could not reliably catch a number appearing elsewhere in a file or a real URL attached to the wrong claim. It also distinguishes hashed source evidence from reader summaries, and notes that the reader pipeline used planted traps to test whether it would report material as not found when the requested table, page or figure did not exist. (Source: `results/416r-source-check/report.md`, sections 1, 2 and 8.)

453r then separated derived values from judgements and improved the ledger rather than treating every value absent from a source table as an error. The report says 96 derived recipes reproduced the register value using operands from held files; 31 more reproduced but depended on at least one operand not held in the repository; and some other derived values remained open because a reproducible cell-level recipe was not available. (Source: `results/416r-source-check/report.md`, section 8, “453r step 7” and preceding “Step 4, derived values”.)

The project status describes 455r as completing the remaining agent-checkable source work and leaving 454r as the author's rulings. That is the immediate reason for the brief: after further reader batches, ledger work and independent re-reads, the outstanding work is now concentrated in decisions that cannot simply be inferred from a source lookup. (Source: `project/STATUS.md`, “Recently done”, 2026-12-20.)

### 2. Why agents can access some sources but not others

There is no single binary distinction between “online” and “offline”. Retrieval depends on the type of source, the access route, and whether the content is exposed in a form the agent can inspect.

**A. Repository-held material.** Files already held in the repository are the most tractable. An agent can read the stored PDF, workbook, image or data file, identify the relevant page/table/cell, compare the figure and, where appropriate, hash the source. This provides a stronger evidence trail than a reader's account of a webpage. The audit explicitly keeps hashed-verified and verified-by-reader as separate statuses; it does not promote a reader summary to hashed verification. (Source: `results/416r-source-check/report.md`, sections 1 and 8.)

**B. Public material accessible through browser or search routes.** Government, institutional, academic and research-organisation pages can often be read through one of the available browser routes even when they are not stored in the repository. A failed retrieval through one route does not establish that the source is unavailable. The 455r work illustrates that independent retrieval routes can recover metadata or documents that an earlier attempt could not access. However, a browser read or WebFetch summary is still not the same as a stored, hashed source file.

**C. Restricted or blocked material.** Paywalls, robots restrictions, authentication requirements, publisher restrictions and browser/tool failures can prevent an agent from reading the underlying publication. A secondary record may still establish that the publication exists and confirm some metadata, without establishing what the paper actually argues. The Zelenak entry is an example in the 455r bibliography review: a faculty CV supported corrected bibliographic details, but the article itself remained unread, so the specific claim about its recommendation and reasoning was not confirmed. (Source: `results/416r-source-check/bib-corrections-455r.md`, section 2.)

**D. Material requiring a particular file or visual inspection.** Some sources are technically public but not available to the agent in a usable form: a workbook may not download, a PDF may have an unusable text layer, or a figure may need visual inspection to connect a label to a plotted series. The 453r report records the W5d table-image issue and the need to inspect the image before changing the register. It also records that one pack file was not in the manifest, which is a repository-integrity question rather than a question about the truth of the underlying statistic. (Source: `results/416r-source-check/report.md`, “Step 1, 60 held-file rows”.)

The practical consequence is that “agent could not access it” should not be treated as a conclusion about the source or the claim. It is a statement about one retrieval attempt. The workflow should record whether the source is absent, inaccessible, blocked, unreadable, or accessible but insufficient.

### 3. What genuinely requires human involvement

**Human authority is required for:**

- Choosing which of two legitimate statistical vintages, definitions or populations WDT intends to adopt.
- Deciding whether a difference is acceptable rounding, a change in definition, an intentional modelling judgement or an error when that decision changes the substantive claim.
- Deciding whether an assumption remains an explicit judgement rather than being presented as an empirical fact.
- Deciding whether a source is appropriate support for the proposition WDT wants to make, where that choice changes the argument.
- Deciding whether to retain, rewrite or abandon an unsupported or misattributed claim.
- Supplying genuinely unavailable source files or access that only the author can provide.

These are not all the same kind of human task. The first five are authorial or interpretive decisions. The last is evidence acquisition.

**Human involvement is not inherently required for:**

- Reading a source file after it has been supplied.
- Extracting and quoting the relevant passage, table, page or cell.
- Recalculating a derived figure from documented operands.
- Proposing a corrected source locator.
- Correcting bibliographic metadata after the author approves the intended publication.
- Updating the ledger, source descriptions and dependent reports after a ruling.
- Checking whether an approved correction has been applied consistently.

The author should not have to perform those mechanical tasks. The agent should present the evidence, explain the alternatives and consequences, and then implement or prepare the approved change through the appropriate project workflow.

### 4. Examples from the current audit

The 455r bibliography review demonstrates why metadata correction and claim validation must be separated.

- **Zelenak2021:** the corrected publication details appear supportable from a secondary academic record, but the article's actual recommendation and reasoning remain unconfirmed because the article was not read. A metadata correction would not resolve the substantive claim.
- **Hasen2017:** the record appears to concern a campaign-finance book, while the WDT papers attribute a progressive accretion wealth-tax proposal and a particular counter-argument to it. This is not merely a year correction; the author needs to decide what work was intended and whether the claim can be supported.
- **Shaviro2021:** the held citation appears not to identify the work described. The similarly titled Zelenak work is a different author, year and publication. Replacing one with the other would change the attribution and cannot be treated as an automatic metadata fix.
- **Weisbach2000:** the record appears to identify a real work with a different year and title. Correcting the record is comparatively straightforward, but the author still owns approval of the citation-key and paper-reference change.

(Source: `results/416r-source-check/bib-corrections-455r.md`, sections 2, 5, 7 and 9.)

The Group E review similarly shows that a number can be genuine without confirming the cited source. For T1b, T7e and T7f, the reader used a different page from the one cited in the register. The figures may be real, but the cited source remains unconfirmed. H3f combines values on different income bases, so the apparent range is not a coherent range until the basis is resolved. D11d-S41 has no source recorded. These require different responses: obtain/read the cited source, clarify the intended definition, or decide how to handle a missing source. They should not all be labelled “author to verify”. (Source: `results/416r-source-check/group-e-455r.md`, “Two points before the table” and “What the table shows”.)

### 5. Workflow improvements

1. **Separate evidence acquisition from authorial judgement.** If the author must supply a workbook or article, the agent should process it after receipt. That should not block unrelated decisions in the same brief.
2. **Require a preliminary agent classification.** For each mismatch, the agent should state whether it appears to be a locator error, rounding difference, definition mismatch, derived value, judgement or substantive discrepancy, with evidence and confidence. Escalate only cases where authorial choice is actually needed.
3. **Separate bibliographic identity from claim fit.** First establish which publication the record identifies. Then independently assess whether that publication supports the sentence that cites it. A correct citation record does not prove a correct claim.
4. **Use explicit retrieval-failure states.** At minimum distinguish: source not found; source exists but retrieval failed; source retrieved but content extraction failed; requested item absent from the source; and source content found but not supportive of the claim.
5. **Keep implementation with agents.** Once the author rules, agents should make the corresponding metadata, locator, recipe, ledger and report changes, then report the exact resulting changes for review.
6. **Avoid treating every open ledger row as a human decision.** Open status means unresolved under the current evidence process, not necessarily incorrect and not necessarily author-only.

## What I could not check

- I did not perform 454r, make any of its requested authorial rulings, or change any register, bibliography, paper or ledger entry.
- This is a meta-study of the workflow and the audit outputs, not a fresh independent retrieval of every underlying source.
- The 455r evidence includes reader notes and WebFetch summaries; where the report says the original publication was not opened, this note does not upgrade that evidence.
- I did not inspect the actual inaccessible workbooks or paywalled publications. Where human acquisition is suggested, that is a workflow conclusion, not a claim that no alternative retrieval route exists.
- I have not classified every remaining 454r item individually. The recommendations describe a general triage method and use selected examples from the 455r outputs.

## Suggested next step

The guru should treat this note as a proposed workflow distinction, not as a ruling on 454r. For each outstanding item, classify the next action as **author decision**, **author supplies evidence**, or **agent completes after evidence/ruling**. Keep the 454r decisions with the author, but return all subsequent retrieval, calculation, record correction and consistency-check work to the agents wherever technically possible.
