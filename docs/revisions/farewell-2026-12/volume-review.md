# Unit 18 in the assembled volumes

**Final assembly accepted · oec-y0n5 · 27 December 2026.** I hashed both final PDFs in `typesetting/full-book/build/` and verified the identities, lengths and page ranges against `checks.json` and `pagination.json`. The checks passed. The final SHA-256 of `checks.json` is `574175d2a28369d874e657037f86c7f67680f3d4636b07fb709262391324db11`.

| PDF | Pages | Unit 18 physical pages | Printed folios | Verified SHA-256 |
| --- | ---: | --- | --- | --- |
| `book.pdf` | 971 | 721–784 | 709–772 | `b48f8e6fac435e02e4970164c6149deb680ad7791f641088c4876e71bee74d7f` |
| `answer-key.pdf` | 488 | 457–488 | 453–484 | `9650471dd64303e8d198377741f9af1c15f2745ae8579e876cfe1a1d25c0ee79` |

## Final index correction

I compared the first assembly in `build/farewell-2026-12/first-assembly-combined.json` with the final `build/full-book/raster/combined.json`, verifying all PNG hashes in both manifests. The first learner PDF had SHA-256 `656bad6d87b2db81bb22a3ac546896835e99d584e2b07de4aeb9f8ba7026bb4e`. The key PDF is unchanged. All 488 key images and 970 of 971 learner images match, including every Unit 18 and glossary page. I matched the 120 pages reviewed below to my private proofs again.

The sole change is on learner physical p. 961, printed p. 949. I inspected both images at full size. All 111 differing pixels fall within the final digit of the *ofðyncean* reference under “Impersonal constructions”, which now reads **738**. I checked both locations. Page 735 contains the paradigm. “Be grieved” on p. 738, physical p. 750, explains the dative experiencer and the clause introduced by *ðæt*. This agrees with `index-locations.json`. The ordered index check passed for all 501 numeric annotations.

## Scope and method

I rendered 120 physical pages directly from the first assembly with Ghostscript 10.08.0 at 150 dpi in RGB. I visually reviewed every page in groups and opened selected paradigms, exercises, key entries, the complete reading, note 14 and changed dictionary entries at full size. On all 119 numbered pages I checked the folio against the page label and compared the first 1,328 scanlines with the retained standalone proof, checking the source PDFs and PNGs against the pagination and source manifests. All matched.

The learner review includes physical pp. 720–785, from the last Unit 17 notes through the opening of the sound history appendix. The key review includes physical pp. 455–488, from the end of Unit 17 through the last page of the volume. Physical p. 456 is the expected blank verso. Running heads alternate correctly. I found no missing or reordered pages, clipped characters, collisions or obscured table labels.

| Glossary | Changed standalone pages | Changed learner physical pages | Printed folios | Physical neighbors also inspected |
| --- | --- | --- | --- | --- |
| Old English–English | 37, 47–57 | 833, 843–853 | 821, 831–841 | 832, 834, 842, 854 |
| English–Old English | 58–59 | 912–913 | 900–901 | 911, 914 |

## Exercises and reading

The learner and key have the same 60 distinct task headings in order and six **Change** exercises each. All 47 Cook XII, XIII.44–48 prompts match the source inventory once in each volume, allowing for PDF spacing and hyphen encoding. Page references below use printed folios.

- Learner p. 748 and key p. 467 distinguish the reflexive dative *ēow* in 46.1 from any named object of fear. Key p. 476 has the additional genitive in 48.6, *ne ofðynce ēow* and the alternative *nē ēow ne ofðynce*. Learner pp. 759–760 and key p. 477 show *nāhwæðer nē ęrian nē rīpan* and *hrædlice*.
- The full 226-word reading is on learner p. 761 with all 29 superscripts. Its text matches the active contract through *ðæt wē mægen ūs geręstan*. Page 762 has the 26 line openings. The help on pp. 765–766 and 768, R03 on p. 769 and its answer on key p. 481 show how the men have different roles with invariant *ðe* at 176.13 and 176.19–20. The answers on pp. 480–482 distinguish the addressees of *Nimað* and the proposed departure from completed actions.
- All 22 original notes match the corrected contract in both volumes. Learner p. 772 and key p. 484 show *Bēowulf*, *grētte þā* and *ōðerne* in note 14. The printed quotation wraps as prose. The source record retains the verse line breaks.
- The glossaries distinguish *ne* and *nē* on p. 821 and include the 48.7 pairing and “nor” on pp. 900–901. The entry for *tō* continues legibly across pp. 831–832 through *tō middes dæges* and *tō hlāforde*. Page 833 keeps relative *ðe* distinct from *ðē* and includes *ongēan ðætte*. Existing duplicated wording under “need” is recorded in the [glossary review](glossary-review.md).

**Optional copyedit.** Key p. 477, 48.9, describes the purpose in third-person narration, “so that they may not perish.” A direct gloss “so that you may not perish” would make the person of *gē* more explicit. The English prompt, Old English model and second-person plural analysis already agree. This is a wording point in the standalone copy and does not affect assembly.
