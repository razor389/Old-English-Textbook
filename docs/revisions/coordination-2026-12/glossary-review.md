# Unit 15 · Standalone glossary review for IX.30.1

**Pass for both candidates.** The entry *nē* “nor” now lists 30.1, 32.5, 39.7 and 48.7 in both directions. Each list still fits on two lines. No subsequent entry moved.

## Page comparison

I verified that the retained PDFs in `typesetting/glossaries/` match the files at `806ed12` byte for byte. I rendered these and the candidates in `typesetting/glossaries/build/` with Ghostscript at 150 dpi, RGB, with four-bit text and graphics antialiasing. The 316 PNGs remain in `build/coordination-2026-12/middle/`. I compared the decompressed scanlines of all 158 pairs. The 156 unchanged pairs also match byte for byte. I visually inspected both versions of the two changed pages and the neighboring candidate pages at full size.

| Direction | Pages | Identical | Changed | Adjacent pages inspected |
| --- | ---: | ---: | ---: | --- |
| Old English–English | 58 | 57 | 37 | 36, 38 |
| English–Old English | 100 | 99 | 59 | 58, 60 |

On Old English p. 37, column 1, *nē* follows *ne* “not” and precedes *nēah*. The macron distinguishes the conjunction clearly. On English p. 59, column 1, “nor” follows “no one” and precedes “northeasterly”. The separate “neither … nor” entry on p. 58 still explains the two infinitives of 48.7. Macrons, hooked vowels, *æ* and *ð*, headings, gutters and folios are clear. Neither log reports a missing character, box warning or compilation error.

I checked the four references against the learner helps. In 30.1 the key retains *Ne swęre* and uses *nē ðurh* twice. The conjunction also links the questions in 32.5, the further subjects and infinitives in 39.7, and the two infinitives in 48.7. Compare Cook, *Exercises* 17 and 55b / PDF 25 and 63, *First Book* §202c and vocabulary 107 and 306b / 123 and 322, and Fulk 295b / 307. The repeated wording under “need” and “obey” on English pp. 58 and 60 is unchanged and belongs to the separate copyediting review.

## File identities

| PDF | SHA-256 at `806ed12` | Candidate SHA-256 |
| --- | --- | --- |
| `old-english.pdf` | `babdac817edf2429af3f2c2bc8552dbfd511b27d8cef5aea8abae8ea078e4e55` | `aeb3cf7c5df50fc16ad1e7f568fbacfba3be0c42f25ec5ca42cfbe1ecbc7f70d` |
| `english.pdf` | `1626a3b9211c1d39a67d74c232d95150a72fe36cf0027a5d88a9b750b2c26ac2` | `0705b56704df30cd83116f5dc4cd74af73d19a993dc8e51b10f87fb14e4553b1` |

| Current source | SHA-256 of file bytes |
| --- | --- |
| `glossaries/old-english.md` | `ca1bbc08cb1f44dab26677022b4cd49d258bf286a2f3c583ab9f8a59107c6bd6` |
| `glossaries/english.md` | `bad87a6448f20e2786537b2e54e386b8cc8df994c16e9581c1b967b123575d2a` |
| `typesetting/glossaries/old-english.tex` | `1b1d6452d0e8de1f639fa00e9cbe416344cfeaf3114b9ca65867172a452c482f` |
| `typesetting/glossaries/english.tex` | `2b6bb73c88a00b1911b39947617bacc328df08a31dbe4d3b5737f15c7b1387f3` |

All four sources are NFC. Each has one changed line adding 30.1. The 1,595 Old English and 2,055 English entry identifiers remain unique and in their original order. This review covers the standalone proofs and their source files. Electronic lookup, registers and combined volumes have separate checks.
