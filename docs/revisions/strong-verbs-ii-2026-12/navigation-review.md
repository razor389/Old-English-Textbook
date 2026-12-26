# Unit 5 navigation review

**Pass after correction.** All 23 printed references into Unit 5 now reach the relevant explanations at 19 distinct destinations. The initial build had 18 destinations. Three entries linked to a section heading one page before the explanation.

| Candidate in `typesetting/full-book/build/` | Pages | SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `cf2be4e800bfb2597ca668f83f8bb0da0a42a8dfa76b3b80f1245a0998158b20` |
| `answer-key.pdf` | 488 | `10cf6dd701c31c12913b53e38ce12d63f48a20d8ad475f8168db05a4de194a05` |

## Corrections verified in the rebuilt learner volume

| Index page | Entry | Previous folio | Verified destination |
| ---: | --- | ---: | --- |
| 947 | Dative, recipient of giving | 123 | 124, the rule for *giefan* |
| 953 | Prefixes, lexical identity and limits of automatic formation | 111 | 112, the paragraph on *gesēon*, *gescieppan* and *geswīcan* |
| 957 | Transitivity and government, intransitive uses | 123 | 124, the posture verbs following *giefan* |

Only the three index pages above changed in the 85 images I compared before and after the corrections. The prefix paragraph has its own destination. The two remaining §1 references still lead to p. 111. The two corrected entries for p. 124 open at the first of the two adjacent paragraphs.

## Scope and evidence

I rendered 85 pages with Ghostscript at 150 dpi, covering the front matter and Unit 5 with its adjoining pages in both volumes and all 17 pages of the grammatical index (physical 955–971, printed 943–959). Compared with `build/strong-verbs-ii-2026-12/combined.json`, the navigation pages that changed were learner v and index pp. 946–948, 953 and 956–958. I visually checked the Unit 5 contents entries on learner v and key iii, the bookmarked headings and all index pages. The running heads and folios are clear. The two columns preserve the hierarchy across breaks, including the continuation of Nouns on p. 951.

I compared PDF text and glyph positions with annotation rectangles, named destinations and outlines in `build/full-book/check/` and the full-book navigation records. All 279 learner and 19 key contents titles and printed folios agree with their links. The 29 learner and 14 key bookmarks for Unit 5 land at the matching headings. Cook I.5 opens on learner p. 126 and key p. 82.

All 501 numeric index links agree with their printed digits and destination pages. I checked the 19 Unit 5 addresses in `book/grammar-index.json` against their TeX lines and all 23 supporting passages in the learner source and rendered pages. Each passage appears at or below its destination on the linked page.

## Final verification after copyediting

I repeated the link, heading and index checks on the PDFs identified above. The navigation and check records match the copies in `build/strong-verbs-ii-2026-12/copyedit/` apart from the PDF hashes. Of the 85 pages rendered again, only key pp. 81, 93 and 94 changed. I inspected all three. The Source notes bookmark still opens at the heading on p. 93, and note 7 begins p. 94. No navigation issues remain.
