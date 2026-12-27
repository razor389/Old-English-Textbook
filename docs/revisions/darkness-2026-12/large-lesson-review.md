# Unit 1 · Letter and A4 lesson proofs

**Both pass. A4 gives the stronger reading spread.** The entire Creation passage and all 13 help rows occupy page 12. Opposite them, page 13 contains the directions, all eight questions and the full review. Both short readings fit on page 11. The tradeoff is a vocabulary table over pages 6–8, with only three entries on the first page and four on the last. The repeated headings keep the columns clear.

Letter fits the vocabulary on pages 7–8. The last three help rows continue on page 13 above the questions, with the heading repeated. The revision keeps Forms 5 together on page 9 and all four review tasks on page 14. The source notes use roughly half the last page. In both layouts, the rule for *ðīestru* and its complete table face each other on pages 4–5.

## Checks

I inspected every page at 65 dpi and checked details at 150 dpi, including the case tables, marked words, frames, reading support and note 8. The two-column exercises run down the left column first, then down the right. Every prompt retains its number. The supplied verbs and blanks are clear. I saw no clipping, overlaps, detached rows or damaged letters. The final proofs have clean build diagnostics. This is an on-screen assessment.

I verified the final Markdown hash in both TeX files and the source and PDF hashes in both proof records. All 92 task IDs follow the master order, including Cook’s 46 prompts. The 221 paragraph and 20 table identifiers follow the Unit 1 export. For both PDFs, `pdftotext -raw` gave exactly the same 30,010 characters as the 23-page Unit 1 export after removing running matter, whitespace, continuation notices and repeated table headings.

**Source note 8** on page 14 of both proofs preserves *þȳstro*. The sole electronic source-note entry under `OE-thiestru` and the `glossaries/form-lookup.json` record for *þȳstro* point to that same headword. The lookup locates `chapters/ch01/student.md` line 867. Fulk 14.47.4 supplies the dative singular citation. It creates no assigned singular or new assessment. The revised `glossaries/entries.json` has SHA-256 `47379fcc88ece171a2fc259b8577c2971ae0bf817b414cc3d68b3cabd2775a10`.

| File | Pages | SHA-256 |
| --- | ---: | --- |
| `build/large-page/letter/lesson-letter.pdf` | 15 | `b950819556cf2f7e4077358cbb066400564a5d42d76fdc77bd593fb5b2043083` |
| `build/large-page/a4/lesson-a4.pdf` | 14 | `f02809b8d2759f565f53e6b0f2e49f311bd607400a55d83778f128d8ebff26ad` |
| `typesetting/ch01/build/chapter-01.pdf` | 23 | `9b09b68a59f7690ae01fe9f534a3c90b0863af77475a40480c97d9f11becf26f` |
| `chapters/ch01/student.md` | — | `b89ddf37d14640aa64a1f6dcf71efd7cda7259f0ce85ce876ef5c964bb08c583` |
