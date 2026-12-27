# Unit 18 full-book proof review

27 December 2026 · oec-y0n5 · Late

## Final assembly

**Pass for both volumes.** The printed index and the PDF link for *ofðyncean* now lead to “Be grieved” on p. 738. All ten Unit 18 references lead to the promised explanations. I found no outstanding page, folio or navigation defect.

I inspected the two replacement proofs, `learner-contact-061.png` and `learner-page-0961.png`, under `build/full-book/raster/proofs/12388120f9da9b1bc904/`. I also checked `learner-folio-041.png` and the destination on physical p. 750. The number 738 is clear in the left column on index p. 949. The destination paragraph gives the dative of the person grieved and introduces the cause by *ðæt*. I checked all ten Unit 18 anchors against the learner fragment, the compiled labels and the PDF annotations recorded in `navigation.json`. Of 501 numeric references, only this one changed its target page. Four others acquired new internal section numbers and still point to their original paragraphs.

I rehashed the first and final assemblies and verified the differences recorded in [index-verification.json](index-verification.json). Only physical learner p. 961 changed. The other 970 learner images, all 488 key images and 196 of the 198 proof images are byte-identical. The earlier inspection below applies to those images. The final PDF hashes agree with the build checks, pagination, navigation, combined render and comparison records. All 1,415 retained page bodies and headers still match their sources, with zero guard flags.

Relative to `a13cbcd`, the final render changes 78 learner pages and 31 key pages. The learner total comprises 58 lesson pages, 14 glossary pages, contents p. xi and index pp. 945, 946, 949, 955 and 957. I confirmed the final totals in `build/farewell-2026-12/pagechanges.json` and `proof-differences.json`. All 14 changed contact sheets and six changed full-size proofs have been visually inspected. The 78 other contact sheets, all 62 folio sheets and 38 other full-size proofs match the previous edition by digest, 178 unchanged in total.

| File | Final SHA-256 |
| --- | --- |
| `typesetting/full-book/build/book.pdf` | `b48f8e6fac435e02e4970164c6149deb680ad7791f641088c4876e71bee74d7f` |
| `typesetting/full-book/build/answer-key.pdf` | `9650471dd64303e8d198377741f9af1c15f2745ae8579e876cfe1a1d25c0ee79` |
| `build/full-book/raster/proofs.json` | `a7ea63c32a002384795b883253f9925309b9470fc3c1e116d58da9ca82bd013c` |
| `build/full-book/raster/comparison.json` | `dbe19860d55e8d67feb31c1f40da5474314dda93589445929331139eee4d8d42` |
| `typesetting/full-book/pagination.json` | `12388120f9da9b1bc90416afc9d563596f695760f60b1a7979531aaf3e13b9de` |

## First assembly

**Page sequence and layout passed.** The lesson occupies printed pp. 709–772 and the answers pp. 453–484. The first index pointed to the inflection tables on 735 for the syntax of *ofðyncean*. The final assembly corrected this reference as described above.

### Pages inspected

I matched the 14 changed contact sheets and five changed full-size proofs in `build/farewell-2026-12/proof-differences.json` by filename against `build/full-book/raster/proofs.json`. I inspected all 19 at their saved sizes in `build/full-book/raster/proofs/ac6877ae9a4ea8ef1f16/`. The contact sheets are 1008 × 1642 pixels and show the arrangement of the pages. I also checked adjacent learner sheets 045 and 050. The [standalone review](ch18-review.md) covers the individual characters, exercises and readings on the 96 lesson and key pages.

| Contact sheet | Physical pages | Observations by printed folio |
| --- | --- | --- |
| learner-contact-001 | 1–16 | The Unit 18 contents fit together on xi between Unit 17 and the sound history. |
| learner-contact-046 | 721–736 | The Unit 17 notes on 708 face the opening on 709. The noun section starts on 710. Each full adjective model fits on one page from 717 to 723. |
| learner-contact-047 | 737–752 | The verb tables continue from 724 through 735. Meanings and complements occupy 736–738. The first two exercise pages keep the tasks and their directions together. |
| learner-contact-048 | 753–768 | F01–03 share 741. Cook 44–48 start on 742, 745, 748, 752 and 756. The shorter pages hold complete items including their local help. |
| learner-contact-049 | 769–784 | Cook 48.10 ends on 760. The whole passage on 761 precedes its line guide on 762. The reading tasks occupy 769–770. Notes on 771–772 lead into the appendix on 773. |
| learner-contact-053–054 | 833–864 | The glossary columns remain distinct through the last entry on 841. The separate list of errors on 842 faces the English glossary on 843. |
| learner-contact-057–058 | 897–928 | The entries for “neither … nor” and “nor” fit on the facing pages 900–901. “Noble people” stays together before “nobody”. |
| learner-contact-060–061 | 945–971 | The glossary ends on 942. The index runs from 943 to 959 with the two closing headings and their entries on the last page. |
| key-contact-029 | 449–464 | The last Unit 17 answer and notes on 451 precede an unnumbered blank verso and the Unit 18 opening on 453. Cook 44 begins on 460. |
| key-contact-030 | 465–480 | Cook 45–48 start on 463, 467, 471 and 475. The short page 470 contains the complete answer to 46.9. |
| key-contact-031 | 481–488 | Cook 48.10 and the first part of R01 share 478. R05 ends on 482 and Cook’s reading notes close the volume on 483–484. |

I inspected the 1988 × 1546 folio sheets covering every revised component page and the two preceding Unit 17 endings. Learner sheets 030–033, 035–036 and 038–039 show printed pp. 685–780, 805–852 and 877–924. Key sheets 019–021 cover 429–484, with physical p. 456 intentionally blank where 452 would have been printed. The folios alternate at the outer margins. I found no skipped or repeated page, cut text, shifted number or newly stranded heading.

### Contents, index and glossaries

The 974 × 1471 full-size proofs are learner-page-0011, 0957, 0958, 0967 and 0969. The section starts on xi agree with the openings above. I also read the unchanged index pages at physical 961 and 964 and compared the ten numeric destinations in the first navigation record with the combined lesson pages at physical 747–750.

| Index folio | Printed references and actual contents |
| --- | --- |
| 945 | The command and the dative with *bēodan* appear on 737. |
| 946 | Anticipatory *ðæs* with *giernan* appears on 736. |
| 949 | The first assembly points to 735 for *ofðyncean*. Its syntax is on 738. |
| 952 | The genitive retained with passive *berēafian* appears on 737. |
| 955 | The two reflexive cases appear on 738. The internal genitive in the relative clause with *beðurfan* is on 736 and the relative clause within a wish on 738. |
| 957 | The preterite with anterior meaning and the prospective *ðonne* clause both appear on 738. |

I read all 14 changed glossary pages at full size in the combined learner render. Printed pp. 821 and 901 give *nē* “nor” with 48.7. Page 900 gives *nāhwæðer nē … nē* with two infinitives. The long *tō* entry on 831–832 ends with *tō middes dæges* and *tō hlāforde*. The conjunction entry for *ðæt* on 833 includes *ongēan ðætte*. The reflow through 834–841 leaves the two *ðonne* entries intact and ends with *ȳð*. The [glossary review](glossary-review.md) records the existing repeated wording under “need” on 900.

### File checks

I rehashed the two candidate PDFs against the checks, pagination, navigation, combined render and comparison records. I verified the 41 component PDFs and 1,415 source images, plus all 1,459 combined images in each edition. The lesson, key and both glossary PDF hashes agree with the standalone reviews. The pixel comparison records all 1,415 retained bodies and headers as exact matches with no guard flags.

The page differences against `build/farewell-2026-12/combined.json` agree exactly with `pagechanges.json`. Of the 77 changed learner pages, 58 are in Unit 18, 14 in the glossaries, one in the contents and four in the index. Printed lesson pp. 717–719 and 721–723 are unchanged. All 31 changed key pages are in Unit 18, with printed p. 458 the sole unchanged page of that unit.

| Volume | Physical pages | Front matter | Arabic folios | Contacts | Folio sheets | Full-size proofs |
| --- | ---: | --- | --- | ---: | ---: | ---: |
| Learner | 971 | i–xii | 1–959 | 61 | 41 | 35 |
| Key | 488 | i–iv | 1–484 | 31 | 21 | 9 |

I rehashed all 198 proof images in each edition. Their names, kinds and ordered page lists agree. Of 92 contact sheets, 62 folio sheets and 44 full-size proofs, 78, 62 and 39 respectively are identical, 179 in all. Nothing was dropped. The contact and folio series each cover every page once in order. The 44 full-size images cover 33 front matter and index pages and 11 inserted blanks.

These are the raw SHA-256 values at first inspection. The coordinator preserved the corresponding records under `build/farewell-2026-12/first-assembly-*.json`. The prior proof manifest matches `typesetting/full-book/feast-2026-12-proofs.json`.

| File | First assembly SHA-256 |
| --- | --- |
| `build/farewell-2026-12/proofs.json` (previous edition) | `a8c0c3fdd3bfc9625b5d87d55837534e058df08cb602450ee412c99583513e78` |
| `build/full-book/raster/proofs.json` | `95949c56652973c9030aa0b51ad0bda3730c98e5f628e1d613f28c549966ed61` |
| `build/full-book/raster/comparison.json` | `5b670e676b59ce1f0864093df2705c4dcf1997925eab8d269439c3bf42a486ac` |
| `typesetting/full-book/pagination.json` | `ac6877ae9a4ea8ef1f16c5785c1e115a6a983b93088d0e963620610b43ef3e47` |
| `typesetting/full-book/build/book.pdf` | `656bad6d87b2db81bb22a3ac546896835e99d584e2b07de4aeb9f8ba7026bb4e` |
| `typesetting/full-book/build/answer-key.pdf` | `9650471dd64303e8d198377741f9af1c15f2745ae8579e876cfe1a1d25c0ee79` |
