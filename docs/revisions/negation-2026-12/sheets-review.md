# Unit 15 full-book proof review

**Pass for oec-045w, 27 December 2026.** The lesson runs from printed pp. 489–551 and its key from pp. 345–374. Both transitions to Unit 16 and both revised index references are correct. I found no missing or repeated page, clipped text, new stranded heading or misplaced folio.

## Visual inspection

I matched filenames from `build/negation-2026-12/proof-differences.json` to the proof manifest. I inspected all 18 changed contact sheets at 1008 × 1642 pixels and both changed full-size proofs at 974 × 1471 pixels, including the labels, under `build/full-book/raster/proofs/d49d22217eb20db56be8/`. The contact sheets show page order, spreads, headings and column fit. They permit limited judgment of individual glossary letters. The separate [standalone review](ch15-review.md) covers the detail of all 93 Unit 15 pages.

| Contact sheet | Physical pages | Observations by printed folio |
| --- | --- | --- |
| learner-contact-032 | 497–512 | Unit 14 ends on 488 facing Unit 15 on 489. The noun tables lead into negation on 499–500. |
| learner-contact-033 | 513–528 | The distributive forms on 501 and the comparisons on 502–503 precede the verb and adjective tables. Table titles stay with their columns. |
| learner-contact-034 | 529–544 | Worked examples lead into practice on 519. Response grids remain together. Cook IX.28 starts on 529. |
| learner-contact-035 | 545–560 | Cook IX.30 and X, XI.31 start on 533 and 535. The reading section starts on 537 with the first introduction. The second and third readings have their own help. |
| learner-contact-036 | 561–576 | The prayer and notes fit on 549, followed by R01–R05 on 550 and sources on 551. Physical 564 is the planned blank verso before Unit 16 opens on 553. |
| learner-contact-051, 052 | 801–832 | The changed Old English glossary columns on 798–799 and 816–817 continue in sequence. The running heads and folios stay clear. |
| learner-contact-054 | 849–864 | The Old English glossary closes on 842 facing the English exercise glossary on 843. Its first changed entries are on 846. |
| learner-contact-055, 056 | 865–896 | English entries B through H on 853–884 retain two distinct columns. Letter headings have entries beneath them. |
| learner-contact-057, 058 | 897–928 | H through S continue on 885–916. Q and R share 911, and S begins with entries on 915. |
| learner-contact-059, 060 | 929–960 | The final English entries run through 942 facing the grammatical index on 943. Index columns remain aligned. |
| learner-contact-061 | 961–971 | The revised references are on 950 and 954. The last two headings and their entries fit on 959. |
| key-contact-022 | 337–352 | Unit 14 closes on 343. Physical 348 is a planned blank. The Unit 15 key opens on 345 with its first response table. |
| key-contact-023 | 353–368 | Responses continue on 349–356. The Cook answers begin on 357 and run through IX.30 on 364. |
| key-contact-024 | 369–384 | X, XI.31 starts on 365. The three reading groups begin on 368, 370 and 371. Sources and grading limits on 374 face the Unit 16 key on 375. |

## Index destinations

I compared the two native-size navigation proofs to the preceding edition and read the integrated lesson on printed pp. 499–503. In `learner-page-0962.png` (950), **Negation** now directs the reader to 500 for constituent contrast with *nā*. The explanation and example are below the *nān* table. In `learner-page-0966.png` (954), **Quantity** now directs the reader to 501 for singular distribution and a plural whole. The paragraph on *ǣlc* and *eall* begins there. The plural group continues into 502, and substantival *micel* and *māre* remain on 503. The figures, ash, eth and length marks are distinct.

## Verification

I recomputed all 198 proof image hashes in both editions and compared filenames, kinds and ordered page lists. The other 178 match byte for byte, comprising 74 contact sheets, all 62 folio sheets and 42 full-size proofs. Both contact and folio sequences cover all 971 learner and 488 key pages once in order. Every artifact record in the refreshed manifest matches the series inspected in `build/negation-2026-12/initial-proof-sheets.json`.

I checked both PDF digests against the build checks, pagination, comparison and combined render manifests. I recomputed the 1,459 combined and 1,415 source page image digests and checked the recorded body and header comparisons. All 1,415 pairs agree. The comparison lists 44 other pages and no guard flags. All 41 source PDF identities agree with the initial run, and both Unit 15 PDFs match the signed standalone review. The refreshed comparison retains all 1,459 original page records.

Against the preceding edition, the 142 changed learner pages comprise 39 lesson pages, four Old English glossary pages, 97 English glossary pages and the two index pages. All 30 changed key pages belong to Unit 15. These sets agree with `build/negation-2026-12/pagechanges.json`.

| File | SHA-256 |
| --- | --- |
| `build/full-book/raster/proofs.json` | `a471afc4beac35fe47ef3719a0ce32a7b38a45cfe01ddb1870cdf53180f6c842` |
| `build/full-book/raster/comparison.json` | `5c14187aa52081280ce0b6fd7e164c93fa1fc9b76c833bbee690268416147985` |
| `build/negation-2026-12/proofs.json` | `c14714cc04c191034adc8b0252027f301a1af0d7a3a8f65a4074513f090a9f27` |
| `typesetting/full-book/pagination.json` | `d49d22217eb20db56be8d82ea52c137ac7e52308e4a81adb6798b38e8a62bd75` |
| `typesetting/full-book/build/book.pdf` | `60b9eb646d3f69aa35f9d40c13e5293f39342d1736153598f4ab7d942e997e2e` |
| `typesetting/full-book/build/answer-key.pdf` | `248cd4e68e6963d9f26ec8f61fe12cbc171646b378555f8c94476ded0ca747b7` |
