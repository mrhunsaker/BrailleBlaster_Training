# Teaching Notes: Unit 3: Transcriber-Focused Lessons

These notes support Lessons 20 to 24. Unit 3 is a production workflow, so teach it as one connected sequence and not as five separate tools.

> [!CAUTION]
> Teach the dependency order explicitly: stabilize structure and volume boundaries before distributing the TOC, then generate and reconcile T-pages. Reordering these steps creates stale pagination and mismatched front matter.

## Lesson 20: Importing and Working with NIMAS Files

**Read the lesson:** [Importing and Working with NIMAS Files](../lessons/20-nimas-production-files.md). **Suggested time:** 150 minutes.

### Teaching strategy and practice design

**Strategy.** Frame NIMAS as the publisher's source: structure and meaning without visual design. Then make clear that it still needs a human.

**Common pitfalls and fixes**

- Assuming it is perfect → review every element.
- Skipping image descriptions → use the Image Describer, and enhance descriptions where needed.
- Ignoring production notes → decide on each one.
- Not checking completeness → compare against the print.

**Going further.** Dividing a NIMAS file among several transcribers, Alphabetic Reference tools, and the legal context (Policy and Standards Background).

**Practice tiers**

- *Beginner:* Open and navigate a NIMAS file.
- *Intermediate:* Decide on notes, sidebars, and images.
- *Advanced:* Plan a multi-transcriber production.

**Companion practice:** [Lab 4](../labs/lab-4-nimas-style-file.md).

### Demonstration idea

Open a sample NIMAS textbook chapter and, before making any changes, use the Book Tree to answer three questions out loud: How many major sections does this lesson have? Where are the practice problems relative to the main instructional text? Is there a glossary or notes section at the chapter's end? Only after mapping the chapter's shape this way should learners begin detailed style review — this mirrors the "read before you fix" principle from [Lesson 2](../lessons/02-opening-word-documents.md), applied to a file type that offers a purpose-built tool (the Book Tree) for doing exactly that reading efficiently.

### Tips and pitfalls

> [!TIP]
> New transcribers sometimes treat a NIMAS file's automatic formatting as fully trustworthy simply because it's structured markup rather than a "messy" Word document. Correct that assumption early: NIMAS gives you a much better *starting point* than an unstructured file, not a finished product. The review habits from [Lesson 2](../lessons/02-opening-word-documents.md) still apply — they're just applied to a smaller set of remaining issues.

A common pitfall: skipping the Publisher's Production Notes because they seem like optional reading. They frequently contain exactly the kind of context (how a particular recurring feature was intended to be handled) that prevents a transcriber from re-deriving a formatting decision from scratch, or getting it wrong.

### Check for understanding

- Navigates with the Book Tree.
- Decides on each production note and can say why.
- Finds and corrects a missing heading.

### Extension activity

Provide learners with a short sample NIMAS chapter. Have them use the Book Tree to produce a written outline of its structure before opening the detailed Print View, then review the chapter for at least one instance of print-only formatting (such as bold carried over on a heading) that needs to be removed despite the heading itself being correctly identified.

---

## Lesson 21: Running Heads and Page Numbering

**Read the lesson:** [Running Heads and Page Numbering](../lessons/21-running-heads-and-page-numbers.md). **Suggested time:** 150 minutes.

### Teaching strategy and practice design

**Strategy.** Print comparison: show a print book and the braille equivalent and point out what braille adds. In braille nothing is automatic.

**Common pitfalls and fixes**

- Forgetting to set up → make it part of the start-of-job checklist.
- Running head too long for the longest page number.
- Confusing braille and print numbers → use the Braille Preview's three navigation modes.
- Not reviewing the Page Change List.

**Going further.** Special page numbering, T-pages, and agency-specific standards.

**Practice tiers**

- *Beginner:* Add a running head and page numbers.
- *Intermediate:* Edit and delete numbers deliberately.
- *Advanced:* Plan numbering for a multi-volume work.

**Companion practice:** [Lab 6](../labs/lab-6-running-heads-and-page-numbers.md).

### Demonstration idea

Set up a short practice document end to end:

1. Add a **Running Head** reading the (short) title of the practice document.
2. Type a two-page print excerpt where the print page break falls mid-way through a braille page — mark the print page number using **Styles > Miscellaneous > Page**, and confirm the page-change indicator appears correctly.
3. Insert a title page and a one-paragraph transcriber's note *before* the main content, and set their braille page number type to **T-page** via the Page Number Dialog; confirm the main content itself begins as **Normal**, braille page 1.
4. Open the **Page Change List** and confirm every manual change made during the exercise is accounted for and intentional.

### Tips and pitfalls

> [!TIP]
> Page numbering is one of the few areas where getting the *concept* right (print vs. braille pagination as two independent tracks) matters more than memorizing every dialog tab. Spend real time up front making sure learners can explain, in their own words, why a print page 5 might correspond to braille pages "5," "b5," and "c5" — once that clicks, the individual dialog tabs are mostly just "where do I make this specific change," which is easy to look up.

A frequent pitfall: setting a running head without checking it against the longest print page number the document will actually use, only to find it doesn't fit once a three-digit page number appears later in the book. Check the extremes, not just the first page, before finalizing.

Another common mistake: forgetting to switch the page number type back to **Normal** at the actual start of content after using T-pages or P-pages for front matter — leaving the whole document numbered as transcriber pages.

### Check for understanding

- Distinguishes print from braille page numbers.
- Checks a running head against the longest page number.
- Reviews the Page Change List before finishing.

### Extension activity

Have learners build a short practice volume containing: a T-page title page, a T-page transcriber's note, a Normal-numbered main body spanning at least two print pages (with at least one print page runover), and a running head. Ask them to review the finished document's Page Change List and write a one-sentence justification for each entry.

---

## Lesson 22: Transcriber's Notes in the Text

**Read the lesson:** [Transcriber's Notes in the Text](../lessons/22-transcribers-notes.md). **Suggested time:** 90 minutes.

### Teaching strategy and practice design

**Strategy.** Teach the decision before the mechanics: is a note needed, and where does it belong?

**Common pitfalls and fixes**

- Writing too many notes → a note is for the reader's need, not the transcriber's comfort.
- Mixing a print caption with a description → keep them apart.
- Putting a note in the wrong place → inline versus its own paragraph.

**Going further.** Standard wording, and keeping the Transcriber's Notes page consistent with the notes in the text.

**Practice tiers**

- *Beginner:* Add an inline note.
- *Intermediate:* Add a paragraph note.
- *Advanced:* Write a set of notes and make them consistent.

**Companion practice:** [Lab 7](../labs/lab-7-relaxation-plan.md).

### Check for understanding

- Decides whether a note is needed and where it goes.
- Applies inline and paragraph notes correctly.
- Separates the caption from the description.

---

## Lesson 23: The TOC Tool and Distributing a TOC Among Volumes

**Read the lesson:** [The TOC Tool and Distributing a TOC Among Volumes](../lessons/23-toc-and-volumes.md). **Suggested time:** 120 minutes.

### Teaching strategy and practice design

**Strategy.** Teach the sequence: plan, insert volume breaks, build the TOC, disperse, verify.

**Common pitfalls and fixes**

- Building the TOC before volumes exist → Disperse to Volumes will warn you.
- Breaking volumes at an arbitrary sheet count → use natural boundaries.
- Page numbers with letters (such as C13) are not found automatically → use the Page Number tool.
- Forgetting to prepare the document → remove emphasis, delete bullets, format sidebars.

**Going further.** TOC headings (Centered, Centered NB, Cell 5, Cell 7), Override Margin for multi-level TOCs, and Volume types.

**Practice tiers**

- *Beginner:* Insert volume breaks.
- *Intermediate:* Build and disperse a TOC.
- *Advanced:* Plan and verify a four-volume set.

**Companion practice:** [Job Aid 6 (DOCX)](../downloads/reference--job-aids.docx) · [XLSX workbook](../downloads/reference--job-aids.xlsx).

### Check for understanding

- Inserts End of Volume markers before building the TOC.
- Chooses volume breaks at natural boundaries.
- Verifies volume and page numbers.

---

## Lesson 24: The T-Page Generator

**Read the lesson:** [The T-Page Generator](../lessons/24-t-page-generator.md). **Suggested time:** 120 minutes.

### Teaching strategy and practice design

**Strategy.** Teach the production order: generate T-pages last, inside the generator, and then proofread.

**Common pitfalls and fixes**

- Generating too early → volumes are not yet set.
- Editing T-pages in the Print View → those edits are lost when the generator reopens.
- Forgetting that special symbols are arranged by volume.
- Trusting Auto Fill blindly → check every symbol it finds.

**Going further.** Auto Fill Options and rules for special symbols, Copy Current Volume, and the secondary title page.

**Practice tiers**

- *Beginner:* Generate a title page.
- *Intermediate:* Generate all pages for one volume.
- *Advanced:* Generate pages for a multi-volume set and verify each.

**Companion practice:** [Job Aids 7 and 8 (DOCX)](../downloads/reference--job-aids.docx) · [XLSX workbook](../downloads/reference--job-aids.xlsx).

### Check for understanding

- Uses the generator rather than manual T-page numbering.
- Produces all three pages.
- Verifies the output and proofreads it.

