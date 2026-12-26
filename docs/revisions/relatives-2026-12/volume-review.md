# Unit 8 in the assembled volumes

**Pass · oec-ky4d · 26 December 2026.** I rendered both PDFs directly with `rungs` at 150 dpi and visually inspected all 53 Unit 8 pages and six adjoining pages. The final SHA-256 digests agree with `typesetting/full-book/checks.json` and `pagination.json`.

| Final PDF in `typesetting/full-book/build/` | Physical pages | Printed folios | Unit pages | Verified SHA-256 |
| --- | --- | --- | ---: | --- |
| `book.pdf` | 215–243 | 203–231 | 29 | `37a1159e4cdf08a9099f99c81e578ed225bee6c40e7362b68b9deaa6adfb9d33` |
| `answer-key.pdf` | 157–180 | 153–176 | 24 | `a4fea9a20d9d3b17c563e48e54a49e03becc8e04e15abb17cf282af12e3f2e95` |

Before the index revision, the learner SHA-256 was `15b24e60f4a7bf16f26bc1eb6325ec14ed1cab46119a6be39aa491fc33e61e77`. The key had the same digest as above. Both matched `build/relatives-2026-12/pre-index-checks.json`. My proofs matched all 59 corresponding image hashes in `pre-index-combined.json`. I independently rendered learner physical 213–245 again after the revision. All 29 Unit 8 pages and four boundary images were byte-identical to the first proofs, including the revised index destination on printed p. 214.

I verified the Markdown, TeX, standalone PDF and 53 standalone image hashes against `ch08-check.json`, which covers 619 prose blocks and 781 visible table cells. The assembled text matched the standalone text on every page apart from the folio. Direct renders differed only at the outer foot where the new folio appears. Page labels and printed numbers agree throughout. I found no clipped or overlapping type, missing characters, interrupted tables or detached exercise labels.

Both volumes have all 66 exercise identifiers in assignment order. The 17 Cook prompts preserve the parenthetical hints, *gesęte*, bracketed *[in]* and the capital in “Bless” in I.8.16. The distinction between *scīnen* and *scinen* is clear in the table on learner p. 218 and the I.8.15 answer on key p. 169. The same key page prints the direct command and second-person *gescēope* in the next two answers.

The 62-word ship dialogue on p. 225 and the four turns between teacher and merchant on p. 226 agree with the course texts. The 72-word excerpt ends at *unēaðe cwic ætberstende*. The twelve local helps and fifteen original notes remain separate. Cook’s p. 129 note 5 continues without loss across learner pp. 228–229. D4 and R3 on key pp. 171 and 173 correctly distinguish accusative *ðā* in *ðā ðe ðū gesāwe* from the subject of *ne bēoð ācęnnede*. Xpdf adds spaces after *ǣ* and extracts a soft hyphen in *fruit-bearing*. The printed words, including *hwǣm*, *sǣlice dǣlas* and *tōgelǣde*, are intact.

Unit 7 ends on learner physical 213 and key 156. Learner 214 and 244 are the expected blank versos. Unit 9 opens on learner 245 and key 181. The four adjoining pages with text also match their standalone editions after folio replacement.
