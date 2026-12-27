# Unit 16 · Navigation and index review

**Pass for both volumes.** The SHA-256 values computed from the assembled PDFs match `checks.json`, `pagination.json`, `navigation.json` and the combined raster manifest.

| File in `typesetting/full-book/build/` | Pages | SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `3e0556345b38f5913bd0372a51a878d94b98f8f4dd4fb2b234bbcea012fafd82` |
| `answer-key.pdf` | 488 | `9dff9250cd6d3781354bffc01cd2f9c3c32c8019d3df94e41c6567f14c8dc668` |

## Unit 16 index destinations

All nine quotations in `book/grammar-index.json` match the learner master. I checked the corresponding TeX lines, compiled labels, printed references, PDF coordinates and teaching on all six destination pages. The line numbers below refer to the learner Markdown and chapter TeX respectively.

| Index page | Lesson page (physical) | Lines | Material at the link |
| ---: | ---: | ---: | --- |
| 943 | 577 (589) | 1499 / 2699 | Action substitution with *dōn*. The illustration follows at the top of p. 578. |
| 944 | 579 (591) | 1569 / 2754 | Adverbs of origin, beginning with *hwanon* |
| 945 | 578 (590) | 1509 / 2714 | Causative *dōn* with a finite *ðæt* clause |
| 948 | 578 (590) | 1513 / 2723 | Genitive of the thing requested or expected |
| 952 | 553 (565) | 35 / 69 | Perception with accusative and infinitive or a finite clause |
| 954 | 564 (576) | 614 / 1112 | Plural *bēgen* in apposition to a dual pronoun |
| 955 | 578 (590) | 1527 / 2742 | Reflexive dative with *bewęndan* |
| 955 | 553 (565) | 25 / 54 | Reported speech, change of speaker and place |
| 956 | 574 (586) | 1266 / 2301 | Subjunctive after *Wēn is ðæt*, conditional *finde* and relative *fēde* |

The **requesting and expecting** link opens at *biddan*. The paragraph contrasts accusative *hwone* for the person with genitive *hwæs* for the thing requested. The next paragraph on the same page explains *wēnan* with a genitive or a clause (learner line 1515). The three links to p. 578 and the two to p. 553 each reach their own passage.

## Contents, bookmarks and page breaks

I ran `scripts/inspect_book_pdf.lua` on both files and compared the PDF text at the link and outline coordinates. All 1,067 learner links and 19 key links resolve. The 280 learner and 19 key contents entries agree with the printed titles, numbers and bookmarks. All 36 learner and 87 key Unit 16 bookmarks open at their headings. The key's 76 task bookmarks follow the order of both masters, including all 59 Cook items.

Learner contents p. x has separate links to the unit title and **Speakers and subjects** on p. 553. The latter is the first section directly under the unit in both outlines. Learner sections 1–7 begin on pp. 555, 565, 577, 580, 581, 581 and 597. The final link reaches all nine source notes on p. 616, including the Cook references for *nē* and the Cook and Fulk locators for the reading. Unit 16 fills printed pp. 553–616 (physical 565–628). Key contents p. iii leads to pp. 375–406 (physical 379–410). Unit 17 follows directly in each volume.

Roman and Arabic labels agree with the pagination. The dictionaries occupy pp. 785–842 and 843–942. The index follows on pp. 943–959 (physical 955–971). I checked all 501 printed references against the TeX, labels and PDF links in order. The 202 cross-references occupy 286 rectangles including wrapped lines. Their captions and heading destinations agree.

I verified the raster hashes and visually checked both front matters and contents, unit and dictionary boundaries, the six lesson destinations and all 17 index pages. The full-size 150 dpi checks included changed physical learner pages 10–12, 955–957, 960, 964 and 966–968. Folios, headings, column breaks and Old English characters are clear. This review covers navigation and its destinations. Separate reviews address the lesson and dictionary text.
