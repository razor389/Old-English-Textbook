# Typesetting for A4

[**Learner’s Book**](full-book/book.pdf) · 615 pages

[**Answer Key**](full-book/answer-key.pdf) · 284 pages

Print at actual size on A4, turning on the long edge. The [common layout](book-layout.tex) has 25 mm inside and 23 mm outside margins. The text begins 23 mm from the top and ends 20 mm above the foot. Black headings, rules and spacing distinguish the parts of the lesson. On running pages the folio sits at the outer top corner.

Cambria body type is 11 points on 14.3-point leading. Readings use 12 points on 16. Paradigms use 10½ points on 13.2, with no vertical rules. Identical verbal plural forms may share **1–3 pl.** The full measure is 162 mm. Paired columns have 77 mm each with an 8 mm gutter. Keep each short prompt beside its help and let the item numbers guide reading order.

## Individual PDFs

The [pronunciation guide](pronunciation/pronunciation.pdf) has 7 pages and its [key](pronunciation/answer-key.pdf) has 3. The optional [sound history](sound-history/sound-history.pdf) has 8 pages. The [Old English–English](glossaries/old-english.pdf) and [English–Old English](glossaries/english.pdf) glossaries have 35 and 57 pages respectively. The eighteen units and their keys contain 742 pages.

| Unit | Learner pages | Key pages | Export notes |
| --- | ---: | ---: | --- |
| 1 | [14](ch01/chapter-01.pdf) | [9](ch01/answer-key.pdf) | [Unit 1](ch01/README.md) |
| 2 | [13](ch02/chapter-02.pdf) | [9](ch02/answer-key.pdf) | [Unit 2](ch02/README.md) |
| 3 | [20](ch03/chapter-03.pdf) | [13](ch03/answer-key.pdf) | [Unit 3](ch03/README.md) |
| 4 | [13](ch04/chapter-04.pdf) | [12](ch04/answer-key.pdf) | [Unit 4](ch04/README.md) |
| 5 | [15](ch05/chapter-05.pdf) | [12](ch05/answer-key.pdf) | [Unit 5](ch05/README.md) |
| 6 | [14](ch06/chapter-06.pdf) | [13](ch06/answer-key.pdf) | [Unit 6](ch06/README.md) |
| 7 | [25](ch07/chapter-07.pdf) | [14](ch07/answer-key.pdf) | [Unit 7](ch07/README.md) |
| 8 | [18](ch08/chapter-08.pdf) | [11](ch08/answer-key.pdf) | [Unit 8](ch08/README.md) |
| 9 | [27](ch09/chapter-09.pdf) | [15](ch09/answer-key.pdf) | [Unit 9](ch09/README.md) |
| 10 | [23](ch10/chapter-10.pdf) | [13](ch10/answer-key.pdf) | [Unit 10](ch10/README.md) |
| 11 | [27](ch11/chapter-11.pdf) | [18](ch11/answer-key.pdf) | [Unit 11](ch11/README.md) |
| 12 | [30](ch12/chapter-12.pdf) | [16](ch12/answer-key.pdf) | [Unit 12](ch12/README.md) |
| 13 | [34](ch13/chapter-13.pdf) | [19](ch13/answer-key.pdf) | [Unit 13](ch13/README.md) |
| 14 | [22](ch14/chapter-14.pdf) | [12](ch14/answer-key.pdf) | [Unit 14](ch14/README.md) |
| 15 | [45](ch15/chapter-15.pdf) | [19](ch15/answer-key.pdf) | [Unit 15](ch15/README.md) |
| 16 | [42](ch16/chapter-16.pdf) | [18](ch16/answer-key.pdf) | [Unit 16](ch16/README.md) |
| 17 | [56](ch17/chapter-17.pdf) | [26](ch17/answer-key.pdf) | [Unit 17](ch17/README.md) |
| 18 | [37](ch18/chapter-18.pdf) | [18](ch18/answer-key.pdf) | [Unit 18](ch18/README.md) |

## Reproduction

Markdown remains the editable master. Keep the corresponding complete TeX sources in step with it, including paragraph, table and item identifiers. To compile candidate PDFs from the current TeX, run the following at the repository root.

~~~powershell
python -B -X utf8 scripts/build_a4.py --jobs 4
~~~

Supply one or more manifest IDs such as <code>ch01/learner ch01/key</code> to select components. The builder runs LuaLaTeX twice in isolated directories under <code>build/a4/components</code>. It leaves the accepted PDFs untouched. See the [review](../docs/revisions/a4/README.md) for the comparison with the previous print edition. A new text revision requires its own content review.

After checking the new component pages, record the accepted sources in the [manifest](../book/contents.json) and [preservation record](../book/preservation.json). Update the exact source lines of the [index targets](../book/grammar-index.json). Follow the [full-volume build and inspection steps](full-book/README.md) to regenerate all page references. Earlier authoring and print commands apply to their own checkpoints.

## Teaching revisions

The [December practice revision](../docs/revisions/practice-2026-12/README.md) updates Units 2 and 3 after the opening revision. The [Unit 4 revision](../docs/revisions/strong-verbs-2026-12/README.md) adds a page of learner material and updates both dictionaries. The [Unit 5 revision](../docs/revisions/strong-verbs-ii-2026-12/README.md) gives the new exercises and their answers in class order. The [Unit 6 revision](../docs/revisions/irregular-verbs-2026-12/README.md) applies the irregular forms in clauses and direct speech. The [Unit 7 revision](../docs/revisions/subjunctive-2026-12/README.md) applies the subjunctive in conditional clauses and direct speech. The [Unit 8 revision](../docs/revisions/relatives-2026-12/README.md) gives fresh applications of relative case and agreement. The [Unit 9 revision](../docs/revisions/objects-2026-12/README.md) places practice in reporting and object agreement beside the explanations. The [Unit 10 revision](../docs/revisions/case-government-2026-12/README.md) adds contrasts in case, agreement and the number of a command. The [Unit 11 revision](../docs/revisions/clauses-2026-12/README.md) moves the first reading forward and corrects the two dictionaries. The [Unit 12 revision](../docs/revisions/reports-2026-12/README.md) places changes of subject and viewpoint beside the rules for time and voice. The [Unit 13 revision](../docs/revisions/word-order-2026-12/README.md) puts analysis beside the examples and adds an application to each form exercise. The [Unit 14 revision](../docs/revisions/word-families-2026-12/README.md) pairs word formation with inflection in sentences. The [Unit 15 revision](../docs/revisions/negation-2026-12/README.md) gives each form exercise a practical application. The [Unit 16 revision](../docs/revisions/requests-2026-12/README.md) pairs the supplied models with changes in person and case. The [Unit 17 revision](../docs/revisions/feast-2026-12/README.md) adds five changes of speaker, subject or recipient and restores Cook’s note references. The [Unit 18 revision](../docs/revisions/farewell-2026-12/README.md) adds eight responses and revisits the clauses with ðe. The [follow-up on 30.1](../docs/revisions/coordination-2026-12/README.md) revises Unit 15 and both dictionaries. The [dictionary revision](../docs/revisions/dictionaries-2026-12/README.md) includes Unit 13, item 22.2. The [prayer revision](../docs/revisions/prayer-2026-12/README.md) updates the Unit 15 lesson and key and the Old English dictionary. The [latest revision](../docs/revisions/darkness-2026-12/README.md) updates Unit 1, the dictionaries and the index.
