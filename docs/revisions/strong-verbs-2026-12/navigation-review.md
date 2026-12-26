# Unit 4 navigation review

**Pass.** Both volumes open at the advertised Unit 4 headings. All 24 printed index references into the unit reach the expected explanations at 13 distinct destinations.

| Candidate in `typesetting/full-book/build/` | Pages | SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `b0427c9191fb7151ae2a42204f65f9ca949fcb8d567ccb76c16cfaa4525a34d1` |
| `answer-key.pdf` | 488 | `8d578406ae9bc9cf6a6385e31295b0bb15d1cbfdcf0ef8fe1ba172043e390ee4` |

## Printed pages

I rendered the front matter, Unit 4 and its adjoining pages in both volumes and the entire grammatical index with Ghostscript at 150 dpi. All 77 images matched the new combined raster manifest. Compared with the frozen `build/strong-verbs-2026-12/combined.json`, only learner v and index pp. 943, 946, 947, 950, 953, 956 and 957 changed among the navigation pages.

I visually inspected learner v, key iii, all 17 index pages (physical 955–971, printed 943–959), the learner section and index destinations and the opening of the key on p. 55. The contents leaders, running heads and folios are clear. The two-column index preserves its hierarchy across breaks, including the continuation of Nouns on p. 951.

## Link and heading checks

I compared PDF text and Ghostscript glyph positions with the annotation rectangles, named destinations and outlines in `build/full-book/check/` and the full-book navigation and index records. All 279 learner and 19 key contents titles and folios agree with their links. All 28 learner and 13 key Unit 4 bookmarks open at the matching headings. The revised §8, “Practice in sentences,” opens on p. 104, below the discussion of *weorðan*.

All 501 numeric index links match the printed digits and destination pages. I checked the 13 Unit 4 addresses in `book/grammar-index.json` against their TeX lines, all 28 supporting quotations and the rendered text.

| Learner folios | Destination checks |
| --- | --- |
| 89–90 | Principal parts and tense, endings and stem alternations |
| 91–93, 95 | Classes I and II and the separate contracted patterns of *wrēon* and *tēon* |
| 96, 98, 100 | Class III and metathesis, *findan* and the two recognition paradigms |
| 102–104 | Syllable weight in *scip*, ordinary objects and intransitive uses, the separate dative paragraph for *helpan* and predicate agreement with *weorðan* |

At high magnification, readers following “strong and weak formation” from p. 958 may need to look just above §1 on p. 89. The comparison opens the unit, and five references share the §1 destination on that page.
