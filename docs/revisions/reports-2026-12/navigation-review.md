# Unit 12 navigation and index review

**Pass.** All 18 Unit 12 index links lead to the intended explanations on eight learner pages. Both candidate hashes calculated from the PDFs match `typesetting/full-book/checks.json` and `typesetting/full-book/navigation.json`.

| Candidate in `typesetting/full-book/build/` | Pages | SHA-256 |
| --- | ---: | --- |
| `book.pdf` | 971 | `c18337516f71889de127ca3ad1a1a6f4a589572fe7ab2426674f62961f68b688` |
| `answer-key.pdf` | 488 | `c8c9c362e61b24bf4627580629d92d7b0b883fc90828b76f83757bef337850e7` |

## Index destinations

I compared all 18 bindings in `book/grammar-index.json` with the evidence in `chapters/ch12/student.md`, the anchor lines in `typesetting/ch12/chapter-12.tex`, the compiled labels and the text at the PDF destination coordinates.

| Printed page | Links | Material at the targets |
| --- | ---: | --- |
| 357 | 2 | Narrative succession and the simple preterite for an earlier event |
| 358 | 2 | Completed action with *habban* and the past viewpoint |
| 359 | 1 | Possible participle agreement with the object |
| 360 | 4 | Affected subject of an agentless passive, event and state readings, recognition of *wesan* with *gewiten* and with *sittende* |
| 361 | 2 | Time relative to the report and anterior *geworht hæfde* |
| 362 | 1 | Later intention expressed by *wolde* with an infinitive |
| 383 | 3 | Accusative duration, genitive of measure, predicative genitive and agreeing possessive |
| 384 | 3 | Quantitative *mā*, equality with *swā … swā*, single *swā* with a noun phrase |

The two references to p. 361 under **Reported speech** on p. 955 lead separately to the opening comparison and the explanation of *hæfde* as a subjunctive in this example. The link to p. 362 reaches the explanation of *wolde*. The four links to p. 360 on p. 952 distinguish the passive uses from the two recognition examples.

## Contents, bookmarks and page proofs

I inspected both PDFs with `scripts/inspect_book_pdf.lua` and compared the printed text at the link rectangles and destinations. The 279 learner and 19 key contents entries agree with the folios and bookmarks. All 104 learner and 10 key Unit 12 bookmarks reach their headings. Contents viii–ix gives the unit and 14 sections, including **Forms and composition** on p. 385, Cook VI.19–21 on p. 387 and the two readings on pp. 394–395. Unit 12 occupies learner pp. 357–402 and key pp. 263–292. Unit 13 opens on pp. 403 and 293 respectively.

All 1,066 learner and 19 key internal links resolve. I checked all 501 printed index numbers against their destination folios and 202 cross-references across 286 link rectangles against the named headings.

I rendered 127 proof pages at 150 dpi and compared their hashes with the frozen proofs for `5015acc`. I visually inspected learner i–xii, key i–iv, both Unit 12 boundaries in each volume, the eight indexed lesson pages, the glossary changes on pp. 825 and 915 and all 17 index pages (printed 943–959, physical 955–971). Changes within the contents and index are confined to learner viii–ix and pp. 943, 945, 948, 953 and 957. The headings, continuations, columns, Old English characters and folios are legible. I found no material navigation defect.
