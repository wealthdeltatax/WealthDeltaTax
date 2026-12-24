# 418c S3: index of the `cannot tell` rows

One line per row, by part and brief. Each row in its findings file says what was not re-opened.

| Part | Brief | Row | Source |
|---|---|---|---|
| 001-099 | 001c | Each stage's checkpoint file exists and meets its check. | `findings-001-099.md:21` |
| 001-099 | 001c | `git diff --stat main` shows changes only under `docs/model-audit/`. | `findings-001-099.md:22` |
| 001-099 | 001c | Each claim about the code cites a file and function name. | `findings-001-099.md:23` |
| 001-099 | 001c | Every error carries a number or a reproducible check, not only a description. | `findings-001-099.md:24` |
| 001-099 | 002g | A written list of briefs with a one-line goal, dependencies and an order. | `findings-001-099.md:34` |
| 001-099 | 002g | Every duplicate named above has a disposition (keep, merge, delete, or ask) recorded in a brief. | `findings-001-099.md:35` |
| 001-099 | 002g | Exactly one source of truth is named for each of: agent rules, model conventions, site architecture, paper style. | `findings-001-099.md:36` |
| 001-099 | 003s | The deploy workflow still builds and deploys; no tracked generated report remains at the repo root. | `findings-001-099.md:46` |
| 001-099 | 004s | Make the site architecture doc true again. | `findings-001-099.md:56` |
| 001-099 | 004s | Every path and script named in the architecture doc exists, or the doc says it is planned. | `findings-001-099.md:57` |
| 001-099 | 005g | `git ls-files Tools` lists exactly the five role `.skill` files and `repo-scaffold.skill`; `grep` finds no rule text in a stub. | `findings-001-099.md:68` |
| 001-099 | 006c | Repo size reported before and after (`git count-objects -vH`; the pack will not shrink because history stays). | `findings-001-099.md:82` |
| 001-099 | 008g | `grep -rn` for each old name finds no reference. | `findings-001-099.md:103` |
| 001-099 | 009c | Take the legacy models out of the tree, keeping what model v3 still reads, so the move that follows is smaller and the duplicate names are gone. | `findings-001-099.md:114` |
| 001-099 | 009c | The tag exists on the remote; `model_v1`, `model_v2` and `audit_d0` are not in the tree. | `findings-001-099.md:115` |
| 001-099 | 009c | Change report lists size removed and the restore command. | `findings-001-099.md:118` |
| 001-099 | 010s | `git ls-files / grep -E '^(model/model_new_2)/'` is empty. | `findings-001-099.md:128` |
| 001-099 | 010s | The site build output is the same set of files as before (compare `find _site -type f / sort` before and after), and the GitHub Action on `main` is g… | `findings-001-099.md:129` |
| 001-099 | 011g | Stages A, A2, B, C and D checkpoints exist and meet their checks. | `findings-001-099.md:141` |
| 001-099 | 011g | `git diff --stat` shows no change to `model_v1/`, `model_v2/`, `source/` or `pipeline/`. | `findings-001-099.md:142` |
| 001-099 | 011g | The author has approved stage A and stage A2 before stage B starts, and stage D before any build brief starts. | `findings-001-099.md:144` |
| 001-099 | 012r | Every tier 1 and tier 2 driver D1 to D11 has rows, or a line stating why not (D2 and D3 are levers; D8 is fixed by the papers and recorded). | `findings-001-099.md:154` |
| 001-099 | 012r | Every row has all ten fields; the row count and the count of rows marked judgement are reported, and judgement rows are listed together. | `findings-001-099.md:155` |
| 001-099 | 012r | Every source has a date accessed and a licence note; every redistribution restriction is listed. | `findings-001-099.md:156` |
| 001-099 | 012r | The tail dataset is named with its licence. | `findings-001-099.md:157` |
| 001-099 | 012r | The M2 check and the Green Book check each report a number or a stated difference. | `findings-001-099.md:158` |
| 001-099 | 012r | `git diff --stat` shows only the Touches list. | `findings-001-099.md:159` |
| 001-099 | 013g | Stages A to E checkpoints exist and meet their checks. | `findings-001-099.md:170` |
| 001-099 | 013g | `git diff --stat` shows no change to `source/`, `pipeline/`, `site/`, `model_v1/` or `model_v2/`. | `findings-001-099.md:171` |
| 001-099 | 013g | The author has approved each stage before the next starts. | `findings-001-099.md:172` |
| 001-099 | 014g | Every listed output has all five items above. | `findings-001-099.md:183` |
| 001-099 | 014g | `git diff --stat` shows only the Touches list. | `findings-001-099.md:185` |
| 001-099 | 015g | Every listed output has all five items above. | `findings-001-099.md:195` |
| 001-099 | 015g | `git diff --stat` shows only the Touches list. | `findings-001-099.md:197` |
| 001-099 | 016g | Every listed output has all five items above. | `findings-001-099.md:207` |
| 001-099 | 016g | `git diff --stat` shows only the Touches list. | `findings-001-099.md:209` |
| 001-099 | 017s | Fix the ID scheme, the URL map and what happens to the old registry, anchors, crosslinks and old paper pages, so the site build can be redesigned. | `findings-001-099.md:219` |
| 001-099 | 017s | A table of every new page: id, title, URL, type (hub, spoke, appendix, standalone, data). | `findings-001-099.md:220` |
| 001-099 | 017s | A table of all 33 old papers with the action for each. | `findings-001-099.md:221` |
| 001-099 | 017s | Every registry and generated file has a stated fate (keep, change, retire). | `findings-001-099.md:222` |
| 001-099 | 017s | A migration order with a deployable state after each step. | `findings-001-099.md:223` |
| 001-099 | 017s | `git diff --stat` shows only the Touches list. | `findings-001-099.md:224` |
| 001-099 | 018s | Design how a hook becomes a value at build time: the file the model writes, the resolver, draft and release builds, and the generated Data block with… | `findings-001-099.md:235` |
| 001-099 | 018s | Every hook form of template section 4 has a resolution rule and an error case. | `findings-001-099.md:237` |
| 001-099 | 018s | The worked example round-trips: hook, data entry, rendered text, Data block row. | `findings-001-099.md:238` |
| 001-099 | 018s | Where the schema needs a field the manifest lacks, it is listed as a question. | `findings-001-099.md:239` |
| 001-099 | 018s | `git diff --stat` shows only the Touches list. | `findings-001-099.md:240` |
| 001-099 | 019s | Design how a figure block becomes a chart and its reference table, with one visual system across the series. | `findings-001-099.md:251` |
| 001-099 | 019s | The rule for uncertainty bands and for the three schedules is stated and shown on a fixture description. | `findings-001-099.md:253` |
| 001-099 | 019s | The table and CSV come from the same data as the drawing, and the document says how that is guaranteed. | `findings-001-099.md:254` |
| 001-099 | 019s | Accessibility and print are covered. | `findings-001-099.md:255` |
| 001-099 | 019s | `git diff --stat` shows only the Touches list. | `findings-001-099.md:256` |
| 001-099 | 020w | Specify the checker for spokes that replaces `check_wdt_format.py` for the new shape: every check, severity, input and an example pass and fail. | `findings-001-099.md:267` |
| 001-099 | 020w | Each template rule that can be checked has a check with a severity. | `findings-001-099.md:268` |
| 001-099 | 020w | Each check has one passing and one failing example. | `findings-001-099.md:269` |
| 001-099 | 020w | Manual-only rules are listed, with the reason. | `findings-001-099.md:270` |
| 001-099 | 020w | The old checker's checks are each marked carried over, changed or retired. | `findings-001-099.md:271` |
| 001-099 | 020w | `git diff --stat` shows only the Touches list. | `findings-001-099.md:272` |
| 001-099 | 021s | Design the flat site: page types, navigation, the hub page and its reader-routing block, spoke and appendix page layout, and where standalone papers… | `findings-001-099.md:282` |
| 001-099 | 021s | Every page type has a layout stated in words or a sketch. | `findings-001-099.md:283` |
| 001-099 | 021s | The routing block is specified as a data file with fields. | `findings-001-099.md:284` |
| 001-099 | 021s | The navigation reaches every page in at most two clicks from the hub. | `findings-001-099.md:285` |
| 001-099 | 021s | Standalone papers and the data layer have a stated place. | `findings-001-099.md:286` |
| 001-099 | 021s | `git diff --stat` shows only the Touches list. | `findings-001-099.md:287` |
| 001-099 | 022r | Every request below has rows, or a stated reason it cannot be sourced (with the nearest evidence). | `findings-001-099.md:297` |
| 001-099 | 022r | Every row has all ten fields; judgement rows are listed together; every source has a date accessed and a licence note. | `findings-001-099.md:298` |
| 001-099 | 022r | An empty-cell check passes on the tables. | `findings-001-099.md:299` |
| 001-099 | 022r | `git diff --stat` shows only the Touches list. | `findings-001-099.md:300` |
| 001-099 | 023r | Every request below has rows, or a stated reason it cannot be sourced (with the nearest evidence). | `findings-001-099.md:310` |
| 001-099 | 023r | Every row has all ten fields; judgement rows are listed together; every source has a date accessed and a licence note. | `findings-001-099.md:311` |
| 001-099 | 023r | An empty-cell check passes on the tables. | `findings-001-099.md:312` |
| 001-099 | 023r | `git diff --stat` shows only the Touches list. | `findings-001-099.md:313` |
| 001-099 | 024r | Every request below has rows, or a stated reason it cannot be sourced (with the nearest evidence). | `findings-001-099.md:323` |
| 001-099 | 024r | Every row has all ten fields; judgement rows are listed together; every source has a date accessed and a licence note. | `findings-001-099.md:324` |
| 001-099 | 024r | An empty-cell check passes on the tables. | `findings-001-099.md:325` |
| 001-099 | 024r | `git diff --stat` shows only the Touches list. | `findings-001-099.md:326` |
| 001-099 | 025w | The author split S11 into FIRST and WIDER and S12 into UNCER, LIMIT and FALS and gave every spoke a shortcode. | `findings-001-099.md:336` |
| 001-099 | 025w | No row has an S id as its destination; every row has a shortcode, a standalone code or a drop reason. | `findings-001-099.md:337` |
| 001-099 | 025w | Words kept per shortcode are listed, and every page over 6,000 words has a proposed split. | `findings-001-099.md:338` |
| 001-099 | 025w | `map.md` sections 4 and 7 use shortcodes only. | `findings-001-099.md:339` |
| 001-099 | 025w | Proposed new outputs are listed, not added. | `findings-001-099.md:340` |
| 001-099 | 025w | `git diff --stat` shows only the Touches list. | `findings-001-099.md:341` |
| 001-099 | 026g | The gate is written as checks, not as a feeling. | `findings-001-099.md:353` |
| 001-099 | 026g | No spoke or hub prose is written. | `findings-001-099.md:354` |
| 001-099 | 026g | `git diff --stat` shows only the Touches list. | `findings-001-099.md:355` |
| 001-099 | 027r | Every tier 1 and tier 2 input with a range appears with low, central, high and swing on at least M1. | `findings-001-099.md:365` |
| 001-099 | 027r | Tornado ordering for M1, M2, M4a and M3 is shown, or the output is marked not reachable with the reason. | `findings-001-099.md:366` |
| 001-099 | 027r | The 0.5-point cut-off is applied and listed. | `findings-001-099.md:367` |
| 001-099 | 027r | The ε · g · ω back-out against 7.34% is shown with its arithmetic. | `findings-001-099.md:368` |
| 001-099 | 027r | Every number traces to a register row id; a number that does not is labelled assumption. | `findings-001-099.md:369` |
| 001-099 | 027r | `git diff --stat` shows only the Touches list. | `findings-001-099.md:370` |
| 001-099 | 028r | Fill the one household input still missing: the share of adults who would pay nothing under WDT (below the threshold W_min), by income decile of all… | `findings-001-099.md:381` |
| 001-099 | 028r | Each row has twelve cells and a unique id; sources have date accessed and licence. | `findings-001-099.md:382` |
| 001-099 | 028r | The joint-distribution route is stated, or the gap is stated with the nearest proxy. | `findings-001-099.md:383` |
| 001-099 | 028r | No row is filled with a figure that has no source. | `findings-001-099.md:384` |
| 001-099 | 028r | `git diff --stat` shows only the Touches list. | `findings-001-099.md:385` |
| 001-099 | 029s | `pages.yml` has one row per page named above and validates in the tests. | `findings-001-099.md:395` |
| 001-099 | 029s | Colliding legacy and new URLs are reported by a test, not silently overwritten. | `findings-001-099.md:397` |
| 001-099 | 029s | `git diff --stat` shows only the Touches list. | `findings-001-099.md:398` |
| 001-099 | 030c | The validator passes the fixture in fixture mode, fails it in final mode, and reports every V rule it implements. | `findings-001-099.md:410` |
| 001-099 | 030c | The two findings above are in the change report. | `findings-001-099.md:411` |
| 001-099 | 030c | `git diff --stat` shows only the Touches list. | `findings-001-099.md:412` |
| 001-099 | 031s | Each of the four pages shows the label. | `findings-001-099.md:422` |
| 001-099 | 031s | The calculators' results for three fixed inputs are identical before and after (record the inputs and results). | `findings-001-099.md:423` |
| 001-099 | 031s | `git diff --stat` shows only the Touches list. | `findings-001-099.md:424` |
| 001-099 | 032r | The check script passes. | `findings-001-099.md:436` |
| 001-099 | 032r | `git diff --stat` shows only the Touches list. | `findings-001-099.md:437` |
| 001-099 | 033c | With today's repository, `--all` exits non-zero and names the failing checks with reasons. | `findings-001-099.md:447` |
| 001-099 | 033c | A synthetic fixture with every input present exits 0. | `findings-001-099.md:448` |
| 001-099 | 033c | G3 counts 87 flagged rows today and reports them as pending. | `findings-001-099.md:449` |
| 001-099 | 033c | `git diff --stat` shows only the Touches list. | `findings-001-099.md:450` |
| 001-099 | 034c | 26 cards exist; the kept-word totals agree with `ledger.md` section 2 (listed in the change report). | `findings-001-099.md:461` |
| 001-099 | 034c | Rerunning the script changes nothing. | `findings-001-099.md:463` |
| 001-099 | 034c | `git diff --stat` shows only the Touches list. | `findings-001-099.md:464` |
| 001-099 | 035g | `git diff --stat` shows only the Touches list. | `findings-001-099.md:476` |
| 001-099 | 035g | The author has approved C1 before 039g starts. | `findings-001-099.md:477` |
| 001-099 | 036r | The note names one recommended generator, the parameter it takes (arithmetic or geometric), and the level 2 low, central and high for the mean and st… | `findings-001-099.md:488` |
| 001-099 | 036r | The effective independent sample for 100-year paths is stated with its method. | `findings-001-099.md:489` |
| 001-099 | 036r | Scripts rerun from a clean checkout and reproduce every table in the note; a second method agrees with the main one within 0.05 points on the mean an… | `findings-001-099.md:490` |
| 001-099 | 036r | The arithmetic mean figure is settled to one value, with the source of the 4.74 against 4.76 difference. | `findings-001-099.md:491` |
| 001-099 | 036r | `git diff --stat` shows only the Touches list. | `findings-001-099.md:492` |
| 001-099 | 037c | Every function or class of 30 lines or more in the four files has a row and a verdict; the row count is checked by script against the source. | `findings-001-099.md:502` |
| 001-099 | 037c | Items 3 and 4 above are answered with file and line numbers that exist. | `findings-001-099.md:503` |
| 001-099 | 037c | Line totals add up to the file lengths (`wc -l`) within the lines not in a function. | `findings-001-099.md:504` |
| 001-099 | 037c | `git diff --stat` shows only the Touches list. | `findings-001-099.md:506` |
| 001-099 | 038c | The 269 register rows are each assigned to pack or register, and the counts sum to 269 (checked by script). | `findings-001-099.md:516` |
| 001-099 | 038c | Every dataset has columns, units, validation rule and source. | `findings-001-099.md:517` |
| 001-099 | 038c | A reader can write the loader from the note alone; the loader is not written here. | `findings-001-099.md:518` |
| 001-099 | 038c | `git diff --stat` shows only the Touches list. | `findings-001-099.md:520` |
| 001-099 | 039g | The seven items above exist; R4, R5, R7, R8, R9 and R11 are each named with a place. | `findings-001-099.md:530` |
| 001-099 | 039g | Every module has a line budget and a test list; every ported item names an element. | `findings-001-099.md:531` |
| 001-099 | 039g | The build stages in item 7 have no shared files, or say which are sequential. | `findings-001-099.md:532` |
| 001-099 | 039g | `git diff --stat` shows only the Touches list; the author has approved C1 before this starts. | `findings-001-099.md:533` |
| 001-099 | 040g | The acceptance run command is named once and nowhere ambiguous. | `findings-001-099.md:544` |
| 001-099 | 040g | Build briefs: no Touches overlap between siblings that can run in parallel (script). | `findings-001-099.md:545` |
| 001-099 | 040g | The author has approved D1 before D2 starts. | `findings-001-099.md:546` |
| 001-099 | 041r | Correct the tornado: its return swing double counted level 1 return risk as parameter ignorance, and it used the geometric mean. | `findings-001-099.md:556` |
| 001-099 | 041r | The I-D1a swing is the level 2 band on the arithmetic mean and the old row is marked superseded. | `findings-001-099.md:557` |
| 001-099 | 041r | The ranking of inputs is restated with the table of changes. | `findings-001-099.md:558` |
| 001-099 | 041r | The break-even return and its level 2 probability are shown with the arithmetic. | `findings-001-099.md:559` |
| 001-099 | 041r | Every number traces to a register row id; a number that does not is labelled assumption. | `findings-001-099.md:560` |
| 001-099 | 041r | `git diff --stat` shows only the Touches list. | `findings-001-099.md:561` |
| 001-099 | 042r | Find out whether a licensed, open series can extend the UK wealth return past 2019, so the generator's central parameters and the level 2 band can be… | `findings-001-099.md:571` |
| 001-099 | 042r | Every series has a licence statement from a page read, with its URL and date accessed. | `findings-001-099.md:572` |
| 001-099 | 042r | The 2020 to 2025 table cites each input series and marks estimates. | `findings-001-099.md:573` |
| 001-099 | 042r | The effect on mean, SD, lag-1 and the band is shown, or the reason it cannot be computed is stated. | `findings-001-099.md:574` |
| 001-099 | 042r | `git diff --stat` shows only the Touches list. | `findings-001-099.md:575` |
| 001-099 | 043r | Every source the register cites is tied to the file held for it (or marked not held), every cited page is checked against the held copy, and the figu… | `findings-001-099.md:585` |
| 001-099 | 043r | Every discrepancy between a register figure and the held source is listed in section 3, none silently fixed. | `findings-001-099.md:588` |
| 001-099 | 043r | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:589` |
| 001-099 | 044c | Sort every tracked file by the **type of thing it is**, into folders a layperson can find from the names alone, with no repeated file names and no ty… | `findings-001-099.md:598` |
| 001-099 | 045g | Every manifest id matches the A7 pattern; every output has a non-empty `element:` (script). | `findings-001-099.md:611` |
| 001-099 | 045g | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:612` |
| 001-099 | 046c | The empty v3 tree, the Samples contract and the tests that enforce layering, import hygiene, no country in code and file budgets, so every later stag… | `findings-001-099.md:622` |
| 001-099 | 046c | Each of five seeded violations (a cross-layer import, a lazy import, a side effect on import, a country name in code, a file over budget) makes its r… | `findings-001-099.md:624` |
| 001-099 | 046c | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:626` |
| 001-099 | 047c | P1 to P7 and P10 pass; the ZZZ pack loads with no code change (R11). | `findings-001-099.md:636` |
| 001-099 | 047c | A changed byte in a fixture file fails on the sha256 and names file, row and column. | `findings-001-099.md:637` |
| 001-099 | 047c | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:639` |
| 001-099 | 048c | `model_v3/pack/GBR/` exists, validates, and carries every number the model takes from outside the register. | `findings-001-099.md:650` |
| 001-099 | 048c | `pack_sha256` of the UK pack is pinned in a test; the 038c scan returns zero hits. | `findings-001-099.md:654` |
| 001-099 | 048c | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:655` |
| 001-099 | 049c | The rate function and the refund mechanics, ported with five changes and tested, with no dependence on any other v3 module. | `findings-001-099.md:666` |
| 001-099 | 049c | S1 to S5 and K1 to K10 pass. | `findings-001-099.md:667` |
| 001-099 | 049c | K8 holds to 1e-12; K6 and K9 hold to 1e-12; K3 is exact to the pound. | `findings-001-099.md:668` |
| 001-099 | 049c | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:670` |
| 001-099 | 050c | The level 1 return generator and the level 2 parameter draw, reproducible from a seed. | `findings-001-099.md:680` |
| 001-099 | 050c | R1 to R7 pass; sample statistics pinned to 0.001 as in the acceptance V3-5 row (the pin is re-derived if the 2019 end changes n, and the change is wr… | `findings-001-099.md:681` |
| 001-099 | 050c | 100,000-path mean, SD and lag-1 within 0.05, 0.05 and 0.02 of the inputs; the level 2 band reproduces its register range within 0.02. | `findings-001-099.md:682` |
| 001-099 | 050c | The pinned sample statistics are re-derived on the 2019 sample and reported; a difference from the register's 4.742 and 8.219 stops the build for the… | `findings-001-099.md:684` |
| 001-099 | 050c | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:685` |
| 001-099 | 051c | The payer lines the kernel runs, calibrated to the pack, with income and liquid assets by band. | `findings-001-099.md:695` |
| 001-099 | 051c | B1 to B5 pass: band shares partition and equal the pack totals; W_min equals the lever ratio times the pack median; income and liquid assets are non-… | `findings-001-099.md:696` |
| 001-099 | 051c | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:698` |
| 001-099 | 052c | M1 to M7 pass; M1 equals its parts to 1e-12; a negative-M1 path passes unclipped. | `findings-001-099.md:708` |
| 001-099 | 052c | I1: post-fill 10-year WDT take 7.34 within 0.02 points of GDP. I2: between 6.34 and 7.36 with the model's refund; the measured difference is in the c… | `findings-001-099.md:709` |
| 001-099 | 052c | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:711` |
| 001-099 | 053c | Burden, non-payer savings and the comparators as per-path arrays. | `findings-001-099.md:722` |
| 001-099 | 053c | D1 to D6 pass; hand cases exact to 1e-12. | `findings-001-099.md:723` |
| 001-099 | 053c | DH1c equals the pack decile table. | `findings-001-099.md:724` |
| 001-099 | 053c | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:726` |
| 001-099 | 054c | Declaration, welfare, lock-in, envelope, migration and capitalisation metrics. | `findings-001-099.md:736` |
| 001-099 | 054c | U1 to U6 pass; hand cases exact. | `findings-001-099.md:737` |
| 001-099 | 054c | S1 off equals S1 absent. | `findings-001-099.md:738` |
| 001-099 | 054c | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:740` |
| 001-099 | 055c | N1 to N7 pass; the same seed gives byte-identical `Samples`. | `findings-001-099.md:750` |
| 001-099 | 055c | The R3 set-equality and R10 grid tests pass. | `findings-001-099.md:751` |
| 001-099 | 055c | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:754` |
| 001-099 | 056c | W1 to W7 pass; each of V1 to V12 has a failing input the validator rejects. | `findings-001-099.md:765` |
| 001-099 | 056c | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:768` |
| 001-099 | 057c | It exits non-zero under each of five seeded breakages (a failing unit test, a changed seed, a missing manifest id, a `null` cell, a non-identical rer… | `findings-001-099.md:779` |
| 001-099 | 057c | `git diff --stat` is limited to the Touches list. | `findings-001-099.md:782` |
| 001-099 | 058c | A complete `--final` model file passes the validator: coverage (V7) counts a line only at its own horizons, and the run fields `pack_sha256`, `pack_c… | `findings-001-099.md:792` |
| 001-099 | 058c | A test builds a file from the fixture with a transition-only M15b line complete and `run.status` final: V7 passes; the same file with one M15b cell f… | `findings-001-099.md:794` |
| 001-099 | 058c | A final file lacking any of the three run fields fails V8; a provisional one warns. | `findings-001-099.md:795` |
| 001-099 | 058c | `git diff --stat` limited to the Touches list. | `findings-001-099.md:797` |
| 001-099 | 059r | The register agrees with the held sources: the wrong figures are corrected, the page notes are exact, and every correction is visible in one list, wi… | `findings-001-099.md:808` |
| 001-099 | 059r | I-D6c, I-D6j: the arithmetic of the 51% split is shown in the note and re-derives the stated low, central and high. | `findings-001-099.md:810` |
| 001-099 | 059r | I-M6l's figures each match the held article's text by page (script pattern check as in 043r). | `findings-001-099.md:811` |
| 001-099 | 059r | Every edit appears in section 6 of `source-map.md`; `git diff --stat` is limited to the Touches list. | `findings-001-099.md:813` |
| 001-099 | 060c | A resolver that expands `{{o:}}`, `{{i:}}`, `{{ref:}}` and `{{lit:}}` hooks in a spoke's text into formatted numbers, or into placeholders in a draft… | `findings-001-099.md:823` |
| 001-099 | 060c | `git diff --stat` shows only the Touches list. Line budgets: `hooks.py` at most 330, `hook_format.py` at most 150, tests at most 520; over by more th… | `findings-001-099.md:828` |
| 001-099 | 061s | Build, as data and code with tests, everything the new navigation needs: the reader routing file and its checks, the navbar, breadcrumbs, Read next a… | `findings-001-099.md:839` |
| 001-099 | 061s | `registry/routing.yml` has six routes, every `start` id exists in `pages.yml`, every one of the 15 menu spokes is in at least one route, no prompt ex… | `findings-001-099.md:840` |
| 001-099 | 061s | Each check of nav.md 4.2 has a test that fails on a deliberately broken routing file and passes on the real one. | `findings-001-099.md:841` |
| 001-099 | 061s | The generated navbar has exactly five items; `Questions` lists the 15 menu spokes in `order` with the registry `label`; no appendix, pending or data… | `findings-001-099.md:842` |
| 001-099 | 061s | The reachability check passes on the real registry with every page at most 2 clicks from the hub, and fails on a fixture with a page 3 clicks away. | `findings-001-099.md:843` |
| 001-099 | 061s | `pytest tests/nav -q`, `pytest tests/pages -q` pass; `git diff --stat` shows only the Touches list. | `findings-001-099.md:845` |
| 001-099 | 062s | Every page type of the restructured site has its layout, styles and banners as plain includes and CSS, proved on fixture pages, so the integration br… | `findings-001-099.md:855` |
| 001-099 | 062s | The draft spoke fixture contains the draft banner text and `<meta name="robots" content="noindex">`; the release spoke fixture contains neither (test… | `findings-001-099.md:857` |
| 001-099 | 062s | A Playwright test at 375 px width loads every fixture page and asserts `document.documentElement.scrollWidth <= 375` (no horizontal page scroll); a s… | `findings-001-099.md:858` |
| 001-099 | 062s | A Playwright test with print media emulated asserts: navbar, jump bar, Read next slot and footer menu are not displayed; every `details` content is v… | `findings-001-099.md:859` |
| 001-099 | 062s | Tap targets: jump bar links and routing slot links have a computed height of at least 44 px at 375 px (test). | `findings-001-099.md:860` |
| 001-099 | 062s | `git diff --stat` shows only the Touches list. | `findings-001-099.md:864` |
| 001-099 | 063s | `registry/retired.yml` records, once and frozen, where each section of the 30 retired numbered papers went, and `pipeline/pages/retired.py` writes th… | `findings-001-099.md:875` |
| 001-099 | 063s | The local site build (command in `docs/agents/web.md`) passes unchanged (the generated page is not wired in), and `git diff --stat` shows only the To… | `findings-001-099.md:879` |
| 001-099 | 063s | The change report lists every ledger target the mapping could not resolve to a page id (expected: the data-layer targets) and the count of `page: nul… | `findings-001-099.md:880` |
| 001-099 | 064s | Replace the paper-only glossary build with a hand-kept `registry/glossary.yml` (one row per term: definition, owning page, aliases), a generator that… | `findings-001-099.md:890` |
| 001-099 | 064s | `registry/glossary.yml` validates in registry mode with exit code 0; every seeded row has a `source` that exists and an owner that exists in `pages.y… | `findings-001-099.md:891` |
| 001-099 | 064s | `--lookup` writes the JSON of design 5; a test loads it and checks the sorted order, the slugs and that every alias is present. | `findings-001-099.md:893` |
| 001-099 | 064s | `git diff --stat` shows only the Touches list. | `findings-001-099.md:895` |
| 001-099 | 065g | The three CK1 hooks resolve to the fixture's values with the right units. | `findings-001-099.md:906` |
| 001-099 | 065g | `git diff --stat` limited to the Touches list; the CK1 line differs only in the added `lines`. | `findings-001-099.md:908` |
| 001-099 | 066c | The UK pack's manifest says what the 048c rulings said: the price base is 2025-26 and each file's `retrieved` date is the date the source file entere… | `findings-001-099.md:918` |
| 001-099 | 066c | `manifest.json` has `base_year: "2025-26"` and a real `retrieved` date for every file; no 2026-11-16 left unless that is the true date. | `findings-001-099.md:919` |
| 001-099 | 066c | `git diff --stat` is limited to the Touches list and the CSV files are unchanged. | `findings-001-099.md:921` |
| 001-099 | 066c | 8 paths | `findings-001-099.md:922` |
| 001-099 | 067c | The ZZZ fixture pack still loads (the enum only grows). | `findings-001-099.md:933` |
| 001-099 | 067c | `git diff --stat` is limited to Touches; other CSVs unchanged. | `findings-001-099.md:934` |
| 001-099 | 068g | Five new rows (four shares, one mode) with low, central, high satisfying the ordering rule except the mode; the four shares at central sum to 100 and… | `findings-001-099.md:945` |
| 001-099 | 068g | `git diff --stat` limited to the Touches list. | `findings-001-099.md:947` |
| 001-099 | 069r | One new row with low <= central <= high, a cited source and cell, and a Coverage cell. | `findings-001-099.md:957` |
| 001-099 | 069r | `git diff --stat` limited to the Touches list. | `findings-001-099.md:959` |
| 001-099 | 070c | `gdp_pc` over the JST UK span in `returns.csv`; `public_expenditure.csv` holds the `total` row; both trace to named cells. | `findings-001-099.md:969` |
| 001-099 | 070c | `git diff --stat` limited to Touches; other CSVs unchanged. | `findings-001-099.md:971` |
| 001-099 | 071g | Seven new rows: `lambda_C`, `lambda_D`, `c`, `a_window`, `horizon`, `safe_share`, `exp_ref_year`; the I-D7a Coverage note; register header counts cor… | `findings-001-099.md:981` |
| 001-099 | 071g | `git diff --stat` limited to Touches. | `findings-001-099.md:983` |
| 001-099 | 072g | The new rows exist with their sources stated; counts in the register header correct. | `findings-001-099.md:993` |
| 001-099 | 072g | `git diff --stat` limited to the Touches list. | `findings-001-099.md:995` |
| 001-099 | 073c | No default constant from v2 in `base.py` (grep for 0.18, 0.51, 700, 1000 in the file). | `findings-001-099.md:1006` |
| 001-099 | 073c | `git diff --stat` limited to Touches. | `findings-001-099.md:1007` |
| 001-099 | 074c | The sum of the recovered effects is compared with the 2.3-point gap and the remainder stated. | `findings-001-099.md:1018` |
| 001-099 | 074c | `git diff --stat` limited to the Touches list; `pytest tests/model_v3 -q` unchanged (153 passed, 2 xfailed). | `findings-001-099.md:1019` |
| 001-099 | 074c | 4 paths | `findings-001-099.md:1020` |
| 001-099 | 075c | A script that fails on a broken link or named path in the agent guides, so stale pointers (a missing brief, a moved folder) are caught before merge. | `findings-001-099.md:1029` |
| 001-099 | 075c | Runs clean on current main, or each finding is fixed in the docs it names (docs edits allowed only to fix a genuine broken pointer; list them). | `findings-001-099.md:1030` |
| 001-099 | 075c | Under 150 lines. | `findings-001-099.md:1032` |
| 001-099 | 076c | Generate `Tools/wdt-<role>.skill` from `.claude/skills/<role>/SKILL.md` by script and check they match, so the manual rebuild and diff in `docs/agent… | `findings-001-099.md:1042` |
| 001-099 | 076c | Build twice: byte-identical zips. | `findings-001-099.md:1043` |
| 001-099 | 076c | `--check` passes on the result and fails after a one-character change to a stub (test). | `findings-001-099.md:1044` |
| 001-099 | 076c | Unzipped content equals each stub. | `findings-001-099.md:1045` |
| 001-099 | 076c | Under 80 lines. | `findings-001-099.md:1046` |
| 001-099 | 077c | One command that runs the repo's test suites each in its own process, so nobody runs them by hand or in one pytest session (the conftests clash). | `findings-001-099.md:1056` |
| 001-099 | 077c | Default run reports all five existing suites with the same pass counts as running each by hand (data 84, gate 17, cards 8, model_v3 134, hooks 67 at… | `findings-001-099.md:1057` |
| 001-099 | 077c | A deliberately failing temp suite is reported and does not stop the others. | `findings-001-099.md:1058` |
| 001-099 | 077c | Under 100 lines. | `findings-001-099.md:1059` |
| 001-099 | 078c | One run of v2 at the `logistic_ln_ref` scenario, with its per-window output and the distribution table it used written to a data file, so identity te… | `findings-001-099.md:1069` |
| 001-099 | 078c | The recorded headline reproduces 7.34 (to the two places) or the report says it does not and stops. | `findings-001-099.md:1070` |
| 001-099 | 078c | `git diff --stat` limited to Touches; `git status` shows nothing changed under `model_v2/`. | `findings-001-099.md:1072` |
| 001-099 | 079g | O2d exists in the manifest; the validator exits 0. | `findings-001-099.md:1083` |
| 001-099 | 079g | `git diff --stat` limited to Touches. | `findings-001-099.md:1085` |
| 001-099 | 080r | Evidence for the **distribution of declared value against true value among payers** (alpha = declared over true): its centre, spread and shape, and a… | `findings-001-099.md:1095` |
| 001-099 | 080r | The note lists at least the sources found with the quantity, number, sample and year, or says plainly that none was found. | `findings-001-099.md:1096` |
| 001-099 | 080r | The proposed-rows table is present, with (J) marked for judgement. | `findings-001-099.md:1097` |
| 001-099 | 080r | `git diff --stat` limited to Touches. | `findings-001-099.md:1098` |
| 001-099 | 081g | `git diff --stat` limited to Touches. | `findings-001-099.md:1110` |
| 001-099 | 083c | The report holds the six items above with numbers; every number reruns from the script with the seed in the report (a second run prints identical fig… | `findings-001-099.md:1121` |
| 001-099 | 083c | Item 1 at (tol 0, m 0) reproduces 055c's F1 of 4.0 to 11.2% over the 27 points, or the report says by how much it differs and why. | `findings-001-099.md:1122` |
| 001-099 | 083c | `git diff --stat` is limited to Touches. | `findings-001-099.md:1124` |
| 001-099 | 083c | 7 paths | `findings-001-099.md:1125` |
| 001-099 | 084c | Every existing runner test passes unchanged except those that passed `payer_taxes`; `samples` for the 055c ids is byte-identical to before for the sa… | `findings-001-099.md:1135` |
| 001-099 | 084c | `git diff --stat` limited to Touches. | `findings-001-099.md:1137` |
| 001-099 | 085c | Each of the eight ids returns one cell per schedule, horizon and `by` value the manifest lists; none is NaN on the 1,000-path central run except wher… | `findings-001-099.md:1148` |
| 001-099 | 085c | OP3 equals `headlines` P3 as above; O1d sums to M1e. | `findings-001-099.md:1149` |
| 001-099 | 085c | `git diff --stat` limited to Touches. | `findings-001-099.md:1151` |
| 001-099 | 086c | Each built id returns one cell per schedule, horizon and `by` value in the manifest; every id not built is listed with the reason (a stated limit of… | `findings-001-099.md:1162` |
| 001-099 | 086c | The early check numbers are in the report. | `findings-001-099.md:1163` |
| 001-099 | 086c | `git diff --stat` limited to Touches. | `findings-001-099.md:1165` |
| 001-099 | 087c | The seven supporting outputs exist in Samples: O7 (M7 tolerant zone), OD1 (M7c and M7d by alpha grid), OW1 (M13), OW2 (M14), OW3 (M15a with M15b on t… | `findings-001-099.md:1175` |
| 001-099 | 087c | Each of the seven ids returns one cell per schedule, horizon and `by` value in the manifest (OW3: M15b on `transition` only, as `line_horizons` says). | `findings-001-099.md:1176` |
| 001-099 | 087c | The early check bounds are in the report. | `findings-001-099.md:1177` |
| 001-099 | 087c | `git diff --stat` limited to Touches. | `findings-001-099.md:1179` |
| 001-099 | 088c | O1e has the manifest's `single` horizon cell per schedule with its range from the draws; OT1 has a low and a high row for each tier 1 input in the ma… | `findings-001-099.md:1190` |
| 001-099 | 088c | DH1a and DH1b match the pack's values (a test reads the pack file). | `findings-001-099.md:1191` |
| 001-099 | 088c | `git diff --stat` limited to Touches. | `findings-001-099.md:1193` |
| 001-099 | 089c | OF1 (F1, M2 and M4a over the 27 schedule-grid points, transition and short) and the CK1 stress check are shaped for the file, under whatever rule the… | `findings-001-099.md:1204` |
| 001-099 | 090c | The report holds items 1 to 6 with numbers and the three opening sentences; the script reruns to identical text with the seed in the report. | `findings-001-099.md:1214` |
| 001-099 | 090c | On the central, consumption-3.5% schedule the script reproduces 083c's first year of relief below M1d (year 13 at tau_m 0.5 and 0.7, year 11 at 0.9)… | `findings-001-099.md:1215` |
| 001-099 | 090c | `git diff --stat` limited to Touches. | `findings-001-099.md:1217` |
| 001-099 | 090c | 6 paths | `findings-001-099.md:1218` |
| 001-099 | 091g | (no Goal section) | `findings-001-099.md:1227` |
| 001-099 | 092c | `per_path(raw, env, again)` everywhere; `Env` has the five members above. | `findings-001-099.md:1236` |
| 001-099 | 092c | The four new tests in Design 4 pass and each fails when its rule is removed. | `findings-001-099.md:1239` |
| 001-099 | 093r | Say what the 3.5% in I-D14c is and what the evidence supports, so the author can rule on the row. | `findings-001-099.md:1249` |
| 001-099 | 093r | The audit (item 1) names the origin of I-D14c, or says none was found; each source in item 2 has quantity, number, sample, year and definitions. | `findings-001-099.md:1250` |
| 001-099 | 093r | The table in item 4 is present, with (J) marked and the gap to 3.5% stated; item 5's reading is stated with its confidence. | `findings-001-099.md:1251` |
| 001-099 | 093r | Saving, revaluation and transfers are kept apart in every figure used, or the note says which a figure mixes. | `findings-001-099.md:1252` |
| 001-099 | 093r | `git diff --stat` limited to Touches. | `findings-001-099.md:1253` |
| 001-099 | 094r | Two pieces of design work before any model change. | `findings-001-099.md:1263` |
| 001-099 | 094r | Every claim in part A cites a file and line or a committed result; each item 1 to 6 is answered or marked "not represented". | `findings-001-099.md:1264` |
| 001-099 | 094r | The dependence table lists every output and prior result that moves with c, with the mechanism. | `findings-001-099.md:1265` |
| 001-099 | 094r | The variable dictionary covers every term of the identity with the columns in B2, and the worked demonstration covers each case in B3 with the arithm… | `findings-001-099.md:1266` |
| 001-099 | 094r | 3.5% is described as legacy comparator only; no scalar is proposed for any band or overall. | `findings-001-099.md:1267` |
| 001-099 | 094r | `git diff --stat` limited to Touches. | `findings-001-099.md:1268` |
| 001-099 | 095r | Map what UK data can and cannot identify for each flow of a household net-worth account: net saving from current income, retained property income, ca… | `findings-001-099.md:1278` |
| 001-099 | 095r | Each flow in item 2 has an entry with quantity, number, population, years, definitions and identification status, or is marked as a gap with a stated… | `findings-001-099.md:1279` |
| 001-099 | 095r | The bridge table (item 3) and the per-flow table (item 5) are present. | `findings-001-099.md:1280` |
| 001-099 | 095r | No figure is used across definitions without the bridge; mixed quantities are labelled. | `findings-001-099.md:1281` |
| 001-099 | 095r | The data-request list (item 4) names the access route for each. | `findings-001-099.md:1282` |
| 001-099 | 095r | Sources list with links; `git diff --stat` limited to Touches. | `findings-001-099.md:1283` |
| 001-099 | 096r | Specify, on paper, the smallest cell structure that applies the 094r household identity and can be calibrated from what 095r found identifiable. | `findings-001-099.md:1293` |
| 001-099 | 096r | Four test cells specified with the same identity and every parameter labelled by status. | `findings-001-099.md:1294` |
| 001-099 | 096r | Each segmentation choice justified against 095r's identification table; flows with no supportable range stay unset. | `findings-001-099.md:1295` |
| 001-099 | 096r | The v3 interface gap list, the validation plan and the comparison plan are present. | `findings-001-099.md:1296` |
| 001-099 | 096r | No scalar depletion rate appears as a proposal; no result is described as favourable or unfavourable to WDT. | `findings-001-099.md:1297` |
| 001-099 | 097r | Collect, or confirm unreachable, the open numeric series the household-flow model needs, so that phase 2 has data in hand. | `findings-001-099.md:1307` |
| 001-099 | 097r | Each of items 1 to 4 has a status per series or file; each extracted CSV has the columns above and values that match the source on at least three spo… | `findings-001-099.md:1308` |
| 001-099 | 097r | Unreachable items list the exact link and file name. | `findings-001-099.md:1309` |
| 001-099 | 097r | No figure is described as a saving, depletion or consumption rate for a wealth band. | `findings-001-099.md:1310` |
| 001-099 | 098r | Every table extracted has its sheet, range, round, unit and weights stated, and matches the workbook on at least three spot-checked cells. | `findings-001-099.md:1320` |
| 001-099 | 098r | The band-edge reconciliation to the pack is shown, or the mismatch is stated. | `findings-001-099.md:1321` |
| 001-099 | 098r | Items 3 and 4 say what is and is not identified; item 5 is a concrete access plan. | `findings-001-099.md:1322` |
| 001-099 | 099r | Read the PDFs in `Research/` that bear on household wealth flows, and extract each usable **moment** with its page, so phase 2 can set cell parameter… | `findings-001-099.md:1332` |
| 001-099 | 099r | Every number in the moments table carries a page checked against the PDF; none from a search summary. | `findings-001-099.md:1333` |
| 001-099 | 099r | Each moment is classed (parameter range, validation moment, context); none is turned into a saving or depletion rate it does not measure. | `findings-001-099.md:1334` |
| 001-099 | 099r | Skipped files are listed with the reason. | `findings-001-099.md:1335` |
| 001-099 | 099r | Each moment says its band scheme, its stage definition and whether it includes pension accrual, or says the source does not state it. | `findings-001-099.md:1336` |
| 001-099 | 099r | Where a moment duplicates a series held in 097r or 098r, the held CSV is cited and any difference is stated. | `findings-001-099.md:1337` |
| 100-199 | 100r | The reconstruction table is committed and the identity check (item 2) is shown with its tolerance and exceptions. | `findings-100-199.md:21` |
| 100-199 | 100r | The schema (item 5) is specified without editing the pack. | `findings-100-199.md:22` |
| 100-199 | 100r | No claim about household saving or retained income. | `findings-100-199.md:23` |
| 100-199 | 101r | Crosswalk the sources and register the parameters for the **flows** of the household account: income, consumption, saving (non-pension and pension),… | `findings-100-199.md:33` |
| 100-199 | 101r | Every variable group of item 3 has rows; every row has a definition, accounting location, classification, exact source reference and intended use. | `findings-100-199.md:34` |
| 100-199 | 101r | Every observed or derived value reproduces from a committed script, tolerance stated and met. | `findings-100-199.md:35` |
| 100-199 | 101r | Every proxy states why and its sensitivity need; every unset row states the consequence for implementation. | `findings-100-199.md:36` |
| 100-199 | 101r | Pension rows state their valuation basis; none mixes the two pension bases. | `findings-100-199.md:37` |
| 100-199 | 101r | No value is chosen with regard to WDT revenue; no new central rate for consumption, saving or depletion appears. | `findings-100-199.md:38` |
| 100-199 | 101r | `git diff --stat` limited to Touches. | `findings-100-199.md:39` |
| 100-199 | 102r | Crosswalk the sources and register the parameters for the **stocks and structure** of the household account: wealth bands, stage weights, asset and l… | `findings-100-199.md:49` |
| 100-199 | 102r | Every variable group of item 3 has rows with definition, accounting location, classification, exact source reference and intended use. | `findings-100-199.md:50` |
| 100-199 | 102r | Every observed or derived value reproduces from a committed script, tolerance stated and met. | `findings-100-199.md:51` |
| 100-199 | 102r | Every proxy states why and its sensitivity need; every unset row states the consequence for implementation. | `findings-100-199.md:52` |
| 100-199 | 102r | Pension stock rows state their valuation basis; none mixes the two pension bases. | `findings-100-199.md:53` |
| 100-199 | 102r | The band reconciliation to the pack shows its mismatch where bands do not align; no cell value is built by spreading an aggregate in proportion to we… | `findings-100-199.md:54` |
| 100-199 | 102r | No value is chosen with regard to WDT revenue. | `findings-100-199.md:55` |
| 100-199 | 102r | `git diff --stat` limited to Touches. | `findings-100-199.md:56` |
| 100-199 | 103r | Merge the two evidence-side registers into one, check consistency across them, and produce the unresolved-data list and the proposed rulings that 104… | `findings-100-199.md:66` |
| 100-199 | 103r | The merged register has a row for every variable of the 094r dictionary and every existing register row named in 101r and 102r; every row classified;… | `findings-100-199.md:67` |
| 100-199 | 103r | Items 2 to 5 are present, with the cross-side checks reported with numbers and tolerances. | `findings-100-199.md:68` |
| 100-199 | 103r | No row is adjusted or chosen with regard to WDT revenue. | `findings-100-199.md:69` |
| 100-199 | 103r | `git diff --stat` limited to Touches. | `findings-100-199.md:70` |
| 100-199 | 104r | From the 103r register, decide **which cells the evidence supports** and **how the household account is to be built**: the coverage matrix (deliverab… | `findings-100-199.md:81` |
| 100-199 | 104r | A coverage matrix covering every pack band and both stages, with each cell's evidence class stated. | `findings-100-199.md:82` |
| 100-199 | 104r | Each convention in item 2 has options, consequences for the identity and a recommendation; the no-double-counting rule is shown to hold with a worked… | `findings-100-199.md:83` |
| 100-199 | 104r | The public-side proposal shows that household payments, the state's stake and the fund reconcile with no created wealth (an identity, with numbers fo… | `findings-100-199.md:84` |
| 100-199 | 104r | Pension liquidity and valuation basis are stated for the base and for settlement. | `findings-100-199.md:85` |
| 100-199 | 104r | The rulings table covers every register row of 103r; no row is given a value the evidence does not support. | `findings-100-199.md:86` |
| 100-199 | 104r | No parameter or option is chosen for its effect on WDT revenue or closure. | `findings-100-199.md:87` |
| 100-199 | 105c | Make the register say only what a cited, checkable source supports for I-D4a, I-D4b and I-D4h, with the smallest change to values. | `findings-100-199.md:97` |
| 100-199 | 105c | I-D4h low 1.86 with the Table 2.13 citation; I-D4a and I-D4b values unchanged with corrected caveats. | `findings-100-199.md:98` |
| 100-199 | 105c | `git diff --stat` limited to Touches. | `findings-100-199.md:100` |
| 100-199 | 106c | Replace the I-D4b central (54.9%, built on 1.77 adults per household) with a central built on the I-D4h value 1.93 (16 and over, Table 2.11), so the… | `findings-100-199.md:110` |
| 100-199 | 106c | Old central reproduced; new central stated with the scaling method; I-D4b and I-D4h agree on adults per household. | `findings-100-199.md:111` |
| 100-199 | 106c | Registry regenerated; v3 suites run in the background (never piped); changed digests, if any, listed for the author. | `findings-100-199.md:112` |
| 100-199 | 106c | Diff limited to Touches. | `findings-100-199.md:113` |
| 100-199 | 107c | Make I-D4c consistent with I-D4b's refit, and update every row that quotes its equivalent household threshold (1.61 times W_min, £241,721), reporting… | `findings-100-199.md:124` |
| 100-199 | 107c | Old I-D4c reproduced; new value and the dependent-row table stated with working. | `findings-100-199.md:125` |
| 100-199 | 107c | A table of every digest, pin or output that moves, with old and new values, written before any pin is changed. | `findings-100-199.md:126` |
| 100-199 | 107c | Registry regenerated; suites run in the background (never piped); the pre-existing failures (five in `data`, one in `hooks`, same on main) reported a… | `findings-100-199.md:127` |
| 100-199 | 107c | Diff limited to Touches. | `findings-100-199.md:128` |
| 100-199 | 108c | One new pure function, `household_step`, that advances one cell's positions by one year under convention A, with a `legacy` mode that reproduces the… | `findings-100-199.md:138` |
| 100-199 | 108c | `household_step` exists with the modes `A`, `B`, `legacy`; identity holds per call to 1e-9. | `findings-100-199.md:139` |
| 100-199 | 108c | The 104r worked household reproduces (54 and 54); the double-count variant is caught. | `findings-100-199.md:140` |
| 100-199 | 108c | `legacy` is bit-equal to `grow_and_consume` on a grid of inputs; all existing v3 digests and suites unchanged. | `findings-100-199.md:141` |
| 100-199 | 108c | Registration done; budget respected. | `findings-100-199.md:142` |
| 100-199 | 108c | Diff limited to Touches. | `findings-100-199.md:143` |
| 100-199 | 109c | Put the scenario ranges the household step needs into the register as labelled judgement rows, and put the cell inputs (cell weights, composition by… | `findings-100-199.md:153` |
| 100-199 | 109c | Four new rows with exact regime values and years computed from the held files; no central presented as an estimate. | `findings-100-199.md:154` |
| 100-199 | 109c | The pack builds byte-identically on a second run; new files tested; every existing digest and pin unchanged (report any that move and stop). | `findings-100-199.md:155` |
| 100-199 | 109c | Registry regenerated; suites run in the background (never piped); the pre-existing failures (five in `data`, one in `hooks`, same on main) reported a… | `findings-100-199.md:156` |
| 100-199 | 109c | Diff limited to Touches. | `findings-100-199.md:157` |
| 100-199 | 110c | Run the ten cells (five pack bands by retired or not) forward for 100 years with **no WDT**, using `household_step` under convention A, and report ho… | `findings-100-199.md:168` |
| 100-199 | 110c | Ten cells run 100 years under the stated inputs; identity residual below 1e-9 in every year; the legacy arm matches the kernel's legacy path. | `findings-100-199.md:169` |
| 100-199 | 110c | Units reconciliation with the gaps reported, not forced. | `findings-100-199.md:170` |
| 100-199 | 110c | The findings note states results for all runs and what drives the paths; no input is tuned. | `findings-100-199.md:171` |
| 100-199 | 110c | Existing digests and suites unchanged (237+ model tests pass; pre-existing data and hooks failures reported as on main). | `findings-100-199.md:172` |
| 100-199 | 110c | Diff limited to Touches. | `findings-100-199.md:173` |
| 100-199 | 111c | Make the pension accrual follow income, not wealth, and rerun the untaxed baseline, so the path is no longer set by an accrual label that grows with… | `findings-100-199.md:184` |
| 100-199 | 111c | I-D1k on the income basis with exact figures; registry regenerated; suites pass (pre-existing data and hooks failures reported as on main); existing… | `findings-100-199.md:185` |
| 100-199 | 111c | Identity residual below 1e-9 in every year of every run; legacy arm still equals `grow_and_consume`. | `findings-100-199.md:186` |
| 100-199 | 111c | Year-1 aggregate accrual equals the stated share of B.6g (2024) within rounding. | `findings-100-199.md:187` |
| 100-199 | 111c | The note reports every run and what now drives the path; no input tuned; any odd result (negative wealth) reported with inputs. | `findings-100-199.md:188` |
| 100-199 | 111c | Diff limited to Touches. | `findings-100-199.md:189` |
| 100-199 | 112r | A design note, no code, that says exactly how `household_step` replaces the kernel's `W(1+g)(1-c)` growth-and-consumption inside the payer-line book,… | `findings-100-199.md:199` |
| 100-199 | 112r | Every section above answered with file and line references; options have consequences and one recommendation. | `findings-100-199.md:200` |
| 100-199 | 112r | The build order lists briefs with three or fewer deliverables each and a named review point. | `findings-100-199.md:201` |
| 100-199 | 112r | A rulings table for the author, recommendation first. | `findings-100-199.md:202` |
| 100-199 | 112r | Diff limited to Touches. | `findings-100-199.md:203` |
| 100-199 | 113c | Store a reference digest of what the legacy arm computes today, with a test that fails if any later change to the kernel, revenue, burden or support… | `findings-100-199.md:213` |
| 100-199 | 113c | The digest reproduces in a second run, a fresh process and a clean checkout; the test passes and takes under the suite's per-test time limit (report… | `findings-100-199.md:214` |
| 100-199 | 113c | Existing suites unchanged; no digest, pin or output moves (pre-existing data and hooks failures reported as on main). | `findings-100-199.md:215` |
| 100-199 | 113c | Diff limited to Touches. | `findings-100-199.md:216` |
| 100-199 | 114c | Change **no result**. | `findings-100-199.md:227` |
| 100-199 | 114c | `hook=None` and `LegacyHook(c)` give equal books to 0.0 on the grid; the invariant holds for a negative `sold`. | `findings-100-199.md:229` |
| 100-199 | 114c | No output, digest or pin moves; if any does, stop and report the numbers. | `findings-100-199.md:231` |
| 100-199 | 114c | Diff limited to Touches. | `findings-100-199.md:232` |
| 100-199 | 115c | Put the ten decile class mixes into the pack as a new dataset, built by `build_gbr.py` from the held table, so the household hook (W5) can give each… | `findings-100-199.md:243` |
| 100-199 | 115c | Ten decile rows by four classes in the pack, byte-identical on a second build, as held, with the tail assumption labelled. | `findings-100-199.md:244` |
| 100-199 | 115c | The decile rows reproduce the band rows to 0.06 pp; classes sum to 100 per decile within rounding. | `findings-100-199.md:245` |
| 100-199 | 115c | Diff limited to Touches. | `findings-100-199.md:247` |
| 100-199 | 116c | Add the pension as a balance beside the book's units, assessed but never sold, and split the payment half out of `household_step` as a pure function,… | `findings-100-199.md:258` |
| 100-199 | 116c | Assessment allocation with a pension delta: `sum_r L_r = L` exactly; no tax lost; losses refunded as before. | `findings-100-199.md:260` |
| 100-199 | 116c | `apply_payment` is pure and `household_step` results are unchanged to 0.0; pension never reduced by a payment. | `findings-100-199.md:261` |
| 100-199 | 116c | A payment above non-pension wealth is capped and reported, never raised; the report states whether any current run triggers it. | `findings-100-199.md:262` |
| 100-199 | 117c | A `HouseholdHook` that runs the household account inside the kernel's year loop with **no WDT** (`T = 0`), so the untaxed household arm can be compar… | `findings-100-199.md:274` |
| 100-199 | 117c | Identity (I1) holds in every year of every test run; `T = 0` hook equals the stored 111c cell baseline within 1e-9; no double count (convention B che… | `findings-100-199.md:276` |
| 100-199 | 117c | No line pays nothing for want of route units; the debt rule is a test (D1's negative net financial earns 0). | `findings-100-199.md:277` |
| 100-199 | 118c | Let the household hook carry a WDT payment: the value the kernel moves to the state comes out of the line's non-pension classes pro rata, I1 holds af… | `findings-100-199.md:289` |
| 100-199 | 118c | With tax on: I1 and the account identity hold to 1e-9 in every line and year tested; the I3 identity holds over several years; deaths and the horizon… | `findings-100-199.md:291` |
| 100-199 | 118c | The account table covers 14 lines by three saving values at years 1, 10, 30 and 100, with the columns above and the identity residuals; the note cont… | `findings-100-199.md:292` |
| 100-199 | 119c | Stop the tail lines holding an impossible pension. | `findings-100-199.md:304` |
| 100-199 | 119c | Tail lines hold pension equal to min(proportional, cap); wealth per line unchanged; I1 and the account identity hold to 1e-9 with tax on. | `findings-100-199.md:306` |
| 100-199 | 119c | Rerun table: `shortfall_lines` empty, or the exact remaining case reported without changing the settlement rule; year-100 rows present for all 14 lin… | `findings-100-199.md:308` |
| 100-199 | 119c | Diff within Touches; no upward import. | `findings-100-199.md:309` |
| 100-199 | 120c | One public ledger by class replaces the state's stake and the fund's bare cash recursion, so household payments and public receipts tie by class, pat… | `findings-100-199.md:320` |
| 100-199 | 120c | Household payments equal ledger receipts per path and year, by class, to 1e-9; `dL = receipts + return - payout` to 1e-9; all six phases and a last-y… | `findings-100-199.md:322` |
| 100-199 | 120c | Death and terminal payments are made in the year they occur (the tests would fail under the old next-year catch-up). | `findings-100-199.md:323` |
| 100-199 | 120c | `unpaid_B` is zero in the production path in every test, or the non-zero case is reported as a model error with its inputs. | `findings-100-199.md:324` |
| 100-199 | 120c | Pension is in the assessed base and never in a payment or ledger class; refunds reconcile. | `findings-100-199.md:325` |
| 100-199 | 120c | Layering R4 test passes; diff within Touches; budgets held. | `findings-100-199.md:326` |
| 100-199 | 121c | A run can choose the household arm. | `findings-100-199.md:337` |
| 100-199 | 121c | `arm` is in the run record and every household-arm output label; the default is `legacy`. | `findings-100-199.md:339` |
| 100-199 | 121c | A household-arm run completes through `core_run`: I1, the account identity and the ledger identities hold; `unpaid_B` is zero or reported as a model… | `findings-100-199.md:340` |
| 100-199 | 121c | M3, M12 and M13 (and any other site 4 or 5 output) are withheld under the household arm and labelled `legacy_only`; no `legacy_only` value is a resul… | `findings-100-199.md:341` |
| 100-199 | 122c | Make a household-arm output file valid. | `findings-100-199.md:353` |
| 100-199 | 122c | The validator behaviours above each have a failing-input test. | `findings-100-199.md:355` |
| 100-199 | 122c | A household-arm file with the six ids withheld passes `--final`; the same file labelled legacy fails V7. | `findings-100-199.md:356` |
| 100-199 | 122c | OT1 under the household arm does not raise and carries the withheld M3 head. | `findings-100-199.md:357` |
| 100-199 | 123c | Under the household arm the burden run's line flows (`fl`) miss the horizon settlement of year T (about £639bn at the account's centre point), while… | `findings-100-199.md:368` |
| 100-199 | 123c | Burden and revenue receipts agree in every year including T under the household arm (test). | `findings-100-199.md:370` |
| 100-199 | 123c | The output-list note no longer says "known gap" for the fixed ids. | `findings-100-199.md:371` |
| 100-199 | 124c | Produce the first outputs of the household arm and show them to the author as **ranges over labelled scenario grid points**, with the checks that say… | `findings-100-199.md:381` |
| 100-199 | 124c | Five grid points run; every result carries its scenario label; no value is called central. | `findings-100-199.md:383` |
| 100-199 | 124c | The checks (I1, account identity, ledger ties, `unpaid_B`, shortfall lines) are reported per grid point and hold, or the failure is reported with its… | `findings-100-199.md:384` |
| 100-199 | 124c | The note shows ranges and the legacy arm only as labelled context. | `findings-100-199.md:385` |
| 100-199 | 125c | Compare what the household arm implies, untaxed and taxed, with the observed moments the research phase held (099r), so the author can see where the… | `findings-100-199.md:396` |
| 100-199 | 125c | No parameter, register row or label is changed; any suggestion is written as a suggestion in the note. | `findings-100-199.md:399` |
| 100-199 | 126c | Bring back the outputs withheld as `legacy_only`: M3 and M12 (burden against the household arm's untaxed path), M13 (the comparators: stock tax, tax… | `findings-100-199.md:409` |
| 100-199 | 126c | Each returned id is computed on the account with the base stated; each id that stays withheld has its reason in the note and keeps `arms: [legacy]`. | `findings-100-199.md:411` |
| 100-199 | 126c | No legacy `c` is read under the household arm (a test scans the household path). | `findings-100-199.md:413` |
| 100-199 | 127c | Two grid points of 124c raise I1 before any output exists: `min_mid` (threshold ratio 0.25, line D5, year 78: non-pension class total -0.0012, net fi… | `findings-100-199.md:424` |
| 100-199 | 127c | No raise at `min_mid` and `median_high`; each failing line is reported through an alarm with point, line, year and balances. | `findings-100-199.md:426` |
| 100-199 | 127c | The note says, per case, bookkeeping or economics, with the evidence. | `findings-100-199.md:427` |
| 100-199 | 128c | Give the household arm real spread across paths, grounded in the process the legacy arm already uses (the JST-based market return paths `g`, T x P),… | `findings-100-199.md:437` |
| 100-199 | 128c | I1, the account identity and the ledger ties hold in every path and year at the grid points, or the failing path, year and balances are reported (as… | `findings-100-199.md:439` |
| 100-199 | 128c | Output cells that depend on the market path have P10 <= mean <= P90 with spread; cells that do not (GDP-only, fixed classes) are listed, not describe… | `findings-100-199.md:440` |
| 100-199 | 128c | The label states market-return risk only. | `findings-100-199.md:441` |
| 100-199 | 129r | The author approved the **audit only** of the longitudinal-identification phase, and will not get the UKDS licence: say, with sources, what longitudi… | `findings-100-199.md:452` |
| 100-199 | 129r | Every row cites a retrievable source and says what was and was not fetched; a source not reachable is a listed data request. | `findings-100-199.md:453` |
| 100-199 | 129r | Every model parameter family in the feasibility map has an evidence class and a stated fallback (scenario or unset). | `findings-100-199.md:454` |
| 100-199 | 129r | The note separates what is direct observation, residual, proxy and scenario; no point estimate is offered for an unidentified cell. | `findings-100-199.md:455` |
| 100-199 | 130c | Every binary research file under `docs/research/` (PDF, XLSX, XLS, ODS, RTF, DOCX, anything else not plain text) gets a **committed Markdown reading… | `findings-100-199.md:466` |
| 100-199 | 130c | Copies carry the header and, where capped, a visible truncation note; none is hand-edited. | `findings-100-199.md:468` |
| 100-199 | 130c | Total added size is reported; if it exceeds 30 MB, stop and report before pushing the RTF block. | `findings-100-199.md:469` |
| 100-199 | 130c | No source file moved or changed. | `findings-100-199.md:471` |
| 100-199 | 131r | Find out how much of the starting wealth distribution, and of the 125c gaps (wealth over GDP 6.14 against 7.5; top-decile share 0.41 against about 0.… | `findings-100-199.md:481` |
| 100-199 | 131r | The ONS-basis column of the side table reproduces the pack's stock exactly; the IFS-basis total reproduces the published mean within the stated error… | `findings-100-199.md:483` |
| 100-199 | 131r | The note says how much of each 125c gap the basis explains, in numbers, and which gaps remain definitional or unexplained. | `findings-100-199.md:484` |
| 100-199 | 131r | Each band carries an evidence class; bands without a published uplift are `unset`. | `findings-100-199.md:485` |
| 100-199 | 132c | 127c made exhausted lines report instead of raising, but the cause is economic: at `median_high` the tax on pension gains takes all the non-pension w… | `findings-100-199.md:496` |
| 100-199 | 132c | I1, the account identity (to 1e-9) and the ledger ties hold with a lien present, in all six phases and in the terminal year. | `findings-100-199.md:498` |
| 100-199 | 132c | `shortfall_lines` and `unpaid_B` at `min_mid` and `median_high` are reported after the change; the floor alarm of 127c no longer fires where the lien… | `findings-100-199.md:499` |
| 100-199 | 132c | The pension is reduced only at lien settlement (a test). | `findings-100-199.md:500` |
| 100-199 | 133c | With per-path returns (128c, merged) the same excess appears on ordinary paths, not only at `median_high` (`unpaid_B` on 2,776 path-phases at `median… | `findings-100-199.md:511` |
| 100-199 | 133c | At `median_high`: I1, the account identity (1e-9) and the ledger ties hold; `shortfall_lines` and `unpaid_B` are reported before and after; the remai… | `findings-100-199.md:513` |
| 100-199 | 133c | The floor alarm of 127c (lines with zero units) is reported separately: it is a different failure and this brief does not remove it. | `findings-100-199.md:514` |
| 100-199 | 134r | The pension-secured lien (132c) and the Route B lien accrue at `r_def`, which is 0.0 in every run because no register row sets it. | `findings-100-199.md:524` |
| 100-199 | 134r | Each candidate has quantity, number, years, real or nominal, and source link; numbers marked "read from a fetched page" unless checked against the pr… | `findings-100-199.md:525` |
| 100-199 | 134r | The proposed row is complete or says why no supportable range exists. | `findings-100-199.md:526` |
| 100-199 | 134r | `git diff --stat` limited to Touches. | `findings-100-199.md:527` |
| 100-199 | 135c | 128c left four things unexplained or unapplied. | `findings-100-199.md:538` |
| 100-199 | 135c | OW1 is a marker, not a value, under per-path returns (test on the written CSV). | `findings-100-199.md:540` |
| 100-199 | 135c | Each of the two I1 alarms has a diagnosis; a bookkeeping cause is fixed, an economic one is reported with balances. | `findings-100-199.md:541` |
| 100-199 | 135c | The tie gap is explained or marked not reproducible with the run that was tried. | `findings-100-199.md:542` |
| 100-199 | 136c | 124c showed the arms agree on some outputs and differ sharply on others, and nobody has said why. | `findings-100-199.md:553` |
| 100-199 | 136c | Each of M1a, M2, M2d, M1 net long, M1c and P6 has a decomposition whose parts reproduce the household and legacy values within a stated error. | `findings-100-199.md:555` |
| 100-199 | 136c | The note says what each of the M2 and P6 gaps is made of in numbers, what stays unexplained, and lists defects with minimal cases (or says none were… | `findings-100-199.md:556` |
| 100-199 | 136c | Scenario labels on every table; no central value, no headline. | `findings-100-199.md:557` |
| 100-199 | 137c | After 133c the floor alarm is the only shortfall left (`min_mid` D4 year 61, D5 year 78; `median_high` D10a year 70 to D1 year 97; about 0.001 to 0.0… | `findings-100-199.md:567` |
| 100-199 | 137c | At `min_mid` and `median_high` the floor alarm is 0 or each remaining case is listed with its balances and cause. | `findings-100-199.md:569` |
| 100-199 | 137c | I1, the account identity and the ledger ties hold at all five points. | `findings-100-199.md:570` |
| 100-199 | 138c | Two things 136c found. | `findings-100-199.md:581` |
| 100-199 | 138c | Household M2 and M2d use total wealth; the 136c like-for-like figures (M2 long 0.14 / 0.25 / 0.10) are reproduced by the model's own M2. | `findings-100-199.md:583` |
| 100-199 | 138c | P6, M1c and M1 net carry both fund settings, labelled scenario values with no central value. | `findings-100-199.md:584` |
| 100-199 | 139c | Enter, as register rows, the four scenario constants that are still named constants or kernel defaults, so each is labelled, ranged and open to chall… | `findings-100-199.md:595` |
| 100-199 | 139c | Four rows exist, each with low, central, high, class and label; the gate checker passes with the new hash. | `findings-100-199.md:596` |
| 100-199 | 139c | The before and after table is in the lien note; the household default is the register central and says so. | `findings-100-199.md:598` |
| 100-199 | 140c | 083c measured F1 (share of paths whose short-window P3 is at most a tolerance) under the legacy 3.5% rule: best 50.6% against 75%, structural. | `findings-100-199.md:608` |
| 100-199 | 140c | Reproducible from a command in the note; a second run is identical; the household points reproduce the 124c fund path at the common point (state the… | `findings-100-199.md:609` |
| 100-199 | 140c | Tables as in 083c for the household arm at the `safe` setting, and the `market` setting if 138c is merged. | `findings-100-199.md:610` |
| 100-199 | 140c | The note states the feasibility result without a recommendation. | `findings-100-199.md:611` |
| 100-199 | 145r | Two labelled scenario axes need evidence before any code: (1) **pension withdrawal** (the pension is never drawn in life today; a ruling made it a ma… | `findings-100-199.md:622` |
| 100-199 | 145r | Every figure has a page and flag; each proposed rate or ratio has an evidence class and challenge note; `unset` parts are listed. | `findings-100-199.md:623` |
| 100-199 | 145r | Withdrawal rates exist by the model's age stages, or the gap is stated; saving shapes exist for the 14 lines (decile lines and the tail), scaled to t… | `findings-100-199.md:624` |
| 100-199 | 146r | (1) **Per-path GDP growth.** Every household-arm path has the same real GDP growth (0.0157 a year), so fund-to-GDP ratios, burden shares and M15a/b c… | `findings-100-199.md:635` |
| 100-199 | 146r | Every figure has a page and flag; each parameter or scaling has an evidence class and challenge note; `unset` parts and open rulings listed. | `findings-100-199.md:636` |
| 100-199 | 146r | The top-1% share of the pack's own lines is computed and stated, with the command. | `findings-100-199.md:637` |
| 100-199 | 147c | Two labelled switches, both off by default, so every existing output is byte-identical until they are used. | `findings-100-199.md:649` |
| 100-199 | 147c | With them on, I1, the account identity and the ledger ties hold at all five points. | `findings-100-199.md:651` |
| 100-199 | 147c | The note reports concentration under each setting against 0.50 and says each is a labelled scenario with no fitted value. | `findings-100-199.md:652` |
| 100-199 | 148c | Three labelled switches, off by default, so every existing output is byte-identical until used. | `findings-100-199.md:662` |
| 100-199 | 148c | With them on, I1, the account identity and the ledger ties hold at all five points; floor write-offs are reported. | `findings-100-199.md:664` |
| 100-199 | 148c | The notes say which quantities scale with the GDP path and show the spread, with no headline number. | `findings-100-199.md:665` |
| 100-199 | 149c | 140c found that no schedule is feasible even on a constant 4.74% path, and traced it to timing, not volatility: with six death phases and a 30-year g… | `findings-100-199.md:676` |
| 100-199 | 149c | Reproducible from commands in the note; a second run is identical; the 6-phase rows reproduce the 140c numbers at the common point (state the check). | `findings-100-199.md:677` |
| 100-199 | 149c | The note states whether the cycle depends on the phase count, with the table, and says what it does to F1 and the first shortfall year; it does not r… | `findings-100-199.md:678` |
| 100-199 | 150c | One household evaluation at 20 paths takes 4.9 s (legacy 1.8 s); O1e (break-even return) costs three schedules x (1 + N2) roots x about 13 evaluation… | `findings-100-199.md:688` |
| 100-199 | 151c | The headline-only result is byte-identical to the full evaluator's headline keys on both arms (test). | `findings-100-199.md:700` |
| 100-199 | 151c | Timings before and after are reported with the machine, path count and spec, for the tornado, one root and the `quick` run; the saving is stated as m… | `findings-100-199.md:702` |
| 100-199 | 151c | `git diff --stat` limited to Touches. | `findings-100-199.md:703` |
| 100-199 | 152c | Under the household arm the burden run and the revenue and ledger run each walk the same years over the same lines. | `findings-100-199.md:712` |
| 100-199 | 153c | The rule holds on every O1e cell at `quick` and at the 20-path smoke size; a table of the per-cell differences is in the report. | `findings-100-199.md:723` |
| 100-199 | 153c | Bisection stays available (`--root-method bisect`) so any run can be redone the old way. | `findings-100-199.md:725` |
| 100-199 | 154c | Timings reported: `level1_1sched_1000` and `quick_full` on this machine, workers 1 and 0, against the estimate (1,100 s to about 300 s on 4 cores); o… | `findings-100-199.md:737` |
| 100-199 | 154c | If the saving is under 1.5x on 2 cores, say why (memory, fork cost, chunk imbalance) and what remains. | `findings-100-199.md:738` |
| 100-199 | 160c | The tree has one branch each for datasets, literature and research notes; no name repeated; no byte duplicate. | `findings-100-199.md:748` |
| 100-199 | 160c | Reference script clean for the moved paths; hooks, data, gate and docs checks pass; model suites unchanged. | `findings-100-199.md:749` |
| 100-199 | 160c | Local-only files listed with old and new paths; the duplicate list is in the report. | `findings-100-199.md:750` |
| 100-199 | 161c | Build and web suites pass except those R5 lists; gate output unchanged outside the papers; deploy workflow points to the new paths. | `findings-100-199.md:762` |
| 100-199 | 161c | Local-only files listed. | `findings-100-199.md:763` |
| 100-199 | 162c | Tripwire equal to the baseline, path-rewrite proof clean, digest and gate hash unchanged, all model suites pass. | `findings-100-199.md:774` |
| 100-199 | 162c | No model file renamed except under R3; no number changed. | `findings-100-199.md:775` |
| 100-199 | 162c | Depth-based path list checked and empty; local-only files listed. | `findings-100-199.md:776` |
| 100-199 | 164c | The programme's acceptance criteria all met (044c). | `findings-100-199.md:799` |
| 100-199 | 165c | The report names every failing suite and test file after the full-map apply, with a cause, a fix and an owning stage; the model side is complete; any… | `findings-100-199.md:811` |
| 100-199 | 165c | The patch applies cleanly to the scratch copy and the model side's suites and tripwire pass with it. | `findings-100-199.md:812` |
| 100-199 | 165c | The scratch copy is deleted; `git status` of the real repo shows only the three files. | `findings-100-199.md:813` |
| 100-199 | 166c | The copy of `fund()` equals the core at `w_pay` 3 (stated in the report, with the largest difference). | `findings-100-199.md:824` |
| 100-199 | 166c | The 6-phase constant-path check reproduces the 140c first-shortfall year and P3. | `findings-100-199.md:825` |
| 100-199 | 166c | The report gives, for every variant, F1 (strict and relaxed), P6, P7a, P7b, with the 200-path standard error noted. | `findings-100-199.md:826` |
| 100-199 | 166c | No design is recommended; the report ends with the question for the author (below), not an answer. | `findings-100-199.md:827` |
| 100-199 | 168c | `fast` is green on main. | `findings-100-199.md:845` |
| 100-199 | 168c | `smoke`, `converge` and `accept` each have one green manual run, linked in the change report, with run ids and wall times. | `findings-100-199.md:846` |
| 100-199 | 168c | The artifacts of the accept run contain two byte-identical `outputs.json` files. | `findings-100-199.md:847` |
| 100-199 | 168c | Stage F0 is answered in the report either way. | `findings-100-199.md:848` |
| 100-199 | 168c | No run was started with `--final`. | `findings-100-199.md:849` |
| 100-199 | 169c | `fast` is green on runners with and without AVX512 (two logged CPU models), and locally. | `findings-100-199.md:860` |
| 100-199 | 169c | `smoke`, `converge`, `accept` each have one green run with id and wall time in the change report. | `findings-100-199.md:863` |
| 100-199 | 169c | No run used `--final`. | `findings-100-199.md:864` |
| 100-199 | 170c | `fast` is green on every runner and on the author's machine; the long checks have run once on GitHub and been read. | `findings-100-199.md:873` |
| 100-199 | 171c | O1f (share of paths with negative net revenue) and the O2b and O2c threshold shares no longer depend on the CPU's rounding. | `findings-100-199.md:882` |
| 100-199 | 172c | Two green `fast` runs on different CPU families, ids in the report. | `findings-100-199.md:893` |
| 100-199 | 172c | Converge: either all four tests green on Actions or the legacy-arm finding reported with evidence. | `findings-100-199.md:894` |
| 100-199 | 172c | Change reports written; no run used `--final`. | `findings-100-199.md:895` |
| 100-199 | 173c | The sweep report lists every file considered and the decision; nothing referenced was removed; the fast suites and the tripwire (after a commit and `… | `findings-100-199.md:906` |
| 100-199 | 174r | Give the author evidence ranges, not a central forecast, for four questions the SWF redesign depends on. | `findings-100-199.md:916` |
| 100-199 | 175r | 174r stopped at 2018-19 and with no annual business rates or IHT because the agent had no shell and the OBR download returned 403. | `findings-100-199.md:926` |
| 100-199 | 176c | A test: `compare` reports `identical: no` when one float is changed by one bit and refuses mismatched numerics headers. | `findings-100-199.md:938` |
| 100-199 | 176c | The small cases total under 3 minutes on this 2-core machine (report the figure). | `findings-100-199.md:939` |
| 100-199 | 177c | Three Actions runs of the job on at least two CPU families, ids, times and CPU lines reported; budget set by the rule above. | `findings-100-199.md:951` |
| 100-199 | 177c | A deliberately slowed run (a sleep behind an env flag, not committed) fails the job with the message; reported. | `findings-100-199.md:952` |
| 100-199 | 177c | No run uses `--final`. | `findings-100-199.md:953` |
| 100-199 | 178c | A default run is byte-identical to the file before the change. | `findings-100-199.md:964` |
| 100-199 | 178c | Wall time for the fast loop reported on this machine and on Actions, against the 3 to 5 minute target; if over 5, say which part dominates. | `findings-100-199.md:966` |
| 100-199 | 179c | Both tables filled with measured numbers; the decision table's row named and the reason given with the numbers. | `findings-100-199.md:977` |
| 100-199 | 179c | The guru's estimate and the measurement side by side; any part off by more than 30% is flagged. | `findings-100-199.md:978` |
| 100-199 | 180c | Stage A figures and stage B differences reported with the machine header; the adoption bar answered point by point, yes or no with numbers. | `findings-100-199.md:988` |
| 100-199 | 180c | Default (numpy) path byte-identical to before; all suites pass with `WDT_KERNEL` unset. | `findings-100-199.md:989` |
| 100-199 | 181c | The merged file validates; headline outputs read and listed in the record (F1, M1 to M4 per point, O1e at the first point); anything that fails the m… | `findings-100-199.md:1000` |
| 100-199 | 181c | Per-unit times recorded against the projection; the largest gap named. | `findings-100-199.md:1001` |
| 100-199 | 181c | The record is enough for someone else to start the next full run without asking. | `findings-100-199.md:1002` |
| 100-199 | 181c | 6 paths | `findings-100-199.md:1003` |
| 100-199 | 182c | Items 1 to 7 each answered with a decision and the evidence (file and line for the seams; numbers for the unit costs). | `findings-100-199.md:1012` |
| 100-199 | 182c | A sentence on what could still make the merge differ from the unsplit file (float summation order across batches is the main one) and how the design… | `findings-100-199.md:1013` |
| 100-199 | 182c | Open questions listed for the author, each with a proposal. | `findings-100-199.md:1014` |
| 100-199 | 184c | Editing only a brief's `Agent`, `Status`, `Needs` or `Length` line and running the script changes the page and the table, and nothing else. | `findings-100-199.md:1032` |
| 100-199 | 184c | `--check` is green on main and red after a header edit without a rebuild. | `findings-100-199.md:1033` |
| 100-199 | 184c | The first brief of each agent is at session 1 whenever its needs are met; the page's other behaviour is unchanged. | `findings-100-199.md:1035` |
| 100-199 | 184c | The migration difference list is in the change report. | `findings-100-199.md:1036` |
| 100-199 | 185r | Every figure has a URL, the date read and the page or table, and a flag. | `findings-100-199.md:1047` |
| 100-199 | 185r | Funds named in the candidates are covered or the note says why one is missing. | `findings-100-199.md:1048` |
| 100-199 | 185r | Each "relevance" paragraph names the SWF term it bears on (short reserve, long reserve, cap, excess release, trigger). | `findings-100-199.md:1049` |
| 100-199 | 185r | No claim of having run or tested anything; `verified` is `unverified` for web claims. | `findings-100-199.md:1050` |
| 100-199 | 186c | Selected-group `of1` byte-identical to the full evaluator on both arms (test); the `quick` output file byte-equal to a before-file made on the same m… | `findings-100-199.md:1059` |
| 100-199 | 186c | Map time before and after, measured, against the guess (about 330 s of a `quick` run on 2 cores, to under 100 s); if the saving is under 2x, say why… | `findings-100-199.md:1060` |
| 100-199 | 187c | Report with the machine header and the Actions run URL; every table row from real output; the pre-registered rule applied as written (any departure l… | `findings-100-199.md:1071` |
| 100-199 | 187c | The 10 measured spreads sit under the derived limits, or the report says which do not and why. | `findings-100-199.md:1072` |
| 100-199 | 187c | Fast job green; the regular converge job unchanged except for reading the limits file and listing all failures. No change to the model. | `findings-100-199.md:1073` |
| 100-199 | 187c | Do not rerun the full converge job on the branch; the guru dispatches it after merge. | `findings-100-199.md:1074` |
| 100-199 | 188g | Every term of the redesign defined with its range or option set and the precedent for it (or the statement that none exists). | `findings-100-199.md:1085` |
| 100-199 | 188g | The retired-tax switch and the feasibility rule settled or listed as open questions for the author. | `findings-100-199.md:1086` |
| 100-199 | 189c | Every applied change: byte-identical `quick` and smoke outputs against a same-setting before-file, and the 171c pins unchanged; `fast` green on Actio… | `findings-100-199.md:1096` |
| 100-199 | 189c | Level 1 time at 1,000 paths before and after each commit, in the ledger, with the speed-up of `quick` projected from the 179c part shares. | `findings-100-199.md:1097` |
| 100-199 | 189c | A stop note: what was tried and left (with gain and difference) and what the next target would be. | `findings-100-199.md:1098` |
| 100-199 | 190c | `rough` time and noise table in the ledger, from real runs; the rule for the path count written and the numbers from it. | `findings-100-199.md:1108` |
| 100-199 | 190c | Time to numbers on Actions stated against the 5 minute target (not a gate); if over, say which part dominates, and what a 1 minute version would drop. | `findings-100-199.md:1110` |
| 100-199 | 191c | `quick` and smoke outputs byte-identical to a same-setting before-file (`run_date` excluded), the split-run comparison still IDENTICAL, `fast` green… | `findings-100-199.md:1121` |
| 100-199 | 191c | The decision on S_low and S_central written in the report with the evidence (the two resolved specs). | `findings-100-199.md:1122` |
| 100-199 | 191c | Time saved at quick size measured on the hosted runner. | `findings-100-199.md:1123` |
| 100-199 | 192c | The all-output comparison table with every difference explained; byte-equal outputs where the definition does not use the path count. | `findings-100-199.md:1134` |
| 100-199 | 192c | `quick` time before and after; `final` projected. | `findings-100-199.md:1135` |
| 100-199 | 192c | If any output differs for a reason that is not the path count as such (a bug: draws used where they should not be), stop and report before changing a… | `findings-100-199.md:1136` |
| 100-199 | 192c | `fast` green on Actions; split-run comparison still IDENTICAL. | `findings-100-199.md:1137` |
| 100-199 | 193c | O7, OD1, OW2 byte-identical to a before-file; all other ids within 1e-9 absolute; split-run comparison IDENTICAL; `fast` green. | `findings-100-199.md:1147` |
| 100-199 | 193c | A test that a switch-on (market paths) run keeps full paths for every group. | `findings-100-199.md:1148` |
| 100-199 | 193c | Time saved reported at `quick` on the hosted runner. | `findings-100-199.md:1149` |
| 100-199 | 194c | The three named specs distinct at smoke, `quick` and final; tests for the median and the tie order; `fast` green; the rule in architecture.md. | `findings-100-199.md:1158` |
| 100-199 | 194c | Unit list unchanged in shape (the plan names stay). | `findings-100-199.md:1159` |
| 100-199 | 195c | If a lever is adopted: byte-identical (or tolerance rule), unit list unchanged, ledger row, final-size projection of the saving. | `findings-100-199.md:1170` |
| 200-299 | 200c | Ledger row; budgets in `architecture.md` kept | `findings-200-299.md:15` |
| 200-299 | 202c | Each model job writes one summary line: name, unit, CPU model, vCPU, RAM, seconds | `findings-200-299.md:26` |
| 200-299 | 202c | One hosted job read back | `findings-200-299.md:27` |
| 200-299 | 203c | Ledger rows | `findings-200-299.md:33` |
| 200-299 | 204r | Per-year step as a percentage of the tax, where a source gives it | `findings-200-299.md:39` |
| 200-299 | 206r | One table of nine taxes and one of wealth links, each number with source row | `findings-200-299.md:52` |
| 200-299 | 208c | FILL: no cut until S and L are at 100% of target, once (`started`) | `findings-200-299.md:68` |
| 200-299 | 208c | Political failure: an uncovered committed amount is recorded and counted, never carried as fund debt | `findings-200-299.md:71` |
| 200-299 | 209c | Wealth-linked group: CGT, inheritance, stamp duties, income tax, NI; fixed group the rest | `findings-200-299.md:79` |
| 200-299 | 209c | Switch off equals main (rough, household, `cmp`, two hash lines differ) | `findings-200-299.md:80` |
| 200-299 | 209c | Realism check of section 10, report only | `findings-200-299.md:81` |
| 200-299 | 210r | A verdict per figure (holds or not) with both numbers copied from the page; re-derive `derived` figures | `findings-200-299.md:86` |
| 200-299 | 210r | No change to the `.bib`, `internal.json` or the existing notes | `findings-200-299.md:87` |
| 200-299 | 211c | `conventions.md` rewritten under 120 lines, no mention of `WDT_Params.toml`, `wdt_core.py`, `rates_core.py` or patches | `findings-200-299.md:92` |
| 200-299 | 211c | `run_suites.py --list` shows `project` and `tools`; `run_suites.py project` passes, test added | `findings-200-299.md:93` |
| 200-299 | 211c | Both tools print the shallow-clone message | `findings-200-299.md:94` |
| 200-299 | 211c | Dead-file list in the change report with reasons | `findings-200-299.md:95` |
| 200-299 | 214c | The diagnostic: refunds as a share of gross tax by year, one `median_mid` run | `findings-200-299.md:118` |
| 200-299 | 215c | `model-specs/metrics.md`: one row per new metric | `findings-200-299.md:125` |
| 200-299 | 216c | Pass the running cost 20 basis points; any E1 run is labelled a limit case | `findings-200-299.md:131` |
| 200-299 | 218r | Every figure marked sourced or recalled; the form and range of `o` stated | `findings-200-299.md:142` |
| 200-299 | 219c | Code default 0 | `findings-200-299.md:148` |
| 200-299 | 219c | Say whether the returns are already net of fees | `findings-200-299.md:150` |
| 200-299 | 220c | Register `slow` in the model_v3 conftest and mark the 13 slow tests | `findings-200-299.md:157` |
| 200-299 | 221c | Part A: the identity I1 blocker at tau_0 0.04, tau_m 0.9 diagnosed (no model change) | `findings-200-299.md:165` |
| 200-299 | 221c | Report run time against the quick and rough budgets | `findings-200-299.md:166` |
| 200-299 | 223c | Remainders within the dead-line floor 1e-12 are zero | `findings-200-299.md:178` |
| 200-299 | 223c | `wo` in the `account()` residual only if shown to be a pure omission | `findings-200-299.md:181` |
| 200-299 | 224c | The legacy digest re-pinned once, old and new named | `findings-200-299.md:188` |
| 200-299 | 227c | The report says whether the 217c boundary moves | `findings-200-299.md:208` |
| 200-299 | 229c | A trace on the saved per-path records: how political failure is defined, and paired points p 0.5 against 1.0 | `findings-200-299.md:219` |
| 200-299 | 230c | Fund-balance view and revenue view as new tabs | `findings-200-299.md:226` |
| 200-299 | 231c | Household series files | `findings-200-299.md:234` |
| 200-299 | 232c | A "Headline run" dashboard tab fed by `outputs.json` | `findings-200-299.md:239` |
| 200-299 | 237c | Boundary figure in the status line | `findings-200-299.md:271` |
| 200-299 | 238c | No-rule point equals 217c | `findings-200-299.md:278` |
| 200-299 | 239c | Series kept under 10 MB | `findings-200-299.md:286` |
| 200-299 | 240c | Append to `results/192c-speedup/ledger.md` | `findings-200-299.md:293` |
| 200-299 | 240c | 0 differences against 217c, 231c, 233c at 448 points | `findings-200-299.md:294` |
| 200-299 | 241c | Run 5 shows all five points | `findings-200-299.md:300` |
| 200-299 | 243c | Revisit after 238c and 239c | `findings-200-299.md:314` |
| 200-299 | 244c | Four diagnostics (L against GDP, correlated fund return, L target bridge, timing and costs) | `findings-200-299.md:320` |
| 200-299 | 245c | Old inputs kept as aliases | `findings-200-299.md:328` |
| 200-299 | 249c | Result: rate and pace rules do not settle L | `findings-200-299.md:356` |
| 200-299 | 254c | `report.md` in the folder | `findings-200-299.md:392` |
| 200-299 | 255c | Pair count, graceful-slowdown measures | `findings-200-299.md:399` |
| 200-299 | 255c | "5.31 on all classes" | `findings-200-299.md:400` |
| 200-299 | 256c | Detector fires in about 100 percent of paths, completion 2 to 4 times slower | `findings-200-299.md:406` |
| 200-299 | 257c | Council seeds 20261125 and 20261202; G1 beats passive in 54 of 54 pairs | `findings-200-299.md:412` |
| 200-299 | 259c | Rebuild WFR from first principles; revenue level not fixed at 2 percent of W0 | `findings-200-299.md:425` |
| 200-299 | 260c | Fix a 9 percent sentence in `tables.md` | `findings-200-299.md:433` |
| 200-299 | 262c | Switch off equals the current run | `findings-200-299.md:446` |
| 200-299 | 263c | FR3 and FR4 give zero fund failure in A1, A2 at x 3 | `findings-200-299.md:453` |
| 200-299 | 266c | Break-even growth 14 to 50 times the 261c range | `findings-200-299.md:467` |
| 200-299 | 268c | Status line gives no result, only "done" | `findings-200-299.md:481` |
| 200-299 | 271c | Price the state's risk in the welfare comparison with `wfr.py`; falsify if the ranking is unchanged | `findings-200-299.md:501` |
| 200-299 | 274c | Tests | `findings-200-299.md:520` |
| 200-299 | 274c | The status line carries no result or date | `findings-200-299.md:521` |
| 200-299 | 275c | `[run]` gate on the 15 study workflows | `findings-200-299.md:529` |
| 200-299 | 275c | Guides under size | `findings-200-299.md:531` |
| 200-299 | 276c | Lever `retirement_pace` | `findings-200-299.md:541` |
| 200-299 | 277c | Report both phase-two paces under one-at-a-time retirement; neither made the rule; `retirement_pace` stays `pounds` | `findings-200-299.md:546` |
| 200-299 | 277c | The 268c council with 1,000 paths in situations (a) and (b) | `findings-200-299.md:547` |
| 200-299 | 284c | Default leaves every output identical | `findings-200-299.md:596` |
| 200-299 | 285c | Boundary pace falls from 23.3 and 48.9 to 16.7 and 36.4 | `findings-200-299.md:604` |
| 200-299 | 292c | Prove the 10,000-path council is chunk independent; build the table | `findings-200-299.md:651` |
| 200-299 | 294c | `levers.json` sweep `tau_m` | `findings-200-299.md:670` |
| 200-299 | 296c | A `bloc` entry in the output list | `findings-200-299.md:684` |
| 300-399 | 301c | No refund or carry-forward in a loss year | `findings-300-399.md:20` |
| 300-399 | 301c | Explain the 33 to 37 percent fund failure | `findings-300-399.md:21` |
| 300-399 | 302c | `run.py --lever name=value` | `findings-300-399.md:28` |
| 300-399 | 303c | M16 and M17 read the payer set that follows `threshold_path: descending` | `findings-300-399.md:33` |
| 300-399 | 304c | Default `own` leaves outputs unchanged | `findings-300-399.md:42` |
| 300-399 | 305c | The reported figure of +£11,680 a year | `findings-300-399.md:48` |
| 300-399 | 307c | Two 298c anomalies (`fixed` reaches 100 percent of adults) | `findings-300-399.md:62` |
| 300-399 | 310c | The refund promise as a constraint, not a probability | `findings-300-399.md:79` |
| 300-399 | 315c | Visible-majority benchmark | `findings-300-399.md:110` |
| 300-399 | 318c | Run and report | `findings-300-399.md:130` |
| 300-399 | 322r | Contents and figures of each note | `findings-300-399.md:162` |
| 300-399 | 333c | `effect_shock_absorb`, spend and debt-service levers accept negative values; widen `SIZES` | `findings-300-399.md:169` |
| 300-399 | 333c | Zero case equals today | `findings-300-399.md:170` |
| 300-399 | 337r | `core/base.py` refuses a line at or above the threshold with no income and wealth data | `findings-300-399.md:193` |
| 300-399 | 338c | Default leaves every output unchanged | `findings-300-399.md:199` |
| 300-399 | 341c | Wealth growth anchored to the evidence rate | `findings-300-399.md:218` |
| 300-399 | 350c | Fund cap with L bounded, S on A2 at s 6 | `findings-300-399.md:268` |
| 300-399 | 352c | Small defects from the triage (groups B and C) in `core/`, `tests/`, `levers.json`, the dashboard, `results/217c-screening/`, `agent-code.md` and the trip… | `findings-300-399.md:281` |
| 300-399 | 355c | `model-specs/inputs.md`, `project/judgement-decisions.md`, `model-specs/stock-floor-hypothesis.md` | `findings-300-399.md:298` |
| 300-399 | 361c | Release X = min(L - c L*, (L - n D) / (1 + n)) | `findings-300-399.md:332` |
| 300-399 | 367c | Labels only in the ledger | `findings-300-399.md:368` |
| 300-399 | 370c | Study scripts under `results/` get the flag only | `findings-300-399.md:386` |
| 300-399 | 375c | A csv and one link line in `OVERVIEW.md` | `findings-300-399.md:418` |
| 300-399 | 378c | Dashboard (373c) shows it | `findings-300-399.md:434` |
| 300-399 | 380c | `headline-dry.yml` only if needed | `findings-300-399.md:448` |
| 300-399 | 381c | A test | `findings-300-399.md:454` |
| 300-399 | 385c | Dashboard (S3) | `findings-300-399.md:475` |
| 300-399 | 386c | `model-specs/pace.md` updated | `findings-300-399.md:482` |
| 300-399 | 387c | Timing-check group in `model-checks.yml`, numerics line in table writers, memory line | `findings-300-399.md:490` |
| 300-399 | 389c | Rebase the pack to the real income-tax series, 30.958 percent of GDP | `findings-300-399.md:500` |
| 400-466 | 400c | Pace-only council and unreactive baseline are points on the same plot | `findings-400-466.md:18` |
| 400-466 | 400c | No rule is chosen | `findings-400-466.md:19` |
| 400-466 | 402r | Four questions (Round 8 correction, ST5 vintage, return gradient, 95 sourceless rows) each get a note with figure, source, date, difference | `findings-400-466.md:34` |
| 400-466 | 403c | Each listed printer prints the three axes or "no axes", never the old flag as a verdict | `findings-400-466.md:40` |
| 400-466 | 405c | Corrected workbook not yet published, so the comparer waits | `findings-400-466.md:59` |
| 400-466 | 406w | Every number appears in its named source file; a and b never pooled | `findings-400-466.md:65` |
| 400-466 | 407c | The 14 slow tests and the second digest test no longer run in a default `standard-checks`, time saved reported | `findings-400-466.md:76` |
| 400-466 | 408c | Read stored run data | `findings-400-466.md:83` |
| 400-466 | 414w | Every figure traces to a stored file | `findings-400-466.md:136` |
| 400-466 | 416r | The register rows with a source id (375) and the provenance table (446) in scope | `findings-400-466.md:156` |
| 400-466 | 420c | Every lever-smoke `outputs.json` byte-identical; tripwire without a re-pin | `findings-400-466.md:173` |
| 400-466 | 425c | Reproduce the 421c line (D10, pension 8.51, delta +0.0874) in a unit test | `findings-400-466.md:213` |
| 400-466 | 426c | Included in run 10 as an arm beside the unconstrained fund | `findings-400-466.md:223` |
| 400-466 | 427c | Item 4 lists 428c's switch if merged; rerun `switches.md` if 428c or 434c merges first | `findings-400-466.md:237` |
| 400-466 | 428c | Every claim (i) to (v) has a verdict | `findings-400-466.md:245` |
| 400-466 | 429c | Fault in the welfare scripts (CGT basis) found by 429c S1 | `findings-400-466.md:254` |
| 400-466 | 431c | The government's peak and unrepaid claim stated for every arm with a backstop; no default chosen | `findings-400-466.md:270` |
| 400-466 | 431c | Result: "a 4 to 16 times GDP year-100 median, the gate not the architecture decides" | `findings-400-466.md:271` |
| 400-466 | 433c | Only the moved pins recaptured, none other | `findings-400-466.md:285` |
| 400-466 | 434c | Target grid to 31.13% of GDP; the 50% block found or its floor explained | `findings-400-466.md:296` |
| 400-466 | 435c | Replace the guru's rough figures (2.3, 4.2, 9.3, 17% growth) by the model's own | `findings-400-466.md:306` |
| 400-466 | 437w | No number is new | `findings-400-466.md:323` |
| 400-466 | 438c | Status says it waits for run 11 | `findings-400-466.md:330` |
| 400-466 | 439r | Every item in `limitations.md` and every A or J ledger row appears once | `findings-400-466.md:336` |
| 400-466 | 441c | The six-phase cell reproduces run 10's base to the digit | `findings-400-466.md:351` |
| 400-466 | 443c | rho = 1 reproduces 434c | `findings-400-466.md:374` |
| 400-466 | 444c | G12: headline block counts refunds; the refunds-floored block as a labelled variant; state the 3.82% with no relief | `findings-400-466.md:381` |
| 400-466 | 445c | Predictions scored; unknowns named | `findings-400-466.md:391` |
| 400-466 | 446c | Budget rows raised where a file passes its max, reported | `findings-400-466.md:399` |
| 400-466 | 446c | Liquidity and solvency kept apart; diagnostic in every table | `findings-400-466.md:400` |
| 400-466 | 448c | Do not say a tax is the largest household burden | `findings-400-466.md:414` |
| 400-466 | 452r | Counts of rulings applied | `findings-400-466.md:445` |
| 400-466 | 457r | The author supplies files; nothing built yet | `findings-400-466.md:462` |
| 400-466 | 462r | Of the 67 rows of route 459r: 8 identifier corrections, 21 confirmed, 3 settled, 7 public pages (465r), 28 need an author file (457r) | `findings-400-466.md:491` |
