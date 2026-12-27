---
id: OA-20261214-15
type: discussion
question: How should WDT papers identify unresolved problems and information gaps so that other researchers can take them forward?
in-reply-to: none
supersedes: none
repo-commit: b12f88a
sources: project/agents/agent-openai.md; project/agents/openai-session-start.md; project/STATUS.md (all read on 2026-12-14)
verified: read-only
confidence: high
status: new
---

## Answer

WDT papers should end with a concise, structured **Open questions and research gaps** section. Its purpose is not merely to list caveats. It should turn unresolved matters into usable starting points for the next researcher, agent, reviewer or external specialist.

The section should distinguish different kinds of incompleteness rather than putting every uncertainty into one undifferentiated list. In particular, distinguish:

1. **Evidence gaps:** the relevant fact, parameter or relationship is not adequately measured or sourced.
2. **Method gaps:** the question is known, but the current method cannot answer it reliably; another dataset, model, experiment or discipline may be needed.
3. **Model coverage gaps:** a real-world mechanism or interaction is absent, simplified, or represented only by a scenario assumption.
4. **Design questions:** more than one implementation is possible and the choice has not been made. This is not necessarily a lack of evidence.
5. **Legal, institutional or operational gaps:** the proposal has not yet been translated into enforceable rights, responsibilities, processes or controls.
6. **Validation gaps:** a proposition or result has not yet been independently checked, stress-tested or compared with observed experience.
7. **Scope exclusions:** something material was deliberately left outside the paper. State this so a reader does not mistake omission for resolution.

A paper should not manufacture gaps to look comprehensive. Include only questions that remain genuinely open and that could change the analysis, conclusions, feasibility or next stage of work.

## Evidence

The current repository workflow already treats a brief as a handoff: the session guide requires an answer, evidence, what could not be checked, and a concrete suggested next step (project/agents/agent-openai.md, “Every note starts with this header”; project/agents/openai-session-start.md, “Write notes”). The same logic can be applied at paper level, but with more context and a clearer separation between categories of uncertainty.

The current project state also illustrates why categories matter. The status board distinguishes source/provenance work, model studies, design decisions, and work waiting on the author (project/STATUS.md, “Where the project is”, “Recently done”, and “Waiting on the author”). These are not interchangeable types of gap. For example, an absent external source is an evidence gap; an unmodelled interaction is a model-coverage gap; an unchosen policy parameter is a design question.

### Suggested format for each gap

Each entry should answer:

- **Question:** What exactly is not known or settled? Phrase it so it can be investigated.
- **Type:** Evidence, method, model coverage, design, legal/institutional/operational, validation, or scope.
- **Why it matters:** Which conclusion, result, risk or decision could change?
- **What this paper establishes:** What is already known, and what should the next person not need to repeat?
- **What remains missing:** The specific evidence, analysis, decision or mechanism still absent.
- **Useful next step:** A concrete investigation, dataset, comparison, test, expert review or decision paper.
- **Dependencies / expertise:** What must happen first, and what discipline or kind of contributor could address it?
- **Priority:** High, medium or low, based on consequence and dependency, not how interesting the topic is.

Keep entries short. A gap should be specific enough that another person could turn it into a brief without having to rediscover the paper's entire argument.

### Example of the difference

Weak: “The fund needs further research.”

Useful: “The paper has not established how the refund guarantee should be financed under correlated market losses, falling tax receipts and increased claims. The current model treats these exposures in [state the actual way they are treated]. Next work: compare actuarial liability valuation, liquidity stress testing and sovereign asset-liability management approaches; identify which risks can be pooled and which require an explicit public backstop. Relevant expertise: actuarial, insurance/reinsurance and sovereign treasury.”

The example is illustrative, not a claim about the current model's exact treatment.

### A short closing structure

A consistent paper ending could be:

1. **What this paper establishes** — the conclusions supported by its evidence and method.
2. **What it does not establish** — the boundary of the claims; include important assumptions and exclusions.
3. **Open questions and research gaps** — numbered, categorised entries using the fields above.
4. **Suggested next investigations** — the few highest-value handoffs, including dependencies where relevant.

The first two sections prevent overclaiming; the latter two make progress possible.

## What I could not check

I read the current session guide, agent guide and status board on main. I did not inspect every paper, nor determine whether a standard paper template already exists elsewhere in the repository. This is a proposed writing convention, not a change to any existing paper or template.

## Suggested next step

The guru should decide whether to adopt this as a standard final section for new WDT papers and, if so, add a short reusable section to the relevant paper template or writing brief. Existing papers need not be retrofitted unless the author explicitly wants that work.
