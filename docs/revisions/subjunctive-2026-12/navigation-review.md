# Unit 7 navigation review

**Pass.** All 39 numerical links into Unit 7 reach the correct passage. They cover 27 targets on 19 learner pages. I found no broken links, stale page references or misplaced headings.

| Candidate in `typesetting/full-book/build/` | Pages | SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `28c25a5cdd996d5ce9806ba78382a25c0b5337c6d97848d3bf5679655479652e` |
| `answer-key.pdf` | 488 | `9915caa5684bffab472298802ded30bbf7a952eefd555171d1318892f317e5c3` |

## Destinations

I checked each Unit 7 anchor in `book/grammar-index.json` against its TeX line, PDF destination and learner page. All 45 supporting quotations match the cited source lines and occur at or below the destination on the same page.

| Learner pages | Targets | Content checked |
| --- | ---: | --- |
| 163–168 | 7 | Wishes, commands and modal meanings, subjunctive stems and endings, two weak and two strong groups, preterite-presents and anomalous verbs |
| 170, 174 | 3 | Genitive with *gīeman*, conditions with *gif* and the independent choice of mood in each clause, preterite forms with present reference |
| 176–179, 181–182 | 8 | Nonfinite forms, prefixes, participial stems and adjective agreement, then the five models *bindende*, *bunden*, *hīered*, *lufod* and *seald* |
| 183–184 | 3 | Passive subject and auxiliary, verbal predicates and adjective agreement, passive commands and wishes |
| 185, 187–188 | 6 | *Eall* and *ǣlc*, the preposition table, the two uses of *ofer*, beneficiary and assigned function, naming, predicate nouns |

The supplied condition link on index p. 956 opens at the explanation of *cōme* and *hulpe* on p. 174. On p. 187 the links from **Dative** and **Prepositions** reach the paragraph on *tō* and a separate beneficiary. **Accusative** and **Object predicates** go to **Naming** just below it, where *ðone mann* and *ūrne gefēran* illustrate the two accusatives. **Agreement** opens at **Predicate nouns** on p. 188.

## Contents and index proofs

I checked both PDF hashes against `typesetting/full-book/checks.json` and `navigation.json`. I compared the visible text at the link rectangles with the page labels, named destinations and bookmarks in the PDF navigation data. The 279 learner and 19 key contents links agree with their titles and folios. All 48 learner and 14 key Unit 7 bookmarks reach the corresponding headings. Unit 7 starts on learner p. 163 and key p. 123. Practice M precedes P in both volumes (learner pp. 175 and 184, key pp. 127 and 129). Unit 8 still starts on pp. 203 and 153 respectively.

All 1,067 learner and 19 key links resolve. All 502 index numbers agree with the printed folios and intended destinations. The 202 cross-references use 286 link rectangles, including wrapped lines, and reach the intended index headings. Compared with `69bcbff`, the index retains its 450 entries, 369 anchors and cross-references. Folios changed in 23 entries, all for Unit 7.

I rendered 107 pages independently with Ghostscript at 150 dpi under `build/subjunctive-2026-12/middle/`. I visually checked learner contents iii–xii, key contents iii, Unit 7 openings, all 19 learner destination pages and all 17 index pages (physical 955–971, printed 943–959). Compared with the frozen raster manifest, the changed navigation pages were learner vi and index pp. 943–944, 946–947, 951–954 and 956–957. Running heads, folios, column breaks and entry continuations remain legible throughout.
