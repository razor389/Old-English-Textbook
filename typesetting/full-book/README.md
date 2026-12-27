# Complete course volumes

| Volume | Physical pages | Contents |
| --- | ---: | --- |
| [Learner’s Book](book.pdf) | 971 | Pronunciation, Units 1–18, sound history, both glossaries, linked contents and grammatical index |
| [Answer Key](answer-key.pdf) | 488 | Pronunciation answers, Units 1–18 keys and linked contents |

The learner volume has twelve Roman-numbered front-matter pages, 942 Arabic-numbered component pages (936 content pages and six blank versos), and a seventeen-page index at printed pages **943–959**. The key has four front-matter pages and 484 Arabic-numbered pages (479 content pages and five blank versos). Components begin on rectos; title and deliberate blank pages omit visible folios.

The index has **450 entries under 112 substantive headings**, 75 see headings and 32 see-also groups. Its **501 printed page references** derive from 369 actual explanation/paradigm targets. Contents links, nested PDF bookmarks and continuous page labels are verified. The learner volume contains no answer keys.

The [manifest](../../book/contents.json) and [current inventory](../../book/proposals/coordination-components.json) bind 41 components and 123 source identities. The [preservation record](../../book/preservation.json) gives the 22 changes from checkpoint `806ed12` for Unit 15, its key, both dictionaries, the registers and two copied references in later contracts. The earlier [opening integration](../../docs/revisions/opening/book-integration.json) identifies the preceding changes. Each fragment preserves the accepted component body and adds reversible navigation and local setup.

## Reproduction

On a fresh checkout first run `python -B docs/revisions/practice-2026-12/check_checkout.py`. The manifest still binds four TeX inputs with Windows line endings. Git stores LF for these files. If the check lists them, run the same command with `--restore` before the book and glossary checks. The [helper](../../docs/revisions/practice-2026-12/check_checkout.py) only restores files whose accepted SHA-256 it can reproduce by changing LF to CRLF. It stops if any TeX content differs.

Run from the repository root with the configured LuaLaTeX, Cambria, Xpdf, Ghostscript and PowerShell/System.Drawing installation:

```powershell
python -B -X utf8 scripts/build_full_book.py --stage all
python -B -X utf8 scripts/check_full_book.py
python -B -X utf8 scripts/render_full_book.py sources --jobs 4
python -B -X utf8 scripts/render_full_book.py source-pixels --jobs 4
python -B -X utf8 scripts/render_full_book.py combined --jobs 4
python -B -X utf8 scripts/render_full_book.py compare --jobs 4
python -B -X utf8 scripts/render_full_book.py proofs --jobs 4
```

The builder verifies all protected and source identities, generates 41 fragments, resolves the index from actual labels, and recompiles until pagination stabilizes. `--stage assemble` resets the index placeholder; use `--stage compile` for subsequent compilation of an existing assembly. Rebuilding does not promote PDFs automatically.

The checker compares all **1,415 component pages** in complete text, verifies every source body after removing only allowed navigation commands, checks answer separation, headers, folios, destinations, bookmarks and labels, and binds all 501 numeric index links to their actual visible rows and targets. The renderer compares decoded body/header RGB pixels at 150 dpi through 225 mm, with a full-width 224–226 mm blank guard separating the changed folio. Footer proofs are inspected separately.

## Current acceptance

The [export receipt for 30.1](coordination-2026-12-export-review.json) identifies both PDFs and records [text parity](text-parity.json), [pagination](pagination.json), [navigation](navigation.json), [index locations](index-locations.json), [checks](checks.json) and [pixel comparison](raster-comparison.json). All 1,415 component pages match their standalone editions. Of the 1,459 full page images, 1,454 match the [previous edition](farewell-2026-12-export-review.json).

The [page review](../../docs/revisions/coordination-2026-12/volume-review.md) covers the five changed pages and their neighbors. The [navigation review](../../docs/revisions/coordination-2026-12/navigation-review.md) checks all 23 Unit 15 index references and four repositioned bookmarks. The [proof review](../../docs/revisions/coordination-2026-12/sheets-review.md) covers the five changed contact sheets. All 62 folio sheets and 44 full-size navigation images match the [previous proofs](farewell-2026-12-proofs.json). See the [current proof manifest](coordination-2026-12-proofs.json).

After copying accepted PDFs, run `python -B -X utf8 scripts/check_full_book.py --retained` to verify both retained copies.
