# Unit 15 · Standalone dictionary review

**Pass for the Unit 15 changes.** The retained PDFs matched `221f965` byte for byte. I compared both candidate masters with that revision and rendered all four PDFs at 150 dpi. Both directions retain their page totals.

| File | SHA-256 |
| --- | --- |
| `typesetting/glossaries/old-english.pdf` at `221f965` | `8a2ccdafbd34a5d485f25146dcdd5f083546f4aedc1f8d1f5eca9fd4f7b862e9` |
| `typesetting/glossaries/build/old-english.pdf` | `2e555f8f71554cd5f5f907a348f34759ac7076dbcc8e6348f046a3206b7cc80c` |
| `glossaries/old-english.md` | `c2546d52877cc84cfbafd5ae534f625b3747bda1afc394c9b8724cb7aa68127f` |
| `typesetting/glossaries/english.pdf` at `221f965` | `ccc4a90f10c10feface2c27457abd8f357484c6e7eeb895de7f82acb4de17d04` |
| `typesetting/glossaries/build/english.pdf` | `e9dd77709a5470455d5469aaddf974ddddf6cde930b47107aea4021fa5b4de40` |
| `glossaries/english.md` | `3563a12eb5bc1a8526b76ab6b7c000e28f47ffd71852296b7cd0049f4e0e19ce` |

| Direction | Page pairs | Identical decoded pixels | Changed pages |
| --- | ---: | ---: | --- |
| Old English–English | 58 | 54 | 14–15, 32–33 |
| English–Old English | 100 | 3 | 4–100 |

I inspected all 101 changed candidate pages visually, using full-size images for the four Old English pages and contact sheets for all 97 English pages. I also inspected all nine English pages with changed wording at full size. The shortened entries near the front of the English dictionary shift later column breaks. The final entries under Æ remain on p. 100. Folios, running heads, section letters, columns and special characters are clear. Neither build log reports overfull boxes or missing characters.

All 1,594 Old English and 2,054 English IDs remain unique and present. Both Markdown files are NFC. Six Old English entries and eleven English entries change spelling. Only *leorningcniht* and *leornung* exchange places, in the correct order after *leornian*. The historical ID `OE-leornungcniht` still identifies the compound. I compared the ordered PDF body text from Ghostscript's character records, excluding running matter, whitespace and discretionary hyphens and normalizing to NFC. Applying only the five spelling changes and that one exchange to the prior text yields the candidate text in full.

## Source and lookup checks

I checked the page images of Cook’s *First Book*, second edition (FB), and *Exercises*. Source locators below give printed page / one-based PDF page. Reading line counts follow the marginal numbering.

| Form | Evidence | Old English page | English pages and entries |
| --- | --- | ---: | --- |
| *ęft* | FB 162.11/178 and 284b/300 | 14 | 4 “afterwards”, “again”, 5 “also”, 10 “back”, 61 “once more” |
| *Ęngle* | FB §44.4, 31/47 and *Exercises* 46b/54 | 15 | 28 “English people”, 83 “the English” |
| *Ęnglisc* | FB 162.2, 10/178 and 285a/301, *Exercises* 46b/54 | 15 | 28 “English”, with both the adjective and the language |
| *inweardlice* | FB 163.13/179 and *in-weardlice* at 301b/317 | 32 | 31 “fervently”, 95 “wholeheartedly” |
| *leorningcniht* | *Exercises* IX.29.10, 16/24. Compare independent *leornung* at FB 303a/319 | 33 | 26 “disciple”. The distinct *leornung* survives under “learning” and “study” on pp. 51 and 80 |

## Separate follow-up for inherited entries

* **Vowel length in Unit 13 VII.22.2.** FB 284a/300 and *Exercises* 46a/54 print *Ēast-ęngle*. Check the initial length in `glossaries/old-english.md` line 1437 (p. 14), `glossaries/english.md` line 2133 (p. 28), Unit 13 learner line 1850 and key lines 355–357. The current course has *Eastęngle*, *Eastęngla*. Restore *Ēastęngle*, *Ēastęngla* with the course's compound spelling and reconcile `eastengle-gen-pl-u13-source`.
* **Direct lookup.** English p. 61, lines 5033 and 5037, prints *uncer* under “of us” but gives only the lemma *ic* for “of us two”. Add the dual genitive itself at the latter entry. Compare Unit 2 lines 16 and 38, Unit 15 A09 and Cook X,XI.31.13. Similarly, cross-reference *nabban* under “not have” (p. 59, line 4907), where the only current entry is supplied *nāgan*. “Have not” (p. 41, line 3263) gives the productive verb for F02.
* **Punctuation.** Inherited terminal periods follow question or exclamation marks in ten Old English and thirteen English entry lines. Examples include *efne* “behold!.” (Old English p. 14, line 1473 and English p. 13, line 795) and *top* “ball?.” (English p. 10, line 611). Retain the uncertainty mark on *top*. Suppress the redundant period.
