# Changelog

Historical entries below describe the curriculum at the time of each change; older lesson counts and unit structures are intentionally retained as history. The current maintained curriculum contains **54 numbered lessons in five units**: Units 1–4 (Lessons 1–32) form the core sequence, and Unit 5 (Lessons 33–54) is the supplemental Handbook. See `README.md` and `my-book/src/SUMMARY.md` for the current reading order.

All notable changes to this curriculum are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/), and versions follow [Semantic Versioning](https://semver.org/) with this meaning: **major** for a change in structure or lesson numbering, **minor** for new lessons, labs, or reference pages, and **patch** for corrections.

## [Unreleased]

### Added (site)
- **Catppuccin color themes.** The theme menu now offers Latte (light), Frappé, Macchiato, and Mocha, in place of the built-in Light, Rust, Coal, Navy, and Ayu. Latte is the default, and a dark operating-system setting starts on Mocha. The stylesheet is `my-book/theme/catppuccin.css` (MIT License, kept with `CATPPUCCIN-LICENSE`). `theme/index.hbs`, `book.toml`, and `custom.css` were updated to match, and table striping now follows the active flavor.
- **Real Word files for the source specimens.** The Word source sample, structured content, emphasis audit, special structures, table examples, glossary and index sample, and translation-edit cases pages, and the two math practice passages, each now have a clearly labelled **Download the practice file** box linking a real `.docx`. The page text stays as a preview. The files use genuine Word styles (Heading 1 to 3, list numbering that restarts and nests, Strong and Emphasis, real tables with header rows). They are produced by `scripts/build_source_specimens.py`, and `--check` (run in the quality workflow) confirms each file still matches its page.
- **Lesson work submission form.** Pages with drills or exercises (53 lessons, the 32 extra-drill pages, the labs, the assignments, and the practice pages) end with a "Submit your work" section that embeds the OpnForm form in an iframe with a title, a heading, and a plain link. The PDF prints the form's address instead. The page rules are in `my-book/scripts/work_submission_pre.py`. The floating popup widget was not used because its button cannot be reached by keyboard or named by a screen reader.

### Fixed (PDF)
- Links to downloadable files (`.docx`, `.zip`, and so on) now point to the published site instead of a path inside the build folder (`src/pdf-links.lua`).
- The two deepest heading levels are now ordinary display headings instead of run-in headings, which matters for practice pages nested under a lesson.

### Corrected (verified against the program source)
- The Miscellaneous style loadout has no keyboard shortcut, even though the User Guide lists one. The shortcuts page and Lesson 4 now say to choose it from the Styles menu.
- Unwrap Element no longer exists in the program (the User Guide still describes it). Lesson 4 already says so and teaches the Breadcrumbs replacement.
- Everything standard imports well from both Word and ODT. The only styles that import from Word and not from ODT are BrailleBlaster's numbered margin styles, `1-1`, `1-3`, up to `11-11`. Lessons 14, 33, 35, 36, 44, and 53, Lab 2, the Pandoc cookbook, and the instructor notes no longer say that ODT loses styles in general. ODT also does not recognize Word page breaks or empty paragraphs, and those lessons say so plainly.

### Changed (PDF layout)
- Parts, chapters, and sections show only their titles. The "Part III", "Chapter 5", and "5.1" labels are gone, so a lesson reads "Lesson 5: Applying Heading Levels". The change is `number-sections = false` in `book.toml`.
- The table of contents lists parts, chapters, and sections (lessons) and no subsections (`toc-depth = 2`).
- Every section, and every practice item that follows a lesson, starts on a new page (`src/pdf-sections.lua`).
- Table column widths are computed from the content of the cells instead of the dashes in the Markdown separator row (`src/pdf-tables.lua`). Overfull-box warnings fell from 340 to 140.
- About the Author is now a regular chapter in the Back Matter part, so it matches every other entry in the table of contents.
- The five unit overview chapters are retitled "Unit N Overview and Checkpoint" so they no longer repeat the part titles.
- Fixed backslash-escaped bold and italic markers that printed literal asterisks inside admonitions and callouts, and added a `check_book.py` rule so they cannot return.

### Changed (reading order)
- Applied labs (Labs 1 to 9), the Extra Practice Drills, and the whole former Appendix B (assignments A01 to A16, seeded-error exercises, source specimens, math, graphics, and production practice) now appear directly after the lesson each one supports. `reference/extra-practice-drills.md` is split into one page per lesson (`extra-drills/`), and the A01 to A16 briefs are split out of the assignment workbook into their own pages. Course-wide records (practical assessment, portfolio, completion checklist) moved into the Capstone part.
- Appendix B was removed, and the Reference Desk appendix is now Appendix B.
- The labs index is now the Applied Practice Guide, and the Practice Library Guide and the group overview pages say where each item now appears.
- Resolved committed merge-conflict markers in `SUMMARY.md`.

### Added
- **Command-Line Reference** (`reference/command-line.md`) for BrailleBlaster 3.3: the `brailleblaster-cli` launcher, `export brf` and `export pef`, braille profiles, exit codes, and batch examples. A command-line section with practice and answer key in Lesson 13, and a batch-safety section in Lesson 49.
- Six Key Mode in the Table Editor (Lesson 25): a table-entry type chart, a how-to, practice Table E, and answer key.
- A "What changed in 3.3" box on the setup page.
- Glossary terms, troubleshooting rows, and error gallery rows E7 and E8 for the new behavior.
- `scripts/update_audit_prompt.json`, an LLM prompt specification for auditing the book against a new BrailleBlaster release for three kinds of change: new capabilities, relocated features, and new command-line tools.

### Changed (BrailleBlaster 3.3)
- **Contraction Relaxer** moved from a standalone Tools dialog into **Settings > Translation Settings**. Lesson 11, Lab 7, Lessons 1, 17, 28, and 29, Job Aid 5, drills F1 to F4, the decision trees, the error gallery, the glossary, the shortcuts page, and the instructor notes now describe the new path, the uncontracted-standard requirement, the removal of a "Fully Contracted" entry, and that the relax level is a BrailleBlaster setting and is not saved in the document.
- **Command line.** Lesson 19 no longer shows `brailleblaster export ebraille`. The launcher is `brailleblaster-cli`, and the guide lists only `brf` and `pef`, so the eBraille command is marked unverified.
- **BBZ is the default save format** and up to 10 documents can be open (Lesson 1, Lesson 49, glossary). The checker no longer bans that claim and now flags the old BBX-default and old-launcher wording.
- ASCII Math spacing note in Lesson 8, and `F3`/`Shift+F3` and `F6`/`Shift+F6` on the shortcuts page.

### Changed
- **Repository reorganized.** The duplicate root-level `src/`, `theme/`, `scripts/`, `book.toml`, `SUMMARY.md`, `custom.css`, `catpuccin-latte.css`, and `BrailleBlaster_Training.pdf` were removed; `my-book/` is the single mdBook project.
- `build_script.sh` and `build_mdbook.sh` were combined into one `build_mdbook.sh`. It keeps the forms step and Biber support, and now stops with a clear message if `biber` or `makeindex` is needed but missing.
- The content-generation and export scripts moved from `tools/` and the root into `scripts/`. Workflows, templates, and documentation point to the new paths.
- `cleanup_admonition.sh` now lives only in `my-book/scripts/`, with the re-runnable backup behavior the build relied on.
- `UPSTREAM_ISSUES.md`, `VERIFICATION.md`, `PROFESSIONALIZATION_ROADMAP.md`, and `CURRICULUM_REVIEW.md` moved to `project-docs/`. Links in the book were updated.
- The README's links to book pages now point into `my-book/src/`.

## [2.3.0]

### Added
- **Unit 5: Handbook (supplemental)**, with 22 lessons (33 to 54): what makes a good source; Markdown, Word, LibreOffice and Google Docs; XML, DTBook, NIMAS, and MathML; the inside of DOCX, ODT, EPUB, eBraille, and BBX packages; LaTeX; text encoding and braille characters; PDFs, scans, and OCR; a Braille Formats crosswalk; quick-reference cards; page geometry and volume sizing; image description; a subject-area guide; job intake and the agency style sheet; file management and student privacy; embosser care; an accessible workflow; decision trees; an error gallery; and a model capstone job.
- A Unit 5 page with a placement table, and Unit 5 teaching notes.
- **`UPSTREAM_ISSUES.md`**, eight findings to report to the BrailleBlaster project, with a reproducible test set (`upstream-test-cases.zip`) and tested fixes for the two most serious.
- New sample files: `markdown-syntax-tour.md`, `line-block-test.md`, `word-05-braille-aware-styles.docx`, and `upstream-test-cases.zip`.
- Job Aids 10 to 13: the intake ticket, the agency style sheet, the embosser maintenance log, and the accessibility test log.
- Glossary terms, resources, and a section in the Pandoc Cookbook on previewing BrailleBlaster's own conversion.
- A "Handbook" note at the top of the lessons it supports.

### Changed
- `VERIFICATION.md` now separates what was run, read, computed, and cited, and lists what is not yet verified.
- The quality checker ignores Markdown examples inside code blocks when it checks links.
- **Capstone:** corrected "four print levels" to three, removed a duplicated heading, and linked the model walkthrough.
- **Lessons 1 and 4:** noted that a screen reader announces every Breadcrumbs change, and how to turn them off.
- The Pandoc Cookbook now uses `--math-method=mathml` and says that BrailleBlaster bundles its own Pandoc.

### Removed
- Orphaned files from the earlier structure (`BrailleBlaster/`, `Backmatter/`, `Contributors.md`, `indexing.md`), which had returned.

## [2.2.0]

### Added
- **Unit 4: Specialized Content**, with eight new lessons: 25 Tables, 26 Controlling the Page with Style Options, 27 Images and Tactile Graphics, 28 Editing the Translation, 29 UEB Technical Material and Other Codes, 30 Line Numbers, 31 Glossaries and Indexes, and 32 Proofreading and Quality Assurance (with a seeded-error exercise).
- Unit 4 page with a checkpoint and a table of where to teach each lesson, Unit 4 teaching notes, and a Proofreading Error Log job aid.
- `VERIFICATION.md`, recording what was checked against the BrailleBlaster source and what is still unverified.
- A manual fallback method for transcriber-generated pages and the table of contents (Lessons 23 and 24).
- Lesson 19: how to reach the eBraille exporter, the command-line `export` command, and the package layout.

### Changed
- **Lesson 11, Lab 7, Drill F, Job Aid 5, and instructor notes:** the Contraction Relaxer is a document-level, cumulative, unit-based tool with no shortcut. `Ctrl+Shift+T` and `Ctrl+D` belong to Change Translation.
- **Lessons 23 and 24, capstone, Unit 3 page:** the TOC Builder, Volume Manager, and T-Page Generator are in the hidden Debug menu in the current 3.x source. Each lesson now says how to find them.
- **Shortcuts page:** rebuilt from Appendix B of the 3.x User Guide, including style loadouts.
- **Lesson 1:** menu map rebuilt from the source, with the Debug menu and the correct Help menu items.
- **Lesson 20:** added the Production Note Manager and Book Tree paths.
- **Lesson 7:** points to Lesson 29 for UEB Technical Material.
- `File > Export > Save BRF/PEF` restored as the correct path.
- The quality checker now also rejects the corrected mistakes listed above.

### Fixed
- Removed references to a **Help > Search** menu item and a **Style Appendix** in the Help menu, which do not exist in 3.x.

## [2.1.0]

### Added
- **Labs 1 to 9** that use real files, with a Labs overview page.
- **Sample Files** page and a generator (`tools/build_samples.py`) that builds Word, ODT, EPUB, LaTeX, Markdown, HTML, NIMAS-style, and plain-text practice files.
- **Practice Drill Bank** with answer keys.
- **Job Aids**: style map, import log, embosser profile log, page numbering plan, relaxation plan, volume plan, production checklist, and production log.
- **Pandoc Cookbook** and **Policy and Standards Background**.
- Instructor Guide: strategy, pitfalls, practice tiers, and companion practice for all 24 lessons, plus twelve **Session Plans**.
- `tools/check_book.py` and a CI workflow that runs it.
- `PROFESSIONALIZATION_ROADMAP.md`, `CONTRIBUTING.md`, `CITATION.cff`, and issue and pull-request templates.
- Practice callouts in lessons that link to labs, drills, and samples.
- Source Citations for Lessons 2, 10, 12, 13, and 20.

### Changed
- **Lesson 1:** the default save format is BBX (BBZ is a zipped NIMAS file set); added the Navigate menu, the three Braille Preview navigation modes, toolbar and icon options, and the list of supported file types.
- **Lesson 23:** added the Volume Manager (Smart Volumes) and TOC Builder workflow from the official guide.
- **Lesson 24:** added the guidance to generate T-pages last and to edit them only inside the generator, and described the four tabs.
- **Capstone:** the deliverable is a `.bbx` file, and volume breaks use the Volume Manager.
- **Shortcuts, Glossary, Lesson 13:** the BRF/PEF save path is **File > Save BRF/PEF** (under **File > Export** in some releases).

### Removed
- Orphaned files from the earlier structure (`BrailleBlaster/`, `Backmatter/`, `Contributors.md`, `indexing.md`).

## [2.0.0]

### Changed
- Restructured the repository from an OpenSCAD course scaffold into a BrailleBlaster curriculum with 24 lessons in three units, a capstone, an Instructor Guide, and a reference section. See `CURRICULUM_REVIEW.md`.
