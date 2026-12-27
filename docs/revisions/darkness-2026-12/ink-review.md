# Independent black-ink review · oec-b47p

**Pass.** All 37 reprints preserve the accepted text and page breaks. The only visible change on each opening page is the darker label above the title.

## Scope and identity

I used the component order in `book/contents.json` at `1f67c17`, omitting Unit 1 and both dictionaries. The 19 learner PDFs cover the pronunciation guide, Units 2–18 and sound history (755 pages). The 18 key PDFs cover pronunciation and Units 2–18 (465 pages). I checked the prior PDF copies against both Git and the manifest, and the current component Markdown and TeX against the manifest. I read each candidate from the component's `build/` directory under its original filename.

For each set I hashed the concatenated UTF-8 records in that order. Each record is the component ID, one tab, the lowercase hexadecimal SHA-256 of the PDF and one LF, including the last record.

| PDF set | SHA-256 of the ordered records |
| --- | --- |
| Accepted at `1f67c17` | `4a09013a8633e113478d65222f6ff7319448c92cc7ab72038efcf8c80b20c9eb` |
| Reprint | `1f655b2fdc2df0a630dc6d1e84b855a3c11d89040c3e84c978b95b4e98feccd8` |

## Checks

- I compared all 1,220 pages per set using `pdftotext -enc UTF-8` separately with `-raw` and `-layout`. Every pair matched byte for byte in both modes, including form feeds. Page counts agreed with the manifest.
- I inspected the opening of every reprint at 150 dpi using `rungs` RGB renders with four-bit text and graphics antialiasing. GUIDE, APPENDIX, SEPARATE KEY and each UNIT number are clear in black. The 9-point labels, 20-point titles, running heads and opening text retain their hierarchy, including titles that occupy two lines. I saw no clipping, overlaps or damaged letterforms.
- I also compared all pixels of each first-page pair at the same resolution. The 974 × 1,423 pixel images differ only in the labels, within columns 124–247 and rows 139–152 measured from zero at top left. The reprinted labels reach pure black, all three channels agree throughout each reprint, and the set of nonwhite pixels is identical to the original. All other first-page content matches exactly.

This independent visual check covers the first pages. The coordinator handles the remaining raster comparison and assembled volumes.
