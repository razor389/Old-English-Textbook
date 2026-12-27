# Unit 9 navigation review

**Pass.** The 49 printed references into Unit 9 reach all 23 intended destinations on 14 learner pages. The reduction from 502 to 501 references in the book is correct. Both PDF hashes match `typesetting/full-book/checks.json` and `navigation.json`.

| Candidate in `typesetting/full-book/build/` | Pages | SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `6fe4df5b7295ee2d025c479c31db188a303c5198d8beef9d425cd193a587ac03` |
| `answer-key.pdf` | 488 | `7fdd9650570ffff570109da25649a920235db6147eac9c3d72425b0ed5b4f481` |

## Why one number disappeared

I compared the printed index and lesson with the edition at `82dd40b`. On index p. 943, **Accusative** under **actor of an infinitive** formerly listed 235 and 236. The explanations of commands with *hātan* and perceived actions with *gesēon* now both begin on p. 236. The single 236 links to the first explanation (`section*.397`), with the second (`section*.398`) below it. **Infinitives** on p. 949 links to each separately, as do **Commands** on p. 945 and **Perception** on p. 952. This is the only reduction. All 450 entries retain their original target lists and all 369 anchors remain.

## Unit 9 destinations

I checked each anchor in `book/grammar-index.json` against its unique line in `typesetting/ch09/chapter-09.tex`, the cited text in `chapters/ch09/student.md` and the actual passage at the PDF destination.

| Printed pages | Links | Targets | Content checked |
| --- | ---: | ---: | --- |
| 233–235 | 12 | 4 | Content clauses with *ðæt*, mood, reported person and time, verb order, dependent questions and the addressee |
| 236–237 | 8 | 3 | Commands, perception and object predicates |
| 238–239 | 12 | 7 | Wishes, refusal, preference, accompaniment, predicative *ðæt ðe*, partitives and apposition |
| 247–248 | 4 | 3 | *sunu*, *rīce* and the agent noun *geðeahtend* |
| 252–254, 256 | 7 | 5 | *manig*, *behēfe*, mixed agreement, direct address and *fręmman* |
| 262 | 6 | 1 | Temporal *on*, intransitive *slēan*, objective genitive, causal *for-ðām* and frequency |

All 51 evidence quotations match the master. Two cite the same paragraph on line 333. Both **Genitive** on p. 948 and **Partitive expressions** on p. 952 lead to *hwilc ēower* at the foot of p. 238. The paragraph continues with *sume hiera* on p. 239. **Apposition** correctly opens at the following paragraph on *hīe sume*.

## Contents and index proofs

I compared PDF text inside the link rectangles with the printed folios, page labels, named destinations and bookmarks. All 279 learner and 19 key contents links agree. All 132 learner and 14 key Unit 9 bookmarks reach their headings. Learner contents vii gives the revised sequence, including the two readings on pp. 264–265 before Cook II.9–12 on p. 268. Unit 9 spans learner pp. 233–274 and key pp. 177–202. Unit 10 opens on pp. 275 and 203 respectively.

All 1,066 learner and 19 key internal links resolve. Each of the 501 numerical references matches its printed number and target. The 202 cross-references span 286 link rectangles. I checked all 187 named index headings at their destination coordinates.

I rendered 105 proof pages independently with Ghostscript at 150 dpi and compared them with the frozen proofs for `82dd40b`. I visually inspected learner contents iii–xii, key contents iii, both unit openings, every indexed Unit 9 page and all 17 index pages (printed 943–959, physical 955–971). The navigation pages that changed visually were learner vii and index pp. 943–945 and 947–958. Headings, column breaks, continuations, special letters and folios remain legible. I found no outstanding navigation issue.
