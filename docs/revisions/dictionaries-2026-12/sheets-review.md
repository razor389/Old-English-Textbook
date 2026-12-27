# Full-book proof review of the dictionary revision

27 December 2026 · oec-rkfq and oec-tvhx · Late · base `fba29ff`

**Pass for both volumes.** The English–Old English glossary ends on printed p. 938. The grammatical index begins on the facing recto, p. 939, exactly as the contents on p. xii indicate. All 17 index pages are present. The last printed page is 955.

## Visual inspection

I inspected all 35 changed proofs in the manifest for pagination `e82c26350f9f698422f176c5e0b9e52662fb61d9e09674359dbb44452f45be2d`. The dimensions below are the saved pixel dimensions. Page numbers in filenames are physical PDF positions.

| Proof | Files inspected | Pixels | Identical to previous edition |
| --- | --- | --- | ---: |
| Contact | Learner 001, 029, 050–061 and key 020 | 1008 × 1642 | 77 of 92 |
| Folio | Learner 040 and 041 | 1988 × 1546 | 60 of 62 |
| Full size | Learner 0012 and 0951–0967 | 974 × 1471 | 26 of 44 |

The contacts show the revised Unit 13 exercise and key, both glossary openings, the change of glossary direction at pp. 842–843 and the transition to the index. The folio sheets show uninterrupted numbering from 925 through 955. The last sheet stops after seven pages. The 18 full-size proofs preserve the two-column index, running heads, special letters and outer folios. The last page contains both “Word formation” and “Word order”. I saw no missing text, clipped columns, displaced headings or unintended blank pages in the changes.

I also inspected the combined 150 dpi renders (974 × 1423) of learner physical pp. 810, 881 and 949–950, and the former glossary ending at 954. Printed pp. 798 and 869 agree on *Ēastęngle* and the supplied genitive *Ēastęngla* in 22.2. The last glossary page still includes *you two* and the three names under Æ, ending with Æthelwulf.

## Four-page shift

The English glossary contracted from 100 to 96 pages. Its first printed page remains 843. The 17 index pages moved from physical 955–971 to 951–967. I decompressed the two sets of PNGs and compared each shifted pair’s first 1,328 filtered scanlines, excluding the footer. All 17 pairs match byte for byte, including the four former end pages. The proof manifest added the full-size views for 951–954 and retired those for 968–971.

| Old physical | Old printed | New physical | New printed | Opening entry |
| ---: | ---: | ---: | ---: | --- |
| 968 | 956 | 964 | 952 | Stress |
| 969 | 957 | 965 | 953 | Suppletion |
| 970 | 958 | 966 | 954 | Verb-second order |
| 971 | 959 | 967 | 955 | Word formation |

## Verification and limits

I verified both sets of 198 proof files and the old and new combined PNGs by SHA-256. The saved baseline manifest matches `typesetting/full-book/coordination-2026-12-proofs.json`. The file differences agree with `pagechanges.json` and `proof-differences.json` in `build/dictionaries-2026-12`. All 163 unchanged proofs are byte-identical. Each physical page occurs once in the contact series and once in the folio series. The 44 full-size views cover all 33 navigation pages and 11 inserted blanks.

At the same physical positions 844 of 967 learner pages and 487 of 488 key pages match the previous edition. The learner changes comprise two Unit 13 pages, 23 Old English glossary pages, 80 English glossary pages and the 18 navigation pages above. Only physical p. 305 changed in the key. I verified all 41 source PDF hashes and 1,411 source image hashes. The comparison records 1,411 matching body and header regions with zero mismatches and zero guard flags. The separate volume and navigation reviews cover page correspondence and PDF destinations.

**Editorial note.** On printed pp. 869 and 937 the English entries “draw near”, “each”, “would have come” and “would rather” repeat a gloss or construction. This wording is unchanged from the baseline. A future copyedit can state each pattern once while preserving the distinctions between senses. This observation does not affect the page or folio checks.

## Verified SHA-256 of file bytes

| File | Pages or proofs | SHA-256 |
| --- | ---: | --- |
| `typesetting/full-book/build/book.pdf` | 967 | `b59fbf33b828d83bd1501f35f502f63a5c70d6a356f1daccc4eee3540cbee2ee` |
| `typesetting/full-book/build/answer-key.pdf` | 488 | `15f7a08f2ac534bdf48f20f05a9e4dd65e3e6c49fce445eaaf6b0bbca3c0d9a1` |
| `build/full-book/raster/proofs.json` | 198 | `369625c6fe55a76d3c2998ee6dded5a16675df1239ceed9d32017ca70fd0ca8e` |
