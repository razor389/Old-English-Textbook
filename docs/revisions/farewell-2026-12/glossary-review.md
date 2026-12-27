# Unit 18 · Standalone dictionary review

**Pass for the final two proofs.** I rendered the baseline and candidates with Ghostscript at 150 dpi using four-bit text and graphics antialiasing and compared every pair of PNGs. All 158 prior pages still match the accepted Unit 17 renders byte for byte. The first pair of candidates changed Old English p. 37 and English pp. 58–59. After the three supplied senses were added I rendered the 58 Old English pages again, replacing only their candidate images. This changed pp. 47–57 relative to the first proof. I visually inspected all 14 changed candidate pages at full size and their neighboring pages. All 316 final images remain in `build/farewell-2026-12/middle/` with the `prior-` and `candidate-` prefixes.

| Direction | Page pairs | Identical | All changed pages | Adjacent pages inspected |
| --- | ---: | ---: | --- | --- |
| Old English–English | 58 | 46 | 37, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57 | 36, 38, 46, 58 |
| English–Old English | 100 | 98 | 58, 59 | 57, 60 |

## File identities

I hashed the raw bytes of each original at `a13cbcd` and each final file. The PDF rows use the original paths in the first column and the new candidates in `typesetting/glossaries/build/` in the last column. The interim Old English proof was superseded.

| File | SHA-256 at `a13cbcd` | Final SHA-256 |
| --- | --- | --- |
| `typesetting/glossaries/old-english.pdf` | `ca6b45e19b44acd262af8a805fb692f401ee300c5850833142ce67f3326b26f2` | `babdac817edf2429af3f2c2bc8552dbfd511b27d8cef5aea8abae8ea078e4e55` |
| `typesetting/glossaries/english.pdf` | `6b08337b4610d2f690884291322cb53dc1ab02f0acf0b307e9d4a2b147d0ae45` | `1626a3b9211c1d39a67d74c232d95150a72fe36cf0027a5d88a9b750b2c26ac2` |
| `glossaries/old-english.md` | `762c7762613d7df91cca0980d2e230543482de549d9b926ba225e8eab45e0da9` | `7d813d716397616eacc3186ebdc76549167f68239c2dee25847c0240707a3561` |
| `glossaries/english.md` | `2e015773a863ae3b5085c34c1e8a783c37ba647e2514833aa26323f113ac3a3b` | `d2472e711bcd31e725fd4d5b8c519c0d8b754710335b7baa7a8f77cc0667a8e6` |
| `typesetting/glossaries/old-english.tex` | `2ade2a0e3ba36b63b2ce3ab0e7ab1c794afa93a6290118673a1748b3e42c2ddb` | `0211e4c9f98eed60bea0ad3bd1f2ec497272881d26aaef6b986fdbf55df8b943` |
| `typesetting/glossaries/english.tex` | `9751a5c23ac767c19dff79510be66e63094c2cee817766bb717670d6135b9925` | `6b4592e92fcdd59b10d05823a483fb44106c8a3913cdd51bebd50c2110fd9b79` |
| `glossaries/entries.json` | `8e32ea6ff3700ddefe3ed6c5814d5d6eaa43e4d40cebd4965a6dbbf9d7b4b4ed` | `ca103d4196bc4945e05f874bc1128911e8db6545fc2607dcc2c63d796d4c8a4d` |
| `typesetting/glossaries/content-map.json` | `922a538a1ea869f438ed2aff422475ada1abf1e5687c75c15ddb4d66c79379d2` | `6fc57c4f27b75bc9af5c60a079ebcd4094c87dcc88cd95a112956100f597c92e` |

## Entries and setting

* Old English p. 37 and English p. 59 give 32.5, 39.7 and 48.7 for *nē* “nor”. The Old English column distinguishes *ne* “not” immediately above *nē*. English p. 58 gives *nāhwæðer nē … nē* for “neither … nor” and correctly describes the two coordinated infinitives of 48.7. Compare Cook, *Exercises* p. 33 / one-based PDF 41, *First Book* p. 306b / 322, and Fulk p. 295 / 307.
* The shorter English note brings the whole “noble people” entry onto p. 58. Page 59 opens with “nobody” and keeps “not” together at the foot of the first column.
* Old English *tō* runs from p. 47 col. 2 to p. 48 col. 1. Both added phrases, *tō middes dæges* (45.4) and *tō hlāforde* (48.8), are together at the end of the entry, distinct from ordinary destination. At p. 49 col. 2 the conjunction *ðæt* gives *ongēan ðætte* (46.3) with its anticipated time sense and retains the separate demonstrative reference. Compare Cook, *Exercises* pp. 30, 31 and 33 / 38, 39 and 41.
* I compared the text of pp. 47–57 by column against the original PDF, normalizing Unicode and ignoring whitespace, running matter and soft hyphens. Word changes were confined to *tō* and *ðæt*. The rest of the change is reflow. Letter headings remain with entries, both *ðonne* entries are complete across the 50–51 boundary, and *ȳð* ends the dictionary on p. 57 before the separate notices on p. 58. The macrons, *æ*, *ð*, *þ*, hooked vowels, headers and folios are clear. Both final compilation logs are clean.

## Electronic entries and scope

Both Markdown masters and TeX sources are NFC. Three Old English and two English entry lines changed in each corresponding source. All 1,595 and 2,055 unique Markdown IDs remain in the same order. Both master hashes in the content map match the file bytes. All electronic entry IDs retain their order and the cross-references are unchanged.

I verified all six added English routes against the electronic Old English senses and the lexical register. “At noon” and “midday” reach `to-u18-midday`, “appoint as” and “as lord” reach `to-u18-appointed-role`, and “against that” and “by the time that” reach `thaet-u18-anticipated-time`. All three uses remain supplied. The electronic adverb `OE-tha-adverb` accepts both *ðā* and *þā*, matching the spelling in Cook’s verse quotation, *First Book* p. 176 n. 14 / 192. `OE-hraedlice` retains *hrædlice*. This review does not cover the generated lookup files or combined volumes.

Existing copyediting issues remain outside this correction. English p. 58, “need”, repeats “Genitive thing needed” as in the prior proof. The same wording occurs under “require” (`glossaries/english.md` lines 4771 and 5919). The adjacent pages repeat guidance under “myself” and “obey” (4721 and 4957). Consolidate duplicated clauses in a separate pass.
