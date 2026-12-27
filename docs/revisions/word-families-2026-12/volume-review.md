# Unit 14 in the assembled volumes

**Pass · oec-90ha · 27 December 2026.** I verified both PDFs under `typesetting/full-book/build/` against `pagination.json` and `checks.json`. The SHA-256 of `checks.json` is `c737f3f59bec34b4091efd944413a882f5668efcda3345ba044d22af50f6ffd9`.

| PDF | Pages | Unit 14 physical pages | Printed folios | Verified SHA-256 |
| --- | ---: | --- | --- | --- |
| `book.pdf` | 971 | 467–500 | 455–488 | `91884b63fea34a1d3956cf98347e4735d52d52874f473365ec7c26f0a73fbc34` |
| `answer-key.pdf` | 488 | 327–347 | 323–343 | `08db33cf8d17c82babba3636d4a062ec4c28eb2d46a98e352990bb4017b186a1` |

I visually inspected 64 pages at 150 dpi using the current `build/full-book/raster/combined.json` images. These comprise all 34 learner and 21 key pages of Unit 14, the three glossary pages below, learner 465–466 and 501, and key 326 and 348–349. I verified the image hashes, the source and combined PDF hashes, and the corresponding standalone proofs in `sources.json`. The first 1,328 pixel rows of all 62 nonblank pages match their standalone counterparts. I checked the four revised Markdown, TeX and standalone PDF sets against `ch14-check.json` and `glossary-edition.json`.

## Page inspection

- The outer folios and running heads change correctly at both ends. Learner 466 and key 348 are blank versos. Unit 15 opens on learner folio 489 and key folio 345.
- A01–05 follow their examples on learner pp. 455–457. The declensions and verb tables on pp. 458–470 retain their headings and distinct forms, including *ārīse* and *ārise* with different stem vowels. A06 on p. 472 and its key on p. 325 distinguish the dative of *gōd* from the weak adjective in *ðā rihtwīsan*. F01–06 and C01–04 have complete models on key pp. 326–329.
- All 21 prompts and responses follow VIII.26–27 in order. The hooked vowels in *gewęndan* and *āhębban* are clear on learner pp. 474 and 477. The help for 26.8 continues on p. 476 before 26.9. The corrections for *wæstm* and *wund* remain distinct from Cook’s prompts.
- The reading fits on p. 479 through *tō nāhte*. S01–07 correspond to key pp. 338–341. The 25 attachment rows on pp. 484–485 retain the two cues for 158.3. All 24 notes are readable, including Greek *ἤρξατο* on p. 486 and the declared expansion *Fortunae* on p. 487. The editorial notes on p. 488 explain the disputed pointer in 157.1.

| Glossary entry | Standalone page | Learner physical page | Printed folio |
| --- | ---: | ---: | ---: |
| *geneahhe* | 22 | 818 | 806 |
| frequently | 35 | 889 | 877 |
| often | 61 | 915 | 903 |

All three entries show *geneahhe* without a macron, as on learner pp. 479, 482 and 488. Columns, headwords and folios are clear. Two older copyediting issues remain outside these changes. The *gelimpan* entry repeats the senses “happen” and “come about” on p. 806, and the gloss for “of what sort” on p. 903 has a period after the question mark. Neither affects Unit 14 or the assembly.
