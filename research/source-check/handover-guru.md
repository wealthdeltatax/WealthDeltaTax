# 416r hand-over to the guru (2026-12-19)

Needs your action or decision:

1. **C47 is wrong (OA-20261217-06 arithmetic; cited in `results/437w-feasibility/statement.md` line 42).** 1,000 x GDP in 300 years needs the fund-to-GDP ratio to grow by 1,000^(1/300) - 1 = 2.33% a year, not 0.77. Ledger row `OA-C47`, status mismatch.
2. **SN3's source description is stale (10 rows, `REG-I-H2a1..10-SN3`).** `parameter-provenance.md` says I-D4b adult share 54.9% and household threshold 1.61 x W_min; the register holds I-D4b = 52.4%, I-D4c = 91.5% of wealth, and the factor is 1.78 since the 2026-11-21 refit (`inputs.md` line 395). W_min = £150,000 matches. Status mismatch on all 10; the SN3 text needs the refit values.
3. **SW6 (2 rows, `REG-I-W7a/b-SW6`): `source-not-found`.** It points to `model_v2/wid_out/wid_long.csv`, which is not in the repo. Either commit the file or change the source.
4. **The four judgement rows `REG-I-H3b..e-SH1`.** The reader found no printed gross-income amount (Tables 4.1 and 4.2 do not print it) and I recomputed each from the tax amount and the share: 38,663, 53,193, 73,698 and 141,350 all match the register. They stay `not-checked` (J). H4d recomputes to 0.24 using the mean net wealth 2,135,600 from ONS FYE 2016-18, which I did not check.
5. **Not reachable from here:** CalPERS trust-level review (fetch fails twice), Ofgem allowed equity returns (the page has no figures; they are in an XLSX I cannot read; the note cites a "regulatory-data summary", not Ofgem), C48 (the envelopes are the note's own judgement across several sources). Attach the CalPERS PDF and the Ofgem XLSX if you want these checked.
6. **C45 and C46 read and agree.** KIA: IMF staff report p. 6 says 640 percent of GDP at end-2025 (the note's 640.3% and US$1,002bn are its own derivation). WTO Table D.7 (p. 158, 2012): 209.3, 146.4, 161.5, 122.2 percent, matching 2.09, 1.46, 1.62, 1.22.

Waiting: the C01 reader note. When it lands I score it and tell you pass or fail before checking R02 to R09. The R06 row-id error (`REG-I-M5q-S29` answered as `M5n`) goes back to the reader as a correction request; I will not edit the file.
