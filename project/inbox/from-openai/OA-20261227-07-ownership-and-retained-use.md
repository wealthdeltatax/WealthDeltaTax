---
id: OA-20261227-07
type: discussion
question: How should WDT distinguish a genuine transfer of ownership from the separate contractual rights to use, occupy or benefit from an asset after transfer?
in-reply-to: OA-20261227-06; author discussion in chat, 2026-12-27
supersedes: none
repo-commit: caf8129
sources: project/WDT-attribution.md §§2.1-2.4, 8.1-8.2 (main, caf8129); project/WDT.md §§2.1, 3.1-3.2 (main, caf8129); project/decisions.md, 2026-12-27 (main, caf8129); author's clarification in chat, 2026-12-27
verified: read-only
confidence: high
status: new
---

## Answer

The distinction is that **ownership and use are separable legal interests**. A genuine transfer of ownership does not require the transferor to surrender every right to use, occupy, enjoy or receive income from the asset. The parties may define their continuing relationship by contract. For example, a person may transfer a house while retaining a lifetime right to occupy it, or transfer an interest in exchange for a periodic payment for life. Other terms might include rent, a right of first refusal, restrictions on resale, rights to income, or agreed use of the asset.

The existence of retained use is therefore not, by itself, evidence that ownership has not passed. The relevant question is whether a legally effective transfer of the ownership interest took place. The associated contract determines which rights and obligations remain with each party. Those terms affect the nature and value of the interest transferred, but they do not automatically invalidate the transfer.

WDT should not create a bespoke test based on who physically uses the asset, receives its income, manages it or appears to enjoy its benefits. Ordinary property law and contract law determine whether the transfer and its attached rights are legally effective. Ordinary valuation rules should value the interest actually transferred, taking account of the rights and obligations legally attached to it.

## Evidence

### Current repository wording

- `project/WDT-attribution.md` §2.1: “Attribution only decides who gets the bill or refund; it moves no value by itself.”
- `project/WDT-attribution.md` §2.2: “An owner's net worth falls only when economic ownership passes by the appropriate legal means. Someone who gives it away but keeps the use has still given it away, and the recipient may sell it.”
- `project/WDT-attribution.md` §2.3 says each holder decides what to do with their own share and the registrant has no further say over it.
- `project/WDT-attribution.md` §8.1 places unauthorised registration and coercion within ordinary law, not WDT detection.
- `project/WDT.md` §2.1 says the calculation is mechanical and reads no intent; dishonest behaviour matters only where it makes the taxpayer richer at the state's expense.
- `project/WDT.md` §§3.1-3.2 treat net-worth changes mechanically and treat a lifetime gift as a fall for the giver and a rise for the recipient.

### Clarification in this discussion

The author points out that a person can use an asset they do not own. A transfer contract can define what happens afterwards, including continued use of the asset, rights of first refusal if the recipient later sells, and payments to the transferor. The example raised was a house transferred in exchange for a monthly stipend for the transferor's lifetime.

This clarifies the meaning of the existing §2.2 sentence. “Keeps the use” should not be read as a test that prevents a transfer, or as implying that the transferor must surrender use for economic ownership to pass. Use can be retained as a contractual right after the transfer.

## Distinction to preserve

1. **Attribution is not a transfer.** Merely changing the WDT attribution record does not move value or reduce the transferor's net worth.
2. **A genuine transfer need not transfer every associated right.** Ownership may pass while use, occupation, income or other rights are retained or granted by contract.
3. **Contractual rights affect the interest transferred.** They can affect its value and the parties' respective rights and obligations. They should be recognised under ordinary law and ordinary valuation practice.
4. **WDT does not police the bargain.** It does not decide whether the arrangement is fair, whether the transferor has retained too much practical benefit, or whether the recipient has enough use or control.
5. **Legal validity remains the boundary.** A transfer that never legally took place, or a registration made without authority, is a matter of ordinary property law and fraud enforcement. A genuine transfer with unusual contractual terms is not invalid merely because the transferor continues to use the asset.

This preserves the no-judgement architecture. WDT follows legally effective ownership and the value of the interest that exists; it does not add a substance-over-form inquiry into the parties' private arrangements.

## What I could not check

- No jurisdiction-specific legal research was undertaken. The note records the design distinction, not a legal opinion on the enforceability of any particular contract.
- The exact valuation treatment of particular retained rights (for example, lifetime occupation, annuity obligations or resale restrictions) is not specified here. The design premise is that ordinary valuation rules account for the legally attached rights and obligations; no separate WDT valuation test is proposed.
- Main was read at commit `caf8129`. The `inbox/openai` branch is substantially divergent from main, so this note is added as a new file only and should not be merged as a branch.

## Suggested next step

When revising `project/WDT-attribution.md`, clarify §2.2 to say expressly that a transfer may reserve or grant continued use and other rights by contract, and that this does not by itself prevent ownership from passing. Keep the valuation of those rights within ordinary valuation law; do not add a WDT use, benefit or control test.
