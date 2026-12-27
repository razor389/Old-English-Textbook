# Unit 12 full-book proof review

**Pass for oec-46rp, 26 December 2026.** Unit 12 spans printed pp. 357–402 in the learner volume and pp. 263–292 in the key. Both open on right-hand pages. The numbered sections and their destinations agree. I found no missing or duplicated page, clipped text, overlapping content or stranded heading in the revised material.

I resolved the filenames in `build/reports-2026-12/proof-differences.json` against `build/full-book/raster/proofs.json` and inspected each changed image at its saved resolution under `build/full-book/raster/proofs/cba3bd3c1fbe0549deb6/`. Contact sheets show sequence, column flow and page breaks. They provide limited detail for individual glossary entries. The separate review in `ch12-review.md` covers all 76 standalone learner and key pages at 150 dpi.

## Contact sheets

The eleven sheets measure 1008 × 1642 pixels. The middle column gives physical pages. The observations use printed folios.

| Sheet | Physical pages | Observations |
| --- | --- | --- |
| learner-contact-001 | 1–16 | The Unit 12 entries run across the facing contents pages viii and ix. The heading stays with §§1–8. The pronunciation guide opens on 1 after xii. |
| learner-contact-024 | 369–384 | The opening on 357 leads to the corresponding construction and translation tables on 358–359. The verbs start on 363 and the nouns on 370. |
| learner-contact-025 | 385–400 | The noun patterns end on 377. The strong and weak adjective tables occupy two spreads, 378–379 and 380–381. Forms, composition and Cook follow in order on 385–387. |
| learner-contact-026 | 401–416 | Exercises 20 and 21 begin on 389 and 391. The two readings face one another on 394–395. The table of note cues continues across 399–400. The sources on 402 face Unit 13 on 403. |
| learner-contact-053 | 833–848 | The Old English glossary continues through N–U on 821–836. The Roman entries on 825 and the thorn and eth group on 833 fit the two-column setting. |
| learner-contact-058 | 913–928 | The English glossary continues through N–S on 901–916. The Q and R headings on 911 and S on 915 stay with entries. |
| learner-contact-060 | 945–960 | The English glossary ends on 942 opposite the grammatical index opening on 943. Running heads, folios and columns remain distinct. |
| learner-contact-061 | 961–971 | The index ends at Word order on 959. The eleven images account for the remaining eleven pages. |
| key-contact-017 | 257–272 | Unit 11 ends on 262 opposite the Unit 12 opening on 263. The A section ends on 265. F starts on 266, with the present construction table on 268. |
| key-contact-018 | 273–288 | The preterite table on 269 faces the present table. Composition starts on 270. The answers to Exercises 19, 20 and 21 begin on 272, 277 and 281. |
| key-contact-019 | 289–304 | The first reading starts on 285 and the second on 287. Notes occupy 291–292. The next key opens on 293 opposite the final notes. |

## Full-size navigation pages

I checked the seven learner images at 974 × 1471 pixels including their proof labels. The contents leaders and page numbers align. The two-column index retains legible macrons and clear forms of æ and ð. I compared the printed references with the section openings and the reviewed lesson.

| Image | Folio | Destinations |
| --- | --- | --- |
| learner-page-0008 | viii | Unit 12 §§1–8 lead in order to 357, 358, 360, 361, 363, 370, 378 and 382. |
| learner-page-0009 | ix | Sections 9–14 lead to 385, 387, 394, 395, 399 and 402. Unit 13 begins on 403. |
| learner-page-0955 | 943 | Accusative duration points to 383. |
| learner-page-0957 | 945 | Equality with swā … swā, numerical mā and the nominal swā phrase lead to 384. The finite comparison on 319 remains separate. |
| learner-page-0960 | 948 | Genitive measurement of breadth or height leads to 383. |
| learner-page-0965 | 953 | Possession leads to the genitive predicate and agreeing possessive on 383. Pluperfect meaning directs readers to both relevant entries under Tense. |
| learner-page-0969 | 957 | Narrative succession and the anterior preterite point to 357. Completed action with habban and its past viewpoint both occur on 358. The earlier present with future reference remains on 298. |

## Verification

I recomputed the SHA-256 of all 198 current PNGs against the current manifest. Filenames, image kinds and ordered page lists match the preceding Unit 11 manifest. The eleven contact sheets and seven full-size pages above account for all differences. The other 180 digests match, including 81 contact sheets, all 62 folio sheets and 37 full-size pages. Both the contact and folio series separately cover all 971 learner pages and 488 key pages in order, once each.

I verified both candidate PDF hashes against `typesetting/full-book/checks.json`. This review concerns printed navigation. The build checks electronic links separately.

| File | SHA-256 |
| --- | --- |
| `build/full-book/raster/proofs.json` | `8e07e43e4cb13cc530189623297f8866e2264f85f1582e1f1ecf45dcdfc0715f` |
| `typesetting/full-book/clauses-2026-12-proofs.json` | `d3196a40425fb41530498b3df1f0b1322a914be3aa2e92a2af310e1c9590e921` |
| `typesetting/full-book/build/book.pdf` | `c18337516f71889de127ca3ad1a1a6f4a589572fe7ab2426674f62961f68b688` |
| `typesetting/full-book/build/answer-key.pdf` | `c8c9c362e61b24bf4627580629d92d7b0b883fc90828b76f83757bef337850e7` |
