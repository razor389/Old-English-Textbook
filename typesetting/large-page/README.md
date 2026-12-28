# Print trial at 99f565b

A4 is now the [complete course format](../full-book/README.md). [Compare the original printed pages at a common scale](comparison.pdf). The two larger settings use black type and rules on white. The complete lesson, its answer key and the 91 entries under Þ / Ð are available separately.

| Setting | Lesson | Answer key | Lesson and key | Dictionary |
| --- | ---: | ---: | ---: | --- |
| 165 × 241 mm | 23 pages | 14 pages | 37 | Historical edition |
| US Letter, 8½ × 11 in | [15 pages](lesson-letter.pdf) | [9 pages](key-letter.pdf) | 24 | [Þ / Ð](dictionary-letter.pdf) |
| A4, 210 × 297 mm | [14 pages](lesson-a4.pdf) | [9 pages](key-a4.pdf) | 23 | [Þ / Ð](dictionary-a4.pdf) |

**A4 keeps the first reading together.** In [the A4 lesson](lesson-a4.pdf#page=12), the left page holds the passage and all thirteen rows of help. The eight questions and review fit opposite it. The tradeoff is a noun list that runs over three pages. [Letter](lesson-letter.pdf#page=7) holds the list on two, with the last three rows of the reading help continuing above the questions.

**Print at actual size** to judge the type and margins. Both settings use Cambria at 11 points for exposition, 10½ points for paradigms, 12 points for the reading and 10 points for the lesson notes. Headings, rules and the space between them distinguish levels. Short exercises run down the left column first. Each sentence frame stays beside its supplied verb. Tables use the extra width for forms and glosses. Page numbers move to the outer corners at the top.

The 35% reduction on Letter and 38% reduction on A4 measure Unit 1 including its key. Other units have different proportions of prose, paradigms, exercises and glosses. The complete books now take [615 and 284 pages](../full-book/README.md).

## Rebuild the samples

Use a separate checkout of the trial at 99f565b. Its TeX inputs and the small edition used for comparison belong to that revision. For the current A4 edition use the [production instructions](../README.md#reproduction).

Run `python -B -X utf8 scripts/proof_large_page.py` at the repository root. Use `--size a4` or `--size letter` to limit the run and `--part lesson`, `--part key` or `--part dictionary` to select one PDF. Outputs and logs go to `build/large-page` by format. The script reads the current Unit 1 and glossary TeX files and uses [the larger-page settings](setting.tex). It leaves the regular edition intact.

Inspect the proofs, then copy approved PDFs here under their generated names. From this directory, run `lualatex -interaction=nonstopmode -halt-on-error -output-directory=build comparison.tex` with a local build directory. The comparison uses the approved PDFs at their recorded proportions. Its text and figures describe this print trial.

See the [lesson review](../../docs/revisions/darkness-2026-12/large-lesson-review.md), [key and dictionary review](../../docs/revisions/darkness-2026-12/large-key-review.md) and [proof records](../../docs/revisions/darkness-2026-12/formats.json).
