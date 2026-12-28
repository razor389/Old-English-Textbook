# A4 learner volume, running heads and folios

Independent assembly review for `oec-z3cl`, 2026-12-27. **Pass** for the headers of all 615 physical pages and the first 31 learner contact sheets.

## Evidence

I verified the learner PDF against `typesetting/full-book/checks.json` and `pagination.json`, then checked the render and proof manifests, all 615 learner image digests and the assigned sheet digests.

| File | SHA-256 |
| --- | --- |
| `typesetting/full-book/build/book.pdf` | `683af278e5d6f94732174aa84f6e02f2d16045af5cf372dcbb631260a974edc7` |
| `typesetting/full-book/pagination.json` | `6dd0abee3bc793b07b8934a206c0786a407f23c8be39be75b0ce9ddc1255d9c4` |
| `build/full-book/raster/a4/proofs.json` | `e0768eaf4089cf538939770d8c0daf9b6d4abdd97b70322f85269270186f0559` |

I inspected all 44 learner folio sheets, grouping the headers at native 150 dpi with physical page numbers for comparison. I also checked the first line extracted by `pdftotext -raw` on each running page for the expected folio, side and title consistency.

## Findings

- All 580 running pages show the expected bold outer folio, italic inner title and intact rule. Even numbers are on the left and odd numbers on the right. The front matter shows ii–x. The Arabic page label is the physical page number less ten.
- The title page and 22 component openers omit the title strip, rule and folio. The twelve blank versos are physical pp. 18, 46, 80, 96, 136, 182, 206, 234, 366, 502, 546 and 604.
- Glossary heads identify the correct direction. The grammatical index keeps its running head and folio on physical p. 605, printed p. 595, and continues through printed p. 605.
- I inspected reduced learner contact sheets 001–031, physical pp. 1–496. No unexpected blank, misplaced opening, clipping or disrupted spread was visible. At native size, physical p. 52 keeps Unit 3 §5 with its table. The sparse physical p. 365 completes Unit 15 note 6 and carries note 7 across from p. 364.

The comparison records 582 matched learner component pages and no flags. Contact sheets 032–039 and the separate full-page proofs are outside this review.
