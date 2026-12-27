# Complete course volumes

| Volume | Physical pages | Contents |
| --- | ---: | --- |
| [Learner’s Book](book.pdf) | 967 | Pronunciation, Units 1–18, sound history, both glossaries, linked contents and grammatical index |
| [Answer Key](answer-key.pdf) | 488 | Pronunciation answers, Units 1–18 keys and linked contents |

The learner volume has twelve Roman-numbered front-matter pages, 938 Arabic-numbered component pages (932 content pages and six blank versos) and a seventeen-page index at printed pages **939–955**. The key has four front-matter pages and 484 Arabic-numbered pages (479 content pages and five blank versos). Components begin on rectos. Title pages and deliberate blank pages omit visible folios.

The index has **450 entries under 112 substantive headings**, 75 see headings and 32 see-also groups. Its **501 printed page references** derive from 370 actual explanation/paradigm targets. Contents links, nested PDF bookmarks and continuous page labels are verified. The learner volume contains no answer keys.

The [manifest](../../book/contents.json) and [inventory](../../book/proposals/darkness-components.json) bind 41 components and 123 source identities. The [preservation record](../../book/preservation.json) gives the 63 changes from checkpoint `1f67c17`. The Unit 1 lesson, key and both glossaries have textual changes. The other 37 PDFs were reset from the same sources with the labels in black.

## Reproduction

On a fresh checkout run `python -B docs/revisions/practice-2026-12/check_checkout.py` to verify the TeX input bytes. All current TeX files use LF. The [helper](../../docs/revisions/practice-2026-12/check_checkout.py) also supports historical editions whose inputs used Windows line endings.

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

The checker compares all **1,411 component pages** in complete text, verifies every source body after removing only allowed navigation commands, checks answer separation, headers, folios, destinations, bookmarks and labels, and binds all 501 numeric index links to their actual visible rows and targets. The renderer compares decoded body/header RGB pixels at 150 dpi through 225 mm, with a full-width 224–226 mm blank guard separating the changed folio. Footer proofs are inspected separately.

## Current acceptance

The [export receipt](darkness-2026-12-export-review.json) identifies both PDFs and records [text parity](text-parity.json), [pagination](pagination.json), [navigation](navigation.json), [index locations](index-locations.json), [checks](checks.json) and [pixel comparison](raster-comparison.json). All 1,411 component pages match their standalone editions. The English glossary ends on printed page 938. The index starts on printed page 939, as in the [previous edition](prayer-2026-12-export-review.json).

The [ink review](../../docs/revisions/darkness-2026-12/ink-review.md) compares the black labels and [channel checks](../../docs/revisions/darkness-2026-12/ink-pages.json) verify monochrome pages. The [navigation review](../../docs/revisions/darkness-2026-12/navigation-review.md) checks the direct index link to *ðīestru* on printed p. 18. The [sheet review](../../docs/revisions/darkness-2026-12/sheets-review.md) covers the [proof manifest](darkness-2026-12-proofs.json).

The combined volumes have 68 changed page images and 1,387 that match the previous edition. The changes affect 43 contact sheets and four full-size pages. All 62 folio sheets match. These counts describe the result of the reflow. The [larger-page trials](../large-page/README.md) compare US Letter and A4.

After copying accepted PDFs, run `python -B -X utf8 scripts/check_full_book.py --retained` to verify both retained copies.
