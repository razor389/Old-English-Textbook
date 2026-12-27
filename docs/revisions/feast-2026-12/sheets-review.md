# Unit 17 full-book proof review

**Pass for oec-kfgk, 27 December 2026.** Unit 17 occupies printed pp. 617–708 in the learner volume and pp. 407–451 in the key. All eight revised index references lead to the intended explanations. I found no omitted or repeated page, misplaced folio, clipped column or newly stranded heading.

## Page sequence and layout

I matched the filenames in `build/feast-2026-12/proof-differences.json` with the current proof manifest. Under `build/full-book/raster/proofs/741f9a24af4c9fe04c80/` I inspected all 18 changed contact sheets at 1008 × 1642 pixels and all eight changed full-size proofs at 974 × 1471. I also read the six folio sheets covering Unit 17 at 1988 × 1546. The reduced contact views show the page sequence, headings, tables and column boundaries. The [standalone review](ch17-review.md) covers individual characters and the content of the 137 lesson and answer pages.

| Contact sheet | Physical pages | Observations by printed folio |
| --- | --- | --- |
| learner-contact-001 | 1–16 | Unit 17 begins on contents page x. The list of Cook exercises continues on xi, facing §6 on x. |
| learner-contact-040 | 625–640 | Unit 16 notes on 616 face the opening on 617. A04 stays together on 619. The noun tables start on 620. |
| learner-contact-041 | 641–656 | The feminine and weak noun sections each begin with their rules. The guide on 639 precedes the strong and weak adjective tables. |
| learner-contact-042 | 657–672 | The adjective tables end on 648. The verb section opens on 649. The headings and person labels remain aligned through the command tables on 660. |
| learner-contact-043 | 673–688 | The two participle declensions on 662–664 remain distinct. Meanings and complements on 669 lead to forms and composition on 673 and Cook 37 on 676. |
| learner-contact-044 | 689–704 | Exercises 38–42 begin on 679, 682, 685, 687 and 690. The study model and change in 38.9 stay together on 681. |
| learner-contact-045 | 705–720 | Exercise 43 starts on 694. A05 and A06 on 697 precede the reading on 698–699. The questions and notes end on 708. I also checked the facing Unit 18 opening on 709. |
| learner-contact-051–054 | 801–864 | The Old English glossary retains two clear columns. The quoted errors on 842 face the English exercise glossary on 843. |
| learner-contact-058 | 913–928 | The English entries on 901 and 905 fit. The letter P stays with the two palm entries on 905. |
| learner-contact-060–061 | 945–971 | The grammatical index follows the glossary on 943 and continues in two columns to 959. |
| key-contact-026 | 401–416 | Unit 16 R06 on 406 faces A01 on 407. A04 ends on 409 and F01 begins on 410. |
| key-contact-027 | 417–432 | C04 and its model share 415. Cook 37 begins on 416. The short pages 420 and 424 each hold a complete final item. |
| key-contact-028 | 433–448 | The short answer on 431 completes Cook 40. The answers to 41–43 begin on 432, 436 and 440. |
| key-contact-029 | 449–464 | A05 and A06 occupy 445 and 446. The performance translation begins on 447. R06 and the source note finish on 451. The blank verso precedes Unit 18 on 453. |

The learner folio sheets 027–030 show physical pp. 625–720, numbered 613–708. The key sheets 018–019 show physical pp. 409–456, numbered 405–451 followed by the intended blank with no printed 452. The numbers are legible and alternate correctly at the outer margins.

## Navigation and glossary details

I read learner-page-0010 and 0011 against the chapter openings and `navigation.json`. The title and page number remain distinct on x. The reading and source notes point to 698 and 707. I checked the six full-size index proofs against the five destination pages in the combined learner render.

| Learner proof number | Index folio | Destination checked |
| --- | --- | --- |
| 0960 | 948 | Figurative language with A05–06 on 697 and genitive *his weorces* on 672 |
| 0962 | 950 | Statement, command and wish in praise on 670 |
| 0963 | 951 | Calling Mary blessed with *sęcgan* and a predicate adjective on 670 |
| 0964 | 952 | Bare and agreeing plural predicates and participles naming people with verbal complements on 669 |
| 0967 | 955 | Possible or indefinite antecedents with *wille* and *āhylde* on 671 |
| 0968 | 956 | The earlier viewpoint and *gesāwe* in Cook 38.8 on 671 |

I read all eight changed glossary pages at full size. The spelling distinctions for *dæghwāmlīc* (796), *Israel* and *Israela* (816) and *ūp-ā-hębban* (837) are visible. The plural *mægenu* on 818 agrees with the corrected lesson and key. Both directions give *nē* for “nor” on 821 and 901. The entry *palmtwig* gives *palmtwigu* on 824 and the two English lookups on 905 use the same headword. The repeated glosses for *Israela* and *ūp-ā-hębban* noted in the [glossary review](glossary-review.md) remain a minor style issue.

## Verification

I recomputed all 198 proof image SHA-256 digests in each edition and compared names, kinds, ordered page lists and file contents. The previous manifest in the revision build matches `typesetting/full-book/requests-2026-12-proofs.json`. Of 92 contact sheets, 62 folio sheets and 44 full-size proofs, 74, 62 and 36 respectively are unchanged, 172 in total. No proof was dropped.

| Volume | Physical pages | Front matter | Arabic folio range | Contact sheets | Folio sheets | Full-size proofs |
| --- | ---: | --- | --- | ---: | ---: | ---: |
| Learner | 971 | i–xii | 1–959 | 61 | 41 | 35 |
| Key | 488 | i–iv | 1–484 | 31 | 21 | 9 |

The contact and folio series each cover every physical page once in order. The full-size series covers all 33 contents, front matter and index pages and 11 inserted blanks. I checked the PDF hashes against the build checks, pagination, navigation, combined render and comparison records. All 41 source PDF digests and all 1,415 source and 1,459 combined page image digests agree with their records. Both Unit 17 PDFs match the signed standalone review. The recorded comparison shows exact body and header matches for all 1,415 retained pages, with no guard flags.

The changes match `build/feast-2026-12/pagechanges.json`. The 108 changed learner pages comprise 92 lesson pages, two contents pages, eight glossary pages and six index pages. The 42 changed key pages all belong to Unit 17. Physical key pp. 450–452, printed 446–448, are the three unchanged pages within that unit.

| File | SHA-256 |
| --- | --- |
| `build/full-book/raster/proofs.json` | `a8c0c3fdd3bfc9625b5d87d55837534e058df08cb602450ee412c99583513e78` |
| `build/full-book/raster/comparison.json` | `b2de6eb5a37c2199bc64958bfb13f2c6fe0306f43496218d1e360b5a2c5ac1ef` |
| `build/feast-2026-12/proofs.json` | `0a7f1b6fda5ced2ae7d1a9fa678c0a284038d1e2bf233e858b8118377e33d624` |
| `typesetting/full-book/pagination.json` | `741f9a24af4c9fe04c80099f312eb9a8f45c2cc60cefc247116135e984368eab` |
| `typesetting/full-book/build/book.pdf` | `3dddb5645f853ccc6e493b852619f96438cd7cb86b08698c618632de87af70dd` |
| `typesetting/full-book/build/answer-key.pdf` | `39f0d608bc55361341a444aa21d977fbc2be6be723a596507e4b36ea5432cb0f` |
