# 458: Source confirmation, the remainder: the agent's classification of each open row

- **Status:** done; PR 269 merged and retired 2026-12-20; all 364 open rows classified (`results/416r-source-check/classification-458r.csv`); report section 10
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-20
- **Depends on:** 416r, 455r (retired); OA-20261220-05
- **Read:** `results/416r-source-check/report.md` (sections 1 to 10); `results/416r-source-check/group-e-455r.md`; `results/416r-source-check/bib-corrections-455r.md`; `research/source-check/ledger.csv`; `project/inbox/from-openai/OA-20261220-05-source-audit-human-agent-boundary.md` (why the split)

## Why
OpenAI's note OA-20261220-05 (the author agrees): the author should rule only where a choice is really authorial, not wade through rows an agent can sort. There are three different limits that were being called "unverified": access (the agent cannot retrieve the source), evidence (the agent cannot show the source supports the claim) and authority (only the author decides what WDT asserts). This brief puts each open row in its class, with evidence, so 454r holds only the third kind.

## Steps
1. **Retrieval-failure states.** Add to the ledger's evidence vocabulary (no new status unless needed): `source-absent` (no such publication), `retrieval-failed` (exists, could not be fetched), `extraction-failed` (fetched, content unusable), `item-absent` (source read, the requested item is not in it), `found-not-supportive` (found, does not support the claim). Re-label the 6 unreachable, 13 not-found and the 70 open rows with one of them (or `judgement`, `derived`), with the page or cell tried.
2. **Classify every open mismatch and judgement row** (the 197 mismatches, 78 judgement rows, 70 open; start with the 72 ranked register inputs of `mismatch-ranking-453r.csv`): locator error, rounding, definition or vintage difference, derived value, judgement, or substantive discrepancy; with the evidence, a confidence (high, medium, low) and the proposed ruling. A locator error or rounding with high confidence is **proposed for the guru to apply without the author** (460r), listed in one table; only definition, vintage and substantive rows go to the author (454r).
3. **Bibliographic identity apart from claim fit** for the nine corrected entries and the 45 flagged bibliography rows: first which publication the record identifies; then whether that publication supports the sentence that cites it (Zelenak2021, Hasen2017, Shaviro2021, Weisbach2000 are the worked cases in `bib-corrections-455r.md`). Two columns, two verdicts.
4. **Group E** (T1b, T7e, T7f, H3f, D11d-S41, T6k, H3g): for each, name the class (read the cited page; clarify the definition; supply the source; judgement).
5. **Update the report** (a new section) with the class counts, and the list of what goes to 454r (authority), 457r (files only the author can give) and 459r (retrieval another route can settle).

## Done when
Every open row has one class and one proposed ruling; the table of rows the agent proposes to apply without the author is complete; the author's list in 454r is only definition, vintage and substantive choices.

## Out of scope
Ruling on a definition or vintage; editing the register, the bibliography or a paper (460r); opening web pages (459r).
