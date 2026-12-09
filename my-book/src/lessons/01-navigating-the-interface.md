# Lesson 1: Navigating the BrailleBlaster Interface

**Lesson at a glance**

- **Unit:** Unit 1: Universal Lessons
- **Suggested time:** about 60 minutes
- **Prerequisites:** None
- **You will need:** BrailleBlaster open and ready, and a way to copy text from this page.

## Learning objectives

By the end of this lesson you will be able to:

- Name the three BrailleBlaster views (Print, Braille, and Style) and say which one you edit text in.
- Show, hide, and rearrange views with **View > Toggle Views**.
- Switch the Braille View between simulated braille and ASCII.
- Open the Braille Preview and move through it by print page number or by ordinal page number.
- Move through a document by structure with Previous Element and Next Element, and by page with Go to Page.
- Find the menu where each major tool in this course lives.

> [!NOTE]
> The three views are different representations of one document, not three independent copies. A change made in one view can affect the others; after editing, check the Print and Braille views rather than assuming the visible pane tells the whole story.

## Why this matters

Every other lesson in this course assumes you can find your way around the BrailleBlaster window. When you apply a style, check a translation, or preview a page, you are moving between the same few views and menus again and again. Ten minutes spent learning how those views work saves hours of confusion later.

This lesson is deliberately short and hands-on. You will not transcribe anything yet. You will build the habits that every later lesson depends on: edit in one place, check in another, and always look at the braille.

---

## How to use this lesson

Read **The Concept** first. Then work through the **Orientation Exercise**, which uses a short practice passage you paste into a new document. Check your results against the **Answer Key**.

> [!NOTE]
> BrailleBlaster changes between releases. This course follows the BrailleBlaster 3.x documentation. If a menu item has moved in your version, use the **BrailleBlaster User Guide** (**Help > BrailleBlaster User Guide**, or `F1`) to find it. The idea behind each step stays the same even when a label changes.

---

## The Concept

### One document, three views

BrailleBlaster shows the same document in three views at once:

- **Print View** shows the print text. This is where you type, paste, select, and edit. In the current documentation, changes to the text of the document are made only in the Print View.
- **Braille View** shows the braille translation of that text, so you can see what your choices produce.
- **Style View** shows which style is applied to each block of text, such as Body Text, a heading, or a list level.

Think of the three views as three windows onto one document. When you change something in the Print View, the other two update. That is why the course keeps telling you to "check the Braille View": the Print View shows what you meant, and the Braille View shows what the reader will get.

### Show, hide, and rearrange views

You choose which views are visible and in what order.

1. Go to **View > Toggle Views**. A check mark appears beside each view that is open.
2. Uncheck a view to hide it. Check it to show it again. (`Alt+P` toggles the Print View.)
3. A view that you hide and then show again comes back on the **right-hand side** of the window. At least one view must always stay displayed.
4. To put the views in the order you prefer, go to **View > Toggle Views > Rearrange Views** and use **Move Up** and **Move Down**. The views appear from left to right in the order of the list.

The same **Toggle Views** menu also turns on the **Breadcrumbs** bar, which you will use heavily in [Lesson 4](04-layout-styles.md). Breadcrumbs show every style that wraps the text at the cursor. (If you use a screen reader, the guide says that every change to the Breadcrumbs is announced. You can turn them off here if that is disruptive. See [Lesson 51](51-accessible-workflow.md).)

### Simulated braille or ASCII

By default the Braille View shows braille cells. If you turn off **View Braille** in the View menu, the Braille View and the Braille Preview show the braille as ASCII characters instead. Neither choice changes the document. It only changes how you look at it. Use whichever is easier to read and check with your own setup.

### The Braille Preview

The **Braille Preview** (**File > Braille Preview**, or `Alt+Home`) shows the document the way it would appear as an embossed BRF, laid out on whole braille pages. Pages appear in **2 Page View**, like an open bound book, with even-numbered pages on the left and odd-numbered pages on the right. If you are producing single-sided material, you can turn 2 Page View off under **View > 2 Page View**.

In the Braille Preview you can move through the document in two ways:

- by **print page number**, which is the number normally shown in the top right corner of a braille page,
- by **braille page number**, which is the number normally shown in the bottom right corner (and includes T-pages and P-pages), or
- by **ordinal page number**, which is the page's position out of the total number of pages, whatever the print and braille page numbers say.

The Braille Preview also has a **Find** box, with a **Six Key** checkbox for searching in six-key input and an **Uppercase** checkbox that appears when a BRF is loaded (some BRFs use uppercase ASCII to simulate braille and others use lowercase). Its status line shows the page, line, and cell number of the cursor, and screen readers can read it.

> [!TIP]
> If you open a BRF file in BrailleBlaster, it opens in the Braille Preview and cannot be edited. A BRF is a finished product. To change it, you need the original source file.

### Moving through a document

You can move line by line with the arrow keys, but BrailleBlaster offers faster ways:

- **Previous Element** and **Next Element** jump from one text element to the next, where an element is a block shown in the Style View. This is much quicker than line-by-line movement in a long document.
- Both are on the **Navigate** menu, with the shortcuts `Ctrl+Up` (previous element) and `Ctrl+Down` (next element).
- **Navigate > Home** (`Ctrl+Home`) and **Navigate > End** (`Ctrl+End`) jump to the beginning and end of the file.
- **Navigate > Go To Page** (`Ctrl+G`) goes to a specific page. You choose whether the number is a print page, a braille page, or an ordinal page, and in a document with volumes you can search within a single volume.
- For a NIMAS textbook, the **Book Tree** lets you jump by section and heading. See [Lesson 20](20-nimas-production-files.md).

### Making the screen comfortable

You can increase or decrease the font size with **View > Increase Font Size** and **Decrease Font Size** (`Ctrl` plus the plus key, or `Ctrl` plus the minus key). **View > Icon Size** gives Small, Medium, or Large toolbar icons, and **View > Toolbar** shows or hides each group of buttons. By default every group is shown except the View and Math tools, so turn on the Math group before the math lessons. Larger text or icons change how much fits on screen in the Print and Braille Views. Adjust until you can work comfortably.

### What happens when you paste

When you copy text from another document and paste it into BrailleBlaster, all of it arrives in the **Body Text** style, with 3-1 margins: the first line starts in cell 3, and runover lines start in cell 1. Special symbols that are not on the keyboard are preserved. Every practice document in this course starts life this way, which is why you will spend so much time in the Style View.

### Files you will meet

- `Ctrl+N` creates a new document and `Ctrl+O` opens a file.
- In BrailleBlaster 3.3, everything you save is a **BBZ**, the default file type. A BBZ is a zipped NIMAS file set, which keeps the images with the document so the Image Describer works well. **Save** keeps your changes in the current file, and **Save As** writes a new file and leaves the original alone.
- A **BBX** is BrailleBlaster's older XML format. BrailleBlaster 3.3 still opens BBX files, including files made with BrailleBlaster 1.x and 2.0, but it no longer saves them as BBX.
- A **BRF** is the finished, embosser-ready braille file, and a **PEF** is the Portable Embosser Format. You create either with **File > Export > Save BRF/PEF**, or without opening a window by using `brailleblaster-cli export brf` or `export pef` in a terminal (see the [Command-Line Reference](../reference/command-line.md)). Neither can be edited in BrailleBlaster, so make every change first. See [Lesson 13](13-paper-size-and-embossers.md). If you must edit a BRF, the free BrailleZephyr editor is meant for that.
- **File > Open** lists every file type BrailleBlaster recognizes: BBX and BBZ, BRF (preview only), BRL, Word (`.docx`), EPUB, HTML and XHTML, Markdown, OpenDocument (`.odt`), LaTeX (`.tex`), plain text, and NIMAS XML or ZIP. [Lesson 2](02-opening-word-documents.md) and [Lessons 14](14-importing-markdown-and-opendocument.md) through [16](16-choosing-an-import-workflow.md) cover them.

### A map of the menus

This is where the tools in this course live. Use it as a table of contents for the program.

- **File**: New, Open, Save, Save As, Braille Preview, Print, Emboss, and **Export > Save BRF/PEF**. See [Lesson 2](02-opening-word-documents.md) and [Lesson 13](13-paper-size-and-embossers.md).
- **Edit**: Undo, Redo, Cut, Copy, Paste, Paste as Math, Find and Replace (`Ctrl+F`), Line Break (`Shift+Enter`), Page Break, Set Cell Position, and the Page Number Dialog. See [Lesson 12](12-find-and-replace.md) and [Lesson 21](21-running-heads-and-page-numbers.md).
- **Navigate**: Home, End, Go To Page, Previous Element, Next Element, and Bookmarks. This lesson.
- **View**: Toggle Views, Rearrange Views, View Braille, Increase and Decrease Font Size, toolbars. This lesson.
- **Styles**: applying styles, Repeat Last Style (`Ctrl+R`), Options, Configure. See [Lessons 4](04-layout-styles.md), [5](05-heading-levels.md), and [6](06-list-formatting.md).
- **Emphasis**: bold, italics, underline, script, and the other typeforms, plus the Remove Emphasis tools. See [Lesson 3](03-typeface-emphasis.md).
- **Tools**: Change Translation, Correct Braille Translation, Six Key Mode, Spell Check, Line Number Tools, and Convert to Print Page Number. See [Lessons 4](04-layout-styles.md), [11](11-contraction-relaxer.md), and [28](28-editing-the-translation.md). (In 3.3 the Contraction Relaxer is no longer here. It is in **Settings > Translation Settings**.)
- **Math**: Toggle Math Translation, Nemeth Block and Inline, ASCII Math Hub, Spatial Math Editor. See [Lessons 7](07-math-translation-toggle.md) through [10](10-spatial-number-lines.md).
- **Insert**: Running Head, Table, Image Manager (the image placeholder), Blank Print Page Indicator, Note Separation Line, and Insert Link. See [Lesson 21](21-running-heads-and-page-numbers.md).
- **Settings**: Translation Settings (the Braille Standard, the default math table, and the **Contraction Relaxer** group), Page Properties, Embosser Settings, and Page Numbers. See [Lesson 11](11-contraction-relaxer.md), [Lesson 13](13-paper-size-and-embossers.md), and [Lesson 21](21-running-heads-and-page-numbers.md).
- **Window**: **Next Document** and **Previous Document**, which move between open documents (`F6` and `Shift+F6`). In 3.3 you can have up to 10 documents open at once, each on its own tab labeled with its file name, and **File > Recent Document** reopens a file you used recently.
- **Debug**: the Debug menu is hidden by default. Press `Ctrl+Shift+` ` to show or hide it. In current 3.x source it holds the TOC Builder, T-Page Generator, Volume Manager, and Alphabetic Reference tools (see [Lesson 23](23-toc-and-volumes.md) and [Lesson 24](24-t-page-generator.md)).
- **Help**: Check For Updates, View Log, the BrailleBlaster Website, the **BrailleBlaster User Guide** (`F1`), About BrailleBlaster, Privacy settings, and Reset BB. The style specification tables, which list the margins and spacing for each style, are in Appendix A of the User Guide.

---

## Orientation Exercise

### Practice Document

Create a new document with `Ctrl+N`, then copy the block below and paste it into the Print View.

```text
My First Braille Document

This paragraph is plain body text. BrailleBlaster places it in the Body Text style when it is pasted.

This is a second paragraph. It is longer than the first, so that the Braille View has more than one line to show. A braille page holds far fewer characters per line than a typical print page, so a paragraph like this wraps onto several lines.

A third and final paragraph completes the passage.
```

### Tasks

1. Look at the **Style View**. What style does each of the four blocks have?
2. Hide the Style View with **View > Toggle Views**. Then show it again. Where on screen does it come back?
3. Open **View > Toggle Views > Rearrange Views** and move the Braille View so it is the first of the three views. Then restore your preferred order.
4. Turn **View Braille** off, look at the Braille View, then turn it back on. What changed, and what did not?
5. Open the **Braille Preview** with `Alt+Home`. On what kind of page layout is the text shown?
6. In the Braille Preview, move to a page using the print page number option, then using the ordinal page number option. Do the two ever differ in this short document?
7. Return to the Print View. Press `Ctrl+End`, then `Ctrl+Home`. Then use **Next Element** to step through the blocks one at a time.
8. Change the font size, then change it back.
9. Try to type a new word directly into the Braille View. What do you find?

### Answer Key

1. All four blocks, including the title line, are in **Body Text**. Pasting always produces Body Text. You will change the title's style in later lessons.
2. It returns on the **right-hand side** of the window.
3. Use **Move Up** or **Move Down** in the Rearrange Views window. The views appear left to right in list order.
4. The Braille View switches between braille cells and ASCII characters. The document itself, the translation, and the Print View do not change. This is purely a display choice.
5. In **2 Page View**, like an open book, with even pages on the left and odd pages on the right.
6. In a short document with no print page numbers added, there is usually nothing to distinguish them. They start to differ in real work, when print page numbers and braille page numbers advance at different rates.
7. `Ctrl+End` goes to the end and `Ctrl+Home` returns to the beginning. Next Element moves one block at a time, which matches what the Style View shows.
8. Any size you find comfortable is correct. Larger text shows less on screen at once.
9. In the current documentation, text changes belong in the **Print View**. If your version behaves differently, note it. It is exactly the sort of difference between releases that this course tells you to verify.

> [!TIP]
> Keep this document. You will reuse it as a safe sandbox for trying out menus while you work through later lessons.

---

## Key takeaways

- The Print View is where you edit. The Braille View and Style View are where you check.
- Views can be hidden, shown, and rearranged under **View > Toggle Views**. Breadcrumbs are turned on from the same menu.
- The Braille Preview shows real braille pages, in 2 Page View, and can be navigated by print page or by ordinal page.
- Previous Element and Next Element move through a document by structure, which is faster than line-by-line movement.
- Pasted text always arrives as Body Text, so the Style View is your starting point for almost every task.

---

## Integrated practice: Views, Preview, and Navigation

This is extra practice with new content that tests the same ideas as the lesson. Work it without looking at the lesson's own worked examples.

Use a different document from the one in the lesson: open any short text you have, or paste three paragraphs into a new file. These scenarios test the same skills as the lesson's tasks.

### Scenarios

1. A classmate says, "I typed a correction into the Braille View, but my sentence is unchanged in the Print View." Which view should the correction be made in, and why?
2. After you hide the Style View, you cannot remember how to bring it back. Name the menu path and the one rule that BrailleBlaster enforces about hiding views.
3. You switch **View Braille** and the dots turn into letters and symbols. Did you damage the document? How do you return to cells?
4. In Braille Preview you jump to "page 3" and the page shows a different print page number than you expected. Explain what each of the two numbers means.
5. Your document has 40 elements. Describe two ways to reach the last element quickly and two ways to step element by element.
6. Your installed menu shows a command under a different name than the lesson. Give the three actions you should take.
7. Describe the exact steps that prove a saved file is intact.

### Answer Key

1. The **Print View**. It is the editing surface. The Braille View displays the translation and is not where ordinary text is corrected.
2. **View > Toggle Views**. At least one view must remain visible.
3. No. The display mode is a viewing preference and does not change the source text. Toggle **View Braille** again.
4. The **ordinal page number** is the page's position in the document. The **print page number** is the pagination value assigned to it. They can differ, especially with front matter.
5. Last element: `Ctrl+End` (Navigate > End), or Go To Page. Step by step: Next Element and Previous Element, or the equivalent Navigate menu commands.
6. Check the user guide for your release, record your version, and find the equivalent command. Do not rely on a remembered menu path.
7. Save the file (BrailleBlaster 3.3 saves a BBZ), close it, reopen it from the same folder, confirm the text is unchanged, and confirm the three views and Braille Preview still open.

---

## Source Citations

**How to read the citations.** Standards are cited in the text by abbreviation and section number, for example BF2016 Sec. 5.3.1 or UEB3 Sec. 9.3. The Reference Key below expands each abbreviation, and the References list gives the complete entry. The [Citation Key](../reference/citation-key.md) lists every abbreviation used in the course.

### Sections cited in this lesson

- **BF2016 Sec. 1.11, 1.15** — Print Page Numbers; Braille Page Numbers. Background for the ordinal-versus-print page distinction in Braille Preview (treated fully in Lesson 21).

### Other sources used

- BBUG3, "Getting Started > Modifying the View" (Toggle Views, Rearrange Views, Changing Simulated Braille to ASCII, and Previewing Your File as an Embossed Braille Document, including Print, Braille, and Ordinal page navigation); "Basic File Operations" (Creating Files > Pasting Text; Navigating Files: Home, End, Go To Page).
- BrailleBlaster release notes (BBREL): the 3.x version this course follows.
- BBUG21, "Basic File Operations > Navigating Files > Navigating Through Text Elements" (Previous Element, Ctrl+Up; Next Element, Ctrl+Down). The 3.x manual does not describe these commands.

### Reference Key

| Abbreviation | Full Citation | Governing Standard |
| --- | --- | --- |
| BF2016 Sec. X.X | *Braille Formats: Principles of Print-to-Braille Transcription* (2016). Braille Authority of North America (BANA). Section and subsection number. | Literary/text formatting for all embossed braille transcription in the US. |

### References

- Braille Authority of North America. (2016). *Braille formats: Principles of print-to-braille transcription*. Braille Authority of North America. https://www.brailleauthority.org/braille-formats-principles-print-braille-transcription-2016 (Section-by-section online edition: https://www.brailleauthority.org/formats/2016manual-web/frontmatter.html)
- **BBUG3.** American Printing House for the Blind. (n.d.). *BrailleBlaster user manual* (BrailleBlaster user documentation 3.0). American Printing House for the Blind. https://aphtech.github.io/brailleblaster-docs/
- **BBREL.** American Printing House for the Blind. (n.d.). *BrailleBlaster releases* [Release notes]. GitHub. https://github.com/aphtech/brailleblaster/releases
- **BBUG21.** American Printing House for the Blind. (2021). *BrailleBlaster user guide* (January 6, 2021 ed.). American Printing House for the Blind. https://brailleblaster.org/docs/manual/manual.php
