# Complete A4 volumes

| Volume | Physical pages | Opening matter | Component pages | Blank versos in body | Index pages |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Learner’s Book](book.pdf) | 615 | 10 | 582 | 12 | 11 |
| [Answer Key](answer-key.pdf) | 284 | 4 | 270 | 10 | — |

The complete edition runs to 899 pages. Print at actual size on A4 with two-sided long-edge binding. Each component starts on a right-hand page. The first page of each component has a local title and no running head. Subsequent pages carry the title inside and the folio outside at the top. PDF page labels distinguish Roman front matter and Arabic pagination.

The [learner contents](book.pdf#page=3) link to 280 entries and the [key contents](answer-key.pdf#page=3) to 19. The pronunciation guide and Units 1–18 have separate keys. The learner book continues with [sound history](book.pdf#page=503), [Old English–English](book.pdf#page=511) and [English–Old English](book.pdf#page=547). The [grammatical index](book.pdf#page=605) runs from printed page 595 to 605. It has 450 entries and 497 printed page references derived from 370 distinct destinations.

## Reproduction

The [manifest](../../book/contents.json) and [source inventory](../../book/proposals/a4-components.json) identify 41 components and 123 source files. The [preservation record](../../book/preservation.json) covers the entire course boundary. To regenerate the individual parts see the [typesetting guide](../README.md#reproduction). To assemble the volumes from the accepted parts, run the following from the repository root with LuaLaTeX, Cambria, Xpdf, Ghostscript and PowerShell with System.Drawing.

~~~powershell
python -B docs/revisions/practice-2026-12/check_checkout.py
python -B -X utf8 scripts/build_full_book.py --stage all
python -B -X utf8 scripts/check_full_book.py
python -B -X utf8 scripts/render_full_book.py sources --jobs 4 --output build/full-book/raster/a4
python -B -X utf8 scripts/render_full_book.py source-pixels --jobs 4 --output build/full-book/raster/a4
python -B -X utf8 scripts/render_full_book.py combined --jobs 4 --output build/full-book/raster/a4
python -B -X utf8 scripts/render_full_book.py compare --jobs 4 --output build/full-book/raster/a4
python -B -X utf8 scripts/render_full_book.py proofs --jobs 4 --output build/full-book/raster/a4
~~~

The builder verifies source identities, generates 41 fragments, and resolves all index entries from actual labels. Compilation repeats until pagination stabilizes. Assembly alone resets the index placeholder. Keep the checked standalone sources and PDF together. Rebuilding the volumes leaves the retained PDFs in place for comparison.

Verify the full text and page images, the new contents and index, all headers and the blank versos before promoting the PDFs. The comparator checks the whole page at 150 dpi except for the number at the outer corner of a running page. It compares the entire opener and checks every page for colored pixels before masking. Printed folios are verified separately. After copying approved PDFs here, run `python -B -X utf8 scripts/check_full_book.py --retained`. The retained check uses the labels and logs of the current assembly.

## Acceptance

The [A4 review](../../docs/revisions/a4/README.md) and [export receipt](a4-export-review.json) cover both retained PDFs. See [pagination](pagination.json), [navigation](navigation.json), [index locations](index-locations.json), [text parity](text-parity.json), [checks](checks.json), [pixel comparison](raster-comparison.json) and the [proof manifest](a4-proofs.json). The earlier [small edition](darkness-2026-12-export-review.json) is recoverable at `99f565b`.
