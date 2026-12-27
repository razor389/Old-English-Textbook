# Unit 13 glossary review

**Pass for the two standalone dictionaries after correction.** I compared the Markdown masters and the original PDFs with revision `4b452c2`. Each original PDF matched its committed file byte for byte. Five entries changed wording in each direction. Both masters are NFC. All 1,594 Old English and 2,054 English entry IDs remain unique and accounted for. The only change of order was the swap on p. 52.

| File | SHA-256 |
| --- | --- |
| `typesetting/glossaries/old-english.pdf` | `faddce6eda6b820baef2d4cb83045006dc430e1b4835658987447b4f815cc6b3` |
| `typesetting/glossaries/build/old-english.pdf` | `39149519b8117b6f5779a983cbd887d577306292eb807a738a6ebd75c6f6244f` |
| `glossaries/old-english.md` | `f8a7634df53dab87af277ddfd82ccad7fee68303d8a813ccd7c3b6ee342e723a` |
| `typesetting/glossaries/english.pdf` | `f27854c4355446b56a9732846c8fbfce10bfc00b11a516825fbd940b5a19da3f` |
| `typesetting/glossaries/build/english.pdf` | `0493023d1bad957229435aa98075082e9ad3e4e6a77b2b185534425acfed06eb` |
| `glossaries/english.md` | `0bc25e227d162e4b3d079f2093341cdc860ae3219a55fa212f5d434e94b778e2` |

I rendered both versions at 150 dpi and compared the decoded pixel buffers of all 158 page pairs. I also compared the extracted text of every page. Both checks identified the same seven changed pages. I inspected those seven candidate pages visually at full size. The folios, running heads, columns, macrons, hooks, æ and ð were clear, with no clipping or lost entries.

| Direction | Total pages in each version | Identical pixels | Changed pages |
| --- | ---: | ---: | --- |
| Old English–English | 58 | 55 | 40, 52, 57 |
| English–Old English | 100 | 96 | 3, 73, 81, 91 |

I checked the following forms against Cook’s page images. PDF numbers are one-based.

- **Old English p. 40 and English p. 91.** The two *ōð* entries now mark their scope, one for distance and one for place or time. The accusative cue and spellings *oð-ðæt* and *ōð-ðæt* remain available under “until.” The Chad passage has *ōð eorðan*, *ōð-ðæt* and *ōð heofonas* alongside short *oððe* in *A First Book in Old English*, 2nd ed., p. 152 (PDF 168), lines 5–6, 9, 13 and 19. See also p. 308 (PDF 324).
- **Old English p. 52 and English pp. 3 and 81.** The first proof left the corrected verb before *underðēodnes*. The new order puts the noun before *underðīedan*, following the glossary’s sorting rule and Cook p. 319 (PDF 335), right column. Both “add” and “subjoin” give the active preterite *Underðīedde* “he added,” confirmed by p. 153 (PDF 169), line 16 and note 13.
- **Old English p. 57 and English p. 73.** “Root” points to *wyrtruma*. Both genitive singular and nominative plural read *wyrtruman*. Cook’s *Exercises in Old English* VII.23.8, p. 12 (PDF 20), divides *wyrt-* and *ruma* across lines. The single *t* follows that prompt.
