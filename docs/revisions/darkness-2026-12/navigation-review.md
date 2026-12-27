# Unit 1 navigation in the combined volumes · oec-ravz

27 December 2026 · **Pass after the index correction.**

I extracted the outline tree, destinations, labels and link rectangles directly from the candidate PDFs with the project’s Lua PDF inspector. I used Xpdf for page text and Ghostscript for rendered text coordinates and independent 150 dpi images. I compared these with the standalone chapter and key, the new volume checks and the prior `pagination.json`, `checks.json` and `index-locations.json` under `build/darkness-2026-12`.

## Navigation

| Volume | Total pages | Front labels | Unit 1 physical | Unit 1 printed | Unit 1 contents links | Unit 1 bookmarks |
| --- | ---: | --- | --- | --- | ---: | ---: |
| Learner | 967 | i–xii | 25–47 | 13–35 | 19 | 25 |
| Key | 488 | i–iv | 9–22 | 5–18 | 1 | 14 |

All page labels, component ranges and intentional blank positions agree with the baseline. The pronunciation guide ends on learner p. 12. The blank physical p. 48 separates the lesson from Unit 2 on printed p. 37. The pronunciation key ends on p. 4 and Unit 2 follows the Unit 1 answers on p. 19.

Both contents pages numbered iii show the correct titles and page numbers. I matched the text inside each Unit 1 link to the destination and its printed folio. I checked all 39 Unit 1 outline titles, depths and positions against the Markdown headings and the first line below each PDF target. The more detailed bookmarks reach the three Cook exercises, the copula and the learner’s supplied help and questions. The Creation sections open on learner p. 30 and key p. 15. Review opens on p. 33 and p. 17 respectively. No internal target failed to resolve.

## Grammatical index

The first assembly retained “plural-only nouns, 17” and the old supporting quotation. The corrected entry on printed p. 947 (physical 959) reads **plural agreement of ðīestru, 18**. I traced its number to `bk-ch01-learner-9d6f6c81a226`, PDF destination `section*.28`, on physical p. 30. The first line at the destination is the new course rule in §7, learner master line 195, directly above the paradigm. The separate entry “irregular case and number patterns, 17” still reaches §7’s opening on physical p. 29.

I checked all 40 index links into Unit 1 against the printed numbers in their rectangles and the corresponding 17 destinations. The target headings, paragraphs and tables agree with the index topics. All 44 supporting quotations at these anchors match the current master lines. The new destination accounts for the change from 369 to 370 index anchors. Of 501 printed references, this is the only change to the combination of topic, anchor and page. The index still starts on printed p. 939 and has 450 entries.

## Page correspondence

For all 23 learner and 14 key pages, the extracted lines including the running heads agree with the signed chapter PDFs through the last body line. I checked the new folios separately. On every page the first 1,328 raster rows at 150 dpi matched the corresponding standalone proof exactly, excluding the footer.

I visually examined all changed Unit 1 pages in the composite proofs. Physical pages were learner 25, 30, 33–37, 39, 46–47 and key 9, 12, 15–17, 19–22. I also checked both contents pages, the adjacent pronunciation and Unit 2 pages, the learner blank and the two affected index pages. The final renders of these ranges matched the initial assembly by PNG digest except for the corrected index p. 947, which I reinspected with its destination. The black labels, spelling marks, tables, directions, models and citations remain legible. This review covers Unit 1, its navigation and immediate transitions. It does not replace the whole-volume proof review.

## Verified SHA-256

| Candidate or record | SHA-256 |
| --- | --- |
| `typesetting/full-book/build/book.pdf` | `c51c1368fb771b8000c85ffe7ee2c84885da82d71f2da0f08ed816d833fcdcc6` |
| `typesetting/full-book/build/answer-key.pdf` | `5589abe27d03891ed3e12f5f7a388c57928ccbfd57951c3a3e0b839bb5f2a778` |
| `typesetting/full-book/pagination.json` | `2b15f5ad5ede2826cede1f80550428a837a4d665552bacf6b58e7696140acfcc` |
| `typesetting/full-book/checks.json` | `25a0ced32150c3373aedf60a09f8b33221b604f35bb2ce433bb696439506f239` |
| `typesetting/full-book/index-locations.json` | `a7d4275d1bdbf881629d0eddb6b1275f44db1efa524595f5deea79297cfe4744` |
| `typesetting/ch01/build/chapter-01.pdf` | `9b09b68a59f7690ae01fe9f534a3c90b0863af77475a40480c97d9f11becf26f` |
| `typesetting/ch01/build/answer-key.pdf` | `3e6e95dff4adffa63741ec2e0c4f2abfefa8919388bb1ced1e8074db8deda1ad` |
