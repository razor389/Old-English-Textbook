# Unit 15 full-book proof review of Cook IX.30.1–2

27 December 2026 · oec-tj9v · Late · base `806ed12`

**Pass for both volumes.** Five pages changed. The rule, exercises, key and both glossary entries agree on *nē* “nor”. The printed folios, running heads and margins are intact.

## Visual inspection

I inspected all five changed contact sheets and the four corresponding folio sheets at their saved resolution. I read the five changed pages in the full 150 dpi combined renders and checked the break before example 7 on learner p. 519.

| Volume | Contact | Folio sheet | Physical page | Printed page | Finding |
| --- | --- | --- | --- | --- | --- |
| Learner | 034 | 023 | 530 | 518 | The oath rule gives *nē* after a prohibition. Example 7 begins the facing page with its translation and explanation. |
| Learner | 035 | 023 | 545 | 533 | The two prompts retain their respective helps. The direction to use *nē* twice belongs to 30.1. |
| Learner | 053 | 035 | 833 | 821 | *Ne* and *nē* have separate entries, with the macron clearly visible. |
| Learner | 058 | 039 | 913 | 901 | “Nor” points to *nē*. Both directions list 30.1, 32.5, 39.7 and 48.7. |
| Key | 023 | 016 | 366 | 362 | Two *nē ðurh* phrases continue the command. The note identifies both verbs with short *ne* in 30.2, *swęre* and *meaht*. |

The folio sheets show consecutive printed pages 517–540, 805–828, 901–924 and 357–380 respectively. The last includes the key transition from Unit 15 on p. 374 to Unit 16 on p. 375. No clipped type, displaced help, detached heading or missing diacritic appeared in the reviewed changes.

## Verification

I rehashed both sets of 1,459 combined page images and all 198 proofs in each assembly. The saved baseline `build/coordination-2026-12/proofs.json` matches `typesetting/full-book/farewell-2026-12-proofs.json`. The differences agree with `pagechanges.json` and `proof-differences.json` in the revision build directory. The other 967 learner and 487 key pages are byte-identical. Matching by filename, proof type and ordered page list preserves every sheet. The other 87 contact sheets, all 62 folio sheets and all 44 full-size proofs match the baseline byte for byte. Earlier inspection stands for the unchanged material outside the visual sample.

Each physical page occurs once in each of the contact and folio series. The 44 full-size proofs cover the 33 navigation pages and 11 inserted blanks. I verified the 41 source PDFs and 1,415 source image hashes, the links between the raster manifests, and the PDF hashes against the checks, pagination, navigation and render records. The comparison records 1,415 exact body and header matches with zero mismatches or guard flags.

| File | Pages or proofs | SHA-256 of file bytes |
| --- | ---: | --- |
| `typesetting/full-book/build/book.pdf` | 971 | `75a8724dc50bc2c022b2dbf1661fce8b92c7519f77336aa93d68191f1409d1aa` |
| `typesetting/full-book/build/answer-key.pdf` | 488 | `0cf5d4815e1de3d466b0035d56d8e93ddd0eb09ed9d94189d0c791e74a041e97` |
| `build/full-book/raster/proofs.json` | 198 | `32520ded5380ebb97c616c2257005d32777f2bbef6f53866481673c7f33d6e92` |
