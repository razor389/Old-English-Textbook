# Large-page trial · Unit 1 key and Þ / Ð

**Verdict.** Both sizes preserve the corrected content. The revised two-column setting keeps each model answer to Cook’s 46 prompts with its explanation. Both formats are suitable for comparison.

| Proof under `build/large-page/` | Pages | PDF SHA-256 |
| --- | ---: | --- |
| `letter/key-letter.pdf` | 9 | `f6b9dae84673520c164acf99d2dab04e60ff2ed0403e9f5a3784ee7c890ddd42` |
| `a4/key-a4.pdf` | 9 | `84581dd8e9a6083fc69fa82c68c23cb631657be6acfa417549da48932060fbc9` |
| `letter/dictionary-letter.pdf` | 2 | `3bfff35541d3ea6dbcdaa6aaa2a6ad00b301093626adff73bd36227feae1648d` |
| `a4/dictionary-a4.pdf` | 2 | `b7ac8a515e81978306be76ed90f60596bcaca9d30283152dec2afe178fe6b6ae` |

## Text and completeness

I checked the four PDF and source digests against their proof records. I compared the generated TeX directly with `typesetting/ch01/answer-key.tex` and `typesetting/glossaries/old-english.tex`, allowing for layout commands and the excerpt title. Both keys retain the same 92 item IDs, 127 paragraph blocks and four tables. Both excerpts retain all 91 entries from B01374 **ðā** through B01464 **ðȳs** in order.

I also compared UTF-8 `pdftotext -raw` output against the corrected small-page builds after removing running heads, folios, the excerpt title and whitespace. The entire key and the contiguous entry sequence match in both sizes. I inspected all 22 pages at 150 dpi and confirmed the supplied images match independent `rungs` renders of these PDFs.

## Page review

- The opening page of each proof omits the running head. Later pages have consecutive outer folios and an italic running title. The rules and headings are clear in black. The text, macrons and hooks are legible, including **ðǣm**, **męnn**, **męte**, **ðīestru** and the distinct **þ** and **ð**. I saw no clipping, collisions or missing forms.
- All four tables on key pp. 1–2 keep the item label, column heads and rows together. On Letter, the explanation following §11.7 begins on the facing page. On A4, §11.3 runs over from p. 1 to p. 2 after all four forms have been given. Neither break divides a table or separates a model form from its case.
- The first proofs broke Letter I.1.8, the I.3 introduction and I.3.9, and A4 I.3.5. The revised §13 on pp. 4–6 fixes these breaks. Letter now gives I.3 all of p. 6. A4 starts I.3 on p. 5 and opens p. 6 with the whole I.3.5 distinction between **ðæs fisces** and **ðāra fisca**.
- The final settings keep §15.2 and the §16.8 translation intact. Letter groups §§14–15 on p. 7 and all eight Creation answers on p. 8. A4 keeps the third Creation answer together on p. 8 after the page turn and places the final commentary immediately below the translation. Both keys preserve the Creation explanation of plural **ðīestru** with **wǣron** and the present-tense correction **Ðā ðīestru sindon** in §17.4.
- No dictionary entry crosses a column or page. B01417 retains “Use the plural in this course” on Letter p. 2 left and A4 p. 1 right. Letter fits the **þurh** cross-reference on one line. On A4 p. 2 right the last bold **þurh** wraps above the next headword **ðurh, þurh**. A hanging indent would distinguish that continuation if the layout is adopted.

For this sample I favor Letter for lookup. Its single page for Exercise 3 and its grouping of later answers make it easier to find a whole set. A4 gives the commentary on the Creation translation more room. This review covers the sample keys and excerpts only.
