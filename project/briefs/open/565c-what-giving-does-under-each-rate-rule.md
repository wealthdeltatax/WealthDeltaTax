# 565: What giving does: follow the refund and the recipients

- **Status:** hold; after 560c's full run
- **Agent:** none
- **Needs:** 560c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2027-01-02
- **Depends on:** 561c, 563c
- **Read:** `results/561c-gifting/report.md`; `results/563c-peak-rate/report.md` section 2; `project/WDT-attribution.md` 3, 5, 6

## Goal
561c and 563c read giving as a cost: tier 1 rises sharply. Giving is wanted, so measure both sides: what it costs the fund and who ends up with the wealth.

## Decisions (author, 2 January)
- A gift may earn the giver a refund. Spreading wealth improves lives and can lower government spending; the WDT is not judged by receipts alone.
- No cap on the giver's refund against the recipient's tax.
- Whether a gift is real (control and benefit given up) is covered by `project/WDT-attribution.md`; not studied here.

## Design
Area, end-point and peak side by side.
1. **Why tier 1 moves.** 561c has one recipient and still shows a large rise. Split the gift's effect into the giver's refund, the recipient's tax, their timing, and the later tax on growth. Say which drives tier 1.
2. **Follow the refund.** It stays with the giver: show how much is given on, taxed at death in the heirs' hands, or spent, and what of it returns as tax.
3. **Recipients.** One gift split among 1, 10, 100 and 10,000 recipients, some with no wealth and some rich, and a charity in two forms: one that spends what it receives (no WDT) and one that accumulates (pays through the corporate levy and its controller, `project/WDT-attribution.md` 3 and 5). Show how much of each the model can hold.
4. **Gift shares.** Realistic ranges beside 561c's 0, 0.5 and 1, each marked as assumed unless a source is found.
5. **What giving achieves.** Number who receive, how much each, and the concentration of wealth after, beside the fiscal figures. No claim about lower government spending: the model does not hold it.

## Touches
`results/565c-giving/`, a workflow named `565c-*`; `model/` only if S1 shows splitting needs it and the guru agrees.

## Stages and session budget
- S1: design and a small case: can several recipients be modelled without a model change? Stop for the guru.
- S2: runs. S3: report in plain words.

## Acceptance criteria
The tier 1 rise is explained or stated as unexplained. Costs and recipients are reported together. Share 0 reproduces 560c's cells.

## Checks to run
The driver's smallest case; `standard-checks` on the pull request.

## Out of scope
Changing the default or a rule; limits on giving or on its refund; the control test.

## Open questions
None.

## Added (guru, 2027-01-02): from OpenAI's review (OA-20270102-03)
- Per gift configuration, one reconciliation: value given; giver's refund; recipient's tax on receipt, apart from tax on later growth; net flow to the fund at the time; refund kept, spent or given on. Value is conserved at the transfer apart from WDT cash and unit flows.
- Per recipient group: starting wealth against the threshold, gift size, share above the threshold after, concentration before and after. Proportions are marked assumed.
- S1 says whether a gift can be modelled as a lifetime transfer in its own year. If only 561c's death-step form is possible without a model change, say so beside every figure.
- A charity's wealth is counted once: state how the corporate levy and the controller's attribution fit together.
