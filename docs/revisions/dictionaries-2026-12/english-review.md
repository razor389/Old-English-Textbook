# English–Old English dictionary proof

**Pass for the 96-page standalone candidate.** I checked the revisions for `oec-tvhx` and `oec-rkfq` against `fba29ff`. The shorter setting preserves all 2,055 English headwords and unique entry IDs in order.

## Page comparison

I verified the retained 100-page PDF against the baseline, then rendered both PDFs with `rungs` at 150 dpi in RGB with four-bit text and graphics antialiasing. The comparison uses `prior-english-001.png` through 100 and `candidate-english-001.png` through 096 under `build/dictionaries-2026-12/middle/`. Each page measures 974 × 1423 pixels.

| Candidate pages | Count | Check |
| --- | ---: | --- |
| 1–7, 14–20, 22–23 | 16 | Identical PNG and decompressed scanline hashes at the same folios |
| 8–13, 21, 24–96 | 80 | Changed, each inspected visually at full size |

The former pp. 97–100 disappear with reflow. Against the accepted 96-page proof, the final copy changes moved text on pp. 8–11 and 83–96. I inspected those 18 pages again at full size and verified the other 78 by PNG hash before carrying forward earlier inspections. The last entry, **Æthelwulf**, is complete on p. 96, with ample space below both columns. The end marker itself belongs to the combined volume and requires its own check there. Letter headings, running heads, folios and column breaks are sound. Macrons, hooked vowels, **æ**, **ð** and **þ** are distinct. The log shows no missing character, box warning or error.

## Learner checks

- **Unit 2 C05–08** (pp. 40–42, 47–48, 74, 82–83). “It” permits **hēo** for **eorðe**. “He” and “she” allow natural gender for persons. “Her” distinguishes accusative **hīe** from dative or genitive **hiere**. “Its” gives **his** or **hiere** according to the possessor. “Their” gives **hiera**. The new **his fugol / his fugles** illustrates the fixed genitive with Unit 1 forms and leaves the reading question on **weorc** open.
- **Unit 6 M10** (pp. 36, 89–90, 95). “Want to” gives **willan** with a plain infinitive and the past **wolde**. The earlier proof supplied both answers. “Go” and “went” now lead to **gān**, **ēode**, **ēodest**, **ēodon**. The pronunciation example **węnde** and supplied imperative **gang** remain qualified. “Would” distinguishes intention, obligation and clause context.
- **Units 6 and 16** (pp. 25–26). “Did”, “do” and “does” give **dyde**, **dydest**, **dydon** and **dēð**, distinguish a repeated action from an English auxiliary, and preserve the accusative thing and dative beneficiary. A negative question such as **ne forlǣtt hē** needs no extra **dōn**.
- **Unit 15 A09, 30.5 and 31.13** (pp. 59–61, 88–90, 96). “One of” gives the supplied **of** with a dative group and points to “of us two” for genitive **uncer**. The learner still parses **ānum**. “Our” and “ours” illustrate agreement with **uncer weorc**. The dual subject **wit** takes a plural verb. The object is **unc**.
- **Unit 15 F02, outputs 17–18** (pp. 40, 58). Both “have not” and “not have” lead to **nabban** for **næfst** and **næfdon**. “Not possess” keeps **nāh** local to 20.4. “Nor” retains **nē** at 30.1, 32.5, 39.7 and 48.7.
- **Other checks.** “As long as” and “inasmuch as” each explain **swā lange swā** once for 15.15 (pp. 8, 44). Page 27 distinguishes **Ēastęngle** from supplied **Ēastęngla** in 22.2. Government is clear under “deny”, “refuse”, “need”, “require”, “obey” and “rule over” (pp. 24, 57–58, 68–69, 71). Page 88 separates **ōð** with the accusative from the conjunction in 33.2.

The Markdown and TeX files are NFC. Each has 83 changed lines. No stray period follows a question or exclamation mark. Comparing English entry, Old English entry and sense IDs in `entries.json` showed five additions under “did”, “does”, “went”, “one of” and “not have”, with no losses. This was a route comparison and selected learner test. The full electronic lookup check is separate.

The four repetitions identified in the earlier proof are resolved. “As … as” (p. 8) gives the two functions of **swā** once and refers to Unit 15 for proportional comparison. “Thine” and “thy” (pp. 83–84) give **ðīn** with agreement and compare **incer** and **ēower** as in Unit 3 §6. “Today” (p. 85) retains **tō-dæg** and identifies **tōdæg** as supplied in Unit 17.

## SHA-256 of file bytes

| File | SHA-256 |
| --- | --- |
| `typesetting/glossaries/english.pdf` at `fba29ff` | `0705b56704df30cd83116f5dc4cd74af73d19a993dc8e51b10f87fb14e4553b1` |
| `build/dictionaries-2026-12/english-first-proof.pdf` | `bc295fe89c948a3635704bf5627a132d338003da19780df58c89e59584f15f4b` |
| `typesetting/glossaries/build/english.pdf` | `98749c9d8f0504526c2f9ab0c7d31b83cc1daa65928ecf35977883c742225040` |
| `glossaries/english.md` | `75f121078f8d5c14653406dec98571534bc3626bc4b4a77cac25457a93f44b74` |
| `typesetting/glossaries/english.tex` | `14ee1b359c15e07025209facb2930436797d4a53231c4f9effeec84a2447770a` |
