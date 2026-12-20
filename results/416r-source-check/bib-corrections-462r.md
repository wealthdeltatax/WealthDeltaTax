# Identifier corrections from the third reader round (462r)

Date 2026-12-20. Source: reader note OA-20261220-09 (R12-B, batch of 18 entries; unverified, the reader is not the note's author), unified in `project/inbox/reader-results/B12.csv` and written to the ledger by the note checker. **No web page was opened for this table; `references.bib` and the papers are not edited (460r).** `held` is read from `literature/references.bib`; `found` and the record URL are the reader's.

Each row is a field correction of an identifier (DOI, stable URL, year, pages) where the entry's authors and title match the reader's record. None changes what the entry says, so none needs the author's ruling; the eight are in the second part of `apply-without-author-458r.csv`. None of the eight keys is among the 23 choices ruled in `rulings-454r.md`.

| Key | Held | Found | The held identifier resolves to | Evidence (the reader's record URL) | Author ruling needed |
|---|---|---|---|---|---|
| JakobsenEtAl2020 | DOI 10.1093/qje/qjz040 (QJE 135(1) 329-388, 2020) | DOI 10.1093/qje/qjz032 | qjz040 is an unrelated healthcare article (reader's words) | https://doi.org/10.1093/qje/qjz032 ; https://www.nber.org/papers/w24371 | no: field correction (doi only) |
| JordaEtAl2019 | DOI 10.1093/qje/qjy032 (QJE 134(3) 1225-1298, 2019) | DOI 10.1093/qje/qjz012 | the reader says qjy032 is wrong and does not say what it resolves to | https://doi.org/10.1093/qje/qjz012 | no: field correction (doi only) |
| KlevenEtAl2024 | year 2024, JEP 38, pages 3-30, DOI 10.1257/jep.38.2.3 | year 2020, JEP 34(2), pages 119-142, DOI 10.1257/jep.34.2.119 | the reader says the held year and DOI do not match the paper; it does not say what jep.38.2.3 resolves to | https://www.nber.org/papers/w25740 (NBER WP 25740, 2019; published in JEP 2020) | no: field correction (year, volume, pages, doi; the key KlevenEtAl2024 is renamed by 460r) |
| Shakow1986 | DOI 10.2307/3311978 (U Penn L Rev 134, 1111-1205, 1986) | DOI 10.2307/3312007 | 3311978 resolves to a different Christopher D. Stone article (reader's words) | https://www.jstor.org/stable/3312007 | no: field correction (doi only) |
| Vickrey1939 | URL JSTOR stable 1829364 (JPE 47, 379-397, 1939) | DOI 10.1086/255390; JSTOR stable 1825655 | the reader says stable 1829364 is not this article and does not say which it is | https://www.journals.uchicago.edu/doi/10.1086/255390 | no: field correction (url or doi only) |
| Ross2004 | DOI 10.1017/S0007123404000109 (BJPS 34, 229-249, 2004) | DOI 10.1017/S0007123404000031 | the reader says the held DOI is wrong and does not say what it resolves to | https://www.cambridge.org/core/journals/british-journal-of-political-science/article/abs/does-taxation-lead-to-representation/C3EF2D437D0AD4D0B44A0883F1A31DF5 | no: field correction (doi only) |
| SaezZucman2022 | DOI 10.1257/pandp.20221065 (AEA P&P 112, 58-62, 2022) | DOI 10.1257/pandp.20221055 | the publisher record ends 21055; the reader does not say what 21065 resolves to | https://www.aeaweb.org/articles?id=10.1257%2Fpandp.20221055 | no: field correction (doi only) |
| LusardiEtAl2011 | DOI 10.1353/eca.2011.0006, BPEA 42, pages 83-150, 2011 | NBER WP DOI 10.3386/w17072; BPEA Spring 2011, pages 83-134 | the reader could not resolve the held DOI to this record | https://www.nber.org/papers/w17072 ; Stanford GSB publication page | no: field correction (pages and identifier; the DOI found is the NBER working-paper DOI, not a journal DOI) |

The reader's record for each row names the same title and authors as the held entry (`record` column of `bib-corrections-462r.csv`). For Jakobsen and Shakow the reader says what the held identifier resolves to; for the other six it says only that the held identifier is wrong or did not resolve, so the table says so and does not guess. Each correction rests on the reader's record URL, not on identifying the held identifier's target.

## Also confirmed in R12-B, not in the eight

- **DiasEtAl2025:** the held arXiv id (2501.07514) resolves to another work; the intended work is arXiv:2511.01823 (Dias, Iglesias, Goncalves; submitted 3 Nov 2025), found by title search. Left to 460r, not in the apply table: the reader found it by title, and the entry's authors were not compared.
- **EuropeanCommission2026:** two records exist, Volume I and Volume II (DOI 10.2778/0913466 for Volume II). 460r cites both or names the volume the paper means.
- **LondonoVelezAvilaMahecha2025:** authors and title match; online-first 12 July 2024, final volume 2025; the held year 2025 stands.
- **HMRC2025a:** the record is found (Annual Report and Accounts 2024 to 2025: Executive summary), ledger status verified-by-reader.
- **Not found or not opened:** AviYonahMazzoni2019 and Harberger1965 (no record), HMTreasury2023 (unreachable), OECD2025 and OSullivan1998 and Zelenak2021 (not opened). These are in section 11's list for 457r or the public-page list.
