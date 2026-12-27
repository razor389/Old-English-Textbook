# Unit 13 navigation and index review

**First proof.** I calculated both SHA-256 values from the files and matched them to `typesetting/full-book/checks.json` and `typesetting/full-book/navigation.json`. The final hashes after the key corrections appear below.

| PDF in `typesetting/full-book/build/` | Pages | SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `8b311ed9e75259fba36c11b0085bcbdce1aed285ab451da03a16faa39654d93a` |
| `answer-key.pdf` | 488 | `665ba4820600be4568514f6d1523429ea52cf9b7057af066738f50423ed66520` |

## Unit 13 destinations

All 17 anchors match the lesson and resolve on eight printed pages. There are 16 printed links under 15 subheadings. On index p. 951 the kinship entry gives 411 once for two tables on the same page. The link reaches Table 2, with Table 3 directly below. The separate Table 3 destination also resolves. The second number, 414, reaches Table 12.

| Learner page | Anchors | Destination text or tables |
| --- | ---: | --- |
| 403 | 1 | The fronted accusative object in Example 2 |
| 404 | 2 | Counting constituents in main clauses and locating late dependent verbs |
| 405 | 2 | A subject pronoun after an opening phrase and a *fram* phrase after the dependent verb |
| 406 | 2 | Pronoun agreement and case, then the ambiguous *hē* |
| 407 | 3 | Shared subject, agreement of the omitted verb, speaker and addressee |
| 408 | 2 | Finding clause boundaries and the supplied analysis of the two fronted objects |
| 411 | 2 | Tables 2–3, *mōdor* and *dohtor* |
| 414 | 3 | Tables 12–14, *brōðor*, *frēond* and *burg* |

I checked the lines and quotations in `book/grammar-index.json` against `chapters/ch13/student.md` and `typesetting/ch13/chapter-13.tex`, then compared the compiled labels, index locations and PDF destination coordinates with the printed text. The six Unit 13 numbers under **Word order** on p. 959 reach six separate paragraphs, including the two on p. 404 and the two on p. 405.

## Navigation and visual checks

I ran `scripts/inspect_book_pdf.lua` on both candidates. All 1,066 learner and 19 key links resolve. The 279 learner and 19 key contents labels agree with their bookmarks and destinations. I checked the heading text at all 192 learner and 11 key Unit 13 bookmarks. The index has 501 numeric links, all matching their printed numbers and destination folios, and 286 link rectangles for 202 cross-references.

I inspected fresh 150 dpi proofs of learner i–xii, key i–iv, the Unit 13 boundaries in both books, all eight indexed lesson pages and all 17 index pages (physical 955–971, printed 943–959). Learner ix lists the unit and its 14 sections, including Cook VII.22–25 on p. 437 and the two readings on pp. 444–445. Unit 13 runs from pp. 403–453, followed by a blank verso and Unit 14 on p. 455. The key runs from pp. 293–322, with Unit 14 starting on p. 323.

I compared equivalent 150 dpi proof hashes with the frozen pre-revision manifest. Changes in the contents and index are confined to learner ix and printed pp. 950, 951 and 959. Headings, column breaks, folios and Old English characters are legible. No navigation defect remains in the reviewed pages.

## Final verification after the key corrections

**Pass for both recompiled volumes.** The SHA-256 values calculated from the current PDFs match both `checks.json` and `navigation.json`.

| PDF in `typesetting/full-book/build/` | Pages | Final SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `0d40f68397fb9a818a8744e9298306b7282da97fae96aaa45593625748866ce2` |
| `answer-key.pdf` | 488 | `16950c71fc745c717639332cc2e6253ec7475e8109635e6ee1896053f9b2ddba` |

I reran the PDF inspector and compared all links, named destinations, outlines, page labels and page records with the first proof. They are identical in both volumes. The contents, Unit 13 bookmarks and 501 index numbers still match their targets. All 17 Unit 13 anchors retain their locations.

I compared the extracted text and coordinates on 83 learner and 36 key pages covering the front matter, Unit 13 and its boundaries, and the index. The only changes were on physical key pages 312 and 321 (printed 308 and 317). The coordinator checks the final raster comparison separately.
