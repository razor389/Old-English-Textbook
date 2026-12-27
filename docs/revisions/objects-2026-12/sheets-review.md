# Unit 9 full-book proof review

**Pass for oec-502f, 26 December 2026.** Unit 9 occupies learner pp. 233–274 and key pp. 177–202. Both openings are right-hand pages. The final notes face Unit 10 in each volume. I found no clipped text, stranded heading, missing glyph, overlapping columns or interruption to the folio sequence.

I matched the filenames in `build/objects-2026-12/proof-differences.json` to the current manifest and inspected all 24 changed PNGs in `build/full-book/raster/proofs/9e62a93d7c8a19f42bae/` at their saved dimensions. The contact sheets show positioning and continuity. The independent standalone review in `ch09-review.md` covers all body pages at 150 dpi.

## Contact sheets

The eight sheets measure 1008 × 1642 pixels. The second column gives physical page numbers. Observations refer to printed folios.

| Sheet | Physical pages | Observations |
| --- | --- | --- |
| learner-contact-001 | 1–16 | The full Unit 9 listing fits on vii. The guide opens on p. 1 after twelve pages of front matter. |
| learner-contact-016 | 241–256 | The Unit 8 notes on 231 precede the blank verso at physical 244. The blank has no printed number. Unit 9 opens opposite on 233. The exercises on reports, questions, infinitives and wishes precede the noun tables. |
| learner-contact-017 | 257–272 | Sunu and rīce appear on 247–248. Adjectives begin on 249. The note on behēfe fits below the final comparative table on 253. The verb section opens on 254. |
| learner-contact-018 | 273–288 | Commands occupy 261. The two readings face each other on 264–265. Cook II.9–12 begins on 268. Practice and the notes end the unit on 273–274, followed by Unit 10 on 275. |
| learner-contact-060 | 945–960 | The English glossary ends on 942 opposite the first page of the grammatical index on 943. The index columns remain distinct. |
| learner-contact-061 | 961–971 | The index runs from 949 through the final Word order entries on 959. Empty space below the last row belongs to the sheet. |
| key-contact-012 | 177–192 | Unit 8 ends on 176. The Unit 9 key opens on 177, the paradigm tables occupy 181–182, the readings follow on 183–186 and Cook II.9 begins on 187. |
| key-contact-013 | 193–208 | II.9.11 resumes on 189. The Cook answers end on 200, followed by X1–2 and notes on 201–202. Unit 10 opens on 203. |

## Full-size learner pages

Each 974 × 1471 image has a separate proof label above the page. The contents leaders and numbers align. In the index, line wraps preserve the hierarchy and the running heads and folios remain clear of both columns. The long vowels, ę, æ, þ and ð are legible.

| Proof | Folio | Printed references checked |
| --- | --- | --- |
| learner-page-0007 | vii | Unit 9 §§1–13 begin on 233, 235, 236, 238, 239, 249, 254, 262, 263, 264, 265, 268 and 273. Sources follow on 274. The next unit heading stays with its first eight entries. |
| learner-page-0955 | 943 | The accusative actor and object predicate lead to 236 and 237. Mixed-gender agreement leads to 254. |
| learner-page-0956 | 944 | Agreement repeats 254. Apposition with nominatives leads to 239 and frequency to 262. |
| learner-page-0957 | 945 | Naming versus commanding leads to 236, parallel phrases in a preference to 238 and factual cause to 262. |
| learner-page-0959 | 947 | Dative distinguishes the hearer on 235, preference on 238, usefulness on 253 and the person benefited on 256. Direct address is on 254. |
| learner-page-0960 | 948 | Genitive continues into the second column. Partitive personal pronouns and service point to 238 and 262. |
| learner-page-0961 | 949 | The infinitive entries distinguish command and perception on 236 from preference on 238. |
| learner-page-0962 | 950 | Refusal with willan points to 238. Agent nouns in -end point to 248. |
| learner-page-0963 | 951 | Nouns continues with the u-stem on 247 and neuters in -e on 248. Adjective agreement in object predicates leads to 237. |
| learner-page-0964 | 952 | The participle entry distinguishes agent nouns on 248. The separate personal genitive and perception references are 238 and 236. |
| learner-page-0965 | 953 | Preference and accompaniment with mid point to 238. The numbered day points to 262. |
| learner-page-0966 | 954 | Many with plural nouns points to 252. Dependent questions and the two uses of hwæðer lead to 235. R stays with Raising. |
| learner-page-0967 | 955 | The headless relative points to 238 and person and simultaneous time in reported speech to 234. The ðe entries continue across the columns. |
| learner-page-0968 | 956 | Subjunctive distinguishes statements reported on 233, dependent questions on 235 and unreal wishes on 238. |
| learner-page-0969 | 957 | Time expressions and the intransitive use under Transitivity and government both include 262. |
| learner-page-0970 | 958 | The Voicing reference prints þ/ð distinctly. Wishes ends with the preterite subjunctive on 238. |

## Verification

I recomputed all 198 image digests against `build/full-book/raster/proofs.json`. All matched. The filenames, kinds and ordered page lists match the signed Unit 8 manifest. The 24 differences exactly match the supplied list. The other 174 proofs are byte-identical to their predecessors, including 84 contact sheets, all 62 folio sheets and 28 full-size pages. Both the contact and folio series cover the 971 learner pages and 488 key pages once each in order.

Both candidate PDF digests match `typesetting/full-book/checks.json`. This pass covers the printed pages and the identity of the files, with PDF link behavior checked separately by the build.

| File | SHA-256 |
| --- | --- |
| `build/full-book/raster/proofs.json` | `1903ce4a90972bf26bd5c0688a4266fbd8a3d06a44a8143aa0c70622a6e34ed8` |
| `typesetting/full-book/relatives-2026-12-proofs.json` | `fb860a1a3d5e55d80425ec988595fe212d97a9f7339ad3f4516cda933597df65` |
| `typesetting/full-book/build/book.pdf` | `6fe4df5b7295ee2d025c479c31db188a303c5198d8beef9d425cd193a587ac03` |
| `typesetting/full-book/build/answer-key.pdf` | `7fdd9650570ffff570109da25649a920235db6147eac9c3d72425b0ed5b4f481` |
