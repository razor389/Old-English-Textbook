# Unit 6 navigation review

**Pass.** All 502 numeric index links agree with the printed numbers and their destinations. All 21 Unit 6 targets reach the relevant learner text. I found no broken links or misplaced headings.

| Candidate in `typesetting/full-book/build/` | Pages | SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `c253297b337a0bb4dc90266d68c12903d8daf55d1e24183e9c9d64caf400ccf1` |
| `answer-key.pdf` | 488 | `6a3299932560d7a6eae5d620742e779ba9c56de65e82383c7812fb6413406bfd` |

## Why the index gained one number

The 450 entries, 369 anchors and cross-references retain the groupings in `c2ad677`. The folios changed in 23 entries. On index p. 949, **Imperative, j-present singulars** formerly combined two targets on p. 148. The first now opens on p. 147 at *bide, lige, site*. The second opens on p. 148 at *hęfe, sciepe, swęre*. Both numbers are printed and linked, bringing the total from 501 to 502.

There are 32 printed links into Unit 6. They use 20 distinct destinations because the two adjacent passages on *willan* and *wolde* share p. 143. The single number under **Modal verbs** on p. 950 opens at the first passage. The example and discussion of a past wish follow directly.

## Destination checks

I compared all 21 Unit 6 anchors in `book/grammar-index.json` with their TeX lines, named destinations and 37 supporting quotations. All quotations occur on the correct page at or below the destination. The 12 distinct printed pages cover the following material.

| Learner pages | Targets | Content checked |
| --- | ---: | --- |
| 138–140 | 4 | Preterite-presents, missing forms, *dōn*, *gān* and *willan* including the past *ēode*, and the *bēo* present. The indicative tables beginning on p. 139 continue on p. 140. |
| 142–143 | 8 | Infinitive formation, finite modal and subject, ability, need, permission, desire, *witan* with an object, purpose after *cuman* and retained case government. The companion reference under **Nonfinite forms** reaches participles on p. 176. |
| 144–145 | 3 | Number of addressees, omitted subject and weak commands in Classes I–III. |
| 146–148 | 3 | Strong commands in Classes I–VII, contractions and j-present singulars. |
| 149–150 | 3 | Irregular pairs, the shortened plural, object cases, negative commands and quoted speech. |

## Contents, links and page proofs

I checked the PDF hashes against `typesetting/full-book/checks.json` and `navigation.json`. I compared PDF glyph positions with the link rectangles, named destinations, bookmarks and page labels recorded in `build/full-book/check/`. The 279 learner and 19 key contents titles and printed folios agree with their links. The 32 learner and nine key bookmarks for Unit 6 open at matching headings, starting on learner p. 137 and key p. 95. All 1,067 learner and 19 key links resolve. The 202 index cross-references use 286 link rectangles, including wrapped lines. Their visible headings agree with their destinations.

I rendered 91 pages independently with Ghostscript at 150 dpi in `build/irregular-verbs-2026-12/nav/`. I visually inspected the contents on learner iii–xii and key iii, the Unit 6 openings and learner target pages, and all 17 index pages (physical 955–971, printed 943–959). Compared with the frozen `combined.json`, the changed navigation pages were learner vi and index pp. 946, 949, 950 and 957. The folios, running heads, columns and entry continuations remain legible across breaks.
