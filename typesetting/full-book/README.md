# Complete course volumes

| Volume | Physical pages | Contents |
| --- | ---: | --- |
| [Learner’s Book](book.pdf) | 971 | Pronunciation, Units 1–18, sound history, both glossaries, linked contents and grammatical index |
| [Answer Key](answer-key.pdf) | 488 | Pronunciation answers, Units 1–18 keys and linked contents |

The learner volume has twelve Roman-numbered front-matter pages, 942 Arabic-numbered component pages (935 content pages and seven blank versos), and a seventeen-page index at printed pages **943–959**. The key has four front-matter pages and 484 Arabic-numbered pages (478 content pages and six blank versos). Components begin on rectos; title and deliberate blank pages omit visible folios.

The index has **450 entries under 112 substantive headings**, 75 see headings and 32 see-also groups. Its **501 printed page references** derive from 368 actual explanation/paradigm targets. Contents links, nested PDF bookmarks and continuous page labels are verified. The learner volume contains no answer keys.

The [manifest](../../book/contents.json) and [current inventory](../../book/proposals/practice-components.json) bind 41 components and 123 source identities. The [preservation record](../../book/preservation.json) gives the exact 19 changes from checkpoint `28f840f` for the four revised components, their contracts, the registers and the lookup tables. The earlier [opening integration](../../docs/revisions/opening/book-integration.json) identifies the preceding changes. Each fragment preserves the accepted component body and adds reversible navigation and local setup.

## Reproduction

On a fresh checkout first run `python -B docs/revisions/practice-2026-12/check_checkout.py`. The previous edition recorded 17 unchanged TeX inputs with Windows line endings. Git stores LF for these files. If the check lists them, run the same command with `--restore` before the book and glossary checks. The [helper](../../docs/revisions/practice-2026-12/check_checkout.py) only restores files whose accepted SHA-256 it can reproduce by changing LF to CRLF. It stops if any TeX content differs.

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

The checker compares all **1,413 component pages** in complete text, verifies every source body after removing only allowed navigation commands, checks answer separation, headers, folios, destinations, bookmarks and labels, and binds all 501 numeric index links to their actual visible rows and targets. The renderer compares decoded body/header RGB pixels at 150 dpi through 225 mm, with a full-width 224–226 mm blank guard separating the changed folio. Footer proofs are inspected separately.

## Current acceptance

The [December export receipt](practice-2026-12-export-review.json) binds these two PDFs to [complete text parity](text-parity.json), [page accounting](pagination.json), [navigation](navigation.json), [index locations](index-locations.json), [checks](checks.json) and [pixel comparison](raster-comparison.json). All 1,413 body pages match their standalone editions. Of 1,459 rendered pages, 1,379 are byte-identical to the reviewed opening page images. Independent reviewers inspected the [66 changed component pages](../../docs/revisions/practice-2026-12/volume-review.md), [contents page iv and all 17 index pages](../../docs/revisions/practice-2026-12/navigation-review.md). The [proof manifest](practice-2026-12-proofs.json) covers all contact sheets, folios and navigation pages.

All 62 folio sheets have the same checksums as the [previous proof set](opening-2026-11-02-proofs.json). Reviewers inspected all ten changed contact sheets. The earlier [export receipt](opening-2026-11-02-export-review.json) and the [opening index review](../../book/reviews/opening-index-semantic.json) apply at their historical checkpoint. After copying accepted PDFs, run `python -B -X utf8 scripts/check_full_book.py --retained` to check the retained copies independently.
