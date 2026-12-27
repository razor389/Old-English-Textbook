# Unit 14 glossary review

**Pass for both standalone dictionaries.** Cook’s *A First Book in Old English*, second edition, prints *geneahhe* in the reading on p. 157, line 5 (one-based PDF 173), and *ge-neahhe* “often, frequently” in the right column of p. 293 (PDF 309). I checked both scans. The adjacent entry *ge-nēa-lǣcan* has a macron. The revised headword and both English lookups correctly use *geneahhe*.

| File | SHA-256 |
| --- | --- |
| `typesetting/glossaries/old-english.pdf` at `8356205` | `39149519b8117b6f5779a983cbd887d577306292eb807a738a6ebd75c6f6244f` |
| `typesetting/glossaries/build/old-english.pdf` | `8a2ccdafbd34a5d485f25146dcdd5f083546f4aedc1f8d1f5eca9fd4f7b862e9` |
| `glossaries/old-english.md` | `164988cb16e20d0a74698a8b3106b88b95a38f1ebf20e622ba6022ca47f6647a` |
| `typesetting/glossaries/english.pdf` at `8356205` | `0493023d1bad957229435aa98075082e9ad3e4e6a77b2b185534425acfed06eb` |
| `typesetting/glossaries/build/english.pdf` | `ccc4a90f10c10feface2c27457abd8f357484c6e7eeb895de7f82acb4de17d04` |
| `glossaries/english.md` | `dfd7af51cebd764501bd03c4360954ec38cacabc03bf1e5383a7ede7966c1463` |

The retained PDFs matched the committed files byte for byte. I rendered both editions at 150 dpi and compared the decoded pixels of all 158 page pairs. I inspected all three changed candidate pages visually at full size. In each case the six differing pixels occupy one horizontal stroke above the second *e* of the former spelling. The columns, running heads, folios and surrounding special characters are intact.

| Direction | Pages in each edition | Pixel-identical | Changed entries |
| --- | ---: | ---: | --- |
| Old English–English | 58 | 57 | p. 22 *geneahhe* |
| English–Old English | 100 | 98 | p. 35 “frequently”, p. 61 “often” |

The only wording change in the Markdown and the extracted PDF text is the corrected spelling in these three places. Both masters are NFC. All 1,594 Old English and 2,054 English entry IDs remain unique and in unchanged order.
