# Unit 15 · Navigation and index review

**Pass for both volumes.** The SHA-256 values calculated from the assembled files agree with `checks.json`, `pagination.json`, `navigation.json` and the combined raster manifest.

| File in `typesetting/full-book/build/` | Pages | SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `60b9eb646d3f69aa35f9d40c13e5293f39342d1736153598f4ab7d942e997e2e` |
| `answer-key.pdf` | 488 | `248cd4e68e6963d9f26ec8f61fe12cbc171646b378555f8c94476ded0ca747b7` |

## Unit 15 destinations

All 23 bindings in `book/grammar-index.json` match the current learner master and chapter TeX. Each has its own numeric link. I checked the compiled labels, printed numbers, destination coordinates and actual teaching at the eight landing pages.

| Printed page | Physical page | Links | Material at the destination |
| ---: | ---: | ---: | --- |
| 495 | 507 | 1 | Root nouns *bōc* and *tōð*, vowel changes and alternatives |
| 496 | 508 | 2 | Kinship noun *sweostor* and the abstract nouns in *-u* |
| 499 | 511 | 3 | Finite *ne* and negative *wesan*, negative possession with *nabban*, refusal with *willan* |
| 500 | 512 | 3 | Strong *nān*, negative concord and constituent *nā* |
| 501 | 513 | 5 | Indefinite *ān*, *hwā/hwæt*, distributive *gehwā/gehwæt*, impersonal *man*, singular distribution and the plural whole |
| 502 | 514 | 5 | Personal and possessive *uncer*, free choice, paired coordination, proportion and degrees of *swīðe* |
| 503 | 515 | 3 | Preference with *swīðor … ðonne*, substantival *micel* and *māre*, exact equality of amount |
| 517 | 529 | 1 | Making equal, predicate agreement and the dative standard |

The quantity reference on index p. 954 lands at *māre*, immediately below *micel*. The following equative illustrates *micel* as an amount. The three paragraphs are together on p. 503. The links from **Double negatives** and **Distributives** on p. 947 reach **Negation** on p. 950 and **Pronouns** and **Quantity** on p. 954 respectively. **Free-choice clauses** on p. 948 reaches **Relative clauses** on p. 955.

## Contents, bookmarks and boundaries

I ran `scripts/inspect_book_pdf.lua` on each file and checked PDF text at the link and bookmark coordinates. All 1,066 learner and 19 key links resolve. The 279 learner and 19 key contents entries match their printed titles, page numbers and bookmarks. All 45 learner and 119 key Unit 15 bookmarks reach their headings. The key's 105 individual task bookmarks follow the exercise order in both masters.

The Roman and Arabic page labels run in sequence. Learner contents p. x lists the unit and all nine sections. The unit occupies printed pp. 489–551 (physical 501–563), followed by a blank verso and Unit 16 on p. 553. Key contents p. iii directs the reader to p. 345. The key follows a blank verso and occupies pp. 345–374 (physical 349–378), with Unit 16 on p. 375. The dictionaries occupy learner pp. 785–842 and 843–942. The grammatical index follows on pp. 943–959 (physical 955–971).

I compared all 501 numeric index references with the generated TeX, compiled labels and PDF links in order. The 202 cross-references occupy 286 link rectangles, including wrapped text. Their captions and heading destinations agree. I verified the 150 dpi image hashes and visually inspected both volumes' front matter, Unit 15 boundaries, the eight indexed lesson pages, dictionary boundaries and all seventeen index pages. Folios, headings, column breaks and Old English letters are clear. The visual review here covers navigation and these destinations. Separate reviews cover the remaining lesson and dictionary pages.
