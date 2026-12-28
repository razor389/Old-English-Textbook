# Complete glossary exports

The [Old English–English PDF](old-english.pdf) has **35 pages** and 1,306 lexical entries with 299 selected cross-reference spellings. The [English–Old English PDF](english.pdf) has **57 pages** and 2,055 English headings. Both export their full [editable masters](../../glossaries/README.md), including usage introductions and the Old English correction appendix.

The [previous edition](../../docs/revisions/darkness-2026-12/glossary-edition.json) and [dictionary review](../../docs/revisions/darkness-2026-12/dictionary-review.md) cover the qualification of *ðīestru* and the new black headings. The [check](../../docs/revisions/a4/glossary-check.json) covers 5,591 spellings, 1,417 tasks and 1,693 registered senses. The [revision](../../docs/revisions/a4/glossary-supplement.json) binds 137 course files. Consecutive entry markers can share a single definition. Keep the text in any `printed_entry` field identical to the corresponding Markdown paragraph.

Both dictionaries use 10½-point Cambria on 13.2-point leading and an 8 mm gutter. The introduction spans the page. The Old English correction section starts on the last page with a heading across both columns.

## A4 reproduction

Use the current TeX files in this directory. Run the following commands at the repository root.

~~~powershell
python -B -X utf8 scripts/build_a4.py glossary/old-english glossary/english
python -B -X utf8 scripts/check_glossary_exports.py --revision docs/revisions/a4/glossary-supplement.json --report build/a4/glossary-check.json
~~~

The second command checks the retained PDFs against the Markdown, marked TeX blocks and current inventories. A new candidate requires page review and its own source identities. The [full-book instructions](../full-book/README.md) cover assembly and navigation.
