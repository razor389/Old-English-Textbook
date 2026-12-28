# Navigation in the A4 volumes

Independent review for `oec-z3cl`, 2026-12-27. **Pass after correction of the Unit 2 index destination.**

## Pages, contents and bookmarks

| Volume | Physical pages | Printed labels | Contents links | Bookmarks | Named destinations | Internal links |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| Learner | 615 | i–x, 1–605 | 280 | 1,532 | 2,611 | 1,051 |
| Answer key | 284 | i–iv, 1–280 | 19 | 565 | 853 | 19 |

I extracted the PDF outlines, page labels, destinations and link rectangles with the Lua inspector. I compared them with the component map, pagination, navigation and index records. I used Ghostscript text coordinates to check the linked wording, printed folios and text at each destination. The checks covered the column containing each heading where two headings share a baseline. The 41 components start on rectos. Their ranges, the 22 intervening blank pages, the front matter and the grammatical index account for all 899 pages. No link targets a blank page or remains unresolved.

I read all nine contents pages and eleven index pages in the 150 dpi combined images. The learner contents span iii–x and the key contents fit on iii. The Unit 17 entry closes viii with its page number, and its section list starts on the facing ix. Learner p. x leads to both glossaries on pp. 501 and 537 and the grammatical index on p. 595. The two-column index runs through p. 605. I found no clipping or collision in the headings, spelling marks, leaders, folios or cross-references.

## Why the reference total changed

I compared all 450 entries with the index locations at `99f565b`. The same 506 assignments use the same 370 anchors. Each entry prints one number per distinct page and links it to the first assigned anchor on that page. Six entries now need one fewer number and two need one more. The remaining 442 keep their previous counts. This accounts for the change from 501 to 497.

| Topic | Previous pages | A4 pages |
| --- | --- | --- |
| Accusative actor of an infinitive | 236 | 146, 147 |
| Instrumental adjective and demonstrative forms | 59, 77, 78 | 38, 51 |
| Kinship nouns *mōdor*, *dohtor* and *brōðor* | 411, 414 | 260, 261, 262 |
| Vowel alternation in *bæð*, *geat* and *sīðfæt* | 323, 324 | 202 |
| Strong subjunctives | 166, 167 | 103 |
| Weak subjunctives | 164, 165 | 102 |
| Umlaut in nouns and derivation | 776, 777 | 495 |
| Preterite-present *unnan* and the substitute command | 296, 297 | 187 |

I matched every printed number to its annotation and destination in index order. The 497 numeric links use 363 distinct anchors. The other seven share pages with earlier anchors. I checked the opening text, heading or table at all 370 destinations and matched the 545 supporting quotations to the recorded master lines. The 202 *see* and *see also* references use 274 annotation rectangles after line wrapping, bringing the index total to 771 links. The link text agrees with the referenced topics. All 112 substantive headings have destinations in the correct column.

## Specific targets

- On index p. 600, “plural agreement of ðīestru, 12” reaches `bk-ch01-learner-9d6f6c81a226` at `section*.28` on physical p. 22. I checked the rule at the foot of printed p. 12 and the paradigm at the top of facing p. 13. The separate §7 link on p. 12 still goes to “Individual paradigms” at `section*.27`.
- The first assembly put `section*.63` below the last line on p. 25. The list item itself begins on p. 26. The corrected index on printed p. 597 now gives **26, 57** for present dental combinations and simplification. I inspected a fresh 150 dpi render of physical p. 607 and checked both changed destinations against the corrected PDF. `section*.63` reaches the first words of the dental rule and `section*.64` reaches the *rw/lw* rule farther down on physical p. 36. Only these two named destinations changed. All bookmark targets and page labels stayed fixed.

In the final combined render, only learner physical p. 607 changed among the 899 page hashes. Its PNG is byte-identical to the 150 dpi replacement I inspected. The final `build/full-book/raster/a4/combined.json` has SHA-256 `5e32be1c6a728828e9db57f90d0a932f857b6d7154dd0d06663e9cf6e0ff21ed`.

## Final identities

Paths are relative to `typesetting/full-book`.

| File | SHA-256 |
| --- | --- |
| `build/book.pdf` | `d9ad44e4bff0b0e77da8f9d52b32fa14642d567b4ae9a665a374f825fb687d36` |
| `build/answer-key.pdf` | `c63af08a5ee6efa1fc32f2168e3202c1c91642ef613bf19eca1c9fc9badeb28e` |
| `pagination.json` | `406919af1ed1b2d560da40122136de0cdeec661be92e81abe46debd26f892b5c` |
| `navigation.json` | `e219557691d9c4b49eab59624d80b50b66f3a94749408455f9dc3e6bfef72159` |
| `checks.json` | `91bf7a81c66197c71534bc56f3c27f71f2587770688135d1d6ae03a7041f9093` |
| `index-locations.json` | `678c24124f3c053c45609bf8a9510490fa2b85cf7a766e994fe2bf92f538119d` |
