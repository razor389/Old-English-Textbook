# Unit 12 glossary review

**Pass for both standalone print candidates.** The only textual changes are *Rōmane* to *Romane* and *Rōmanisc* to *Romanisc* in each direction. All 1,594 Old English and 2,054 English entry identifiers remain unique and in their prior order.

| File | SHA-256 |
| --- | --- |
| `glossaries/old-english.md` | `f9691d719027a250cb4d4c27506ffcc6b80bd4aeb176e4469deec5e3f59cee18` |
| `typesetting/glossaries/build/old-english.pdf` | `faddce6eda6b820baef2d4cb83045006dc430e1b4835658987447b4f815cc6b3` |
| `glossaries/english.md` | `f0eb3fec1d3572ab65660361c23a55468311086da1c0e748d82c999ef869d63e` |
| `typesetting/glossaries/build/english.pdf` | `f27854c4355446b56a9732846c8fbfce10bfc00b11a516825fbd940b5a19da3f` |

I matched both prior and both candidate PDF hashes to `build/reports-2026-12/glossary-diff.json`. I checked all 158 candidate PNG hashes against its manifest and compared each with the corresponding prior image. The other 57 of 58 Old English pages and 99 of 100 English pages were byte-identical. I inspected the two changed pages and their predecessors at full size at 150 dpi. I also compared the two complete Markdown masters and the text extracted from every PDF page with the saved editions in `seed/glossaries/`. Applying only the two substitutions above reproduces each candidate’s text exactly.

- Old English–English p. 41 retains *rōd, Romane, Romanisc, Rome, rōwan*. The ethnonym and adjective remain distinct from the place name.
- English–Old English p. 73 retains *road, Roman, Romans, Rome, roof*. “Roman” points to *Romanisc* and “Romans” to *Romane*. The column breaks, headings, neighboring macrons and folios remain clear on both pages.

I checked Cook’s *First Book*, second edition (1895), vocabulary p. 310, left column (one-based PDF 326), and Reader VI pp. 144 and 146 (PDF 160 and 162). Cook prints *Romane* at the start of the account and divides *Roma-* and *nisca* across prose lines 7–8 of p. 146. The glossaries follow the unmarked vowels of Cook’s headwords. This spelling makes no independent claim about vowel length. The review covers the printed dictionaries. Form lookup is a separate check.
