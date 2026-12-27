# Dictionary source review · oec-rkfq and oec-tvhx

I checked the exercise wording and readings before comparing the lessons, keys, active contracts, registers and both dictionary directions at `fba29ff`. The references below give printed page / one-based PDF page, with **a** and **b** for left and right columns. I read the page images of Cook’s *A First Book in Old English*, second edition (FB), Cook’s *Exercises in Old English* (Ex) and Fulk’s 2020 grammar. Reading lines are counted from the text with marginal numbers as anchors.

## East Anglians · Unit 13

**Restore Ēastęngle and supplied Ēastęngla.** FB 284a/300 prints *Ēast-ęngle*. Ex 46a/54 has *Ēast-* at the line end and *ęngle* below under “East Angles (East Anglia)”. Both point to §44.4. FB 30–31/46–47 gives genitive plural *-a* and includes *Ęngle* among the plural names of peoples. The course joins the compound. The initial macron belongs to both vocabulary witnesses.

Ex VII.22.2, 11/19, reads “Etheldred was (om. the) daughter of the king of the East Anglians.” Cook supplies no Old English name here. The course derives *Ēastęngla* for the king’s people in *Æðelðrȳð wæs Ēastęngla cyninges dohtor*. The king in turn is the father. FB Reader VII, 150.1/166 and n. 4, identifies the daughter and actually reads *of Eastęnglum*. Preserve that unmarked dative plural in any transcription.

Apply the vocabulary spelling to both headword displays, the Unit 13 learner help (line 1850), model and explanation (355–357), and their active records. Keep `eastengle-gen-pl-u13-source` and `eastengle-u13-source`. The genitive remains supplied for VII.22.2 alone. The English prompt and teaching scope stand.

## Two uses of uncer

* **Of us two.** Ex X,XI.31.13, 18/26, explicitly gives “to one of us two (uncer)”. FB §81, 49/65 and Fulk §38, 24/36 give personal genitive dual *uncer* beside plural *ūre*. In the course’s *ānum uncer* the recipient is dative singular and the genitive names the two from whom one is selected (FB §154b–c, 90/106). Show *uncer* directly under “of us two”, with *ic* as the paradigm reference. Preserve the “of us” distinction and the links to `ic-gen-dual` and `ic-u15-partitive-dual`.
* **Our, ours.** Ex 56b/64 gives *ūre*. FB §83, 49–50/65–66, also gives *uncer* for two possessors. Both follow strong adjective agreement. Fulk 314b/326 illustrates inflection with *uncres*. In Unit 15 A09, subject *uncer hūs* has one house, nominative neuter singular, with two owners. Show each possessive once per English entry. Retain the personal genitive cross-reference under the Old English adjective.

## Not have

Ex 50b/58 and 55b/63 point from “have not” and “(have) not” to *nabban*. Compare FB 306b/322, §§120–121, 74–75/90–91 and Fulk §105b, 73/85. For this contracted negative of *habban* the course selects present *næbbe, næfst, næfð, nabbað* and expands Cook’s abbreviated preterite to *næfde, næfdest, næfde, næfdon*. Unit 2 introduces recognition and Unit 15 F02 requires both tenses. Include *nabban* under “not have” as well as “have not”.

Retain *nāgan* for negative possession. Ex VI.20.4, 10/18, says “owns not (127)”. FB §127, 77/93 gives *āgan* and *nāgan*. Unit 12 supplies *nāh* for this clause. The lookup change introduces no further paradigm.

## The endpoint, the clause and the verb ending

FB §172, 96–97/112–113 and Ex 66a/74 support **ōð with the accusative**. FB 308b/324 and 309a/325 distinguish *ōð* and *ōð-ðæt*, as does Ex under “until”. FB 152.9, 13, 19/168 has *ōð eorðan*, *ōð-ðæt hē becōm* and *ūp ōð heofonas*. Fulk 299b/311 uses unmarked *oð* for the preposition and also gives *oð ðæt* as a conjunction. An unmarked search spelling can have independent lexical support.

| Exercise | Evidence and course wording |
| --- | --- |
| Ex VII.24.3, 12/20 and XII,XIII.35.7, 21/29 | The phrases “unto [until] the earth” and “unto (ōð, 172) the third heaven” illustrate the spatial limit. Unit 16 supplies *ōð ðone ðriddan heofon*. Keep the distinct teaching records for `oth-preposition` and `oth`. |
| Ex XII,XIII.47.5, 32/40 | The search proceeds from the eldest to the youngest. Unit 18 key 657, 663 already reads *fram ðǣm ieldestan ōð ðone gingstan*. The first endpoint takes the dative after *fram*, the last the accusative after *ōð*. |
| Ex XII,XIII.33.2, 19/27 | The prompt “until (that) I tell thee (verb last)” calls for a clause. Unit 16 key 615–621 uses *oð-ðæt ic ðē sęcge*, the Unit 11 spelling and an anticipated event. Compare FB §196b, 105/121, *bīd ōð-ðæt hē cume*. The first singular *sęcge* has the same shape in both moods (FB §123, 75/91). |

Correct the obsolete `OE-oth-preposition` lookup note at `glossaries/entries.json` line 56471. It attributes *oð* to 47.5 and spaced *oð ðæt* to 33.2. Use the actual answers above. Keep the clause entry separate. The final *-oð* in Unit 5 *sēoð, gesēoð* belongs to a contracted present plural (learner 218, 225, 270, compare FB §§101, 106, 58/74 and 64/80). It supplies no example of the free preposition.

## Other findings in the course audit and Unit 15 review

* FB §§81, 83, 49–50/65–66 support direct lookup of *his* (masculine or neuter singular possessor), *hiere* (feminine singular) and *hiera* (plural). These third-person genitives stay fixed when the possessed noun changes. Use the Unit 2 selections from Cook’s variants.
* FB §§139–141, 79–80/95–96 support showing *dēst, dēð* beside *dyde*, *gǣst, gǣð* beside *ēode*, and *wilt, wille* beside *wolde*. Cook gives *wil(l)e* in the first and third singular. Fulk §134, 102/114 has third singular *wile*. Retain Unit 6 *wille*.
* The two punctuation counts agree. The masters have eight Old English and eleven English instances of `?.`, plus two `!.` in each direction. Suppress only the added period. Ex 40a/48 gives *top(?)* and *ðoðor* for “ball”. FB 316b/332 has “top? ball?” under *top*. Preserve uncertainty there, the interrogative marks elsewhere and the exclamation in “behold!” for *efne* (FB 284b/300, Ex 40b/48).

These conclusions concern source readings, lookup and grammatical scope. They leave assignments, source transcriptions and the sequence of independent production intact.
