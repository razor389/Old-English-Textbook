# Unit 11 navigation and index review

**Pass.** The 25 numerical links from 24 index entries reach the correct Unit 11 material on 13 learner pages. All 26 anchors match their source paragraphs. The hashes calculated from both PDFs agree with `typesetting/full-book/checks.json` and `typesetting/full-book/navigation.json`.

| Candidate in `typesetting/full-book/build/` | Pages | SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `3f5fc9cef458ecb2a97adc6c20a8e54f2190e5664f2a49d5b881ec486513c9f2` |
| `answer-key.pdf` | 488 | `7cc8b071a8aa7811e8dff4296dc15f70f4d58e3ae32bd9bb99e63f5c0779acb4` |

## Unit 11 destinations

I checked each Unit 11 record in `book/grammar-index.json` against the evidence in `chapters/ch11/student.md`, the corresponding line of `typesetting/ch11/chapter-11.tex`, the compiled label and the text at the PDF coordinates.

| Printed pages | Links | Anchors | Material at the destinations |
| --- | ---: | ---: | --- |
| 315 | 3 | 3 | Adverbial relations and mood, past *ðā*, recurring or prospective *ðonne* |
| 316 | 4 | 5 | *ðā-hwīle-ðe*, *mid-ðȳ*, *ǣr* and *oð-ðæt*, the speaker’s viewpoint |
| 317–318 | 4 | 4 | Factual cause, subjects of purpose clauses, negative purpose and asserted result |
| 319 | 6 | 6 | Concession, open and contrary conditions, present reference of past subjunctives, finite *swā*, *mā … ðonne*, temporal *ðe* |
| 323–325, 328 | 4 | 4 | Vowel alternation in *bæð*, *geat* and *sīðfæt*, loss of *h* in *seolh*, case agreement in apposition |
| 335–337, 340 | 4 | 4 | Weak comparative predicates, *dēadra* and *cwicra*, direct address, base participles as passive predicates |

On index p. 957 **Time clauses** prints 316 once for “anticipated before and until.” It opens at *ǣr* (`section*.620`, TeX line 116). The *oð-ðæt* paragraph follows on the same page (`section*.621`, line 133). **Subjunctive** on p. 956 leads separately to the discussion of the anticipated event (`section*.622`, line 151). Under **Nouns**, 323 and 324 distinguish the *bæð* and *geat* discussion from *sīðfæt*. Direct address retains both 254 and 337.

## Contents, dictionaries and page proofs

I inspected the PDFs with `scripts/inspect_book_pdf.lua` and checked printed text at the link rectangles and destination coordinates. The 279 learner and 19 key contents entries match the folios, labels and bookmarks. All 38 learner and 11 key Unit 11 bookmarks reach their headings. Learner contents viii gives separate links for the reading and the noun models on p. 321. Unit 11 occupies learner pp. 315–356 and key pp. 233–262. The key has a blank verso before the unit. Unit 12 starts on pp. 357 and 263 respectively.

Sound history ends on p. 784. Old English–English runs from 785 to 842, including “Quoted errors and reconstructions” on 842. English–Old English runs from 843 to 942. Both sets of glossary bookmarks (26 and 27) reach their headings. The extracted body text of all 158 pages matches the reviewed standalone dictionaries after removing running heads and folios.

All 1,066 learner and 19 key links resolve. I checked the 501 printed index numbers against their destination folios and the 202 cross-references across 286 link rectangles against the 187 named headings. The index retains 450 entries and 369 anchors.

I rendered 124 proof pages independently at 150 dpi. I visually inspected learner i–xii, key i–iv, the Unit 11 boundaries, all 13 indexed learner pages, the glossary transitions and all 17 index pages (printed 943–959, physical 955–971). Compared with the frozen proofs for `72f2db8`, the changes within the front matter and index are confined to learner viii and index pp. 943–946, 950–952 and 954. Headings, continuations, columns, special characters and folios are legible. I found no material navigation defect.
