# Combined volume review

26 December 2026 · oec-d9rd · **Pass with one minor spacing observation**

I inspected all 66 changed body pages at 150 dpi. The scope follows `changed_components` in `build/practice-2026-12/pagechanges.json`. Physical pages count from 1 in each PDF. Folios are the numbers printed on the pages.

| Volume | Unit | Physical pages | Folios | Count |
| --- | --- | --- | --- | ---: |
| Learner | 2 | 49–63, 65, 67–68 | 37–51, 53, 55–56 | 18 |
| Learner | 3 | 69–70, 72–93, 95–97 | 57–58, 60–81, 83–85 | 27 |
| Answer key | 2 | 23–30, 33 | 19–26, 29 | 9 |
| Answer key | 3 | 38, 40–42, 49–56 | 34, 36–38, 45–52 | 12 |

Every visible folio matches `typesetting/full-book/pagination.json`. The running heads identify the correct unit and volume. The vocabulary and principal parts tables continue with column headings on learner folios 47 and 48. A7 and A8 face one another on 64–65. P5 follows the comparison model on 70. Cook I.4 precedes the readings in both volumes, with items 1–17 in order. The four correction marks in X2 on 85 are visible, and the key on 52 distinguishes *lǣssa* from *lǣsse*.

Table rules sit close to the following explanations on key folios 21, 23 and 34. Allow a little more space in a future typesetting pass. The letters and length marks remain legible. I found no clipped text, missing glyphs, displaced headings or obscured folios. Checks included *ð*, *æ*, *ǣ*, *ę* and vowel length marks in prose, tables and bold answers.

I verified the PDF hashes against both pagination and `build/full-book/raster/combined.json`, and all 66 page image hashes against the latter. This review covers the changed body pages only. Navigation and independent linguistic checks are separate.

| PDF | SHA-256 |
| --- | --- |
| `typesetting/full-book/build/book.pdf` | `7131a2ace01eab1eec63606a23f7a9adc95b3136d5d89d878003f050be91dd78` |
| `typesetting/full-book/build/answer-key.pdf` | `90a451aa138d7bfec29fe84bd9e7ebe93031c7680f4d5379cd37bc65d3619ece` |
