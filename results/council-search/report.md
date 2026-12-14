# 400c: searching the council rule parameters

Written by `code`, 2026-12-14. Tables: `report-tables.md` and plot: `front.png`, both written by `report.py` (run 49367500906). Model unchanged; no rule is chosen. Earlier stages: `design.md`, `screen.md`, `design-read.md`.

![The front on the search and fresh seeds](front.png)

## Question
Does any council rule replace the six first-retired taxes in about 20 years from launch with a breach share at or under 5% in every cell, in a and in b, and what does it cost the nine and the payers?

## Answer
**It reaches full replacement in about 12 years, but does not keep it.**

- Three rules on the fresh seeds replace the six in 12.4 (a) and 11 (b) years with a worst-cell breach of 1.1 to 4.5%. All have the fund capped near 1x GDP, k_ln 3.4 to 4 and x 61 to 67.
- "Replaced" is the first year all six are gone. Under these rules taxes then come back: **at year 100 only 31 to 37% of the six's revenue is still replaced**. The council changes level 90 to 127 times in 300 years, and the fund's runway is under 5 years on 72 to 97% of paths. The likely reading (not tested) is that a fund capped at 1x GDP is too thin for the council to hold the retirements.
- No rule of the 586 that replaces the six within 20 years under the 5% limit keeps more than 48% of it at year 100 (search seed). The best of those (cap 2.4 to 2.7x GDP, x 49 to 55) reach 19 to 20 years in a, with no breach and a sound runway; they were not among the 36 re-scored.
- The most any rule under the limit keeps with the six replaced within 30 years is 68% (uncapped, x about 68).

**Cost to the nine and the payers** (fresh, a / b):

| rule | years | never nine % | payers at year 100 % |
|---|---|---|---|
| fastest (x 61, cap 1.04) | 12.4 / 11 | 3.0 / 1.2 | 45 / 72 |
| x 69, end 321k, cap 1.56 | 22.2 / 18.9 | 1.4 / 0.0 | 32 / 62 |
| pace only, x 70 | 26 / 22 | 43.5 / 0.9 | 54 / 74 |

Against the pace-only council at x 70, the fastest rule replaces the nine on far more paths in a, and has 9 points fewer payers in a (2 in b). "Payers" is the share of households above the threshold at year 100; the report measures no household's burden.

## Search and fresh seeds
The fresh run repeated the search seed: all 504 cells match the design and refinement values exactly, so `main`'s run 9 changes to the headline driver do not reach these cells. On the fresh seeds 6 of the 7 search-front rules stay on the front. Breach and years move little on the three fast rules; some slower rules lose several years (the x 67 descent: 56 to 60).

## The S1 ruling's answers
The ruling lists five (the finish list says six).

| question | ruled | what was done |
|---|---|---|
| budget | full, staged | screen, design (256 Sobol and 10 reference rules), refinement (320), fresh (36 rules): about 25 job-hours |
| parameters | the table plus `rate_control` | as ruled; the screen kept cap, bands, ewma, path, tau_0; `rate_control` not searched past the screen |
| about 20 years | from launch, from start beside | both written; from the start of replacement the fast rules take 3 to 4 years |
| refinement | random restarts; CMA-ES if under 10 points | CMA-ES: the design's set had 3 points |
| cells | all 14 | all 14 in every stage |

## For run 10
- **Vary:** x (beyond 70; the pace-only end of the front sits near it), k_ln (beyond 4; the fast rules sit on it), the fund cap (1 to 3x GDP, where speed trades against holding), the end threshold (payers), tau_0 (the front spans 0.04 to 0.10), the runway bands.
- **Hold:** ewma 1, lag 1, the threshold path fixed or descending over 20 years (longer descents are slow), tau_m, family, levels, dwell, step, dead band.
- **Measure:** whether replacement holds (the replaced share over time, not only the first year), as an objective. Without it a search favours rules that retire and reinstate.

## Limits
- The 5% limit is read on the worst of the 14 cells. 300 paths on the search seed, 1,000 on each of two fresh seeds.
- Never-nine and payers exist for the 36 re-scored rules only, so that front is over them. The 36 were picked for spread (`select.py`), not for keeping the replacement.
- The refinement ran on breach-and-years scores; the finish list, with its new objectives, landed after it started.
- `rate_control` (now 1.0 to the cap) was screened at 0.75 and not searched: about 10 times the cost, and it cannot run with a descending threshold.
