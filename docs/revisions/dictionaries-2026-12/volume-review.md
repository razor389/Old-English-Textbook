# Integrated volume review

**Pass for oec-tvhx and oec-rkfq.** I verified these SHA-256 digests against the files in `typesetting/full-book/build/`, `checks.json`, `pagination.json` and the combined raster manifest.

| Volume | Physical pages | SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 967 | `b59fbf33b828d83bd1501f35f502f63a5c70d6a356f1daccc4eee3540cbee2ee` |
| `answer-key.pdf` | 488 | `15f7a08f2ac534bdf48f20f05a9e4dd65e3e6c49fce445eaaf6b0bbca3c0d9a1` |

## Comparison with fba29ff

I compared the saved and current pagination and combined image manifests. All 41 components retain their starting pages. The following four source PDFs changed.

| Component | Printed span | Physical pages with changed images in the retained span |
| --- | --- | --- |
| Unit 13 learner | 403–453 | 450–451 |
| Unit 13 key | 293–322 | 305 |
| Old English–English | 785–842 | 797, 809–813, 815, 818, 823–828, 832, 836, 844, 848–853 |
| English–Old English | 843–938 | 862–867, 875, 878–950 |

The English glossary shortened from 100 to 96 pages. Contents p. xii now points to the index at 939. All 17 index pages retain the same raster above the folio after moving four pages earlier to physical 951–967.

I checked `build/full-book/raster/comparison.json` against both render manifests, the PNG digests, pagination and text parity. All 932 learner and 479 key component pages, including the 106 changed pages above, match their standalone sources in normalized text and every 150 dpi RGB pixel in rows 0–1327. Folios follow the assembled labels. No boundary guard flags occurred. The comparison excludes footers and the 44 front, blank and index pages. Navigation and proof sheets have separate reviews.

## Visual inspection

I inspected 150 dpi images of learner physical pages 12, 449–452, 796–797, 809–810, 815, 823–824, 827, 832, 836, 848, 851, 854–855, 862–863, 879–881, 895–896, 902, 912–915, 936–939, 942–944, 949–951 and key 304–306.

The supplied names follow 22.2. The key keeps *Æðelðrȳð wæs Ēastęngla cyninges dohtor* with the two genitive explanations. Both glossaries agree on *Ēastęngla*. The break before 23.1 preserves the instructions and the two helps for 23.8 stay together.

I checked *dōn*, *gān*, *willan*, negative forms, the third-person genitives and the distinction between “of us two” and possessive *uncer*. Letters, length marks and hooks remain legible. Both glossary boundaries are clean. The final entry and `end-glossary-english` label fall on printed 938. The index opens cleanly at 939. No assembly defect found.
