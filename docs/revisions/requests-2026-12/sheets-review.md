# Unit 16 full-book proof review

**Pass for oec-x627, 27 December 2026.** The lesson occupies printed pp. 553–616 and its key pp. 375–406. All nine revised index references lead to the intended explanations. I found no displaced folio, missing or repeated page, clipped column or newly stranded heading.

## Visual inspection

I matched the filenames in `build/requests-2026-12/proof-differences.json` to the current manifest. I inspected all 17 changed contact sheets at 1008 × 1642 pixels and all 11 changed full-size navigation proofs at 974 × 1471 pixels under `build/full-book/raster/proofs/8ce414c1ae5058b1603b/`. The contacts show page order, facing pages, headings and column fit. At that scale individual glossary letters are difficult to judge. The [standalone review](ch16-review.md) covers the detailed text and characters of the 64 learner and 32 key pages.

| Contact sheet | Physical pages | Observations by printed folio |
| --- | --- | --- |
| learner-contact-001 | 1–16 | Contents through xii lead into pronunciation on 1. Unit 16 and all its main divisions fit on x. |
| learner-contact-036 | 561–576 | Unit 15 ends on 551. Physical 564 is the planned blank verso. Unit 16 opens on 553 with Speakers and subjects and A01. The table for *bēgen* stays with F05 on 564. |
| learner-contact-037 | 577–592 | The verbs begin on 565. The command tables on 571–572 and the present subjunctives on 574 retain their headings. F04 precedes §3 on 577. |
| learner-contact-038 | 593–608 | Sections 5 and 6 both begin on 581. The short page for 32.8 on 583 keeps the help and response directions together. Exercises 33–36 start on 585, 587, 590 and 593. |
| learner-contact-039 | 609–624 | The reading begins on 597. The supporting tables and notes lead into the text on 609–610. The original notes precede R01 on 612. |
| learner-contact-040 | 625–640 | R02–R06 occupy 613–615. The sources on 616 face the opening of Unit 17 on 617. |
| learner-contact-051, 052, 053 | 801–848 | Old English glossary changes on 795, 804, 813 and 821–823 retain clear column boundaries, running heads and folios. |
| learner-contact-054 | 849–864 | Quoted errors and reconstructions on 842 face the English exercise glossary on 843. Its first revised page is 846. |
| learner-contact-058, 059 | 913–944 | The English entries on 901, 907, 911, 914 and 929 fit. Q and R share 911 with entries beneath both headings. |
| learner-contact-060, 061 | 945–971 | Glossary 942 faces the index on 943. The two columns continue through the final headings on 959. |
| key-contact-024 | 369–384 | Unit 15 grading notes on 374 face the revised opening and A01 on 375. C01 and the form exercises follow. |
| key-contact-025 | 385–400 | A03 continues on 381. The comparison tasks on 382 lead into the Cook answers on 383. The numbered answers remain distinguishable through 396. |
| key-contact-026 | 401–416 | The Cook answers end on 400. The gymnasium translation begins on 401. R06 on 406 faces Unit 17 on 407. |

## Contents and index

I read `learner-page-0010.png` through `0012` (x–xii). The new opening entry points to 553, the reading to 597 and the source notes to 616. The remaining contents continue in order through the two glossaries and the grammatical index. Page numbers and leaders stay separate from titles.

I compared the eight full-size index proofs with the six destination pages in the integrated learner volume. The hooked vowel, ash, eth and length marks are distinct.

| Learner proof number | Index folio | Destination checked |
| --- | --- | --- |
| 0955 | 943 | *dōn* repeating a previous action on 577, with the example on 578 |
| 0956 | 944 | Direction, relation and time words on 579 |
| 0957 | 945 | Causative *dōn* with a finite *ðæt* clause on 578 |
| 0960 | 948 | Genitive of the thing requested or expected on 578 |
| 0964 | 952 | Perception with an infinitive and the subject of a finite clause on 553 |
| 0966 | 954 | Plural *bēgen* and its declension on 564 |
| 0967 | 955 | Reflexive dative with *bewęndan* on 578 and changes of person and place in reports on 553 |
| 0968 | 956 | Expectation and the possible provider with *finde* and *fēde* on 574 |

## Verification

I recomputed all 198 proof image digests in each edition and matched filenames, kinds and ordered page lists. The 170 unchanged images agree byte for byte, including 75 of 92 contact sheets, all 62 folio sheets and 33 of 44 full-size proofs. Both the contact and the folio series cover all 971 learner and 488 key pages once in order.

I checked both candidate PDF digests against the build checks, pagination, combined render and comparison records. I verified the 41 source PDF identities and 1,415 source and 1,459 combined page image digests. Both Unit 16 source PDFs match the signed standalone review. The recorded comparisons show exact body and header matches for all 1,415 retained pages, 44 additional pages and no guard flags.

The changes agree with `build/requests-2026-12/pagechanges.json`. The 78 changed learner pages comprise 55 lesson pages, six in each glossary, three contents pages and eight index pages. All 29 changed key pages belong to Unit 16.

| File | SHA-256 |
| --- | --- |
| `build/full-book/raster/proofs.json` | `0a7f1b6fda5ced2ae7d1a9fa678c0a284038d1e2bf233e858b8118377e33d624` |
| `build/full-book/raster/comparison.json` | `1c36fdea6b51b354a64f7da03c6ae64e7acac3aed9d6e4a3c60573d9ff2a2b9b` |
| `build/requests-2026-12/proofs.json` | `a471afc4beac35fe47ef3719a0ce32a7b38a45cfe01ddb1870cdf53180f6c842` |
| `typesetting/full-book/pagination.json` | `8ce414c1ae5058b1603be832e0646994f435b22de9e341a76f53a9e139be9275` |
| `typesetting/full-book/build/book.pdf` | `3e0556345b38f5913bd0372a51a878d94b98f8f4dd4fb2b234bbcea012fafd82` |
| `typesetting/full-book/build/answer-key.pdf` | `9dff9250cd6d3781354bffc01cd2f9c3c32c8019d3df94e41c6567f14c8dc668` |
