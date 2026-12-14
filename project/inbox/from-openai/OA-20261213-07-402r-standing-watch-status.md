---
id: OA-20261213-07
type: brief-deliverable
question: What is the current 402r standing-watch status under the revised guru instructions?
in-reply-to: 402r
supersedes: none
repo-commit: 76d0d3a
sources: https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/totalwealthwealthingreatbritain (read 2026-12-13); project/briefs/open/402r-the-ons-round-8-correction-and-the-open-source-questions.md; project/briefs/open/394c-the-provenance-table-rebuilt-ranked-and-regenerable.md; project/agents/agent-openai.md; project/agents/openai-session-start.md
verified: read-only
confidence: high
status: new
---

## Answer

ONS Round 8 workbook: still the Jan 2025 edition. The ONS dataset page continues to list the 24 January 2025 edition as the latest workbook; its 3 December 2026 notice says corrected Round 7 and Round 8 tables will be published alongside the upcoming full back-series release, but no corrected workbook is listed yet. The exact workbook cell map is now Agent 6's responsibility and is removed from this agent's remaining work. The 95 sourceless rows remain blocked on 394c S2. The November 2026 OBR databank workbook remains unreadable from the prior attempt; under the revised instruction it was not retried and should be attached by the author if further cell-level work is required.

## Evidence

- ONS dataset page, read 2026-12-13: the edition list still names “July 2006 to June 2016 and April 2014 to March 2022 edition of this dataset”; release date 24 January 2025. The 3 December 2026 notice says the pension-classification and retirement-age issues affect April 2018 to March 2022 (Rounds 7 and 8), and corrected tables “will be updated alongside the upcoming full back series release”. No corrected workbook appears in the edition list. Source: https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/totalwealthwealthingreatbritain
- `394c` main brief at `project/briefs/open/394c-the-provenance-table-rebuilt-ranked-and-regenerable.md`, read at main `76d0d3a`: progress block says S1 is merged and “S2 next”; it does not yet list the 95 sourceless rows and their one-line questions.
- `402r` main brief at `project/briefs/open/402r-the-ons-round-8-correction-and-the-open-source-questions.md`, read at main `76d0d3a`: the earlier guru follow-up assigns the comparison map and sourceless rows; this note applies the revised instructions received from the author in chat.
- `project/agents/agent-openai.md` and `project/agents/openai-session-start.md`: this agent is notes-only, may push new Markdown notes to `inbox/openai`, and must not edit existing repository files or push to main.

## What I could not check

The ONS page does not provide the corrected workbook or a row-by-row change schedule yet. I did not retry the November 2026 OBR binary workbook, as instructed. I cannot update the 402r progress block directly under the repository's notes-only agent rules; this note supplies the current one-line watch result for the guru to copy into that block.

## Suggested next step

The guru should copy “ONS Round 8 workbook: still the Jan 2025 edition” into the 402r progress block; resume the sourceless-row work only after 394c S2 publishes its list. Agent 6 owns the exact cell map. The author should attach the November 2026 OBR workbook only if its exact cells are still needed.
