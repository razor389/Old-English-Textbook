# Unit 16 · Standalone dictionary review

**Pass for the three spelling corrections and the new entry for *nē*.** I verified the retained PDFs against `012c8e0`, compared both candidate masters with that revision, then rendered all four volumes with Ghostscript at 150 dpi. All 158 prior PNGs match the accepted Unit 15 candidate images byte for byte. For the final builds I compared decoded pixels across 158 page pairs and inspected all twelve changed candidate pages at full size.

| File | SHA-256 |
| --- | --- |
| `typesetting/glossaries/old-english.pdf` at `012c8e0` | `2e555f8f71554cd5f5f907a348f34759ac7076dbcc8e6348f046a3206b7cc80c` |
| `typesetting/glossaries/build/old-english.pdf` | `a7fc731987277a433321c72a557d25c8accf9dbe440942df9bc90cc1aea8beb1` |
| `glossaries/old-english.md` | `b02c6ce714f8a158083754d29d51baedeef69c6fd550216600eb408fa1ec8e5d` |
| `typesetting/glossaries/english.pdf` at `012c8e0` | `e9dd77709a5470455d5469aaddf974ddddf6cde930b47107aea4021fa5b4de40` |
| `typesetting/glossaries/build/english.pdf` | `2d5d0deac09db5e87e1d2a9799c6e85b7370c0d209e4760124d9c79e43635081` |
| `glossaries/english.md` | `cb272123cdbeebb8959fa24a9e6b77c76a13b401e2979403ae326a57a6762f52` |

| Direction | Page pairs | Identical pages | Changed pages |
| --- | ---: | ---: | --- |
| Old English–English | 58 | 52 | 11, 20, 29, 37–39 |
| English–Old English | 100 | 94 | 4, 59, 65, 69, 72, 87 |

The new entry follows *ne* “not” on Old English p. 37 and “no one” on English p. 59. The macron on *nē* is clear. Reflow in the Old English volume extends through p. 39. The *on* entry continues cleanly across pp. 38–39. Running heads, folios and special characters remain legible. Neither log reports overfull boxes or missing characters.

Both masters remain NFC. All earlier entries retain their IDs and relative order. The additions `OE-ne-conjunction` and `EN-fb14067bfdd0` bring the totals to 1,595 and 2,055 unique IDs. The three spelling replacements and the single insertion in each direction account for the full master changes. I independently compared the ordered PDF body text from Ghostscript's character records, excluding running matter, whitespace and discretionary hyphens and normalizing to NFC. The same changes account for all differences.

## Printed routes

I checked the page images of Cook’s *First Book* (1895, second edition). The first number is the printed page and the second is the one-based PDF page. Reading line counts follow the marginal numbering. Cook’s vocabulary hyphens are omitted in the corresponding course entries.

| Course entry | Cook evidence | Old English page | English pages |
| --- | --- | ---: | --- |
| *cynesetl* | *cyne-setl*, 282a/298 and *cynesetle*, 169.14/185 | 11 | 72 “royal seat”, 87 “throne” |
| *gecwēmlice* | *ge-cwēmlice*, 291a/307 and 169.14/185 | 20 | 4 “agreeably”, 65 “pleasantly” |
| *hrædlice* | 300a/316, 169.4 and 169.10/185, 170.15/186 | 29 | 69 “quickly”, alongside *hraðe* |
| *nē* | 306b/322, *Exercises* 32.5 at 18/26 and “nor” at 55b/63. Compare Fulk 295b/307. | 37 | 59 “nor” |

The electronic route for the Unit 18 spelling *hrædlīce* is outside this print comparison.

## Inherited wording

Review the separate paired construction in Unit 18 with the corresponding English entry “neither … nor” (p. 58, line 4807). The current *nāhwæðer ne … ne* in that entry, Unit 18 learner lines 2645 and 2661 and key line 799 uses short vowels. Cook at both vocabulary locators above distinguishes *nē … nē* from the negative particle *ne*. Fulk 295b/307 likewise shows *nāwðer (…) nē … nē*.

The changed pages also show some repetition already present in the older masters. A general dictionary copyedit could consolidate *cweðan* “say” (Old English p. 11, line 1141), *ge* “both … and” (p. 20, line 2137), *welig* and *rīce* under “rich” (English p. 72, line 5971) and the second pair of *tō-dæg*, *tōdæg* under “today” (p. 87, line 7363). Both spellings of “today” should remain available.
