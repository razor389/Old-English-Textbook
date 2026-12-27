# Unit 1 · Register and dictionary review

**Pass.** Both directions say “Use the plural in this course.” The correction preserves *darkness*, Cook’s neuter grouping and the four assigned plural cases. Neither dictionary adds a singular.

## Teaching and assessment

I compared the registers and later contracts with `1f67c17`. Both registers and Unit 1 cite the same `U01-THIESTRU-SCOPE` evidence. Cook, *First Book* 123 n. 7, 124 n. 4 and 318a (PDF 139, 140, 334), specifies the plural here. Fulk 313a (PDF 325) identifies *þȳstro* at 14.47.4, 213 (PDF 225), as dative singular. The distinction changes the scope of the statement alone.

* The grammar feature still applies to `CH01-READ02` and `CH01-REVIEW04`. The review uses the printed subject to elicit plural agreement. The genitive remains available in the paradigm with no separate test. The supplied naming analysis in Unit 1 remains supplied.
* I verified the two contract hashes and all eight links in `register-links.json`. Unit 3 R01 adds the accusative and sense to the translation record. Unit 5 R04 adds nominative, dative, accusative and sense for the supported translation. Unit 5 R01 asks for verb analyses and the subject of *hēt*. Despite its local sense list, the cumulative register correctly records the accusative and sense as context only. All eight uses and six assessments match. No milestone changed.
* The only changes in the later contracts are the scoped gender labels in Units 3, 5, 9 and 15 (1, 6, 1 and 3 occurrences). I confirmed equality after substituting the label. The singular direction for I.1.4 and I.3.5 leaves the existing fish targets intact.
* `EN-14272bd361c9` and `EN-ACCESS-083` still reach `OE-thiestru` and `thiestru-1`. The electronic entry retains *ðīestru*, *ðīestra* and *ðīestrum*. The presentation record, both Markdown entries and both TeX exports agree.

## Standalone proofs

I rendered both prior and candidate sets with `rungs` at 150 dpi, RGB with four-bit text and graphics antialiasing. All 154 prior PNG hashes matched `docs/revisions/prayer-2026-12/glossary-edition.json`. Of 154 candidate pages, 146 matched byte for byte.

| Dictionary | Pages | Changed | Inspected visually |
| --- | ---: | --- | --- |
| Old English–English | 58 | 1, 50–54 | 1–2, 49–55 |
| English–Old English | 96 | 1, 24 | 1–2, 23–25 |

The shared black-ink change affects only GLOSSARY on each first page. The same 551 pixels changed within columns 125–209 and rows 140–152 from zero at top left. The set of nonwhite pixels is unchanged. The new wording appears on Old English 50 and English 24. The extra line on 50 shifts entries through 54. I checked the surrounding columns, order, headings, folios, eth, thorn, hooks and length marks. No clipping, missing entries or broken continuations appeared. Comparing `pdftotext -raw` word sequences across page breaks confirmed only the two intended wording changes.

## SHA-256 of reviewed files

| File | SHA-256 |
| --- | --- |
| `curriculum/grammar.json` | `495d79019e193b29f73b8581d26ce00abafbe2d3579d7c7ef6ea47bff9c9d2fc` |
| `lexicon/entries.json` | `49523f8fcc61532cb8afa5ac46e04cf162cbbe019cc095f69e2e10e3c602af95` |
| `glossaries/entries.json` | `aecd9401b65d16d76f5da7b2e064530c3d3f0769d62d1829640f8e20019e7238` |
| `glossaries/dictionary-presentation.json` | `8e23d9954b11a758bb4c31ebe8c453a4af6d3501ee4fd37b63f3462151c7e9d2` |
| `glossaries/old-english.md` | `038b954e561ddeb3e4c720d775e0901a114701a1f135000b859f4c5ff86a4a57` |
| `glossaries/english.md` | `c8996bcda687b9262c7dff5b3a48371b05f196fd38c012bbe65b48043d6f346f` |
| `typesetting/glossaries/old-english.tex` | `e4063db7b68f0e96b4ede3fe2742c91c0dea1f98638925d861c3f204772dad1a` |
| `typesetting/glossaries/english.tex` | `58db4f653c37859b4fc7f94450ac2689e7cccaced82371efd5b8b7271cec1346` |
| `typesetting/glossaries/build/old-english.pdf` | `93d33d6ecfad7080a530b09439a2565e5ebfd907a5270dc83bd2537c0db4725a` |
| `typesetting/glossaries/build/english.pdf` | `31712f8570ee040959260b4045071720a2707f60d239c97fee8efe7c4748caac` |
