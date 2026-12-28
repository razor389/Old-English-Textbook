# A4 pronunciation, Units 1–6 and sound history

Independent review for `oec-z3cl`, 2026-12-27. **Pass** for 15 standalone proofs, 104 learner pages and 71 key pages. All page numbers below refer to the individual PDFs.

## Checks

I rendered every page from `build/a4/components` at 150 dpi with `rungs` into `build/a4-early/components`. I inspected all 175 pages on 26 contact sheets and checked selected tables, page turns, Old English letters and marks at native resolution. The 15 openers have clear head margins. The other 160 pages have mirrored running heads and outer folios. Pixel checks reported no flags or non-grey pixels. The PDF hashes, page counts and common layout matched the compile records, which list no warnings.

I compared raw UTF-8 text from `pdftotext` with the previous PDFs in `build/a4/base`. All 15 matched after excluding whitespace, running heads, folios, generated continuation notices and repeated table headers. Linguistic review and volume assembly are separate.

## Page flow

- The pronunciation exercises and key remain in sequence. Unit 1 shows *ðīestru* clearly in the paradigm on learner p. 5 and in the right column of key p. 4. I.3.5 keeps both forms of the genitive together on key p. 6.
- Unit 2 learner pp. 7–8 mark the continuation and repeat the column headings for the final *nabban* row.
- Unit 3 learner §5 now opens p. 6 with its introduction and the *ðing* and *lēoht* table. I rechecked pp. 5–6. All 173 other page images matched the preceding pass by SHA-256.
- Unit 4 key p. 10 keeps the shipwreck heading with R1. Unit 5 learner pp. 3 and 5 begin with superscript notes facing their tables. Unit 6 keeps the commands and infinitives distinct and the help for the fisherman reading in order.
- Some bracketed citations wrap alone, including Unit 5 key p. 2 F2 and F4. They remain directly below the relevant answers in the same column.
- The three examples of fronting and restoration now share a single table on sound history p. 2.

I found no remaining detached headings, clipped text or ambiguous breaks in the task sequence.

## Checked PDFs

| Component | Pages | SHA-256 |
| --- | ---: | --- |
| `pronunciation/learner` | 7 | `57b087a6175b4835cb177fc67c33669e72960d3527f514d4679438aea6b76b9a` |
| `pronunciation/key` | 3 | `fdbc29e8a00bf0701972a8d181714f90fd42b087b0d9411a1965c5ca9cc86468` |
| `ch01/learner` | 14 | `c368d2a99664d5eb0163671d6cf70324b2ae0be986a5168bec283c26e889dc65` |
| `ch01/key` | 9 | `e8630466fa0f687c42d2f6ddf1a50a5c02ef633be98bad31d794d9f15719270d` |
| `ch02/learner` | 13 | `f362f2688e1f61ab1c968fa6ce519f2e65309d8c17dac8902ef2cf7946ffa2b9` |
| `ch02/key` | 9 | `2253b604eaa49f713daa1c87b752f8327f1133be30f9443803b8a793c2f5bf29` |
| `ch03/learner` | 20 | `8758fe4102daac54d58e48b130b916a62d279fc15a49d0a3297c4d1d31f23ed4` |
| `ch03/key` | 13 | `bf0f57450e502eae7ca18d57e17f37a0dbb5d75a5c1f38d5283043c524d0a986` |
| `ch04/learner` | 13 | `ae54d14193e0db5b8b052cc27d936382a22bd1fb37ed7d377d0e260fa20ffcf6` |
| `ch04/key` | 12 | `36eec1f4310af4d0e7bd4a69c2d3a7e74452711c3c13ea3f7f8a2c24121d4e37` |
| `ch05/learner` | 15 | `c1cd3ee061b30809c5253987b07ed6e3b01345e3df5982c336028cf676af0709` |
| `ch05/key` | 12 | `82eb4cbc3b1b31fcd8cecdab7696f8c90c84d0567338fc67e2c3d0d50cdfac65` |
| `ch06/learner` | 14 | `6232013ee3f38fbc924fbc78afd49c53119fcb1c8f6673582eecc68bab6a831a` |
| `ch06/key` | 13 | `baf48ba033a8c37bd82629f54d70aea09e0a1ce0fa3aedfcc85851b77b3cd3e3` |
| `sound-history/learner` | 8 | `d7acc3d20cd9fb89da62712005cd72621f9b12dfd4460a190408d3809bdfc09a` |
