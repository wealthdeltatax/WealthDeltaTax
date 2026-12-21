# 476r: Source confirmation, the remainder: the H3f split and the T6l gap

- **Status:** done; PR 286 merged and retired 2026-12-21; I-H3f split into I-H3f1 and I-H3f2, T6l marked a gap, tripwire re-baselined (inputs hash), output fixture recaptured; retired on the author's word (the guru out of token)
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 474r (retired); `results/416r-source-check/report.md` section 13
- **Read:** report section 13 (H3f, the source hunt); `project/agents/agent-research.md` (the source-confirmation rules); `model-specs/inputs.md` row I-H3f

## Goal
1. **H3f split (author: agreed).** Replace I-H3f by two rows, each cell labelled by measure and the central always disposable: **I-H3f1** (poorest fifth): low 9,600 original, central 15,200 disposable, high 25,700 final; **I-H3f2** (richest fifth): low 85,100 final, central 85,600 disposable, high 116,600 original. Update the register, `inputs.json`, the provenance files, the ledger rows and any statement or claim that cites I-H3f; check that no model brief reads it (the 474r report says none does; confirm by grep and tests). Hash the ONS Main points page for each figure if it can be fetched; otherwise reader-labelled, not hashed. If `inputs.json` changes, re-baseline the move tripwire in the same PR (`move_tripwire.py --baseline`, full-history clone) and recapture the output fixture; say which files moved.
2. **T6l (author: a gap).** Keep the source-not-found label on I-T6l-ST6 with the note that business relief is an inheritance-tax relief and does not enter capital gains tax (gains are forgiven at death, I-T7f); mark the row `gap` in the register's notes so it is not chased again. No reader batch for it.
3. Keep the ledger and the apply table CRLF (rule 14).

## Done when
I-H3f1 and I-H3f2 in the register, provenance and ledger; T6l marked a gap; count in report section 14; tests and `standard-checks` green.
