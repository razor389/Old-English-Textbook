# Unit 14 navigation and index review

**Pass for both volumes.** The SHA-256 values calculated from the two PDFs agree with `typesetting/full-book/checks.json` and `navigation.json`.

| File in `typesetting/full-book/build/` | Pages | SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `91884b63fea34a1d3956cf98347e4735d52d52874f473365ec7c26f0a73fbc34` |
| `answer-key.pdf` | 488 | `08db33cf8d17c82babba3636d4a062ec4c28eb2d46a98e352990bb4017b186a1` |

## Destinations

I matched all 15 Unit 14 bindings in `book/grammar-index.json` to the learner master and chapter TeX, then checked the compiled labels, destination coordinates, printed text and folios. The 16 numeric links reach six lesson pages. On index p. 959 the agent noun and noun suffix entries correctly share the first paragraph on p. 456. The other links to that page land on separate explanations.

| Learner page | Anchors | Links | Material at the destinations |
| --- | ---: | ---: | --- |
| 455 | 3 | 3 | Derivation and inflection, the final member of compounds, and whole-word meanings |
| 456 | 4 | 5 | Noun suffixes including *-end*, doubling in *-nes*, adjective *-lic*, and adverbial *-e* and *-lice* |
| 457 | 3 | 3 | Prefixes and their limits, lexical and participial *ge-*, and substantival adjectives beside the noun *gōd* |
| 460 | 1 | 1 | Syncope in *wuldor*, including the plural reference limit |
| 470 | 1 | 1 | Why the base verb alone cannot predict a prefixed verb’s government |
| 471 | 3 | 3 | Accusative reflexive with *gebiddan*, datives with *onfōn* and *gemiltsian*, and the reflexive beneficiary of *tilian* |

## Integrated checks

I ran `scripts/inspect_book_pdf.lua` on both files and examined the PDF text at the link and bookmark coordinates. All 1,066 learner and 19 key links resolve. The 279 learner and 19 key contents lines agree with the titles, bookmarks and page labels. All 104 learner and eight key Unit 14 bookmarks lead to their headings. Roman front matter and Arabic body labels run in sequence in both files.

I rechecked the regenerated 102,673-byte `grammar-index.tex` after assembly had temporarily left a first-pass placeholder. Its 501 numeric links match the PDF in order, printed number and destination. The 202 cross-references occupy 286 link rectangles because of line wrapping. Their heading sequence agrees, including the routes to **Word formation** on p. 959. No unresolved index issue remains.

I visually inspected fresh 150 dpi proofs of learner i–xii, key i–iv, the Unit 14 boundaries in both volumes, all six indexed lesson pages and all 17 index pages (physical 955–971, printed 943–959). This includes all five changed navigation pages. Learner ix–x list the unit and all eleven sections. Physical 959, 960 and 967 carry the updated dative, government and reflexive references on printed pp. 947, 948 and 955. Headings, column breaks, folios and Old English characters are clear.

The learner unit occupies pp. 455–488 between a blank verso and Unit 15 on p. 489. The key occupies pp. 323–343, followed by a blank verso and Unit 15 on p. 345. Visual inspection here covers navigation, boundaries and indexed destinations. The separate unit and dictionary reviews cover the other changed body pages.
