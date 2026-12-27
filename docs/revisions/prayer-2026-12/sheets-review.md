# Full-book proof review of Alfred’s prayer

27 December 2026 · oec-n865 · Late · base `616d5bc`

**Pass for both volumes.** The prayer, its vocabulary, R02 and the Old English glossary agree on *hiera*. The complete construction help now faces the reading. I found no clipping, stranded headings, missing notes or interruptions to the folio sequence.

## Visual inspection

I inspected the following images at the saved dimensions. Page numbers in filenames are physical PDF positions.

| Images | Learner | Key | Pixels |
| --- | --- | --- | --- |
| All changed contacts | 035, 036, 052 | 024 | 1008 × 1642 |
| Folio sheets covering the changes | 024, 035 | 016 | 1988 × 1546 |
| All changed combined pages at 150 dpi | 558–562, 824 | 376 | 974 × 1423 |

The learner’s vocabulary on printed pp. 546–547 leads to the construction help on p. 548. The prayer and its nine notes fit on p. 549. R01–R05 fit on p. 550. The answer on key p. 372 distinguishes the two possessors and explains the dative and genitive. The learner ends Unit 15 on p. 551, leaves the verso blank without a printed number and opens Unit 16 on p. 553. The key passes directly from p. 374 to Unit 16 on p. 375.

I compared the earlier and current glossary on printed p. 812. The right column now has one *hiera* reference to *hē* between *hiene* and *hīeran*. The old *hīera* correction has gone. The variants *heora* and *hira* and the final *hīw* entry remain legible. A separate copyediting point predates this change. In the left column *hęrian* repeats “praise” after its usage notes.

## Verification and limits

I verified the candidate PDF bytes against the checks, pagination, combined render and comparison records. The current proof manifest names pagination SHA-256 `cd63f2e47f7436ae967e5863957bf478395342fdcd1da7ad6204108cf4d6dc32` and matches the current comparison. The saved baseline `build/prayer-2026-12/proofs.json` matches `typesetting/full-book/dictionaries-2026-12-proofs.json`.

I recomputed both sets of 198 proof hashes and compared the page assignments by filename. The 88 other contacts, all 62 folio sheets and all 44 full-size proofs match the earlier acceptance. Every physical page appears once in each of the contact and folio series. Full-size proof coverage is unchanged at 16 front matter pages, 17 index pages and 11 inserted blanks. The file differences agree with `proof-differences.json`.

I verified the old and new combined page image hashes. The 961 identical learner pages and 487 identical key pages agree with `pagechanges.json`. I also checked all 41 source PDF hashes and 1,411 source image hashes. Every retained page has matching source and combined body and header pixel digests in the comparison, with zero guard flags. Unchanged proof pages retain their prior visual acceptance. This check covers page appearance and sequence. It does not test PDF link destinations.

## Verified SHA-256 of file bytes

| File | Pages or proofs | SHA-256 |
| --- | ---: | --- |
| `typesetting/full-book/build/book.pdf` | 967 | `582da6423e6242814444229fcd00b4eb228803afa00aa1c8e161808dca3f79b5` |
| `typesetting/full-book/build/answer-key.pdf` | 488 | `eafe1dcfd41efd4dacd7d9da5e2f9ba4fc476f84250b4af701e10eca3346114e` |
| `build/full-book/raster/proofs.json` | 198 | `6436d2fb3f11076ad6f51b2901bca62a8ce3fde09fcfe705f80828a60c011d13` |
