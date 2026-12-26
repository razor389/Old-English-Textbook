# Unit 8 navigation review

**Pass.** All 29 numerical references into Unit 8 reach the intended passages at 19 targets on 13 learner pages. I verified both corrections under **Relative clauses** on index p. 955 and found no outstanding navigation errors. Both final PDF hashes match `typesetting/full-book/checks.json` and `navigation.json`.

| Final candidate in `typesetting/full-book/build/` | Pages | SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `37a1159e4cdf08a9099f99c81e578ed225bee6c40e7362b68b9deaa6adfb9d33` |
| `answer-key.pdf` | 488 | `a4fea9a20d9d3b17c563e48e54a49e03becc8e04e15abb17cf282af12e3f2e95` |

## Destinations

I compared each Unit 8 target in `book/grammar-index.json` with its unique line in `typesetting/ch08/chapter-08.tex`, the supporting lines in `chapters/ch08/student.md`, and the printed passage at the PDF destination.

| Learner pages | Links | Targets | Content checked |
| --- | ---: | ---: | --- |
| 203–205 | 8 | 4 | Direct question order, case and the singular forms of *hwā* and *hwæt*, *hū* and *hwȳ*, interrogative adjectives |
| 207–208 | 2 | 2 | Indefinite quantity and retention of *i* in *ǣnig* |
| 210–213 | 7 | 5 | Strong *ōðer*, weak *ilca*, emphatic and reflexive *self*, reference forms of *gehwā* and *gehwæt* and the instrumentals |
| 214 | 4 | 3 | The three relative constructions, invariant *ðe*, agreement and internal case |
| 216 | 5 | 3 | Possessive relative, person of the verb, the two reading notes |
| 218–219 | 3 | 2 | Count use of *līf* and the cognate accusative, *on* with dative *gewealde* |

Proposal 218 now opens at the start of §5 on p. 214 (line 559), where the reader finds the rule for an inflected relative with or without *ðe*. Proposal 215 still leads to agreement and internal case lower on the page (line 587). On p. 216 the two recognition items share **For reading**. Proposal 222 now cites Cook’s *ðe hine* on line 655, immediately after the case attraction note on line 653. All 30 quotations match their cited lines and occur on the relevant PDF page at or below the destination.

## Contents and index proofs

I compared the printed titles and numbers inside PDF link rectangles with page labels, named destinations and bookmarks. All 279 learner and 19 key contents links agree with their titles and folios. The 67 learner and 11 key Unit 8 bookmarks reach their headings. Learner contents vi ends with §6 on p. 217 and vii resumes with §7 on p. 219. Unit 8 occupies learner pp. 203–231 and key pp. 153–176. Unit 9 begins on pp. 233 and 177 respectively.

All 1,067 learner links and 19 key links resolve. The 502 numerical references match their printed folios and destinations. The 202 cross-references span 286 link rectangles and lead to the expected index headings. Compared with `b5eabad`, the index retains 450 entries, 369 anchors and the same cross-references. Only proposal 218 changed its choice of anchor.

I independently rendered 91 pages at 150 dpi with Ghostscript under `build/relatives-2026-12/navigation-review/`. I visually inspected learner contents iii–xii, key contents iii, the Unit 8 openings, every indexed Unit 8 page and all 17 index pages (physical 955–971, printed 943–959). Compared with the frozen proofs for `b5eabad`, the navigation pages that changed visually were learner vi–vii and index pp. 943, 947 and 954–955. The column breaks, continuations, special letters, running heads and folios remain legible. After the link correction I rendered all 61 learner proof pages again. Each image matched its reviewed proof byte for byte.
