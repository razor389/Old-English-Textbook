# Unit 10 full-book proof review

**Pass for oec-icll, 26 December 2026.** Unit 10 runs from 275 through 314 in the learner book and 203 through 231 in the key. Both units open on a right-hand page. The learner’s closing note faces Unit 11. In the key an unnumbered blank verso follows the notes and Unit 11 opens on 233. I found no missing page, stranded heading, overlap, clipping or broken character.

I matched all 17 changed filenames in `build/case-government-2026-12/proof-differences.json` to the current manifest. I inspected each PNG at its saved dimensions under `build/full-book/raster/proofs/47c31e71f721685f828a/`. The contact sheets establish page order and placement. The independent review in `ch10-review.md` covers all 69 standalone body pages at 150 dpi.

## Contact sheets

The ten sheets measure 1008 × 1642 pixels. The middle column lists physical pages. The observations use printed folios unless otherwise specified.

| Sheet | Physical pages | Observations |
| --- | --- | --- |
| learner-contact-001 | 1–16 | The Unit 10 listing crosses from vii to viii after §8. The guide starts on 1 after twelve pages of front matter. |
| learner-contact-018 | 273–288 | The Unit 9 notes on 274 face the opening of Unit 10 on 275. The noun section begins on 276. |
| learner-contact-019 | 289–304 | The vocabulary table on 280 continues on 281 with repeated headers. The adjective guide precedes its tables. The case exercises and §7 opening fit through 292. |
| learner-contact-020 | 305–320 | The two unnan tables face one another on 296–297. Forms and composition lead into Cook III.13–15 on 301–305. The readings face one another on 306–307 and the helps continue on 308. |
| learner-contact-021 | 321–336 | Cook’s notes on 309 and the reading questions on 310 precede the source notes on 311–314. The lexical table continues from 312 onto 313. Unit 11 opens on 315. |
| learner-contact-060 | 945–960 | The English glossary ends on 942 opposite the start of the grammatical index on 943. Columns and running heads remain clear. |
| learner-contact-061 | 961–971 | The index continues through Word order on 959. Unused space below the final row belongs to the proof sheet. |
| key-contact-013 | 193–208 | The Unit 9 notes on 202 face the Unit 10 opening on 203. Answers A1–5 occupy 203–204. |
| key-contact-014 | 209–224 | A6–12 precede the form tables on 207–209 and composition on 210–211. Exercises 13 and 14 begin on 212 and 216. |
| key-contact-015 | 225–240 | Exercise 15 ends on 226. The two readings occupy 227–230, followed by notes on 231. Physical 236 is blank, with no printed 232 or running head. The Unit 11 key begins on physical 237, printed 233. |

## Full-size learner proofs

Each 974 × 1471 proof has a separate label above the page. The contents leaders and page numbers align. In the index, the column breaks preserve the reading sequence and the wrapped entries stay distinguishable. The length marks, æ and ð remain legible.

| Proof | Folio | References checked |
| --- | --- | --- |
| learner-page-0007 | vii | The Unit 10 heading stays with §§1–8, which begin on 275, 276, 281, 288, 289, 291, 292 and 298. |
| learner-page-0008 | viii | §§9–12 begin on 300, 301, 306 and 307. Notes begin on 311, followed by Unit 11 on 315. |
| learner-page-0955 | 943 | Accusative with hyngran points to 289. Adjective agreement, lexical -e, doubled consonants and adjectives naming people point to 281, 283, 285 and 287 respectively. |
| learner-page-0960 | 948 | The Genitive entries across both columns lead to 275 for dependent, governed, subjective and objective uses, 276 for the thing with a dative person and 288 for selection from a group. |
| learner-page-0961 | 949 | Impersonal hyngran leads to 289. The two Instrumental entries for means and shared forms lead to 291. |
| learner-page-0963 | 951 | The noun entries lead to shortened stems on 276, the discussion of fæder on 277, hand and woruld on 278, and gāt on 279. Object predicates after perception lead to 298. |
| learner-page-0965 | 953 | The genitive inside a prepositional phrase and the right-side expression with on both point to 298. |

## Verification

I recomputed all 198 PNG digests and matched them to the current manifest. The same filenames, kinds and ordered page lists occur in the prior Unit 9 manifest. The ten contact and seven full-size differences match the supplied list exactly. All 181 other proofs match the earlier digests, including 82 contact sheets, all 62 folio sheets and 37 full-size proofs. Each contact and folio series covers the 971 learner pages and 488 key pages once each, in order.

The two candidate PDF digests match `typesetting/full-book/checks.json`. This review covers printed references and file identity. The build checks PDF links separately.

| File | SHA-256 |
| --- | --- |
| `build/full-book/raster/proofs.json` | `bbc3ba010525f23ee53b0e8f88eccebf77fc7bd0cc029abd71ec91de2fe5efc9` |
| `typesetting/full-book/objects-2026-12-proofs.json` | `1903ce4a90972bf26bd5c0688a4266fbd8a3d06a44a8143aa0c70622a6e34ed8` |
| `typesetting/full-book/build/book.pdf` | `08e39193c1c326a1e3cea8cfccfeab978ac4fdf9364295186bddaba64f5a22e1` |
| `typesetting/full-book/build/answer-key.pdf` | `ea9a8931a427e5140eaa9bd194b3aa9d2dc5d3e5c39bd7f6d32fdfa40c39caf3` |
