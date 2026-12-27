# Old English–English dictionary proof

**Pass for the standalone candidate.** The prior PDF matches `fba29ff` byte for byte. Both PDFs have 58 pages.

| File at review | SHA-256 |
| --- | --- |
| `glossaries/old-english.md` | `203499d8325247440378dd6fb05d51c1b082e35149c0f8a2a6fdf202181d8888` |
| `typesetting/glossaries/old-english.tex` | `c91e954e658b5a4cb9b20834d71f71af892b557817d2966ca380f84daf68f953` |
| Candidate `typesetting/glossaries/build/old-english.pdf` | `c9b31613c431740347327d54839402c05a3087577a22c2f4ccf5578f5a2ecc55` |
| Prior `typesetting/glossaries/old-english.pdf` | `aeb3cf7c5df50fc16ad1e7f568fbacfba3be0c42f25ec5ca42cfbe1ecbc7f70d` |

I rendered both series with `rungs` at 150 dpi, `png16m`, `-dTextAlphaBits=4 -dGraphicsAlphaBits=4 -dSAFER -dBATCH -dNOPAUSE`. I compared all 58 pairs by PNG SHA-256 and inspected every changed candidate page at full resolution.

* **23 changed pages** — 1, 13–17, 19, 22, 27–32, 36, 40, 48, 52–57.
* **35 matching pages** — 2–12, 18, 20–21, 23–26, 33–35, 37–39, 41–47, 49–51, 58.

The running heads and folios are correct throughout. The columns, alphabet headings, continuations, length marks, hooks, æ, ǣ, ð and þ are legible. The short final lines of the Unit 13 and Unit 11 references on pp. 19 and 22 stay with their entries. No missing character, box warning or lost entry requires a new proof.

I checked the ordered text of each PDF against its own Markdown and TeX. After removing markup, running heads, folios and whitespace, normalizing to NFC and reading extracted soft hyphens as hyphens, the three texts agree in each edition. The candidate has 107,061 characters on that comparison. The Markdown retains all 1,595 entry identifiers in order. Two identifiers now share one displayed preposition.

## Reading checks

Page pairs for sources give print / one-based PDF. I used the [source review](source-review.md), the unit texts and additional page images to check the changed wording.

* **1, 13, 19, 36, 55.** The guide includes person 2. The entries give *dēst, gǣst, næfst, wilt* and *nelt* with the correct present and past forms. Unit 13 supplies *gang*. Unit 6 retains *wille* and the third-singular variant *wile* is identified. Compare Cook FB §§121, 139–141, 74–75/90–91 and 79–80/95–96, and Fulk §134, 102/114. The *nāh* reference still leads to *nāgan*.
* **14, 22, 32, 52.** The headword *Ēastęngle* and supplied genitive *Ēastęngla* carry both marks and retain the reference to 22.2. The shortened *gelimpan* entry gives the supplied forms in Units 16, 14 and 11 respectively. *Israela* is genitive plural, with Cook’s *Isræla* preserved. The readings have *ūpāhōf* with *hē* in Unit 6 and *ūpāhōfon* with *wē* in Unit 11. The note preserves the 40.6 hint *ūpāhebban*.
* **27–28, 31, 52–53.** The genitives *his, hiere, hiera* identify the possessor. The old *hīera* lookup directs the reader to *hiera*. I confirmed *hiera earnungum* at Cook FB 163.5/179 beside *gehīersumnesse* on line 4 and *hiera, hiere* immediately below *hīeran* at 299a/315. The correction in the Unit 15 lesson and prayer belongs to `oec-n865`. Under *ic*, *ānum uncer* illustrates selection from two. The adjective *uncer* and plural *ūre* each retain their genitive cross-reference.
* **40.** One preposition *ōð* takes the accusative and gives the unmarked spelling *oð*. The separate clause entry *oð-ðæt* leads to 33.2, identifies *ōð-ðæt* and correctly attributes spaced *oð ðæt* to Fulk 299b/311. Unit 18 uses *ōð* with *ðone gingstan* in 47.5.
* **13–14, 29–30, 48.** The eight superfluous periods after question marks and two after exclamations are gone. The question in *ball?* marks real uncertainty. I verified the comparison of *top* with *ðoðor* at Cook FB 169/185, n. 10.

I recommend accepting this PDF. The separate English–Old English proof, lesson amendments and combined volumes are outside this review.
