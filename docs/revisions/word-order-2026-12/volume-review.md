# Unit 13 in the assembled volumes

**Pass · second proof · oec-xhyv · 27 December 2026.** Both key corrections are confirmed. I verified the two assembled PDFs against `typesetting/full-book/checks.json` and `pagination.json`. The current `checks.json` has SHA-256 `6644135574af82dfe898b4b892b0367a8e3d2fe0fa8ed94d12519febc01e94d4`.

| Current PDF under `typesetting/full-book/build/` | Pages | Verified SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `0d40f68397fb9a818a8744e9298306b7282da97fae96aaa45593625748866ce2` |
| `answer-key.pdf` | 488 | `16950c71fc745c717639332cc2e6253ec7475e8109635e6ee1896053f9b2ddba` |

I rendered the two replacement key pages at 150 dpi and checked each against the revised standalone key, SHA-256 `57af0292cf1614fc825dd89c8d0c4a68d58c954530473a17b3c234c2c92bf920`. The first 1,328 pixel rows match the corresponding standalone page in both cases. The running heads, outer folios, line breaks and diacritics are clear.

- Physical 312, printed 308, standalone 16. VII.23.9 now identifies accusative *æxe* as “the ax taken”. VII.23.10 keeps the five hatchets, *fīf adesan*.
- Physical 321, printed 317, standalone 25. R01 now directs the reader to keep three speeches in order. The monk asks, the bishop commands, then the bishop addresses the group. R02 and R03 fit below the translation and guidance.

These two checks supersede the corresponding first-proof pages. The earlier visual inspection stands for matching images elsewhere. The coordinator records the comparison of the other 1,457 pages separately.

## First proof · 26 December 2026

I checked the actual PDFs under `typesetting/full-book/build/` against `pagination.json` and `checks.json`. The first proof’s `checks.json` has SHA-256 `f9c10b74764ea599bdb225ffe4f14016352ab6fa023a594388b732ff8a7f74ee`.

| First proof | Physical pages | Printed folios | Unit pages | SHA-256 |
| --- | --- | --- | ---: | --- |
| `book.pdf` | 415–465 | 403–453 | 51 | `8b311ed9e75259fba36c11b0085bcbdce1aed285ab451da03a16faa39654d93a` |
| `answer-key.pdf` | 297–326 | 293–322 | 30 | `665ba4820600be4568514f6d1523429ea52cf9b7057af066738f50423ed66520` |

I rendered and visually inspected 93 pages at 150 dpi. This includes all 81 Unit 13 pages, learner 414 and 466–467, key 296 and 327, and the seven glossary pages below. All 93 image digests match the corresponding first proof in `build/full-book/raster/combined.json`. All 92 nonblank pages match their standalone images above the footer through the first 1,328 pixel rows. I verified the four revised masters, TeX files and standalone PDFs against `ch13-retained-check.json` and `glossaries-confirm.json` in `build/word-order-2026-12/`.

## Page inspection

- The running heads and outer folios change correctly between Units 12, 13 and 14. Learner physical 466 is the intended blank verso before Unit 14 on folio 455. The key proceeds directly from 322 to 323.
- The examples and A01–12 retain their clause boundaries and speaker changes. The corrected *Æfter ðon hē underðīedde* appears on learner p. 405 and key p. 295. The tables on learner pp. 409–435 keep their headings, number and case distinctions, including *wyrtrum-* and *wyrtruman* on pp. 415–417. The F03 table on key p. 297 also shows *wyrtrumena* clearly.
- Cook’s 52 prompts and models follow VII.22–25 in order. VII.23.8 has *wyrtruma* on learner p. 439 and key p. 307, where the double-*t* variant is separately identified. VII.24.3 has *ōð eorðan* on key p. 309. The VII.25.7 prompt on learner p. 443 and answer on key p. 314 preserve the distinction between *dōð* and *bebēode*.
- The new account and the full Chad extract each fit a single page, learner pp. 444 and 446. The latter preserves *ōð eorðan*, *ōð-ðæt*, *ūp ōð heofonas* and *unāsęcgendre*. The 18 helps, S01–08, 29 attachment rows and 24 notes remain legible through p. 452, including the hooked vowel in 152.18 and *hǣl* in 153.6. The corresponding key and notes run through p. 322.

| Glossary | Standalone pages | Physical learner pages | Printed folios |
| --- | --- | --- | --- |
| Old English–English | 40, 52, 57 | 836, 848, 853 | 824, 836, 841 |
| English–Old English | 3, 73, 81, 91 | 857, 927, 935, 945 | 845, 915, 923, 933 |

Both *ōð* entries and the alternate *ōð-ðæt* are visible. *Underðēodnes* precedes *underðīedan*. Both directions give the active gloss for *underðīedde* and single-*t* *wyrtruma*. The running heads, columns, letter divisions and folios remain clear. The previously reported repetition under “rule over” persists on p. 915.

## First proof findings resolved in the second proof

- Key p. 308, VII.23.9 calls *æxe* “the hatchet taken”. Use “the ax taken” to match the prompt and distinguish *æx* from *adesa*.
- Key p. 317, R01 asks readers to preserve “both speeches”. The story and translation give the monk’s inquiry and two speeches by the bishop. Specify all three speeches.
