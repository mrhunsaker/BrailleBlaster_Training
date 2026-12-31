# Contributing

Thank you for helping improve this curriculum. Errors in a training course cost real time, so corrections are especially welcome.

## Report a problem

Open an issue. The most useful reports say:

- which lesson or lab, and which step;
- your BrailleBlaster **version** and operating system;
- what the book says, what you saw, and what you expected.

Menu paths and shortcuts change between releases, so the version matters.

## Change the book

1. Edit files in `my-book/src`. Never edit `my-book/docs`.
2. Follow the lesson pattern in the README.
3. Run the checks before you open a pull request:

   ```bash
   python3 scripts/check_book.py
   mdbook build my-book
   ```

4. If you change a menu path or shortcut, say **which BrailleBlaster version you verified it with** in the pull request.
5. If you change the sample files, edit `scripts/build_samples.py` and re-run it. Do not edit the generated files by hand.

## Repository layout

| Path | What it holds |
| --- | --- |
| `my-book/` | The mdBook project: `book.toml`, `src/` (all book content), `theme/`, `custom.css`, and `scripts/` (the preprocessors and LaTeX cleanup that `book.toml` and the PDF build call). |
| `build_mdbook.sh` | The one build script: forms, mdBook, LaTeX cleanup, and the dated PDF. Run it from the repository root. |
| `scripts/` | Everything else that generates or checks content: `build_downloadable_forms.py`, `build_samples.py`, `check_book.py`, `update_audit_prompt.json` (an LLM prompt specification for auditing the book against a new BrailleBlaster release; see its `$comment` for how to render it), `instructor_expansion.py`, and the Canvas exporter (see `scripts/CANVAS_EXPORT_README.md`). |
| `project-docs/` | Project records: the curriculum review, the verification log, findings for the BrailleBlaster project, and the professionalization roadmap. |
| `.github/` | Workflows and templates. |

## How the PDF layout is controlled

The PDF is compiled straight from the file that `mdbook-pandoc` writes. Do not edit the generated `.tex`. Change the layout in these places instead:

- `my-book/src/pdf-style.tex` is the LaTeX preamble template: page geometry, fonts, headers, admonition boxes, and table styling.
- `my-book/book.toml` (`[output.pandoc.profile.tex]`) controls numbering, table-of-contents depth, and which Pandoc filters run.
- `my-book/src/pdf-tables.lua` sizes table columns from their content. `my-book/src/pdf-sections.lua` starts sections on new pages.
- `my-book/scripts/admonitions_pre.py` turns `> [!NOTE]`-style blocks into LaTeX environments, and `cleanup_admonition.sh` finishes the conversion.
- The order and nesting in `my-book/src/SUMMARY.md` decide the reading order. A page nested under a lesson follows that lesson in both the HTML book and the PDF.

## Standards for content

- Cite *Braille Formats 2016* sections where a rule is stated.
- Use plain language, and write for learners who may be using a screen reader or a braille display. Do not rely on color or position to carry meaning.
- Give every image a text alternative.
- Write original sample text, or record its source and license.
- Do not copy passages from copyrighted works. Link and summarize instead.
- Describe behaviors you have not verified as expectations, and say so.

## Conduct

Be kind, assume good faith, and remember that the people who read this book include learners who are new to braille.
