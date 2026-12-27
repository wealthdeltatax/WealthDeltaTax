---
id: OA-20261227-01
type: discussion
question: How should WDT attribute charitable wealth so genuine giving is treated neutrally while retained control and opaque accumulation cannot shelter wealth?
in-reply-to: none
supersedes: none
repo-commit: 9df9c69
sources: project/WDT.md §§2.2, 3.1-3.2, 4.1-4.4, 5.1-5.4 (main, 9df9c69); project/decisions.md, 2026-12-26 entry; papers/legacy/6a_Corporate_Architecture_Appendix.md §§C, E.2, E.4 (main, 9df9c69)
verified: read-only
confidence: medium
status: new
---

## Answer

The proposal is coherent as an attribution mechanism, but it should not be described simply as beneficial ownership. It combines (i) mandatory attribution where a person retains effective control or an economic interest, and (ii) voluntary tax attribution by people who accept responsibility for a share of an entity's wealth changes without acquiring legal ownership or governance rights. A genuine operating charity that promptly deploys donations has little or no retained net-wealth increase and therefore little or no positive WDT delta; an accumulating endowment has a positive delta; and a nominal charity whose donor retains effective control remains attributable to that donor. An unattributed share needs an explicit residual treatment, potentially the existing legacy proposal of a maximum-rate entity charge, but that is a distinct mechanism from the listed-company corporate levy.

The most important correction is the lien/refund sequence. Under the current WDT baseline, refunds are capped by what the fund has received from the taxpayer. A deferred bill secured by a lien is not necessarily a receipt by the fund. Therefore, a later fall in the charity's attributed value cannot automatically generate a refund that repays an unpaid initial lien: the lifetime refund envelope may not yet contain any contribution. The author needs to decide whether the lien is treated as a paid/credited contribution for refund-envelope purposes, whether the liability is instead recalculated as a running deferred balance, or whether the proposed charity mechanism needs a separate settlement rule. This is not a minor drafting point; it determines whether the proposed financing bridge works.

## Evidence

### Current baseline and author rulings

- `project/WDT.md` §2.2 says each assessment uses the previous assessment record and current submission; the historical record is retained but routine access to it is not required.
- §3.1 defines the base as the change in net worth, with existing debts and unpaid liens reducing it; the bill being assessed is not deducted first; WDT payments and refunds are left out of the change.
- §3.2 says a gift in life is a fall for the giver, who is refunded under the usual rules, and a rise for the recipient, who is taxed.
- §4.1 assigns routes asset by asset using fungibility and acceptance of a professional valuation. Route B is for non-fungible assets accepting a professional valuation. A charity as an organisation is not automatically one Route B asset: its constituent assets may fall into different routes, while an interest in a private charitable vehicle may itself be valued under Route B if it meets the route conditions.
- §4.4 makes a Route B bill payable through a choice including sale, lien, private borrowing or the state liquidity facility. The lien is a deferral/security arrangement, not proof that the fund has received the tax.
- §5.1 says falls are refunded within the cap and floor and route rules, with liens reduced first. §5.3 says refunds never exceed what the fund received from that person. Read together, these rules do not establish that an unpaid lien creates refund-envelope credit.
- The 26 December entry in `project/decisions.md` says trusts and charities remain covered by legacy CORP.A until rewritten. It also says the consolidated `project/WDT.md` baseline supersedes the loose project documents and the legacy papers are not themselves used as a source for the new baseline. The legacy treatment is therefore context to reconcile, not a settled current ruling.

### Relevant legacy treatment

- `papers/legacy/6a_Corporate_Architecture_Appendix.md`, §C, classifies an endowment/charity as having no human claimant and applies a final `tau_0` treatment to its listed-company corporate-levy tranche. This is the listed-company attribution chain, not a general WDT assessment of all charitable assets.
- §E.2.1 says a charity generally has no proprietary human claimant, but identifies two possible attribution routes: retained effective control by a donor/family, and voluntary registration by an individual with the entity's agreement. It expressly says voluntary registration creates no legal/equitable interest, governance rights or claim on distributions.
- §E.2.2 says an operating charity that deploys donations rather than accumulating them has no positive delta from retained net assets; the donor's fall is treated under ordinary WDT mechanics. It says reserves retained before deployment create a positive delta.
- §E.2.3 says an accumulating endowment has positive net-asset growth and, where attribution fails, receives `tau_m` treatment with no refund symmetry.
- §E.4 applies a similar attribution logic to trusts: identifiable, consenting humans receive allocated deltas; opacity is more costly than attribution.

These legacy sections already contain much of the conceptual structure in the author's proposal. The new discussion should reconcile them with the current WDT baseline, especially the Route B asset-level approach, the lifetime refund envelope, and the distinction between listed-company `tau_0` and an unattributed charity's possible `tau_m` residual charge.

## Analysis and suggested refinements

### 1. Separate legal ownership, control and tax attribution

Do not define every voluntary participant as a beneficial owner. A director may accept tax consequences without owning the assets, receiving distributions or having governance rights. Prefer a distinct term such as **attribution participant**, **registered tax bearer**, or simply **tax attribution**.

Three categories should be kept separate:

1. **Mandatory attribution:** a person has actual economic entitlement or retains effective control, including reserved powers or board dominance. Attribution follows the facts; the person cannot opt out merely by transferring legal title.
2. **Voluntary attribution:** a person knowingly accepts a defined share of the entity's WDT delta, with the entity's agreement. This creates no legal or equitable ownership, governance rights, or entitlement to assets or distributions.
3. **Unattributed balance:** the part not allocated under either route. It receives the explicit residual treatment.

This also avoids allowing a director to volunteer someone else's tax capacity. Voluntary attribution requires informed consent and a recorded percentage. Allocations must reconcile to 100%; the rules need a procedure for changes, vacancies, disputes and overlapping control claims.

### 2. Attribute the change, not the whole donation as a fresh receipt every year

The tax base should remain the change in the charity's net assets, allocated by the attribution percentages. It should not be a tax on gross donations or gross expenditure.

Illustration, assuming a £100m donation and £90m of expenditure within the same assessment period:

- Donor: -£100m net-worth change from the gift, subject to ordinary refund rules.
- Charity: +£10m retained-net-asset change, before other asset movements and liabilities.
- The £90m deployed in charitable activity is no longer held as charity net wealth.

If the charity spends the full donation within the same assessment period, its retained-net-asset delta may be approximately zero. If it retains and invests the donation, subsequent net appreciation is visible. The assessment-window timing matters: expenditure after the assessment date appears in a later period, so the charity may temporarily show the donation as retained wealth.

### 3. Donor and charity attribution must not be conflated

There are materially different cases:

- **Donor genuinely relinquishes control; independent charity:** the donor's gift is a fall for them. The charity's retained wealth is attributed to independent participants or receives the residual treatment.
- **Donor remains in effective control:** the donor's attributed share of the charity's wealth changes remains in their WDT position. A paper transfer should not produce a lasting wealth drop for tax purposes.
- **Independent volunteer accepts attribution:** the donor can receive ordinary treatment for the gift, while the volunteer accepts the WDT consequences of the charity's allocated wealth changes. This is a genuine form of non-cash support, but it may create a substantial personal tax exposure.
- **No attribution:** the residual rule applies. A genuine ownerless charity and a deliberately opaque structure may reach the same mechanical result, even though their motives differ. If the policy wants to distinguish them, it needs an objective rule other than an inquiry into charitable worthiness.

A further point: if the original donor is also the sole attribution participant, the transfer should not be treated as both a final personal wealth reduction and a separate charity wealth increase outside their portfolio. The attributed charity interest/wealth must be included consistently in their WDT position so that the transfer itself does not create an artificial fall.

### 4. Unattributed treatment is a separate design choice

The legacy appendix uses `tau_m` on an accumulating endowment's unattributed net-asset growth. That could be retained as a residual anti-opacity charge. But it must be made clear who is legally liable: the charitable entity itself, a responsible trustee, or another statutory payer. The WDT baseline otherwise centres individual assessment, while the listed-company corporate levy is a separate collection instrument.

Do not reuse the `tau_0` final treatment from CORP.A §C as if it were the same rule. That `tau_0` concerns a charity's tranche of a listed company's corporate levy. It does not settle the tax treatment of the charity's own accumulated assets.

A proportionate model is to allocate attributable and unattributable portions separately. If 60% of a charity's economic delta is attributed to consenting participants and 40% is not, the former follows their individual WDT rates and the latter receives the residual treatment. The precise basis for allocating mixed assets and liabilities needs to be specified.

### 5. The lien/refund issue needs a ruling before the example can be claimed to work

The author's example assumes:
- the initial charity wealth increase creates a bill;
- the participant defers it with a lien;
- subsequent charitable expenditure reduces attributed net wealth;
- refunds then pay down the lien.

The first three steps can be described under the current framework, but the fourth does not follow automatically. Section 5.3 caps refunds by amounts received by the fund from that taxpayer. If the initial bill remains unpaid and merely secured by a lien, there may be no fund receipt and thus no refund envelope available. Section 5.1's rule that refunds reduce liens first only governs the use of an otherwise valid refund; it does not itself create refund entitlement.

Possible resolutions for the author to choose between:
- Treat a lien-secured assessment as a deemed contribution to the refund envelope, even though cash has not yet been received. This grants refund capacity against a contingent/uncollected liability and needs anti-abuse and default treatment.
- Keep the existing cap. Then the participant must actually settle some tax before later losses can generate capped refunds; the lien is not automatically amortised by charitable spending.
- Design a charity-specific deferred assessment balance that is recalculated against later attributed net-asset changes, rather than describing later falls as refunds. This may be closer to the intended economic bridge but changes ordinary WDT settlement and must specify interest, route changes and transfer of control.

The first option is closest to the author's proposed story, but it is a substantive exception to the current lifetime envelope rule. The second is most consistent with the baseline. The third may better match the intended cash-flow outcome but needs a complete accounting rule.

### 6. Route B is an asset valuation choice, not a charity exemption

A private charitable company or other non-fungible interest may be Route B if it accepts an independent professional valuation. But its constituent holdings are not automatically all Route B: cash and listed shares may be fungible and follow their own routes; property, private company interests and other non-fungible assets may follow Route B. If the WDT instead values the charity as one entity, the rule needs to explain how liabilities, restricted funds, operating assets, reserves and non-transferable charitable-purpose constraints affect the valuation.

A sum-of-assets approach is simple but may not equal the value of the entity's ownership interest. It can ignore liabilities, restrictions on use, governance constraints, and the fact that charitable assets cannot be distributed to a private owner. Those issues are valuation questions, not proof that the charity should be exempt.

### 7. Direct charitable grants and services

The donor's fall and the charity's retained-wealth change are only half the transfer chain. If the charity provides services, the expenditure reduces its assets without necessarily creating an equivalent asset in the recipient's net worth. If it gives cash or property directly to a recipient, the recipient receives a rise under the general gift/receipt rule in WDT §3.2. Below-threshold recipients will generally have no bill, but a recipient above the threshold could be taxed on a substantial grant. The charity proposal should not accidentally imply that charitable beneficiaries are exempt from ordinary receipt treatment. Whether certain relief payments need a separate rule is an independent policy question.

## What I could not check

- The current replacement for CORP.A has not yet been written; the author has explicitly left trusts and charities in the legacy paper until then.
- No current decision settles whether a voluntary attribution participant's attributed charity assets enter their personal net-worth level for marginal-rate purposes, or only their allocated delta enters the tax base. The author's chat proposes including the charity's value in the participant's rate position; this should be stated explicitly.
- I did not establish the legal treatment of liens over assets owned by charitable trusts or companies, or whether a charity can grant security for a tax liability attributed to a director or volunteer.
- No model run tests charities, voluntary attribution, mixed attribution, or the refund-envelope interaction.
- The repository's `inbox/openai` branch is substantially divergent from current `main` (1654 commits ahead and 285 behind at the time checked). This note is written to the required branch, but the guru should copy/read it as a note rather than merge the branch.

## Suggested next step

Ask the author to settle one decisive question first: **does a lien-secured but unpaid initial charity assessment count as a contribution to the participant's lifetime refund envelope?** If no, the claimed automatic refund-to-lien mechanism does not work under the current rules. Once that is decided, draft a new charity-attribution section that distinguishes mandatory control attribution, voluntary tax attribution and residual unattributed wealth, and reconcile it with the old CORP.A §§C, E.2 and E.4.
