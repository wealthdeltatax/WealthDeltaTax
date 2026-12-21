# 474r: Source confirmation, the remainder: the R13 ingest and H3f

- **Status:** done; PR 283 merged and retired 2026-12-21; R13 ingested (seven rows), OECD2025 corrected, H3f diagnosed; the split and the T5d hunt moved to 476r and 477r
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Asks:** the author for H3f (the disposable-income figures)
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 460r (retired); 465r (retired, R13 note delivered)
- **Read:** `project/inbox/from-openai/OA-20261220-16-source-read-r13.md`; `results/416r-source-check/report.md` section 12; `project/agents/agent-research.md` (the source confirmation rules)

## Goal
1. Ingest the R13 reader note the way 462r ingested R12: T5a and T7e found (hash what can be hashed); T5d and T6l not on the HMRC commentary (route them as a source hunt for the real publication); H5e only the pooled 1.5, no Frisch value (not-supportive); T1e ambiguous (savings 20/40/45 and dividends 10.75/35.75/39.35 are separate schedules; report which the register row means); BIB-OECD2025 record differs: Hourani and Perret, *Taxing capital gains: Country experiences and challenges*, OECD Taxation Working Papers No. 72, 2025, DOI 10.1787/9e33bd2b-en (a bibliography correction, the guru approves).
2. **H3f** stays held: the ruling's figures were original income, not disposable income; the author supplies the disposable-income figures (a ruling: £9,600 / £116,600 is the H3f entry, to be confirmed against the register row). Apply it when the author confirms.
3. Keep the ledger and the apply table CRLF (rule 14 of `agent-research.md`); edit in binary mode.

## Done when
Seven R13 rows updated with the `[474r]` tag, the correction applied, the count recorded in report section 12, tests and `standard-checks` green.

## Out of scope
The 457r files; any value that needs the author's ruling.
