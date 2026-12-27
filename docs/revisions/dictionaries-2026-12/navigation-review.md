# Dictionary revision · Navigation review

**Pass for both assembled volumes.** I hashed the candidates in `typesetting/full-book/build/` and independently ran `scripts/inspect_book_pdf.lua` on both and on the PDFs extracted from `fba29ff`. The candidates match `checks.json`, `pagination.json` and `navigation.json`. The saved checks, index locations and pagination under `build/dictionaries-2026-12/` match the checkpoint byte for byte.

| Candidate | Pages | Internal links | Bookmarks | Named destinations | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `book.pdf` | 967 | 1,067 | 1,532 | 2,962 | `b59fbf33b828d83bd1501f35f502f63a5c70d6a356f1daccc4eee3540cbee2ee` |
| `answer-key.pdf` | 488 | 19 | 565 | 1,057 | `15f7a08f2ac534bdf48f20f05a9e4dd65e3e6c49fce445eaaf6b0bbca3c0d9a1` |

All links and bookmarks resolve to the stated pages and coordinates. The Roman and Arabic page labels agree with pagination. I matched the 280 learner and 19 key contents titles and printed numbers to the PDF text at each link. Only the index number changed, from 943 to 939. All bookmark titles, hierarchy and target names survive. In the learner book 51 bookmarks changed position, 22 in Unit 13, six in the first dictionary, 22 in the second and one at the index. The key retains every bookmark position.

## Unit 13 and VII.22.2

Learner contents p. ix leads to the unit and all fourteen sections on pp. 403–453 (physical 415–465). Key contents p. iii leads to pp. 293–322 (physical 297–326). I checked the headings at all 192 learner and 11 key bookmarks in the unit. Both masters keep the 90 task IDs in the same order. All 52 Cook item bookmarks match the numbered models in sequence.

* Section 10 opens on learner p. 437. **Cook VII.22.2** (`section*.905`) opens on p. 438 (physical 450) at the prompt and help. The final item, 22.15, now fits on p. 438 and its bookmark follows it. Exercise 23 starts on p. 439.
* The key’s **Cook Group VII. Exercise 22** bookmark (`section*.160`) opens on p. 301 (physical 305). In *Æðelðrȳð wæs Ēastęngla cyninges dohtor*, *Ēastęngla* depends on *cyninges*, which depends on nominative *dohtor*. Both dictionaries show *Ēastęngle* and supplied *Ēastęngla* on learner pp. 798 and 869 (physical 810 and 881).
* The dependent genitive link on index p. 944 opens Unit 10 p. 275. The kinship entry on p. 947 prints 411 and 414. The first reference opens the *mōdor* table directly above *dohtor* on p. 411. The Table 3 bookmark leads straight to *dohtor*. Table 12 on p. 414 gives *brōðor*.

## Dictionaries and index

The glossary links on p. xii lead to pp. 785 and 843, and their **Entries** links to pp. 786 and 844. I checked all 26 Old English and 27 English dictionary bookmarks against the headings at their coordinates. **Quoted errors and reconstructions** remains on p. 842. The English dictionary now takes 96 pages. The compiled `end-glossary-english` label and final **Æ** bookmark both resolve to `section*.1779` on p. 938 (physical 950). The final entry is *Æthelwulf*. The next page is the index on p. 939 (physical 951), reached by the contents link and bookmark at `section*.1780`. The final index folio is 955 (physical 967). Only `page.956` through `page.959` disappeared from the named destinations.

The semantic index, `index-locations.json` and generated index TeX match the checkpoint byte for byte. All 17 index pages retain their text apart from folios. I checked the 501 numerical links against their printed numbers, targets and TeX order. I matched 202 cross-references across 286 rectangles to their captions and verified all 187 heading positions. All 369 anchors agree with the compiled labels. Unit 13 has 16 printed references for 17 anchors including the two kinship tables sharing p. 411. I checked each against the source line, supporting quotation, TeX and destination. All link rectangles and target coordinates agree after allowing for the four-page shift.

The text and folios of all 235 Unit 13 and dictionary pages match the four standalone PDFs after allowing for running heads, folio offsets and extraction spacing. I inspected 150 dpi renders of learner physical pp. 9, 12, 287, 415–420, 423, 426, 449–451, 797–798, 810, 854–856, 881, 949–951, 956, 959, 967 and key pp. 3, 297, 305. The headings, special letters and transitions are clear. I found no broken link or wrong reference.
