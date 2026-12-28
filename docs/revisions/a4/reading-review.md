# A4 reading and page flow, Units 7–12

Independent review for `oec-z3cl`, 2026-12-27. **Pass** for the twelve standalone proofs below. I inspected all 237 pages, comprising 150 learner pages and 87 answer pages. Page numbers here are local to each component.

## Checks

I rendered the PDFs under `build/a4/components` with `rungs` at 32 dpi and inspected the pages in order on contact sheets. I checked page joins against `pdftotext -raw` and enlarged selected tables, exercise groups, reading helps and notes with 95 dpi renders. After recompilation I compared the page images by hash and inspected replacements. For all twelve files the PDF digest and page count matched the corresponding `compile.json`, with no warnings recorded. This was a layout review of the standalones. It did not repeat the linguistic audit or check assembly into the full volumes.

- Unit 7 learner pp. 16–17 separate the singular and plural tables for *ǣlc* at the page turn. Both have captions and complete rows. The apparent space after *ǣ* in text extraction does not occur in print.
- Unit 8 learner p. 14 keeps I.8.13 and its help together before the shorter paired items. The teaching dialogue spans the measure, followed by D1–4. The merchant introduction leads into the reading on p. 15.
- Unit 9 originally left four vocabulary captions behind at page turns. I rechecked pp. 5–11. The captions for *fiscere*, *hūs*, *ðyrel* and *smiððe* now start with their tables on pp. 6, 7, 8 and 10. The local helps for II.10.14, II.12.7 and II.12.13 remain identifiable among the short prompts on pp. 25–26.
- Unit 10 learner pp. 18–19 keep III.14.11 and III.15.15 with their help. The key originally stranded the source heading after S4. On reinspection of pp. 12–13, “Source and form notes” now starts p. 13 with its two columns of references.
- Unit 11 key p. 5 starts the review of forms with F1 and its tables. Learner pp. 23–25 keep the reading and numbered helps full width. The dense run of helps 7–17 on p. 25 preserves visible divisions, macrons, *ð*, *æ* and *ę*.
- Unit 12 learner pp. 27–28 mark the continuation of the source-note table and repeat the headers. The notes on pp. 28–29 give way to the source list under its own heading on p. 30. In the key, the long S1 answer continues on p. 14 before the numbered sequence and S3 table.

I found no further detached headings, clipped tables or breaks that obscure task order in these proofs.

## Checked PDFs

| Component | Pages | SHA-256 |
| --- | ---: | --- |
| `ch07/learner` | 25 | `619a4090501f0638f08d14c571706337e5719386d60eb8371835421cc58bd9cf` |
| `ch07/key` | 14 | `b87087747b210e084d6ad8c9352d9b7979f511c95845637cfbe8757f2f544cac` |
| `ch08/learner` | 18 | `804ca80b5d7e0715e9340d7917a34b8265944d0ff489dfa9b38d0ed661a3eb91` |
| `ch08/key` | 11 | `79ed334165c83ec76c8ce842d38bd4048ef18fb03cf8042171f77787e22f58b8` |
| `ch09/learner` | 27 | `69bcf8879d90b0fa78e9d1329efa297313f853558e79c47475ca560f37a00f3b` |
| `ch09/key` | 15 | `e9dea34265957f5b789ef41bd8af44f72df3b8d77af912b2016cf460b2441a7e` |
| `ch10/learner` | 23 | `3362622b1c6fea5479401cd6c7fa1a482170af951e3cd8d7bc0047ae64a7ec92` |
| `ch10/key` | 13 | `0f12fedd37e6568a4d84db561835648abc217ff60de474f5352425852b65a17b` |
| `ch11/learner` | 27 | `77ea649843c5f0a1cbec1d406601fd4cbf1e981738aea9cd848ffc6a2e0d1416` |
| `ch11/key` | 18 | `119e55292bd9fbd160fd799af0bbbe5785940db8f05cb8359db8ff31546c33d4` |
| `ch12/learner` | 30 | `fe081c5e61185630e5b5928a6293e732d83a8473da7d10645c9588deb38cba0d` |
| `ch12/key` | 16 | `3a7cfa202ca1bb50cef610b9f8891a74513c90dfa84b066b7bc2517193ba2ce3` |
