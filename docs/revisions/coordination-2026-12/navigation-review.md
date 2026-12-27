# Unit 15 · Navigation review after the IX.30.1 correction

**Pass for both volumes.** I hashed the assembled PDFs in `typesetting/full-book/build/`. Their identities match `checks.json`, `pagination.json`, `navigation.json` and the final combined raster manifest.

| File | Pages | Internal links | Bookmarks | Named destinations | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `book.pdf` | 971 | 1,067 | 1,532 | 2,966 | `75a8724dc50bc2c022b2dbf1661fce8b92c7519f77336aa93d68191f1409d1aa` |
| `answer-key.pdf` | 488 | 19 | 565 | 1,057 | `0cf5d4815e1de3d466b0035d56d8e93ddd0eb09ed9d94189d0c791e74a041e97` |

## Comparison with 806ed12

I verified the prior PDFs against the checkpoint bytes and ran `scripts/inspect_book_pdf.lua` independently on all four PDFs. Every internal link, including its rectangle, target name, page and coordinates, is unchanged. The page labels and bookmark hierarchies also agree. Four bookmarks moved vertically on their original pages. **Translated examples** moved up on learner p. 518 and **Cook IX.30.2–4** moved up on key p. 362. I checked all four new positions against the actual headings.

The 280 learner and 19 key contents entries match the printed titles, page numbers and destinations. Learner contents p. x gives the unit and its nine sections on pp. 489–551 (physical 501–563). Key contents p. iii leads to pp. 345–374 (physical 349–378). I compared all 45 learner and 119 key Unit 15 bookmarks and the 53 glossary bookmarks with text at their destinations. All 105 task identifiers occur in the same order in both masters and the key headings match the bookmarks.

## Index

The semantic index, `index-locations.json` and generated index TeX are byte-identical to the checkpoint. I checked the 501 printed numerical references against the links in order, and the 202 cross-references against their 286 rectangles and heading destinations. All 23 Unit 15 references have distinct destinations. I matched their source quotations, TeX anchors and compiled labels, then inspected the eight landing pages.

| Printed page | Physical page | Links | Subjects |
| ---: | ---: | ---: | --- |
| 495 | 507 | 1 | Root nouns and their vowel alternations |
| 496 | 508 | 2 | *Sweostor* and abstracts in *-u* |
| 499 | 511 | 3 | Finite *ne* and negative forms of *wesan*, *habban* and *willan* |
| 500 | 512 | 3 | *Nān*, negative concord and constituent *nā* |
| 501 | 513 | 5 | Indefinite reference, impersonal *man* and distribution |
| 502 | 514 | 5 | *Uncer*, free choice, paired coordination, proportion and *swīðe* |
| 503 | 515 | 3 | Preference, amount and exact equality |
| 517 | 529 | 1 | Predicate agreement and the dative standard of comparison |

## Page evidence

I checked all 1,459 image hashes against the current manifest and compared them with the preceding manifest. All front matter and the entire index on pp. 943–959 match the [previously reviewed edition](../farewell-2026-12/navigation-review.md). I visually rechecked the two contents pages cited above, the Unit 15 opening, the eight destinations, the negation index on p. 950 and all five changed pages at 150 dpi. These independent renders match the current combined images.

* Learner p. 518 (physical 530) explains the shared command. The **Cook IX.30** bookmark opens on p. 533 (545), where the *nē* instruction belongs to 30.1 alone.
* Key p. 362 (366) opens the group with *Ne swęre* and retains both *nē ðurh* phrases. The explanation contrasts the two finite verbs in 30.2.
* The *nē* and “nor” entries on learner pp. 821 and 901 (833 and 913) show the same four uses, beginning at 30.1. For all 158 glossary pages the first 1,328 pixel rows match the accepted standalone bodies, with footer numbering outside the comparison.

The macrons, headings and folios are clear. I found no unresolved destination or incorrect page reference.
