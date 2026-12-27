# Alfred’s prayer · Navigation review

**Pass for both assembled volumes.** I ran `scripts/inspect_book_pdf.lua` independently on both candidates and both prior PDFs. The prior PDFs retained in `typesetting/full-book/` and the three reports saved in `build/prayer-2026-12/` (`checks.json`, `pagination.json` and `index-locations.json`) match their counterparts at `616d5bc` byte for byte. The following candidates in `typesetting/full-book/build/` match the current checks, pagination and navigation reports.

| Candidate | Pages | Internal links | Bookmarks | Named destinations | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `book.pdf` | 967 | 1,067 | 1,532 | 2,962 | `582da6423e6242814444229fcd00b4eb228803afa00aa1c8e161808dca3f79b5` |
| `answer-key.pdf` | 488 | 19 | 565 | 1,057 | `eafe1dcfd41efd4dacd7d9da5e2f9ba4fc476f84250b4af701e10eca3346114e` |

All 41 component ranges and all page labels are unchanged. I compared the full link records, including rectangles and targets. They match the prior PDFs exactly. The 280 learner and 19 key contents links agree with the printed titles, numbers and resolved pages. The bookmarks retain their names, hierarchy and pages. Both volumes have zero unresolved targets.

## Unit 15

The learner contents on p. x link to the unit and nine sections on pp. 489–551 (physical 501–563). The key contents on p. iii link to the unit on pp. 345–374 (physical 349–378). I matched the 45 learner and 119 key bookmarks to the unit headings in the PDFs.

* The learner bookmark for the prayer opens p. 546 (physical 558) at the heading above the vocabulary, which includes *hiera*. The text and R02 have *hiera earnungum* on pp. 549 and 550. The dictionary entry on p. 812 (physical 824) points to *hē*.
* In the key the prayer opens on p. 371 and R02 on p. 372. The only bookmark movements in either volume are R03 and R04 on key p. 372 (physical 376). The targets `section*.290` and `section*.291` move down about 2.3 points each with their headings. I verified the coordinates and inspected the page at 150 dpi. R05 remains on p. 373.

## Index and later pages

The semantic index, generated index TeX and index locations match the checkpoint byte for byte. I matched all 369 anchors to the compiled labels and destinations, the 501 numerical links to their printed numbers in order, and the 202 cross-references to their text across 286 link rectangles. All 187 heading destinations agree with the headings. Each of the 23 Unit 15 references agrees with the cited Markdown, TeX and target paragraph on pp. 495–496, 499–503 or 517. I checked *Ǣlc*, *Ǣgðer* and *Swīðor* against 150 dpi images of pp. 501–503 where one extraction method separated the marks. The letters are clear.

The only changes in page-by-page PDF text are on learner pp. 546–550 and 812 and key p. 372. Unit 16 still begins on learner p. 553 and key p. 375. The glossary headings remain on pp. 785 and 843 and the index occupies pp. 939–955. I found no later displacement or broken reference.
