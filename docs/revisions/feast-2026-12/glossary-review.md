# Unit 17 · Standalone dictionary review

**Pass for both candidates.** I verified both retained PDFs against `ff401b3` and rendered all four files with Ghostscript at 150 dpi. All 158 retained images match the accepted Unit 16 images byte for byte. I compared the decoded pixels of every page pair and visually inspected both versions of each changed page at full size. The 316 images remain in `build/feast-2026-12/middle/` under the `prior-` and `candidate-` prefixes.

| Direction | Page pairs | Identical | All changed pages in order |
| --- | ---: | ---: | --- |
| Old English–English | 58 | 52 | 12, 32, 34, 37, 40, 53 |
| English–Old English | 100 | 98 | 59, 63 |

| File | SHA-256 |
| --- | --- |
| `typesetting/glossaries/old-english.pdf` at `ff401b3` | `a7fc731987277a433321c72a557d25c8accf9dbe440942df9bc90cc1aea8beb1` |
| `typesetting/glossaries/build/old-english.pdf` | `ca6b45e19b44acd262af8a805fb692f401ee300c5850833142ce67f3326b26f2` |
| `glossaries/old-english.md` | `762c7762613d7df91cca0980d2e230543482de549d9b926ba225e8eab45e0da9` |
| `typesetting/glossaries/old-english.tex` | `2ade2a0e3ba36b63b2ce3ab0e7ab1c794afa93a6290118673a1748b3e42c2ddb` |
| `typesetting/glossaries/english.pdf` at `ff401b3` | `2d5d0deac09db5e87e1d2a9799c6e85b7370c0d209e4760124d9c79e43635081` |
| `typesetting/glossaries/build/english.pdf` | `6b08337b4610d2f690884291322cb53dc1ab02f0acf0b307e9d4a2b147d0ae45` |
| `glossaries/english.md` | `2e015773a863ae3b5085c34c1e8a783c37ba647e2514833aa26323f113ac3a3b` |
| `typesetting/glossaries/english.tex` | `9751a5c23ac767c19dff79510be66e63094c2cee817766bb717670d6135b9925` |

## Printed entries

* Old English p. 12 distinguishes *dæghwāmlīc* from Cook’s *dæghwāmlic*. Page 32 retains *Israel, Israeles, Israela* and records *Isræl, Isræla*. Page 53 distinguishes *ūp-ā-hębban* from *ūpāhebban* in 40.6. Compare Cook, *Exercises*, 37.14, 39.1, 40.6 and 41.8 on printed pp. 23, 24 and 26 (one-based PDF 31, 32 and 34).
* Old English p. 34 gives the nominative plural *mægenu* under *mægen*, following Cook, *First Book* §47.1, p. 33 (PDF 49). I rendered all 58 Old English pages again after this correction. Only p. 34 changed from the first candidate. The added *e* is clear and the surrounding entries retain their positions.
* Old English p. 37 and English p. 59 both give 32.5 and 39.7 for *nē* “nor”. The learner support and key in 39.7 distinguish the two conjunctions from *ne mæg*.
* Old English p. 40 gives *palmtwig, palmtwiges, palmtwigu*. English p. 63 gives *palmtwig* under both “palm branch” and “palm twig”. The dotted *i* agrees with Cook 42.3, p. 27 (PDF 35). The short neuter plural agrees with the revised supplied phrase and key. The [source review](source-review.md) documents the inflectional evidence.

The new column breaks keep *Dęne* together on p. 12 and “not” together on p. 59. Headings, folios, macrons, hooked vowels and ligatures remain clear. Neither build log reports warnings, overfull boxes or missing glyphs.

The two Markdown masters retain all 1,595 and 2,055 unique entry IDs in their original order. Both masters and both TeX files remain NFC. The seven Old English and three English entry changes account for all differences in the ordered PDF body text after normalizing Unicode and ignoring whitespace, discretionary hyphens and running matter. The existing repetitions in the *Israela* and *ūp-ā-hębban* glosses predate this revision.
