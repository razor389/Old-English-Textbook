# Unit 8 integration proof sheets

**Visual review for oec-ky4d, 26 December 2026.** The learner unit occupies printed pp. 203–231 and the key pp. 153–176. Both Unit 8 openings are on right-hand pages. Learner physical pages 214 and 244 are blank versos without printed folios. The key passes directly from Unit 7 to Unit 8 and from Unit 8 to Unit 9.

I resolved all 15 names in `build/relatives-2026-12/proof-differences.json` against the artifact paths in `build/full-book/raster/proofs.json`. I inspected each PNG in `build/full-book/raster/proofs/8967f72b54edef6c286b/` at its saved dimensions, 1008 × 1642 pixels for the nine contact sheets and 974 × 1471 for the six full-size proofs. The sheets show continuity and placement. The separate Unit 8 review covers the full-size body pages.

## Contact sheets

| Sheet | Physical pages | Observations |
| --- | --- | --- |
| learner-contact-001 | 1–16 | Unit 8 occupies facing contents pages vi and vii. The pronunciation guide opens on printed p. 1 at physical page 13. |
| learner-contact-014 | 209–224 | The last Unit 7 notes on 201 precede the blank facing Unit 8 on 203. The interrogative and adjective tables follow in order. |
| learner-contact-015 | 225–240 | The reference tables on 213 lead into relative clauses on 214. Practice begins on 219. Cook I.8 ends on 224, followed by the ship and merchant readings on 225 and 226. |
| learner-contact-016 | 241–256 | Cook’s long note resumes on 229. Cumulative practice and source notes occupy 230 and 231. The blank faces Unit 9 on 233. |
| learner-contact-060 | 945–960 | The English glossary ends on 942 opposite the opening of the grammatical index on 943. The two columns remain distinct. |
| learner-contact-061 | 961–971 | The index continues from 949 through the final entry on 959. Unused space on the sheet lies outside the volume. |
| key-contact-010 | 145–160 | The Unit 7 sources on 152 face the Unit 8 opening on 153. A1–8 occupy 153–156. |
| key-contact-011 | 161–176 | A9 keeps its two tables and explanation together on 157. The answers to Cook I.8 occupy 166–169. The two dialogues follow on 170–172. |
| key-contact-012 | 177–192 | R3–5 complete the merchant answers on 173. The cumulative answers occupy 174–175, followed by sources on 176 facing Unit 9 on 177. |

## Full-size proofs

| Learner proof | Printed page | Observations |
| --- | --- | --- |
| learner-page-0006 | vi | Unit 8 §§1–6 start on 203, 205, 207, 210, 214 and 217. The heading stays with all six entries. |
| learner-page-0007 | vii | §§7–11 and the source notes point to 219, 223, 225, 226, 230 and 231. Unit 9 begins on 233. Leaders and page numbers align. |
| learner-page-0955 | 943 | Accusative points to the cognate object on 218. The adjectives entry continues into the second column and refers to syncope on 61 and 208. |
| learner-page-0959 | 947 | Emphasis directs readers to agreeing self on 211. The cross-references for distributives and do-support fit. |
| learner-page-0966 | 954 | Pronominal adjectives refers to 210–211. Questions distinguishes direct questions on 203–205 from dependent questions on 234. R retains its first entry. |
| learner-page-0967 | 955 | Reflexive constructions refers to reinforcement on 212. Relative clauses continues into the second column. The references to 214 and 216 and the forms ðe and bewęndan are clear. |

The full-size proofs show clear macrons, eth, æ and ę. I found no stranded heading, displaced folio, clipped entry or break in the sequence.

## Verification before the index link adjustment

I recalculated the SHA-256 digests of all 198 current images. Each matched the manifest. The previous manifest in `build/relatives-2026-12/proofs.json` is byte-identical to the signed Unit 7 manifest. All filenames, proof kinds and physical page lists match across versions. The only changes are the 15 images described above. All 183 other proofs match Unit 7 by digest, including 83 contact sheets, 62 folio sheets and 38 full-size pages. Contact and folio sheets each cover every physical page of both books exactly once in order.

I recalculated the candidate PDF digests before the adjustment. The corresponding checks and proof manifest are preserved in `build/relatives-2026-12/pre-index-checks.json` and `build/relatives-2026-12/pre-index-proofs.json`.

| File at first inspection | SHA-256 |
| --- | --- |
| `build/full-book/raster/proofs.json` | `ff96589121ed3d893c1fbea95ab7363dee8c4edddf988ba05ff872e83331dd90` |
| `typesetting/full-book/subjunctive-2026-12-proofs.json` | `65d6ecfd20be364e710ce90493b55deb7df7a399577a3a08d48d34aa15dbdc96` |
| `typesetting/full-book/build/book.pdf` (971 pages) | `15b24e60f4a7bf16f26bc1eb6325ec14ed1cab46119a6be39aa491fc33e61e77` |
| `typesetting/full-book/build/answer-key.pdf` (488 pages) | `a4fea9a20d9d3b17c563e48e54a49e03becc8e04e15abb17cf282af12e3f2e95` |

## Final verification and decision

I recalculated the digests of all 198 final PNGs in `build/full-book/raster/proofs/090a041a8a71bfd47364/`. Their filenames, types, page lists and digests match `build/relatives-2026-12/pre-index-proofs.json`. All 1,459 individual page images also match the corresponding entries in `build/relatives-2026-12/pre-index-combined.json` by digest. The visual observations above therefore apply to the final volumes.

One index destination changed. I checked the entry “inflected relative with or without ðe” on p. 955 against the PDF navigation report. Annotation 25 on physical page 967 now leads to §5 on printed p. 214, physical page 226, where the opening paragraph presents both constructions. The separate reference to case within the clause still leads to the lower paragraph on that page.

I verified both final PDF hashes against `typesetting/full-book/checks.json` and the final page render records.

| Final file | SHA-256 |
| --- | --- |
| `build/full-book/raster/proofs.json` | `fb860a1a3d5e55d80425ec988595fe212d97a9f7339ad3f4516cda933597df65` |
| `typesetting/full-book/build/book.pdf` (971 pages) | `37a1159e4cdf08a9099f99c81e578ed225bee6c40e7362b68b9deaa6adfb9d33` |
| `typesetting/full-book/build/answer-key.pdf` (488 pages) | `a4fea9a20d9d3b17c563e48e54a49e03becc8e04e15abb17cf282af12e3f2e95` |

**Accepted for Unit 8 integration.** No material issue remains in the changed proofs. Independent reviewer, 26 December 2026.
